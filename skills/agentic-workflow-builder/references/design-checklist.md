# Design Checklist

Apply every item to the workflow under design. If an item is not applicable, note it as N/A and move on. If an item cannot be satisfied from the provided goal and tools, record it as a design gap and list it under INCOMPLETE in the verdict.

## 1. System boundary

- Is the goal stated as an observable, verifiable outcome — not an activity description?
- Are all inputs listed, including their source, format, and validation rules?
- Are all outputs listed, including their destination and delivery guarantee (at-least-once, at-most-once, exactly-once)?
- Are environment constraints explicit (runtime, network, storage, permissions)?
- Are assumptions stated separately from verified facts?
- Is the boundary between the agent's responsibility and the external system's responsibility drawn explicitly?

## 2. State machine completeness

- Does every state have a defined entry condition?
- Does every state have a defined exit condition?
- Does every state have a defined failure path — no state may dead-end without a failure transition?
- Is there an explicit initial state?
- Is there at least one terminal state (success) and at least one terminal state (failure)?
- Are all transitions triggered by observable conditions, not internal heuristics?
- Are invariants stated and do they hold across every state, not just the happy path?
- Is the state machine free of unreachable states (every state is reachable from the initial state)?
- Is the state machine free of states with no path to a terminal state (no infinite loops except explicitly bounded retry states)?

## 3. Tool contracts

- Does every tool used in the workflow have a contract with preconditions, postconditions, and failure modes?
- Are preconditions checkable before invocation (not "the service is up" but a concrete API check)?
- Are postconditions verifiable after invocation (not "it worked" but a concrete response field or state assertion)?
- Is at least one failure mode defined per tool? A tool with no failure mode is an unverified assumption.
- Are retry policies bounded (max attempts, backoff strategy, jitter)?
- Are idempotency properties stated for tools that may be retried?
- Are tool calls rate-limited or throttled where the downstream system requires it?
- Is the tool selection criterion explicit — what determines which tool runs next?

## 4. Human-in-the-loop gates

- Is each gate triggered by a specific, observable condition — not a vague "when needed"?
- Does each gate define what the human is approving (the exact artifact, action, or decision)?
- Does each gate define both the approval path and the rejection path?
- Is there a timeout or escalation path if the human does not respond within a bounded time?
- Can the workflow proceed or safely hold without human input indefinitely?
- Is the gate the minimal necessary intervention — no unnecessary approvals that block autonomous operation?
- Are gate decisions logged for auditability?

## 5. Termination conditions

- Is the success condition stated as an exact, observable predicate — not "the task is done"?
- Is the failure condition stated as an exact, observable predicate — not "something went wrong"?
- Is there a cancellation trigger (user-initiated, timeout, or external signal)?
- Does cancellation have defined cleanup semantics — what state is rolled back, what is preserved, what is abandoned?
- Is there a maximum number of steps or iterations after which the workflow terminates regardless of state?
- Are there any paths that could loop indefinitely without reaching a terminal state?

## 6. Failure semantics

- Are retries bounded by max attempts and backoff (no infinite retry loops)?
- Are partial failures handled — if step N succeeds and step N+1 fails, is the system left in a recoverable state?
- Are transient failures distinguished from permanent failures (retryable vs. non-retryable)?
- Is there a compensation or rollback path for steps that cannot be retried idempotently?
- Are timeouts defined per state or per tool, with explicit action on expiry?
- Is escalation to a human or higher-order process defined for unrecoverable failures?
- Are errors propagated with sufficient context (tool name, state, input summary) for diagnosis?

## 7. Observability

- Are metrics emitted for each state transition (latency, count, error rate)?
- Is a correlation identifier (trace ID, request ID) propagated across all states and tool calls?
- Are log entries structured and emitted at each state entry, tool call, and state exit?
- Can an operator reconstruct the full execution path of a single run from the logs?
- Are human gate decisions logged with the approver identity and the artifact approved?
- Are cost-relevant metrics (token usage, API calls, compute time) emitted where applicable?

## 8. Resource bounds

- Are concurrency limits stated (max parallel tool calls, max concurrent workflows)?
- Are memory and CPU bounds stated or bounded by the runtime?
- Is there a cost budget (tokens, API calls, compute) with a mechanism to enforce or alert on it?
- Are rate limits on downstream tools respected with explicit values?
- Are there unbounded data structures (queues, buffers, history) that could grow without limit under failure?
- Is there a maximum wall-clock time for the entire workflow, after which it terminates?
