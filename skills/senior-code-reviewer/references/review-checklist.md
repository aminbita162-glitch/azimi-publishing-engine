# Review Checklist

Apply every item to the code under review. If an item is not applicable to the language or framework, note it as N/A and move on. If an item cannot be evaluated from the provided input, record it as a finding — missing critical information is itself a finding.

## 1. Correctness under concurrent load
- Are shared mutable state accesses protected by locks, atomics, or equivalent synchronization?
- Are there TOCTOU (time-of-check-time-of-use) races between validation and use?
- Can concurrent requests cause duplicate writes, lost updates, or phantom reads?
- Are database transactions scoped correctly (isolation level, optimistic/pessimistic locking)?
- Are background tasks, queues, or event handlers safe under concurrent dispatch?
- Are idempotency guarantees present where retries or duplicate delivery are possible?

## 2. Resource bounds and timeouts
- Are all I/O calls (HTTP, DB, cache, queue) bounded by explicit timeouts?
- Are connection pools sized and bounded?
- Are there unbounded loops, recursive calls, or data structures that can grow without limit?
- Are file descriptors, temp files, and handles cleaned up in all paths (success, error, cancel)?
- Are bulk operations paginated or streamed to prevent OOM under large inputs?
- Are rate limits and backpressure mechanisms in place for downstream dependencies?

## 3. Failure semantics and retries
- Are retry policies bounded (max attempts, backoff, jitter)?
- Are partial failures handled atomically — can a retry leave the system in an inconsistent state?
- Are errors propagated correctly, or silently swallowed (empty catch, broad except)?
- Are circuit breakers present for dependencies that can degrade?
- Is there a dead-letter or compensation path for failed background work?
- Does the code distinguish between transient and permanent failures?

## 4. Security (injection, authz, secrets, input validation)
- See references/security-patterns.md for the full security pattern catalog.
- Is all external input validated, typed, and bounded before use?
- Are authorization checks present on every privileged path, not just authentication?
- Are secrets loaded from environment or vaults, never hardcoded or logged?
- Is sensitive data sanitized from logs, error messages, and trace spans?
- Are TLS and certificate validation enforced for outbound connections?
- Are security-relevant decisions (authz, access control) testable and tested?

## 5. Maintainability at 10x scale
- Are functions and modules within reasonable size and complexity limits?
- Is there clear separation of concerns between transport, business logic, and persistence?
- Are public interfaces documented (types, contracts, failure modes)?
- Can the code be tested without spinning up the entire system?
- Are magic numbers and configuration values externalized?
- Does the code introduce unnecessary dependencies or abstractions?
- Would a new team member understand the critical path within 30 minutes of reading?

## 6. Observability and auditability
- Are log levels used correctly (INFO for business events, DEBUG for diagnostics, ERROR for failures)?
- Are log messages structured and correlated (request IDs, trace IDs)?
- Are metrics emitted for latency, error rate, and throughput on critical paths?
- Are alerts derivable from the emitted metrics?
- Can an operator reconstruct the sequence of events for a given request from logs?
- Are audit-relevant actions (auth, state changes, data access) logged with sufficient context?

## 7. Error handling completeness
- Are all error return values or exceptions checked and handled?
- Are default/fallback values safe (not empty string as success, not 0 as valid ID)?
- Are null/None/undefined accesses guarded or guaranteed by contract?
- Are error messages actionable (tell the operator what failed and what to do)?
- Does the code fail closed (deny by default) on security-critical errors?
- Are panic/exit paths safe — do they leak resources or leave state inconsistent?
