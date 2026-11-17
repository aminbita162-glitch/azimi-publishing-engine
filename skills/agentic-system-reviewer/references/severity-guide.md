# Severity Guide — Agentic System Reviewer

Classify every finding into one of four severity levels. When uncertain, classify to the higher severity.

---

## Critical

A Critical finding means the system will fail, cause harm, or compromise security under normal operation or a likely scenario. It blocks production use.

**Criteria (any one qualifies):**
- Data loss, corruption, or exfiltration is possible.
- Secrets can be exposed to logs, tool outputs, or end users.
- The agent can perform irreversible or high-cost actions without a human gate.
- The system has no termination guarantee (can loop forever).
- Prompt injection from tool output can control the agent's next action.
- There is no audit trail; post-hoc reconstruction is impossible.

## High

A High finding means the system will degrade or fail under realistic conditions, or that a Critical-class problem is mitigated but not fully resolved. It should block a release until fixed.

**Criteria (any one qualifies):**
- A failure mode is unhandled but not catastrophic (e.g., partial results silently dropped).
- Retries are missing or misconfigured (no backoff, no max count).
- A human-in-the-loop gate exists but can be bypassed under specific conditions.
- Observability gaps make diagnosis slow but not impossible.
- Resource bounds are missing for one class of resource (e.g., token budget exists but no cost ceiling).
- Required information for a complete review is missing from the design.

## Medium

A Medium finding means the system works today but will be fragile under scale, edge cases, or future changes. It should be tracked and fixed before the next milestone.

**Criteria (any one qualifies):**
- Error messages leak internal details to end users.
- Logging is present but unstructured or not correlated.
- A tool contract is documented but lacks a timeout or size bound.
- State is not persisted across restarts but the design tolerates restart loss.
- Tests exist but do not cover failure paths.
- Maintainability will degrade at 2–5x scale without refactoring.

## Low

A Low finding means a quality, clarity, or convention issue that does not affect correctness or safety. Fix opportunistically.

**Criteria (any one qualifies):**
- Naming or documentation inconsistencies.
- A tool could be idempotent but is not; current callers do not depend on it.
- A runbook is missing for a rare, non-critical failure mode.
- Configuration uses a hardcoded value that should be parameterized.
- Prompt versions are not tagged but are tracked in source control history.
