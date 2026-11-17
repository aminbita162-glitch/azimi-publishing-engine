# Reliability & Failure Semantics Review Checklist

Apply every item. Record a finding for any item where the system under review fails to satisfy the requirement or where the design is silent.

---

## 1. System Boundaries & Failure Surface

- [ ] Are all external dependencies (LLM APIs, databases, queues, storage, identity providers) enumerated with their failure modes?
- [ ] Is there a defined boundary between trusted and untrusted input? Does every tool or plugin accept input through a validated entry point?
- [ ] Are network calls isolated so that a single downstream outage does not cascade into a full agent stall?
- [ ] Is the blast radius of each tool documented — what state can it read, write, or delete?

## 2. Partial Failure & Degradation

- [ ] Does each tool define partial-success semantics? Can a tool return partial output without the agent treating it as complete?
- [ ] Is there a defined degradation path when a non-critical dependency is unavailable (e.g., web search down → proceed without it, or fail closed)?
- [ ] Are multi-step workflows idempotent? If a step is retried after a partial write, does it produce the same end state?
- [ ] Are intermediate results persisted so that a crash mid-workflow does not lose all progress?

## 3. Retry, Backoff, and Retry Storms

- [ ] Is every retry bounded by a maximum attempt count?
- [ ] Is exponential backoff with jitter applied to retries on external calls?
- [ ] Are retries suppressed for non-retryable errors (4xx, validation failures, auth errors)?
- [ ] Is there a circuit breaker or admission gate that halts retries when a downstream is consistently failing?
- [ ] Could parallel tool calls trigger a thundering herd against a single backend? If so, is concurrency limited?
- [ ] Is the total retry budget (time × attempts) bounded and visible to the operator?

## 4. Timeout Behavior

- [ ] Does every external call have an explicit timeout?
- [ ] Are timeouts propagated correctly — does a timed-out call leave the system in a consistent state?
- [ ] Is there a deadline-cancellation mechanism for long-running agent loops? Can a stuck loop be killed externally?
- [ ] Are timeouts calibrated to the slowest realistic response, not the average?
- [ ] Is there a watchdog for agent steps that block indefinitely (e.g., waiting for human input, spinning on a resource)?

## 5. State Corruption & Consistency

- [ ] If the agent maintains conversation or task state, is it versioned or schema-migrated?
- [ ] Are state mutations atomic or transactional? Can a crash leave state half-written?
- [ ] Is there a mechanism to detect and recover from corrupted state (checksums, integrity checks, rollback)?
- [ ] Does the agent guard against writing to state after a failure mid-step (stale-write prevention)?
- [ ] Is the session/history store resilient to concurrent access from the same user across multiple sessions?

## 6. Recovery & Human-in-the-Loop

- [ ] After a failure, does the agent resume from the last known-good checkpoint rather than restarting from zero?
- [ ] Is there a defined recovery procedure for each failure class (tool timeout, LLM refusal, auth lapse, quota hit)?
- [ ] Does the system surface failures to a human operator with enough context to intervene (trace ID, input, error, state snapshot)?
- [ ] Are there guardrails on autonomous recovery? Can the agent retry infinitely without escalating?
- [ ] Is there a maximum number of recovery attempts before mandatory human escalation?
- [ ] Does the agent distinguish between recoverable and unrecoverable errors in its output to the user?

## 7. Resource Exhaustion

- [ ] Are token budgets bounded per-request and per-session? What happens at the limit?
- [ ] Is memory usage bounded for long-running sessions (history truncation, summarization, eviction)?
- [ ] Are there limits on concurrent tool calls, parallel branches, or spawned sub-agents?
- [ ] Is disk/file usage bounded for scratch space, caches, and generated artifacts?
- [ ] Is there backpressure when the request queue exceeds capacity, or does the system accept unbounded load?

## 8. Observability of Failures

- [ ] Is every failure logged with a structured, correlatable trace ID?
- [ ] Are error categories distinguishable in telemetry (timeout vs. auth vs. rate-limit vs. logic error)?
- [ ] Is there an alert on sustained error rates or circuit-breaker trips?
- [ ] Can an operator reconstruct the full decision trace of a failed run from logs alone?
- [ ] Are silent failures possible? Is there a mechanism that catches "succeeded but wrong" outcomes?
- [ ] Are retries and their outcomes visible in telemetry, not just final success/failure?

## 9. Concurrency & Race Conditions

- [ ] If multiple agents or sessions share state, is access serialized or conflict-detected?
- [ ] Are tool calls that modify shared resources (files, DB rows) protected against concurrent writes?
- [ ] Can a user trigger the same long-running action twice simultaneously? Is the result defined?
- [ ] Are async callbacks ordered or guaranteed not to interleave destructively?

## 10. LLM-Specific Failure Modes

- [ ] Is there handling for structured-output failures (JSON parse errors, schema violations, truncated responses)?
- [ ] Does the system guard against hallucinated tool calls or fabricated parameters?
- [ ] Is the context window overflow handled gracefully (truncation strategy, not a crash)?
- [ ] Are model refusal and safety-filter triggers treated as a distinct failure class with a defined response?
- [ ] Is there detection for model loops (repeating the same tool call or output indefinitely)?
- [ ] Is there a cost guardrail that halts execution when spend exceeds a threshold?
