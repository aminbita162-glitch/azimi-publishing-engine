# Sample Output

The following is a realistic example of the reviewer's output format. It demonstrates multi-severity findings, evidence citation, and a verdict line.

---

### Critical
- Unbounded retry on LLM API calls with no circuit breaker
  Evidence: The tool layer calls `call_llm()` in a `while True` loop (agent.py:142) that retries on every exception type including `AuthenticationError` and `ValidationError`, with no maximum attempt count and no backoff. The only exit condition is a successful response.
  Impact: An LLM provider outage or a persistent auth failure causes the agent to retry indefinitely, consuming API quota, blocking the worker thread, and potentially triggering rate-limit cascades across other consumers sharing the API key. Under sustained failure the retry loop never terminates — the agent hangs with no recovery path.
  Required fix: Introduce a bounded retry policy: maximum 3 attempts, exponential backoff with jitter (base 1s, factor 2, cap 30s), suppress retries for non-retryable errors (HTTP 4xx except 429, JSON schema violations, auth errors). Add a circuit breaker that opens after 5 consecutive failures within a 60s window and trips a defined degradation path (fail closed with a structured error) rather than continuing to call the failing endpoint.

- State corruption on crash mid-workflow with no transactional writes
  Evidence: The workflow engine writes step results to `session_state.json` via `json.dump()` after each step (workflow.py:88–95). If the process is killed between writing the status field and writing the result field, the file is left partially written. There is no atomic write (temp-file + rename), no checksum, and no rollback.
  Impact: A crash at any point during a multi-step workflow leaves the session state file in an inconsistent state. On restart, the agent reads corrupted JSON or a logically inconsistent record and may proceed on invalid state, silently producing wrong outputs or crashing repeatedly.
  Required fix: Use atomic writes (write to a temporary file, then `os.replace` to the target). Add a JSON schema validation step on load that rejects corrupted state and falls back to the last known-good checkpoint. Document the recovery procedure for an operator who encounters a corrupted state file.

### High
- Timeout configured only on the main LLM call, not on tool sub-calls
  Evidence: `call_llm()` sets a 120s timeout (agent.py:130), but `web_search()` (tools.py:44), `db_query()` (tools.py:71), and `file_read()` (tools.py:103) make HTTP/IO calls with no timeout parameter. The database connection pool has no statement timeout configured.
  Impact: Any of the three tool calls can block indefinitely if their downstream service hangs. A single hung tool call stalls the agent's event loop with no watchdog to detect or kill it. Under concurrent load, this can exhaust the worker pool.
  Required fix: Set explicit timeouts on every tool call (web_search: 10s, db_query: 30s, file_read: 5s). Configure a statement timeout on the DB connection pool. Add a per-tool-call deadline wrapper that cancels the call and returns a structured timeout error if exceeded.

- Silent failure on structured-output parsing
  Evidence: The agent parses LLM JSON output with `json.loads(response)` inside a bare `except Exception` block (agent.py:201) that logs the error and returns `None`. The caller treats `None` as a valid empty result and proceeds to the next step.
  Impact: When the model returns malformed JSON or truncated output, the agent silently proceeds with a null payload. Downstream steps operate on missing data, producing wrong but well-formed outputs. The error is logged but not surfaced to the user or operator as a failure — the run appears successful.
  Required fix: Distinguish parse failure from empty result. On parse failure, either retry with a repair prompt (bounded) or fail the step with a structured error that propagates to the user. Never allow `None` from a parse failure to be treated as a valid empty payload.

- No maximum retry ceiling before mandatory human escalation
  Evidence: The recovery handler (recovery.py:34–50) retries failed steps up to 5 times, then logs a warning and retries 5 more times. There is no path that escalates to a human operator or aborts the workflow.
  Impact: A persistently failing step cycles through 10 retries with no escalation, consuming resources and delaying detection. The operator is never notified that a run is stuck.
  Required fix: Define a hard maximum (e.g., 3 recovery attempts) after which the workflow transitions to a `FAILED` state, writes a recovery record with full context, and notifies the configured operator channel. Document the escalation criteria.

### Medium
- Backoff present but jitter absent
  Evidence: The retry loop in `call_llm()` uses `time.sleep(2 ** attempt)` (agent.py:155) — exponential backoff without jitter. All concurrent retries on the same failure will sleep for identical durations and retry simultaneously.
  Impact: Under concurrent failures (e.g., rate-limited batch requests), all retries synchronize and hit the endpoint simultaneously at each backoff interval, increasing the probability of continued rate-limiting and extending the outage.
  Required fix: Add jitter: `time.sleep((2 ** attempt) + random.uniform(0, 1))` or use a full-jitter strategy. This decorrelates concurrent retries and smooths load on the recovering endpoint.

- Observability covers final outcomes but not retry attempts
  Evidence: Telemetry logs the final result of each tool call (telemetry.py:67) but does not emit events for individual retry attempts, their durations, or whether they were retryable vs. non-retryable errors.
  Impact: Burst retry storms and transient failures are invisible in dashboards. An operator seeing a 200ms final latency cannot tell whether the call succeeded on attempt 1 or attempt 5 after 30s of retries.
  Required fix: Emit a structured event per retry attempt (attempt number, error category, duration, retryable flag) correlated by the same trace ID. Surface retry counts and cumulative retry time in the run summary.

- Concurrent access to session state not explicitly serialized
  Evidence: The session store (`SessionStore` in store.py) uses an in-memory dict with no lock. The architecture currently runs one agent per process, so contention is unlikely, but the design does not prevent a second request from the same session ID from arriving during an active write.
  Impact: Under the current single-worker deployment this is unlikely to manifest. If the deployment scales to multiple workers or async handling, concurrent writes to the same session can interleave and corrupt the state dict.
  Required fix: Add a per-session lock (or switch to a serialized store). Document the concurrency model and the assumption that one session is active in one worker at a time.

### Low
- Timeouts calibrated to average latency, not worst-case
  Evidence: The web_search tool timeout is set to 5s (tools.py:44), which matches the observed average response time of 2.3s. The P99 latency for the search provider is 8s per the provider's SLA documentation.
  Impact: Under provider-side latency spikes (P99 events), legitimate successful calls will be killed at 5s and retried, adding load to an already slow endpoint.
  Required fix: Calibrate the timeout to P99 or P99.9 latency (e.g., 15s for web_search) and rely on the circuit breaker to handle sustained degradation rather than aggressive timeouts.

- Error messages include trace ID but not input or state snapshot
  Evidence: Error logs (logger.py:28) include the trace ID and exception message but do not capture the input that triggered the call or a snapshot of the session state at the point of failure.
  Impact: An operator investigating a failed run can see what failed but must reproduce the input manually to diagnose why. This increases mean-time-to-resolution but does not affect correctness.
  Required fix: Include the sanitized input (redact secrets) and a lightweight state snapshot (current step, step count, session ID) in error logs for failed calls.

Verdict: FAIL
