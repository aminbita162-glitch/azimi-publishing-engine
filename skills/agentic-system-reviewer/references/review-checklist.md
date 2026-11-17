# Review Checklist — Agentic System Reviewer

Apply every item below to the system under review. Each unanswered or failing item becomes a finding classified by the severity guide.

---

## 1. Tool Selection Criteria and Contracts

- [ ] Is every tool's purpose documented and justified against alternatives?
- [ ] Does each tool have a typed input contract (schema, types, constraints)?
- [ ] Does each tool have a typed output contract (return shape, error shape)?
- [ ] Are tool side-effects (filesystem, network, DB, payment) explicitly marked?
- [ ] Are tools idempotent where re-invocation is possible?
- [ ] Is there a maximum token/size bound on tool inputs and outputs?
- [ ] Are tool timeouts defined and enforced?
- [ ] Are deprecated or unsafe tool variants removed or guarded?

## 2. State Machine Completeness

- [ ] Is every agent state explicitly named and documented?
- [ ] Are all valid state transitions enumerated?
- [ ] Are invalid or unreachable states identified and prevented?
- [ ] Is there a defined initial state and a defined terminal state set?
- [ ] Can the system reach a dead-lock or live-lock state?
- [ ] Is state persisted or recoverable across process restarts?
- [ ] Are concurrent state mutations guarded (locks, queues, CAS)?

## 3. Termination Conditions

- [ ] Is there an explicit maximum-step / maximum-iteration bound?
- [ ] Is there a wall-clock timeout for the overall task?
- [ ] Are infinite loops detectable and interruptible?
- [ ] Does the agent stop when all sub-tasks report done, not just on success?
- [ ] Is there a fail-closed path when the agent cannot make progress?

## 4. Human-in-the-Loop Gates

- [ ] Are approval gates placed before irreversible or high-cost actions?
- [ ] Is the human shown enough context to make an informed approval?
- [ ] Can the human reject and branch (not just approve/abort)?
- [ ] Is there a timeout or escalation path if the human does not respond?
- [ ] Are gates logged with who approved what and when?
- [ ] Are there no gates that can be silently bypassed by the agent itself?

## 5. Failure Semantics and Retries

- [ ] Are tool failures classified (transient vs permanent vs partial)?
- [ ] Is retry policy explicit (count, backoff, jitter, max delay)?
- [ ] Is there a circuit breaker for repeated downstream failures?
- [ ] Are partial results handled (not treated as full success or full failure)?
- [ ] Are error messages surfaced to the caller without leaking internals?
- [ ] Is there a rollback or compensating action for multi-step failures?

## 6. Resource Bounds

- [ ] Is there a token budget per turn and per task?
- [ ] Is there a cost ceiling (dollars) per task?
- [ ] Is there a concurrent-call limit on tools?
- [ ] Are queue depths bounded and back-pressured?
- [ ] Are file handles, connections, and temp files cleaned up on all paths?
- [ ] Is memory growth bounded (context window trimming, history pruning)?

## 7. Observability and Audit Trail

- [ ] Is every agent decision logged with inputs, outputs, and rationale?
- [ ] Are tool calls logged with arguments, latency, and status?
- [ ] Is there a correlation ID per task for tracing across agents/hops?
- [ ] Can an auditor reconstruct the full execution path post-hoc?
- [ ] Are logs structured (JSON) and queryable?
- [ ] Are sensitive fields redacted from logs (secrets, PII, credentials)?
- [ ] Are there metrics dashboards for latency, error rate, cost, and step count?

## 8. Security

- [ ] Are secrets stored in a vault, never hardcoded or logged?
- [ ] Is the agent sandboxed (filesystem, network egress) where possible?
- [ ] Are tool inputs validated against injection (prompt, SQL, command)?
- [ ] Is untrusted output from tools/tools sanitized before being fed to the model?
- [ ] Is there a defense against prompt injection from tool-returned content?
- [ ] Is data exfiltration prevented (no arbitrary outbound network from tools)?
- [ ] Are permissions least-privilege (scope, duration, blast radius)?
- [ ] Is there a kill switch to halt all agents immediately?

## 9. Maintainability at 10x Scale

- [ ] Can the system handle 10x the current load without redesign?
- [ ] Are agent prompts version-controlled and diffable?
- [ ] Is there a regression test suite for agent behavior?
- [ ] Can new tools be added without modifying core orchestration?
- [ ] Is the system observable enough to diagnose a novel failure in under 30 minutes?
- [ ] Is there runbook documentation for the top 10 failure modes?
- [ ] Is there a change-management process for prompt or tool modifications?
