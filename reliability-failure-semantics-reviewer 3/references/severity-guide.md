# Severity Guide for Reliability Findings

Use these definitions to classify every finding. When a finding spans two levels, assign the higher one.

---

## Critical

Data loss, unrecoverable state corruption, or an unbounded failure mode that can take the entire system down with no defined recovery path.

A finding is **Critical** if **any** of the following hold:

- A single component failure can silently corrupt persistent state with no detection or rollback mechanism.
- There is no timeout on an external call that can block the agent indefinitely, and no external watchdog exists.
- Retries are unbounded or can form a positive-feedback loop (retry storm) with no circuit breaker.
- A partial tool failure is treated as full success, causing downstream operations to execute on invalid data.
- Recovery after a crash restarts from the beginning, losing all intermediate work with no checkpoint.
- The system can enter a state from which no automated or manual recovery is documented.

## High

A failure mode that causes significant operational disruption, degrades correctness silently, or requires manual intervention but does not destroy data or block recovery entirely.

A finding is **High** if **any** of the following hold:

- A timeout exists but is misconfigured or does not cover all call paths, leaving some calls unbounded.
- Retries are bounded but lack jitter or backoff, risking thundering-herd behavior under load.
- Error categorization is absent or coarse — operators cannot distinguish timeout from auth from logic errors.
- A degradation path exists but is undefined for at least one non-critical dependency.
- Silent failures are possible: the system can return a wrong-but-well-formed result with no error signal.
- Human-in-the-loop escalation is mentioned but has no maximum retry ceiling before escalation is mandatory.
- State mutations are not transactional; a crash can leave state inconsistent but recoverable.
- Token or resource budgets are unbounded per-session, allowing a single session to exhaust shared capacity.

## Medium

A reliability weakness that reduces resilience or observability but is unlikely to cause data loss or system-wide outage under normal operation. It manifests under edge cases or sustained load.

A finding is **Medium** if **any** of the following hold:

- Backoff exists but jitter is absent, increasing collision probability under concurrent retries.
- Retry logic does not distinguish retryable from non-retryable errors, wasting attempts on permanent failures.
- Observability covers final outcomes but not retry attempts, making burst storms invisible.
- Context-window overflow is handled but the truncation strategy is undefined or undocumented.
- Concurrent access to shared state is not explicitly serialized but the current architecture makes contention unlikely.
- Cost guardrails are absent but the deployment context limits blast radius (e.g., single-user, bounded sessions).
- Model-loop detection is absent but there is an outer iteration cap that bounds the damage.

## Low

A minor gap in defensive design, documentation, or edge-case handling that does not affect correctness under normal operation and is unlikely to escalate under load.

A finding is **Low** if **any** of the following hold:

- Timeouts are present and correct but not calibrated to worst-case rather than average latency.
- Error messages include a trace ID but do not carry the full input or state snapshot for diagnosis.
- The degradation path is defined but not documented, requiring source-code reading to discover.
- Retry budgets are bounded and visible but not surfaced in a dashboard or status endpoint.
- Idempotency is implied by the architecture but not explicitly tested or documented.
- A non-critical dependency lacks a circuit breaker but has a short, bounded timeout that limits exposure.

---

## Classification Rules

1. **Missing information is a finding.** If the input does not provide enough detail to evaluate a checklist item, record it under High (or Critical if the missing area is state corruption or unbounded retries).
2. **Never split a single root cause across two severities.** Assign the highest applicable.
3. **Never downgrade** a finding because the system is "probably fine in practice." Rate on the design as presented.
4. **Do not invent findings** for requirements the system explicitly states it does not support — record those as scope limitations, not reliability defects, only if the omission creates a real failure path.
5. **Every finding must cite evidence** from the input. No evidence, no finding.
6. **The verdict is independent of finding count.** One Critical finding is a FAIL regardless of how many Low findings exist.
7. **Verdict mapping**: `FAIL` = any Critical finding. `CONDITIONAL` = High findings but no Critical. `PASS` = no Critical or High findings (Medium/Low only).
