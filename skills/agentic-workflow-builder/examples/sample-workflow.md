# Sample Workflow

**Input:** Design a workflow that takes a user's research question, searches a knowledge base, summarizes the findings, and produces a cited answer. Available tools: `search_kb(query, limit)`, `summarize(text, max_tokens)`, `cite(source_id)`.

---

### Goal

Produce a cited answer to a user's research question using the knowledge base, with every claim in the answer traceable to a retrieved source.

### System Boundary

- Inputs: research question (string, max 2000 chars), source count limit (integer, default 5, max 20)
- Outputs: cited answer (markdown string, max 4000 tokens), source list (array of source IDs with metadata)
- Environment constraints: single-threaded execution, knowledge base available over HTTP with 10-second SLA
- Assumptions: the knowledge base returns relevance-ranked results; the summarizer preserves factual content from its input; the user has read access to the cited sources

### State Machine

- States:
  - `VALIDATE_INPUT`: check the research question for format and length constraints
  - `SEARCH`: call `search_kb` with the validated query and limit
  - `EVALUATE_RESULTS`: check whether the search returned sufficient results to answer
  - `HUMAN_GATE_SUFFICIENCY`: if results are insufficient, ask the user whether to proceed with partial results or refine the query
  - `SUMMARIZE`: call `summarize` on the retrieved passages
  - `CITE`: call `cite` for each source referenced in the summary
  - `ASSEMBLE_OUTPUT`: combine the summary and citations into the final answer
  - `SUCCESS`: terminal — the cited answer is ready
  - `FAILURE_VALIDATION`: terminal — the input was invalid
  - `FAILURE_NO_RESULTS`: terminal — the search returned no results and the user declined to proceed
  - `FAILURE_TOOL`: terminal — a tool call failed after all retries
  - `FAILURE_TIMEOUT`: terminal — the workflow exceeded its wall-clock budget

- Transitions:
  - `VALIDATE_INPUT` → `SEARCH`: input passes all validation checks
  - `VALIDATE_INPUT` → `FAILURE_VALIDATION`: input fails validation (empty, over length, non-string)
  - `SEARCH` → `EVALUATE_RESULTS`: `search_kb` returns a response (success or empty)
  - `SEARCH` → `FAILURE_TOOL`: `search_kb` fails after max retries
  - `EVALUATE_RESULTS` → `SUMMARIZE`: results are sufficient (≥ 1 result returned)
  - `EVALUATE_RESULTS` → `HUMAN_GATE_SUFFICIENCY`: results are insufficient (0 results or below a confidence threshold)
  - `HUMAN_GATE_SUFFICIENCY` → `SEARCH`: user approves a refined query (new query provided)
  - `HUMAN_GATE_SUFFICIENCY` → `FAILURE_NO_RESULTS`: user declines to proceed
  - `HUMAN_GATE_SUFFICIENCY` → `FAILURE_NO_RESULTS`: gate timeout (60 seconds) with no response
  - `SUMMARIZE` → `CITE`: `summarize` returns a summary
  - `SUMMARIZE` → `FAILURE_TOOL`: `summarize` fails after max retries
  - `CITE` → `ASSEMBLE_OUTPUT`: all citations resolved
  - `CITE` → `FAILURE_TOOL`: `cite` fails for a source after max retries
  - `ASSEMBLE_OUTPUT` → `SUCCESS`: output assembled and validated
  - Any state → `FAILURE_TIMEOUT`: workflow wall-clock budget (120 seconds) is exceeded

- Invariants:
  - At most one tool call in flight at any time.
  - Every tool call has a 10-second timeout.
  - No tool is invoked with inputs that have not been validated against its preconditions.
  - The research question is never logged in full — only its hash for correlation.
  - Human gate approval is required before re-running `SEARCH` with a refined query.

### Tool Contracts

- Tool: `search_kb`
  Preconditions: query is a non-empty string ≤ 2000 chars; limit is an integer 1–20; the HTTP endpoint is reachable (verified by a 1-second health check).
  Postconditions: returns an array of {source_id, passage, relevance_score} objects; the array may be empty; each source_id is a non-empty string.
  Failure modes: endpoint unreachable (retryable); endpoint returns 5xx (retryable); endpoint returns 429 (retryable after backoff); endpoint returns 4xx with validation error (non-retryable); response schema mismatch (non-retryable).
  Retry policy: max 3 attempts, exponential backoff (1s, 2s, 4s) with 0–50% jitter, retryable failures only.

- Tool: `summarize`
  Preconditions: text is a non-empty string; max_tokens is an integer 100–4000; input text does not exceed the model's context window (verified by token count before invocation).
  Postconditions: returns a string ≤ max_tokens; the summary contains only claims present in the input text (no hallucinated content — verified by a citation check in `CITE`).
  Failure modes: model timeout (retryable); model returns empty string (non-retryable — treat as a generation failure); model exceeds context window (non-retryable — input was not properly bounded).
  Retry policy: max 2 attempts, fixed 2-second backoff, retryable failures only.

- Tool: `cite`
  Preconditions: source_id is a non-empty string matching a source returned by `search_kb`; the source exists in the knowledge base (verified by a lookup).
  Postconditions: returns a citation object {source_id, url, title, retrieved_at}; the citation is valid and resolvable.
  Failure modes: source_id not found (non-retryable — the source was never returned or has been deleted); citation service unreachable (retryable); citation service returns malformed response (non-retryable).
  Retry policy: max 3 attempts, exponential backoff (0.5s, 1s, 2s) with 0–50% jitter, retryable failures only.

### Human Gates

- **Sufficiency gate**: triggered when `EVALUATE_RESULTS` determines the search results are insufficient (zero results or all results below a relevance threshold of 0.3). The human is shown the query and the result count with relevance scores. On approval with a refined query → transition to `SEARCH` with the new query. On rejection → transition to `FAILURE_NO_RESULTS`. On timeout (60 seconds) → transition to `FAILURE_NO_RESULTS`. The gate decision (approver identity, action, timestamp) is logged at INFO level.

### Termination Conditions

- Success: the workflow reaches `ASSEMBLE_OUTPUT` and the output passes validation (non-empty, ≤ 4000 tokens, at least one citation present).
- Failure: the workflow reaches any `FAILURE_*` terminal state — input invalid, no results and user declined, tool failure after all retries, or wall-clock timeout exceeded.
- Cancellation: the caller sends a cancellation signal; the current state is allowed to complete or fail its current tool call; no new tool calls are initiated; any acquired resources are released; the workflow transitions to the nearest `FAILURE_*` state with a cancellation reason.

### Failure Semantics

- Retry: per-tool retry policies as defined in each tool contract. Max 3 attempts for `search_kb` and `cite`, max 2 for `summarize`. Exponential backoff with jitter for network failures; no retry for validation or schema failures.
- Timeout: 10 seconds per tool call; 120 seconds for the entire workflow (wall-clock). On tool timeout, the tool call is retried if attempts remain; on workflow timeout, the workflow transitions to `FAILURE_TIMEOUT` regardless of current state.
- Partial failure: if `SUMMARIZE` succeeds but `CITE` fails for one source, that source is dropped from the output and a warning is emitted; the remaining citations are assembled. If `CITE` fails for all sources, the workflow transitions to `FAILURE_TOOL` (a citationless answer is not acceptable). If `SEARCH` succeeds with partial results and `SUMMARIZE` fails, the search results are discarded — no checkpoint is persisted because the workflow is stateless between runs.
- Escalation: on `FAILURE_TOOL` or `FAILURE_TIMEOUT`, an ERROR-level log entry is emitted with the state name, last tool call, error message, and retry count. A metric `workflow_failure_total{state, reason}` is incremented. The error is propagated to the caller as a structured error object. No human escalation queue is configured for this workflow — failures are surfaced to the caller for manual retry or refinement.

### Observability

- Metrics: `workflow_run_total{outcome}` (success/failure), `workflow_duration_seconds`, `tool_call_total{tool, outcome}`, `tool_call_duration_seconds{tool}`, `human_gate_total{gate, decision}`.
- Logging: INFO at every state entry and exit with state name, trace ID, and elapsed time. ERROR on any tool failure with tool name, error type, error message, and retry attempt number. INFO on human gate decision with approver identity and action.
- Tracing: a trace ID is generated at workflow start and propagated to every tool call as a header. Each state transition creates a span; each tool call creates a child span. The trace ID is returned in the output for correlation.

### Resource Bounds

- Concurrency limits: 1 (single-threaded, at most one tool call in flight).
- Memory/CPU bounds: input text capped at 2000 chars; summary capped at 4000 tokens; search results capped at 20 entries. No unbounded data structures.
- Cost budget: max 10 tool calls per workflow run (search: 1–3, summarize: 1–2, cite: 1–20 but bounded by the source count limit). A `workflow_cost_total` metric tracks token usage.
- Rate limits: `search_kb` is limited to 1 call per second by the downstream service; the workflow does not batch or parallelize search calls, so this is inherently respected.

Verdict: COMPLETE
