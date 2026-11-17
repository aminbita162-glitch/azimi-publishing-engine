# Failure Semantics

How to specify retries, timeouts, partial failure, and escalation in an agentic workflow. Follow these when constructing the Failure Semantics section of the output.

## Retries

- State the maximum number of attempts explicitly. "Retry until it works" is not a policy.
- State the backoff strategy: fixed (same delay each time), linear (delay increases by a fixed delta), or exponential (delay doubles each time, optionally with a cap).
- Add jitter to every retry delay to prevent thundering herd on shared downstream systems. State the jitter range (e.g., 0–50% of the base delay, randomized uniformly).
- Define which failures are retryable and which are not:
  - Retryable: network timeout, 5xx from a stateless service, rate limit (429) after a delay, transient connection reset.
  - Non-retryable: 4xx with a validation error, 401/403 (auth won't improve by retrying), malformed request, policy denial.
- On the final retry attempt, the failure must be classified and propagated — it does not become a silent success.
- State whether the retry re-executes the entire tool call or resumes from a checkpoint. These have different idempotency requirements.

## Timeouts

- Define a timeout for every state that performs I/O or waits on an external condition.
- State the timeout value explicitly (e.g., 30 seconds per tool call, 120 seconds per state, 600 seconds for the entire workflow).
- On timeout, define the action: retry, fail the state, escalate to human, or cancel the workflow.
- Distinguish between per-call timeouts (one tool invocation) and per-state timeouts (the entire state including retries). These should be different values — the state timeout must be greater than the product of max-retries × per-call timeout.
- A timeout on a human gate must escalate, not silently wait forever.

## Partial failure

- Partial failure occurs when some steps in the workflow succeed and a later step fails. The design must specify what happens to the already-completed work.
- Options, in order of preference:
  1. **Compensation**: undo the completed work via a reverse operation (e.g., delete the created resource, revert the updated record). State the compensation logic.
  2. **Checkpoint and resume**: persist the completed work and allow a subsequent run to resume from the point of failure. State what is persisted and how the resume is triggered.
  3. **Fail forward**: leave the completed work as-is and mark the workflow as partially complete with a manual remediation step. State what is left inconsistent and what the operator must do.
- Never leave the system in an inconsistent state without explicitly stating that it will be inconsistent and what the recovery action is.
- If the workflow orchestrates multiple agents or sub-tasks, state whether a failure in one sub-task aborts all others or allows them to complete.

## Escalation

- Define escalation as the action taken when the workflow cannot recover autonomously — all retries exhausted, all compensation paths failed, or a human gate timed out without a response.
- Escalation targets:
  - Human operator: the workflow halts and produces a structured incident report (state, last tool call, error, attempted actions).
  - Dead-letter queue: the failed work item is enqueued for manual or out-of-band processing. State the queue name and retention policy.
  - Higher-order workflow: a parent process is notified and takes corrective action. State the notification mechanism.
- Escalation must be observable: an alert, a log entry at ERROR level, and a metric increment.
- Escalation is terminal — after escalation, the workflow does not continue attempting work on its own.

## Error propagation

- Every error must carry enough context to diagnose without re-running: tool name, state name, input summary (redacted of secrets), error type, error message, and the retry attempt number.
- Errors must not be silently swallowed. An empty catch block, a broad except with no logging, or a fallback to a default value without an error signal are all design flaws.
- Distinguish between the error that caused a failure and the error that is reported to the caller. The reported error may be sanitized for security; the diagnostic error must be full-fidelity in the logs.
