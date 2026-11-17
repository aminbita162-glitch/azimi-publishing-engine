# From Architecture to Implementation Roadmap {{#ch-roadmap}}

OBJECTIVES: Translate a system architecture into a sequenced implementation roadmap with measurable milestones. || Map stakeholders, capabilities, and dependencies into a document that survives contact with production. || Identify and avoid the seven most common failure modes in roadmap-to-execution translation.

## The Architecture-to-Roadmap Translation Problem

Every production system begins as an architecture diagram, a set of quality attributes, and a collection of stakeholder expectations. The implementation roadmap is the bridge between these abstractions and the daily engineering decisions that determine whether the system ships, survives, and scales. The translation problem is not merely sequencing work items. It is the discipline of preserving intent, measurability, and accountability across the gap between design and deployment.

The translation fails in predictable ways. Architects produce roadmaps that encode design elegance but not production constraints. Engineering leads produce roadmaps that encode task lists but not the rationale behind sequencing decisions. Stakeholders receive a calendar and lose the reasoning that would let them renegotiate when reality intervenes. The solution is a structured translation process that carries forward the decision context, not just the task list.

Consider the three layers that must remain coherent throughout translation. The first layer is the architecture itself: component boundaries, data flows, quality attributes, and the constraints that shape them. The second layer is the capability map: what the system must do, broken into discrete, testable capabilities that map to architecture components. The third layer is the implementation roadmap: sequenced work items, each tied to a capability, each carrying a definition of done that reflects the architecture's quality attributes. When any layer drifts, the roadmap becomes a fiction.

The translation process has four phases. Phase one decomposes the architecture into capabilities. Phase two maps each capability to a measurable acceptance criterion. Phase three sequences the capabilities by dependency and risk. Phase four assigns each capability to a milestone with a binary readiness gate. Each phase produces an artifact that the next phase consumes. No phase is optional, and no artifact is implicit.

| Phase | Input | Output | Verification |
|-------|-------|--------|-------------|
| Decompose | Architecture document, quality attributes | Capability map with 15-40 items | Every component has at least one capability |
| Measure | Capability map, stakeholder requirements | Acceptance criteria per capability | Each criterion is binary and testable |
| Sequence | Capabilities, dependencies, risk register | Dependency graph with critical path | No circular dependencies exist |
| Assign | Sequenced capabilities, team capacity | Milestone plan with gate criteria | Every milestone has a binary gate |

The verification column is not decorative. Each verification step catches a specific failure mode that recurs across production projects. Capabilities without architectural coverage produce phantom work items that consume engineering time without advancing the system. Acceptance criteria that are not binary produce endless debate about whether a milestone is complete. Circular dependencies produce deadlock schedules that no amount of re-planning can resolve. Milestones without gate criteria produce the most expensive failure: a system that ships without anyone confirming it is ready.

### Why Architecture Diagrams Are Not Roadmaps

An architecture diagram answers the question: what are the components and how do they interact? A roadmap answers the question: in what order do we build them, and what confirms each step? The two questions share a subject but not a method. An architecture diagram is a spatial arrangement of components; a roadmap is a temporal arrangement of work. Conflating them produces roadmaps that list components as if they were tasks, ignoring the engineering work that connects them.

The gap between diagram and roadmap is most visible in the integration layer. An architecture diagram shows two services connected by an arrow. The roadmap must account for the contract negotiation, the schema design, the error handling, the retry semantics, the circuit breaker, the observability hooks, and the integration test suite that makes that arrow real. A roadmap derived directly from the diagram omits all of this and discovers it during integration, when the cost of rework is highest.

The remedy is a capability decomposition that operates at a finer grain than the architecture diagram. Each component in the diagram is decomposed into three to seven capabilities. Each capability is a statement of what the system must do, not what the system is. A component called `Agent Orchestrator` becomes capabilities like `route agent invocations by task type`, `enforce execution timeout`, `capture per-invocation telemetry`, and `recover from agent process failure`. These capabilities are the atoms of the roadmap.

### The Rationale Carrier Problem

A roadmap that does not carry its own rationale is a schedule that cannot be renegotiated. When a milestone slips, the team needs to know why it was placed where it was, what depends on it, and what the consequences of moving it are. A roadmap without rationale forces the team to either accept the slip silently or re-derive the entire sequencing logic under pressure. Both outcomes are bad.

The solution is a rationale field on every roadmap entry. Each work item carries three pieces of context: the capability it implements, the dependency that determines its position, and the risk that determines its priority. When a milestone slips, the team reads the rationale fields and determines the blast radius. When a stakeholder requests a reprioritization, the team reads the rationale fields and determines whether the request is compatible with the dependency graph.

The rationale carrier is not a documentation burden. It is a decision-support tool that pays for itself the first time a milestone slips. A roadmap entry without a rationale is a task that the team cannot defend, cannot renegotiate, and cannot safely move. A roadmap entry with a rationale is a decision that the team can revisit with full context.

## Stakeholder Mapping and Communication Contracts

A production agent system has more stakeholders than any engineer initially assumes. The engineering team is one stakeholder among many. The product owner, the security reviewer, the compliance officer, the operations lead, the customer support lead, and the executive sponsor all have legitimate claims on the roadmap. Each stakeholder has a different vocabulary, a different cadence, and a different definition of success. The roadmap must serve all of them without becoming a lowest-common-denominator document that serves none.

Stakeholder mapping begins with a simple matrix: who needs to know what, when, and in what format. The matrix is not a communication plan. It is a specification of the information contracts that the roadmap imposes on the team. Each stakeholder has an information contract: the set of roadmap signals they will receive, the cadence at which they will receive them, and the actions they are expected to take in response.

| Stakeholder | Signal | Cadence | Action |
|-------------|--------|---------|--------|
| Executive sponsor | Milestone status, risk register changes | Biweekly | Approve scope changes, unblock resources |
| Product owner | Capability completion, acceptance criteria | Weekly | Prioritize remaining capabilities, accept completed work |
| Security reviewer | New dependency, new data flow, new access pattern | Per change | Review and sign off before merge |
| Operations lead | Deployment topology, runbook draft, alert definitions | Per milestone | Prepare on-call rotation, verify runbooks |
| Engineering lead | Daily status, blocker list, dependency changes | Daily | Resolve blockers, adjust assignments |
| Compliance officer | Data handling changes, retention policy changes | Per change | Verify compliance before production |

The cadence column is not a suggestion. A stakeholder who receives signals at the wrong cadence either floods the team with questions (too infrequent) or ignores the signals (too frequent). The cadence must match the stakeholder's decision cycle. An executive sponsor makes resource decisions biweekly; a daily signal is noise. An engineering lead makes assignment decisions daily; a biweekly signal is stale.

The action column is the most important field in the matrix. Every signal must have an expected action. A signal without an action is noise that the stakeholder learns to ignore. A signal with an action creates accountability: the stakeholder knows what is expected of them, and the team knows whether the stakeholder acted. When a security reviewer receives a signal about a new dependency, the expected action is to review and sign off before merge. If the reviewer does not act, the signal escalates. If the signal had no action, the dependency would merge without review.

### Communication Contract Failures

Three failure modes recur in stakeholder communication. The first is signal flooding: the team sends every status update to every stakeholder, and stakeholders tune out. The second is signal starvation: the team sends nothing until a milestone is late, and stakeholders cannot intervene in time. The third is signal mismatch: the team sends the right signal to the wrong stakeholder, and the decision-maker never sees it.

Signal flooding is the most common failure in engineering-led projects. Engineers default to transparency, which produces a high-volume, low-signal stream that drowns the important messages. The fix is the stakeholder matrix: each stakeholder receives only the signals that map to their actions. The engineering lead receives daily status; the executive sponsor receives biweekly milestone status. The same information, filtered by stakeholder, produces the right cadence for each audience.

Signal starvation is the most common failure in stakeholder-heavy projects. The team spends so much time communicating that it stops communicating, and stakeholders discover the gap only when a milestone slips. The fix is a standing cadence that does not require manual effort. A weekly automated report from the issue tracker, a biweekly milestone review meeting, and a per-change notification from the CI pipeline are signals that fire without human intervention. The team's communication burden is the setup, not the ongoing effort.

Signal mismatch is the most insidious failure because it is invisible. The team sends a security-relevant signal to the product owner, who does not act on it, and the security reviewer never sees it. The fix is the stakeholder matrix's signal column: each signal type maps to exactly one stakeholder role, and the routing is automated. A new dependency in the issue tracker triggers a notification to the security reviewer, not to the product owner. The routing is configured once and enforced by the tooling, not by human memory.

The three communication failures are not independent. A team that suffers from signal flooding also suffers from signal mismatch, because the flooding desensitizes the stakeholders and makes them unable to distinguish the relevant signals from the noise. A team that suffers from signal starvation also suffers from signal flooding when the silence breaks, because the accumulated status is delivered in a single overwhelming burst. The remedy for all three is the same: the stakeholder matrix, with its signal-to-stakeholder mapping, its cadence-to-decision-cycle alignment, and its action-to-signal binding. The matrix is not a communication plan; it is a communication contract that the team and the stakeholders agree to uphold.

## Milestone Definition: Measurable, Binary, Time-Bound

A milestone is a checkpoint in the roadmap that answers a single question: is this part of the system ready to proceed? The answer must be binary. A milestone that answers "mostly" or "80 percent done" is not a milestone. It is a status report dressed in milestone clothing, and it provides no decision value to anyone in the stakeholder matrix.

The three properties of a useful milestone are measurability, binarity, and time-boundedness. Measurability means the milestone has a verification procedure that produces a repeatable result. Binarity means the result is pass or fail, with no partial credit. Time-boundedness means the milestone has a target date and a latest acceptable date, and the gap between them is the schedule's risk budget.

Measurability is the property that most roadmaps lack. A measurable milestone specifies the verification procedure, the environment in which it runs, the data it uses, and the threshold it checks. An immeasurable milestone says "integration complete." A measurable milestone says "the integration test suite runs in the staging environment with production-like data and passes all 47 tests, including the two error-path tests that were failing last week."

| Property | Weak milestone | Strong milestone |
|----------|---------------|-----------------|
| Measurable | Integration complete | 47/47 integration tests pass in staging with production-like data |
| Binary | Mostly done | All tests pass or any test fails; no partial credit |
| Time-bound | Q3 | October 15 target, October 22 latest acceptable |
| Verification | Manual review | Automated suite plus human sign-off from named reviewer |
| Reversibility | N/A | Rollback procedure documented and tested |

The reversibility property is often overlooked. A milestone that cannot be rolled back is a one-way door. If the milestone fails after deployment, the team must be able to revert to the previous state without data loss or manual intervention. A milestone without a rollback procedure is a commitment that the team cannot safely break. Every milestone in a production roadmap should have a rollback procedure, and the rollback procedure should be tested before the milestone is declared complete.

### The Binary Gate Discipline

A binary gate is a checkpoint that produces exactly one of two outcomes: pass or fail. There is no "pass with concerns," no "conditional pass," and no "pass pending follow-up." The gate either opens or it does not. This discipline is uncomfortable because it forces the team to confront ambiguity: if the gate is not clearly pass, it is fail.

The discomfort is the point. A gate that allows conditional passes erodes over time. The first conditional pass is granted for a good reason. The second is granted because the first set a precedent. By the tenth conditional pass, the gate is decorative, and the team is shipping without any checkpoint. The binary gate prevents this erosion by making every exception a visible, documented decision that requires explicit stakeholder approval.

A binary gate has four components: the criterion, the verification procedure, the authority, and the escalation path. The criterion is the condition that must be true for the gate to pass. The verification procedure is the method by which the criterion is checked. The authority is the person who declares the gate passed or failed. The escalation path is the procedure for requesting a gate bypass, which should be rare and require executive approval.

The criterion must be stated as a proposition that can be tested. `All integration tests pass` is a testable proposition. `The system is stable` is not, because stability is a spectrum. The criterion should reference a specific test suite, a specific environment, and a specific data set. `The integration test suite (suite-integration.yml) passes in the staging environment (staging-eu-west-1) with the production data snapshot from October 10` is a criterion that two engineers can verify independently and reach the same conclusion.

### Time-Boundedness and Risk Budgets

Every milestone has two dates: a target date and a latest acceptable date. The target date is the date the team plans to hit. The latest acceptable date is the date after which the milestone's slip creates cascading consequences for downstream milestones. The gap between the two dates is the schedule's risk budget for that milestone.

A milestone without a latest acceptable date has an infinite risk budget, which means the team has no incentive to hit the target date. A milestone with a latest acceptable date that equals the target date has a zero risk budget, which means any slip cascades immediately. Neither extreme is useful. The risk budget should be proportional to the milestone's uncertainty and the downstream milestones' flexibility.

The risk budget is not padding. Padding is extra time added to a target date to make it easier to hit. A risk budget is the explicit gap between the target and the latest acceptable date, and it is visible to all stakeholders. Padding hidden inside a target date is not a risk budget; it is a lie about when the work will be done. A visible risk budget is an honest statement about the schedule's tolerance for slippage.

## Capability Decomposition: From System Qualities to Engineering Tasks

Capability decomposition is the process of breaking a system architecture into discrete, testable, schedulable capabilities. The output is a capability map: a list of 15 to 40 capabilities, each tied to an architecture component, each with a measurable acceptance criterion, each with a dependency list. The capability map is the input to the sequencing phase, and its quality determines the quality of the roadmap.

A capability is a statement of what the system must do, phrased as a verb phrase with a measurable outcome. `Route agent invocations by task type` is a capability. `Agent router` is not a capability; it is a component name. `The system should route efficiently` is not a capability; it is a quality attribute without a measurable outcome. The distinction matters because capabilities are the atoms of scheduling, and atoms that are not well-defined produce schedules that are not well-defined.

The decomposition process starts with the architecture's component list. Each component is examined for the capabilities it must provide. A component typically yields three to seven capabilities. The capabilities are then cross-referenced against the quality attributes to ensure that every quality attribute is covered by at least one capability. A quality attribute that is not covered by any capability is an unaddressed risk, and the team must either add a capability for it or explicitly accept the risk.

| Component | Capability | Quality Attribute | Acceptance Criterion |
|-----------|-----------|-------------------|----------------------|
| Agent orchestrator | Route by task type | Modifiability | New task type added without code change to router |
| Agent orchestrator | Enforce execution timeout | Reliability | Agent invocation killed after 30s; 100 percent of test cases |
| Agent orchestrator | Capture per-invocation telemetry | Observability | Latency, token count, and status logged for every invocation |
| Agent orchestrator | Recover from agent failure | Resilience | Failed agent retried with exponential backoff; max 3 attempts |
| LLM provider | Route to correct model | Correctness | Model selection matches configured routing table 100 percent |
| LLM provider | Redact secrets from prompts | Security | No API key or token present in any prompt or log line |
| State store | Persist conversation context | Durability | Context survives process restart; verified by integration test |
| State store | Handle concurrent access | Consistency | Concurrent writes produce no lost updates; tested with 10 threads |

The acceptance criterion column is the most important field. An acceptance criterion that is not measurable is a criterion that cannot be tested, and a capability that cannot be tested is a capability that cannot be scheduled. The criterion should specify the test, the environment, and the threshold. `No lost updates` is not measurable. `Concurrent writes from 10 threads produce no lost updates, verified by the concurrent-write test in the integration suite` is measurable.

The quality attribute column ensures that the capability map covers the architecture's quality attributes, not just its functional requirements. A capability map that covers only functionality is a feature list, not a capability map. The quality attributes are the non-functional requirements that determine whether the system is production-ready, and they must appear in the capability map with the same prominence as functional capabilities.

### Decomposition Granularity

The granularity of the capability map determines the quality of the roadmap. A capability map that is too coarse has 5 to 10 capabilities, each of which is a mini-project that cannot be scheduled or tracked. A capability map that is too fine has 80 to 100 capabilities, each of which is a task that loses the architectural context. The right granularity is 15 to 40 capabilities, each of which is a schedulable unit of work that a team of 2 to 4 engineers can complete in 1 to 3 weeks.

The test for correct granularity is the scheduling test. If two capabilities are always scheduled together and have the same dependencies, they are too fine and should be merged. If a capability requires more than 3 weeks of work for a 4-engineer team, it is too coarse and should be split. The split should follow the component's internal boundaries, not arbitrary lines.

A practical decomposition strategy is the two-pass method. In the first pass, decompose each component into 2 to 4 capabilities without worrying about granularity. In the second pass, review the capabilities for scheduling cohesion: merge capabilities that are always scheduled together, split capabilities that are too large to schedule. The two-pass method produces a capability map that is both architecturally grounded and schedulable.

### Cross-Cutting Capabilities

Cross-cutting capabilities are capabilities that span multiple components: observability, security, error handling, and configuration management. These capabilities are often omitted from the capability map because they do not map to a single component. Their omission is a common source of production readiness gaps, because the cross-cutting capabilities are the ones that determine whether the system is operable.

Every capability map should include a cross-cutting capabilities section. The section lists the capabilities that span the architecture and assigns each to a component that is the primary owner. The primary owner is responsible for the capability's implementation, but the capability's acceptance criteria apply across all components. For example, the `redact secrets from prompts` capability is owned by the LLM provider component, but its acceptance criterion applies to every component that handles prompts.

The cross-cutting capabilities are the most likely to be dropped when the schedule tightens, because they do not map to a single component and their absence is not immediately visible. The remedy is to make cross-cutting capabilities mandatory milestones in the roadmap, with binary gates that cannot be bypassed without executive approval. A system that ships without observability is a system that cannot be operated, and the roadmap must enforce this constraint.

The cross-cutting capabilities also have a unique dependency profile that the capability map must account for. A functional capability depends on specific other capabilities through hard dependencies that the dependency graph captures. A cross-cutting capability depends on every component it spans, and the dependency is often soft rather than hard: the observability capability can be added after the components are built, but adding it later is more expensive than building it in from the start. The capability map should mark cross-cutting capabilities with a `cross-cutting` flag, and the sequencing heuristics should prioritize them early in the project, because their late addition requires rework of every component they span.

## The Roadmap Document: Structure and Conventions

The roadmap document is the artifact that the team, the stakeholders, and the future team members consult throughout the project. Its structure determines whether it is useful or decorative. A useful roadmap document answers three questions for any reader: what is done, what is next, and what is blocked. A decorative roadmap document answers one question: what was the plan at the start.

The structure of a roadmap document has six sections. The first is the executive summary: one paragraph that states the project's goal, current status, and top risk. The second is the milestone list: the milestones, their target dates, and their gate criteria. The third is the dependency graph: the capabilities, their dependencies, and the critical path. The fourth is the risk register: the top risks, their mitigations, and their owners. The fifth is the decision log: the decisions made, the rationale, and the alternatives considered. The sixth is the change log: the changes to the roadmap, the reason, and the impact.

| Section | Content | Update cadence | Owner |
|---------|---------|---------------|-------|
| Executive summary | Goal, status, top risk | Weekly | Engineering lead |
| Milestone list | Milestones, dates, gate criteria | Per milestone change | Engineering lead |
| Dependency graph | Capabilities, dependencies, critical path | Per capability change | Engineering lead |
| Risk register | Risks, mitigations, owners | Biweekly | Engineering lead |
| Decision log | Decisions, rationale, alternatives | Per decision | Engineering lead |
| Change log | Roadmap changes, reasons, impacts | Per change | Engineering lead |

The update cadence column is not a suggestion. A roadmap document that is not updated is a historical artifact, not a roadmap. The executive summary must be updated weekly because its top risk field is the most read field in the document, and a stale top risk misleads every stakeholder. The decision log must be updated per decision because decisions are the most important context for future team members, and a decision that is not logged is a decision that will be re-litigated.

The change log is the section that most roadmaps lack and most need. A roadmap without a change log appears to be a static plan, which creates the false impression that the plan has not changed. In reality, every roadmap changes, and the change log is the record of how the plan evolved. A change log entry has four fields: the date, the change, the reason, and the impact. The impact field states which downstream milestones are affected and how. A change log that does not state impact is a log of changes without their consequences, which is half the information that a reader needs.

### The Decision Log as Institutional Memory

The decision log is the section that survives team turnover. When a senior engineer leaves the project, the decision log is the artifact that lets the replacement understand why the system is the way it is. A decision log that is maintained throughout the project is worth more than any amount of verbal onboarding, because it captures the reasoning that is otherwise lost.

A decision log entry has five fields: the date, the decision, the rationale, the alternatives considered, and the status. The status field is either `active`, `superseded`, or `reversed`. A decision that is reversed is not deleted from the log; it is marked as reversed, with a reference to the reversing decision. This preserves the full history of the project's reasoning and prevents the team from re-litigating decisions that were already made and reversed.

The alternatives field is the field that most decision logs lack. A decision without its alternatives is a decision that cannot be revisited, because the reader does not know what was considered and rejected. The alternatives field should list two to four alternatives, with a brief statement of why each was rejected. `We chose SQLite over PostgreSQL because the system is single-user and the deployment must not require a managed database` is a useful entry. `We chose SQLite` is not.

## Alignment Protocols: Keeping Roadmaps Honest

A roadmap is honest when its status reflects reality, not aspiration. Honesty is maintained through alignment protocols: scheduled checkpoints where the team compares the roadmap to the actual state of the project and reconciles the differences. Without alignment protocols, the roadmap drifts from reality, and the drift is discovered only when a milestone slips, by which point the gap is large and the recovery is expensive.

The primary alignment protocol is the weekly milestone review. Each week, the team reviews every active milestone and updates its status. The status is one of three values: `on track`, `at risk`, or `slipped`. `On track` means the milestone is expected to hit its target date. `At risk` means the milestone is expected to hit its latest acceptable date but not its target date. `Slipped` means the milestone is expected to miss its latest acceptable date.

The distinction between `at risk` and `on track` is the most important distinction in the protocol. A milestone that is `at risk` is a milestone that the team expects to hit, but with reduced margin. A milestone that is `on track` is a milestone that the team expects to hit with full margin. The distinction matters because `at risk` triggers a mitigation conversation: what can the team do to restore the margin? A milestone that is reported as `on track` when it is actually `at risk` deprives the team of the opportunity to mitigate before the slip becomes irreversible.

| Status | Definition | Trigger action | Escalation |
|--------|-----------|---------------|------------|
| On track | Expected to hit target date with full margin | None | None |
| At risk | Expected to hit latest acceptable date, not target | Mitigation conversation at next standup | Notify engineering lead |
| Slipped | Expected to miss latest acceptable date | Re-plan session within 48 hours | Notify executive sponsor |
| Blocked | Cannot proceed without external input | Escalation to blocker owner | Daily until unblocked |

The `blocked` status is a fourth state that is distinct from `at risk` and `slipped`. A blocked milestone is one that cannot proceed because of an external dependency: a vendor delivery, a security review, a compliance sign-off. The distinction matters because a blocked milestone requires escalation, not mitigation. The team cannot fix a blocked milestone by working harder; it requires the blocker owner to act. The `blocked` status makes the blocker visible and triggers the escalation path.

### The Drift Detection Protocol

Drift is the gap between the roadmap's status and the project's actual state. Drift detection is the process of measuring this gap and correcting it before it becomes a slip. The protocol has three steps. First, the team compares the roadmap's milestone status to the actual state of the work. Second, the team identifies any milestone whose roadmap status is more optimistic than its actual state. Third, the team updates the roadmap status to match the actual state and records the correction in the change log.

The most common drift pattern is the `almost done` milestone. The team reports a milestone as `on track` because the work is 90 percent complete, but the remaining 10 percent is the hardest part: the integration test, the performance validation, the security review. The milestone drifts because the team equates `90 percent of the work` with `90 percent of the time`, when the last 10 percent of the work typically consumes 30 percent of the time.

The fix is a two-date milestone definition. Every milestone has a `work complete` date and a `verification complete` date. The `work complete` date is when the engineering team finishes implementation. The `verification complete` date is when the gate criteria are met and the milestone is declared done. The gap between the two dates is the verification period, and it is where the `almost done` drift hides. A milestone that reports `work complete` but not `verification complete` is `at risk`, not `on track`, because the verification period is where the surprises live.

## Common Failure Modes in Roadmap Translation

Seven failure modes recur across production agent system projects. Each failure mode has a signature, a cause, and a remedy. The remedies are not theoretical; they are the practices that distinguish teams that ship from teams that slip.

| Failure mode | Signature | Cause | Remedy |
|--------------|----------|-------|--------|
| Phantom capabilities | Roadmap items with no architectural basis | Roadmap written from imagination, not architecture | Capability decomposition from architecture |
| Unmeasurable milestones | Milestones with no binary criterion | Milestones defined by effort, not outcome | Binary gate discipline with testable criteria |
| Hidden dependencies | Milestones slip because of unlisted dependencies | Dependency analysis skipped or incomplete | Dependency graph with critical path analysis |
| Rationale-free sequencing | Milestones cannot be renegotiated when they slip | No rationale field on roadmap entries | Rationale carrier on every entry |
| Cross-cutting gaps | Observability, security, error handling missing | Capabilities mapped to components only | Cross-cutting capabilities section in capability map |
| Verification drift | Milestones reported complete but not verified | No binary gate at milestone boundary | Binary gate with automated and manual verification |
| Communication collapse | Stakeholders surprised by milestone slips | No stakeholder matrix or signal routing | Stakeholder mapping with information contracts |

The phantom capabilities failure mode is the most insidious because it is invisible until the integration phase. A phantom capability is a roadmap item that sounds reasonable but has no basis in the architecture. It was added because someone thought it would be needed, not because the architecture requires it. The phantom consumes engineering time and produces a component that does not integrate with the rest of the system, because it was not in the architecture. The remedy is the capability decomposition process, which derives every capability from the architecture and eliminates phantoms by construction.

The hidden dependencies failure mode is the most expensive because it is discovered late. A hidden dependency is a relationship between two capabilities that was not identified during the dependency analysis. The team schedules the two capabilities independently, and when the first capability is complete, the team discovers that the second capability depends on an interface that the first capability did not provide. The remedy is the dependency graph, which forces the team to identify every dependency before scheduling begins.

### The Integration Trap

The integration trap is the failure mode that the previous seven lead to. The team completes each capability on schedule, declares each milestone done, and arrives at the integration phase with a set of components that do not work together. The integration phase is where the hidden dependencies, the phantom capabilities, and the cross-cutting gaps converge into a single crisis.

The integration trap is not a failure of engineering. It is a failure of the roadmap. The roadmap treated integration as a single milestone at the end of the project, when integration is a continuous activity that begins with the first capability and ends with the last. The remedy is the sandwich integration strategy: integrate early, integrate often, and integrate explicitly. The first integration milestone is not at the end of the project; it is after the first three capabilities are complete, and it tests whether those three capabilities work together.

A local-first multi-agent system such as the one at `https://github.com/aminazimi42-coder/aegis-agent` demonstrates this principle in practice. The system integrates its consented profile, proposed actions, and human approval gate as a single end-to-end loop from the first milestone, not as separate components that are integrated at the end. Each capability -- profile management, action proposal, approval gating, and local work product rendering -- is tested against the others from the earliest integration point. This approach would have prevented the integration trap if the capabilities had been scheduled independently and integrated only at the end.

The lesson is that integration is not a phase. It is a property of every milestone. A milestone that does not test integration is a milestone that declares a capability complete in isolation, and isolation is not production. The binary gate at each milestone should include an integration criterion: the capability must work with the capabilities that are already in production, not just in isolation.

KEY: Chapter summary. A production roadmap is the structured translation of architecture into sequenced, measurable, binary-gated milestones, and it fails predictably when capabilities are phantom, milestones are unmeasurable, dependencies are hidden, or integration is deferred to the end. The seven failure modes each have a specific remedy rooted in the translation process: capability decomposition, binary gates, dependency graphs, rationale carriers, cross-cutting coverage, verification discipline, and stakeholder communication contracts.

# Decision Frameworks for Production Trade-offs {{#ch-decisions}}

OBJECTIVES: Apply named decision frameworks to resolve production trade-offs in agent systems. || Evaluate trade-offs using measurable criteria rather than intuition or precedent. || Document decisions with enough context to be revisited and reversed when conditions change.

## The Trade-off Matrix: Structuring Unstructured Decisions

A production trade-off is a decision in which two desirable properties conflict, and the team must choose how much of one to sacrifice for the other. The trade-off matrix is the tool that structures these decisions, making the conflict explicit and the resolution defensible. Without a matrix, trade-offs are resolved by the loudest voice in the room. With a matrix, trade-offs are resolved by the criteria that the team agreed on in advance.

The trade-off matrix has five components. The first is the decision: the specific question being resolved. The second is the options: the two or more alternatives being considered. The third is the criteria: the dimensions along which the options are evaluated. The fourth is the weights: the relative importance of each criterion, reflecting the project's current priorities. The fifth is the scores: the evaluation of each option against each criterion, on a defined scale.

The matrix is not a voting mechanism. It is a reasoning mechanism. The scores are not objective truths; they are the team's structured judgment, made explicit so that it can be scrutinized, challenged, and revised. A matrix that produces a surprising result is not a failed matrix; it is a matrix that revealed an insight that the team's intuition had missed. The value of the matrix is not the final score but the conversation that produces it.

| Component | Purpose | Common mistake |
|-----------|---------|----------------|
| Decision | The specific question being resolved | Vague decisions that cannot be scored |
| Options | The alternatives being considered | False dichotomies with only two options |
| Criteria | The dimensions of evaluation | Criteria that are not independent |
| Weights | The relative importance of each criterion | Equal weights that hide real priorities |
| Scores | The evaluation of each option per criterion | Scores without a defined scale |

The common mistakes are not theoretical. A vague decision like `choose a database` cannot be scored because it does not specify what is being evaluated. A specific decision like `choose a state store for the agent orchestrator's conversation context, considering single-user deployment, offline operation, and zero-configuration startup` can be scored because it specifies the context. The context determines the criteria and the weights, and without it, the matrix is arbitrary.

A false dichotomy presents two options when three or more exist. `Build vs buy` is a false dichotomy when the third option -- embed an open-source library -- is available and viable. The matrix should include all viable options, not just the two that are most obvious. The third option is often the one that the matrix reveals as superior, and excluding it forecloses that discovery.

### Scoring on a Defined Scale

The scores in a trade-off matrix must use a defined scale. A scale of 1 to 5 is common, with 1 being `poor fit` and 5 being `excellent fit`. The scale must be anchored: each score level should have a description that distinguishes it from the adjacent levels. Without anchors, two engineers scoring the same option against the same criterion will produce different scores, and the matrix loses its value as a reasoning tool.

| Score | Anchor | Meaning |
|-------|--------|---------|
| 1 | Poor fit | Option fails the criterion; significant work needed |
| 2 | Weak fit | Option partially meets the criterion; moderate work needed |
| 3 | Acceptable | Option meets the criterion; no extra work needed |
| 4 | Good fit | Option exceeds the criterion; provides margin |
| 5 | Excellent fit | Option is designed for this criterion; minimal effort |

The anchors are not generic. They should be customized for each criterion. For a criterion called `operational simplicity`, the anchors might be: 1 = `requires dedicated operations team`, 2 = `requires daily manual intervention`, 3 = `requires weekly monitoring`, 4 = `self-monitoring with alerts`, 5 = `zero operational overhead`. The specific anchors make the scoring reproducible and the matrix auditable.

The weight column reflects the project's current priorities. A criterion that is critical to the current milestone gets a weight of 3. A criterion that is important but not critical gets a weight of 2. A criterion that is desirable gets a weight of 1. The weights are not permanent; they change as the project progresses and priorities shift. A criterion that is weighted 3 in the early milestones might be weighted 1 in the later milestones, because the early decision has already been made and the later milestones are operating within its constraints.

### Worked Example: State Store Selection

Consider the decision of selecting a state store for an agent orchestrator's conversation context. The options are SQLite, PostgreSQL, and a managed cloud database. The criteria are operational simplicity, query capability, concurrency support, deployment portability, and cost. The weights reflect the project's priorities: a single-user, local-first system that must deploy without infrastructure.

| Criterion | Weight | SQLite | PostgreSQL | Managed cloud |
|-----------|--------|--------|------------|---------------|
| Operational simplicity | 3 | 5 | 3 | 2 |
| Query capability | 2 | 3 | 5 | 5 |
| Concurrency support | 2 | 2 | 5 | 5 |
| Deployment portability | 3 | 5 | 2 | 1 |
| Cost | 2 | 5 | 4 | 2 |
| Weighted total | | 42 | 39 | 31 |

The matrix produces a clear winner: SQLite, with a weighted total of 42. The result is not surprising given the weights, but the matrix makes the reasoning explicit. The weights reflect the project's priorities: operational simplicity and deployment portability are weighted 3 because the system must deploy without infrastructure. If the weights were different -- if concurrency support were weighted 3 and deployment portability were weighted 1 -- the winner would be PostgreSQL.

The matrix is not a commitment. It is a recommendation that the team reviews, challenges, and either accepts or overrides. The override is a valid outcome, but it requires a documented rationale. `The matrix recommends SQLite, but we choose PostgreSQL because we expect to scale beyond single-user within six months, and the migration cost exceeds the operational benefit of starting with SQLite.` This is a defensible override. `We choose PostgreSQL because it is the industry standard` is not.

## Latency, Cost, and Quality Triangle for Agent Systems

The latency-cost-quality triangle is the fundamental trade-off in agent system production. Every agent invocation involves a model call that takes time, costs money, and produces output of variable quality. The three dimensions are in tension: reducing latency may reduce quality, reducing cost may increase latency, and increasing quality may increase both latency and cost.

The triangle is not a theorem. It is an empirical observation that holds across model providers, model sizes, and task types. The tension is not absolute -- some optimizations reduce both latency and cost -- but the trade-off surface is real, and the team must navigate it deliberately rather than accidentally.

| Optimization | Latency effect | Cost effect | Quality effect |
|-------------|---------------|-------------|----------------|
| Smaller model | Lower | Lower | Lower |
| Fewer tokens in prompt | Lower | Lower | Variable |
| Caching previous responses | Lower | Lower | None |
| Batch processing | Higher per request | Lower | None |
| Streaming output | Lower perceived | Same | None |
| Fine-tuning | Same | Lower | Higher |
| Model distillation | Lower | Lower | Slightly lower |
| Increased max tokens | Higher | Higher | Higher |

The table shows that the only optimization that improves all three dimensions is caching. Caching reduces latency by serving a stored response, reduces cost by avoiding a model call, and has no effect on quality because the cached response is identical to a fresh response. Caching is the first optimization that any agent system should implement, and its absence is a sign that the team has not yet engaged with the production trade-off surface.

The other optimizations involve trade-offs. A smaller model reduces latency and cost but also reduces quality, which may be unacceptable for tasks that require reasoning. Fewer tokens in the prompt reduces latency and cost but may reduce quality if the prompt loses context that the model needs. Batch processing reduces cost but increases latency per request, which may be unacceptable for interactive use cases.

### The Quality Floor

The quality floor is the minimum acceptable quality for a given task. Below the floor, the agent's output is not useful, and the cost savings from reducing quality are offset by the cost of rework or human intervention. The quality floor is task-specific: a summarization task has a lower floor than a code generation task, because a mediocre summary is still useful while a mediocre code patch is not.

The quality floor must be measured, not assumed. The measurement procedure is task-specific: a test set of inputs, a rubric for evaluating outputs, and a threshold for acceptable quality. The test set should contain 50 to 200 examples, sampled from the production distribution. The rubric should have 3 to 7 criteria, each scored on a defined scale. The threshold should be a minimum score on each criterion, not an average, because an output that is excellent on five criteria but fails one is not acceptable if the failed criterion is critical.

A quality floor that is not measured is a quality floor that drifts. The team assumes a floor, the model degrades over time, and the degradation is discovered only when a user complains. The measured quality floor is a regression test: the test set is run periodically, and any input that falls below the threshold triggers an alert. The alert is the signal that the quality floor has been breached, and the team responds by investigating the cause and restoring the quality.

### The Latency Budget

The latency budget is the maximum acceptable latency for a given interaction. The budget is determined by the user's expectations, not the system's capabilities. A user who types a message expects a response within seconds, not minutes. A user who submits a batch job expects completion within hours, not days. The budget is the constraint that the system must meet, and the trade-off is between the budget and the other two dimensions.

The latency budget is allocated across the system's components. An agent invocation that takes 10 seconds might spend 2 seconds on prompt construction, 6 seconds on the model call, and 2 seconds on output processing. The allocation is the budget breakdown, and it identifies the component that consumes the most budget. The component that consumes the most budget is the optimization target, because reducing its latency has the largest effect on the total.

| Component | Budget | Actual | Status |
|-----------|--------|--------|--------|
| Prompt construction | 2s | 1.5s | On budget |
| Model call | 6s | 8s | Over budget |
| Output processing | 2s | 1.8s | On budget |
| Total | 10s | 11.3s | Over budget |

The table shows a system that is over its latency budget because the model call exceeds its allocation. The optimization target is the model call, and the available optimizations are those that reduce model call latency: a smaller model, fewer tokens, or caching. Each optimization has a quality effect, and the team must evaluate whether the quality effect is acceptable given the quality floor.

## Build vs Buy vs Embed: The Integration Decision

The build-buy-embed decision is one of the most consequential trade-offs in an agent system project. The team must decide whether to build a component from scratch, buy a commercial product, or embed an open-source library. Each option has a different cost profile, a different risk profile, and a different operational profile.

Build means implementing the component from scratch, using the team's engineering capacity. The cost is engineering time, which is high upfront and zero ongoing until maintenance is needed. The risk is implementation risk: the team may underestimate the complexity. The operational profile is full control: the team owns the code, the bugs, and the roadmap.

Buy means licensing a commercial product that provides the component. The cost is a license fee, which is low upfront and ongoing. The risk is vendor risk: the vendor may discontinue the product, change the pricing, or fail to meet the team's quality requirements. The operational profile is limited control: the team depends on the vendor for bugs, features, and roadmap.

Embed means integrating an open-source library that provides the component. The cost is integration time, which is moderate upfront and low ongoing. The risk is maintenance risk: the library may be abandoned, have security vulnerabilities, or diverge from the team's needs. The operational profile is shared control: the team owns the integration but not the library, and can fork if necessary.

| Option | Upfront cost | Ongoing cost | Control | Risk |
|--------|-------------|-------------|---------|------|
| Build | High (engineering time) | Low (maintenance) | Full | Implementation complexity |
| Buy | Low (license fee) | High (recurring) | Limited | Vendor dependency |
| Embed | Moderate (integration) | Low (maintenance) | Shared | Library abandonment |

The decision depends on the component's strategic importance and the team's core competencies. A component that is strategically important -- one that differentiates the system from its competitors -- should be built, because buying or embedding it cedes the differentiation to a vendor or a library. A component that is not strategically important but is complex to build -- such as a PDF rendering engine -- should be bought or embedded, because the engineering cost of building it exceeds its strategic value.

The embed option is the most underused. Many teams default to build because they underestimate the integration cost of an open-source library, or to buy because they overestimate the risk of open-source maintenance. The embed option is often the best choice for components that are well-defined, widely used, and actively maintained: PDF rendering, HTTP routing, database access, and serialization. The integration cost is lower than the build cost, and the maintenance risk is lower than the vendor risk, because the team can fork the library if the upstream maintainer abandons it.

### The Embedding Risk Assessment

Embedding an open-source library introduces a dependency, and every dependency introduces risk. The risk assessment for an embedded library has five dimensions: maintenance activity, security posture, license compatibility, API stability, and community health.

Maintenance activity is the frequency and recency of commits, releases, and issue responses. A library that has not been updated in two years is a maintenance risk, because bugs will not be fixed and compatibility will drift. A library that releases monthly and responds to issues within days is a low maintenance risk.

Security posture is the history of vulnerabilities, the presence of security policies, and the responsiveness to security reports. A library with a history of unpatched vulnerabilities is a security risk, because the same vulnerabilities may recur. A library with a security policy, a track record of rapid patches, and no unpatched vulnerabilities is a low security risk.

| Dimension | Low risk | High risk |
|-----------|----------|-----------|
| Maintenance activity | Monthly releases, issue response within days | No release in 12 months |
| Security posture | Security policy, rapid patches, no CVEs | No security policy, unpatched CVEs |
| License compatibility | MIT, Apache 2.0, BSD | GPL, AGPL, proprietary |
| API stability | Semantic versioning, no breaking changes in minor releases | No versioning policy, breaking changes in patches |
| Community health | Multiple contributors, active discussion | Single maintainer, no discussion |

The license compatibility dimension is often overlooked and is the most consequential. A library licensed under AGPL is incompatible with a proprietary system, because the AGPL requires source code disclosure for network-accessible services. A library licensed under MIT or Apache 2.0 is compatible with any system, because these licenses impose minimal obligations. The license check must happen before the library is embedded, not after, because removing a dependency after integration is expensive.

## Synchronous vs Asynchronous Agent Invocation

The synchronous-asynchronous trade-off is the decision of whether an agent invocation blocks the caller until completion or returns immediately with a promise of future completion. The trade-off is between latency, complexity, and reliability.

Synchronous invocation is simple: the caller sends a request, the agent processes it, and the caller receives the response. The simplicity is the advantage: no queue, no worker, no status tracking, no retry logic. The disadvantage is that the caller blocks for the duration of the invocation, which may be seconds or minutes. A long invocation consumes a connection, a thread, and the caller's attention, all of which are resources that could be used for other work.

Asynchronous invocation is complex: the caller sends a request, the agent enqueues it, a worker processes it, and the caller polls or is notified when the result is ready. The complexity is the disadvantage: a queue, a worker pool, a status tracker, a retry mechanism, and a notification system. The advantage is that the caller does not block: the request is enqueued in milliseconds, and the caller can do other work while the agent processes.

| Property | Synchronous | Asynchronous |
|----------|------------|--------------|
| Caller blocks | Yes | No |
| Implementation complexity | Low | High |
| Failure handling | Immediate error | Retry queue, dead letter queue |
| Status visibility | Implicit (caller is waiting) | Explicit (status stored in database) |
| Scalability | Limited by connection pool | Limited by queue depth and worker pool |
| User experience | Simple for short tasks | Better for long tasks with progress |

The decision depends on the invocation's expected duration and the caller's tolerance for blocking. An invocation that completes in under 1 second is a candidate for synchronous, because the blocking cost is negligible. An invocation that takes 30 seconds or more is a candidate for asynchronous, because blocking for 30 seconds is unacceptable for interactive use cases. The gray area -- invocations of 1 to 10 seconds -- depends on the user experience design and the system's concurrency model.

### The Hybrid Pattern

The hybrid pattern is synchronous for short invocations and asynchronous for long ones, with a threshold that switches between the two. The threshold is the expected duration: if the invocation is expected to complete within the threshold, it runs synchronously; if not, it is enqueued for asynchronous processing. The threshold is typically 2 to 5 seconds, depending on the user experience tolerance.

The hybrid pattern requires a prediction of the invocation's duration. The prediction is based on the task type, the input size, and the historical duration of similar invocations. A task type with a median duration of 1 second and a 95th percentile of 3 seconds is a candidate for synchronous, because the probability of exceeding the threshold is low. A task type with a median duration of 5 seconds and a 95th percentile of 30 seconds is a candidate for asynchronous, because the probability of exceeding the threshold is high.

The prediction does not need to be perfect. It needs to be correct often enough that the hybrid pattern is simpler than pure asynchronous. If 90 percent of invocations are synchronous and 10 percent are asynchronous, the system is simpler than a pure asynchronous system, because 90 percent of invocations do not require queue, worker, and status tracking. If 50 percent are synchronous and 50 percent are asynchronous, the hybrid pattern is more complex than pure asynchronous, because the team maintains both paths.

## State Management: Local, Replicated, and Managed

State management is the decision of where the agent system's state lives: locally on the user's device, replicated across devices, or managed by a cloud service. The trade-off is between data ownership, availability, and operational cost.

Local state lives on the user's device, in a file system or a local database. The advantage is data ownership: the user controls their data, and no cloud service can access it without the user's consent. The disadvantage is availability: the data is available only on the device where it was created, and device failure may cause data loss. The operational cost is low: no cloud infrastructure, no database administration, no network.

Replicated state is synchronized across the user's devices, using a replication protocol such as CRDTs or last-write-wins. The advantage is availability: the data is available on every device. The disadvantage is replication complexity: conflict resolution, sync failures, and eventual consistency. The operational cost is moderate: a sync server, a conflict resolution engine, and a monitoring system.

Managed state lives in a cloud database, accessed over the network. The advantage is simplicity: the cloud provider handles backups, scaling, and availability. The disadvantage is data ownership: the cloud provider has access to the data, and the user depends on the provider for availability. The operational cost is high: a managed database service, network latency, and vendor lock-in.

| Approach | Data ownership | Availability | Operational cost | Complexity |
|----------|---------------|-------------|-------------------|------------|
| Local | Full | Single device | Low | Low |
| Replicated | Full | Multi-device | Moderate | High (conflict resolution) |
| Managed | Shared | High (SLA-backed) | High | Low (provider handles ops) |

The decision depends on the system's data sensitivity, the user's device pattern, and the team's operational capacity. A system with sensitive data -- such as a personal agent that processes private documents -- should use local state, because the data should not leave the user's device. A system with multi-device usage -- such as a collaborative agent that is accessed from phone and laptop -- should use replicated state, because the user expects their data on every device. A system with high availability requirements -- such as a customer-facing agent that must be available 99.9 percent of the time -- should use managed state, because the cloud provider's SLA is stronger than the team's operational capacity.

### The Local-First Pattern

The local-first pattern is a specific approach to state management that prioritizes local state and treats cloud synchronization as an optional enhancement. The system works fully offline, with all state stored locally, and synchronization is a background process that runs when the network is available. The pattern is relevant to agent systems that process sensitive data or that must function in environments with unreliable network access.

A local-first multi-agent system such as the one at `https://github.com/aminazimi42-coder/aegis-agent` demonstrates this pattern. The system uses SQLite under a configurable data directory, with all work products rendered as local markdown files. The system's cognitive twin loop -- profile, propose, approve, and render -- operates entirely on local state, with no network dependency. An optional HTTP provider can be configured for LLM completions, but the default is an offline echo provider that requires no API key and no network. This design means the system's core loop is always available, and the network is an enhancement, not a dependency.

The local-first pattern's advantage for agent systems is that it eliminates the most common production failure: the network outage. A system that depends on a cloud LLM provider is unavailable when the provider is down, which happens more often than any team expects. A local-first system with an offline fallback continues to function, with degraded quality but full availability. The trade-off is quality: the offline fallback may produce lower-quality output than the cloud provider, and the team must decide whether the availability gain is worth the quality cost.

## Failure Mode Selection: Fail-Closed vs Fail-Open

The fail-closed vs fail-open decision is the trade-off between safety and availability when a component fails. Fail-closed means the system stops when a failure is detected, preventing any action that might be unsafe. Fail-open means the system continues with a degraded mode when a failure is detected, preserving availability at the cost of safety.

The decision is consequential because it determines the system's behavior under failure, and failures are when the system is most vulnerable. A system that fails open during a security component failure may allow unauthorized actions. A system that fails closed during an availability component failure may deny service to legitimate users. The trade-off is between two bad outcomes, and the team must choose which is less bad for their system.

| Failure mode | Fail-closed behavior | Fail-open behavior | Appropriate for |
|--------------|----------------------|-------------------|-----------------|
| LLM provider unavailable | Refuse all invocations | Return cached or fallback response | Safety-critical: closed; user-facing: open |
| Authentication service down | Deny all requests | Allow cached identities | Always closed |
| Rate limiter failure | Deny all requests | Allow unlimited requests | Always closed |
| Audit log failure | Block all state-changing actions | Allow actions without audit | Always closed |
| Telemetry failure | Continue normally | Continue normally | Open (telemetry is non-critical) |

The table shows that the appropriate behavior depends on the component's role in the system's safety and security posture. Authentication, authorization, rate limiting, and audit logging should fail closed, because their failure creates a safety or security risk. Telemetry and monitoring should fail open, because their failure does not create a safety risk, and failing closed would make the system unavailable for non-safety-critical reasons.

The LLM provider failure is the most nuanced case. A safety-critical system -- one that proposes actions with real-world consequences -- should fail closed, because a failed LLM provider may produce unreliable output. A user-facing system -- one where the LLM's output is advisory and the user retains decision authority -- should fail open with a cached or fallback response, because the user can tolerate degraded quality and the alternative is complete unavailability.

### The Fail-Closed Discipline

Fail-closed is the safer default, and the team should justify fail-open rather than justify fail-closed. The discipline is to start with fail-closed for every component and then relax to fail-open only for components where the team has explicitly assessed and accepted the risk. The assessment has three steps: identify the worst-case outcome of failing open, evaluate the probability of that outcome, and decide whether the availability benefit justifies the risk.

The worst-case outcome of failing open is the scenario that the team must contemplate. For an authentication service, the worst case is unauthorized access to the system. For a rate limiter, the worst case is resource exhaustion that takes down the system. For an audit log, the worst case is an untraceable security incident. The team must decide whether they can accept the worst case, not whether they expect it to happen.

The probability of the worst case is the likelihood that failing open produces the worst-case outcome. The probability is not a number; it is a judgment that considers the component's failure mode, the system's exposure, and the attacker's motivation. A public-facing system with a high attacker motivation has a higher probability than an internal system with a low attacker motivation. The team's tolerance for the worst case should decrease as the probability increases.

## Security Boundary Decisions for Agent Tool Access

Agent systems that invoke tools -- functions, APIs, shell commands -- face a security boundary decision: which tools can the agent invoke, under what conditions, and with what constraints. The decision is consequential because tool access is the mechanism by which an agent affects the real world, and unrestricted tool access is the mechanism by which an agent causes real-world harm.

The security boundary has three layers. The first is the tool allow-list: the set of tools that the agent is permitted to invoke. The second is the parameter constraint: the restrictions on the parameters that the agent can pass to each tool. The third is the execution environment: the sandbox in which the tool runs, limiting its access to the file system, network, and system resources.

| Layer | Purpose | Implementation | Verification |
|-------|---------|----------------|--------------|
| Tool allow-list | Limit which tools the agent can invoke | Static configuration, enforced at invocation | Test that non-allowlisted tools are rejected |
| Parameter constraint | Limit what the agent can pass to each tool | Schema validation, range checks, pattern matching | Test that out-of-range parameters are rejected |
| Execution sandbox | Limit what the tool can access | Container, namespace, or restricted process | Test that sandbox escapes are prevented |

The three layers are complementary, not alternative. A system that uses only the tool allow-list but not parameter constraints allows the agent to pass dangerous parameters to safe tools. A system that uses only parameter constraints but not the allow-list allows the agent to invoke unsafe tools with safe parameters. The defense-in-depth principle requires all three layers, because each layer catches a different class of attack.

The tool allow-list should be minimal: the agent should have access to exactly the tools it needs, and no more. The principle of least privilege applies: each agent role gets the smallest set of tools that enables its function. An agent that summarizes documents needs a `read_file` tool but not a `write_file` tool. An agent that proposes code changes needs a `read_file` and `write_file` tool but not a `execute_command` tool. The allow-list is reviewed at every milestone, because the agent's tool needs may change as capabilities are added.

### The Approval Gate Pattern

The approval gate pattern is a security boundary that requires human approval before the agent executes a tool with real-world consequences. The pattern is appropriate for tools that are irreversible or high-impact: sending an email, deploying code, modifying a database, or executing a shell command. The gate ensures that a human reviews and approves the action before it is executed.

The approval gate has four components: the trigger, the presentation, the decision, and the execution. The trigger is the condition under which the gate is activated: a specific tool, a specific parameter range, or a specific state change. The presentation is the information shown to the approver: the action, the parameters, the context, and the risk assessment. The decision is the approver's response: approve, reject, or modify. The execution is the action taken based on the decision: execute, abort, or re-propose with modified parameters.

The aegis-agent system at `https://github.com/aminazimi42-coder/aegis-agent` implements the approval gate pattern in its core loop. The system proposes actions through a consented profile, presents them to the operator for approval, and executes only approved actions. The LLM completions go through a safety layer that enforces a tool allow-list cage and redacts secrets from prompts. This architecture means that even if the LLM produces a dangerous proposal, the approval gate prevents its execution without human consent.

The approval gate pattern's cost is latency and throughput. Every gated action requires a human in the loop, which adds latency and limits throughput to the operator's review speed. The cost is acceptable for high-impact, low-frequency actions but not for high-frequency, low-impact actions. The team must calibrate the gate's trigger to the action's risk profile: gate only the actions whose consequences are irreversible or costly, and let the agent execute low-risk actions autonomously.

## Observability vs Privacy: The Logging Trade-off

The observability-privacy trade-off is the tension between logging enough information to operate the system and logging so much that the system's users are compromised. Agent systems that process user data face this trade-off acutely, because the agent's prompts and outputs may contain sensitive information that should not be logged.

The trade-off is not binary. The team can log metadata without content, content with redaction, or content with encryption. Each approach provides a different level of observability and a different level of privacy. The choice depends on the system's operational needs and its data sensitivity.

| Logging approach | Observability | Privacy | Complexity |
|------------------|--------------|---------|------------|
| No logging | None | Full | Trivial |
| Metadata only | Moderate | Full | Low |
| Content with redaction | High | High | Moderate |
| Content with encryption | High | Moderate | High |
| Full content | Maximum | None | Trivial |

Metadata-only logging records the request's metadata (timestamp, user, task type, duration, status) without the request's content (prompt, output, tool calls). The approach provides moderate observability: the team can track system health and performance but cannot debug content-level issues. The privacy is full, because no content is logged. The complexity is low, because metadata is structured and does not require redaction logic.

Content with redaction logging records the request's content with sensitive fields removed. The approach provides high observability: the team can debug content-level issues because most of the content is available. The privacy is high, because the redaction removes the sensitive fields. The complexity is moderate, because the redaction logic must identify and remove the sensitive fields, and the logic must be tested to ensure that it does not miss any.

The redaction logic must be comprehensive and tested. A redaction that removes API keys but not tokens is a partial redaction that leaves the system exposed. The redaction should use a list of patterns -- API key format, token format, credential format -- and should be tested against a corpus of known-sensitive strings. The test corpus should include edge cases: keys with unusual formats, tokens embedded in URLs, credentials in JSON payloads. The redaction that passes the test corpus is the redaction that the team can trust in production.

### The Secret Redaction Test

The secret redaction test is the verification procedure for the redaction logic. The test has three steps. First, the team creates a corpus of known-sensitive strings: API keys, tokens, passwords, and credentials in various formats. Second, the team embeds the strings in realistic contexts: prompts, log lines, error messages, and JSON payloads. Third, the team runs the redaction logic on the corpus and verifies that every sensitive string is removed.

The test corpus should contain at least 50 strings, covering the common formats and the edge cases. The common formats are the API key formats of the system's cloud providers, the token formats of the system's authentication services, and the credential formats of the system's databases. The edge cases are the unusual formats: keys with spaces, tokens with special characters, credentials in nested JSON.

The verification is not a spot check. The team runs the redaction on every string in the corpus and verifies that the output contains no sensitive string. A single missed string is a test failure, because the missed string represents a class of strings that the redaction does not cover. The team investigates the failure, updates the redaction logic, and re-runs the test. The test passes only when every string is removed.

KEY: Chapter summary. Production trade-offs in agent systems are structured by named frameworks -- the trade-off matrix, the latency-cost-quality triangle, the build-buy-embed decision, the synchronous-asynchronous choice, the state management pattern, the fail-closed fail-open discipline, the security boundary, and the observability-privacy trade-off -- each of which converts an unstructured debate into a measurable, documented, and reversible decision that the team can defend and revisit.


# Sequencing, Dependencies, and Critical Path {{#ch-sequencing}}

OBJECTIVES: Construct a dependency graph that captures every inter-capability relationship in the system. || Identify the critical path and distinguish it from the non-critical work that can be parallelized. || Apply sequencing heuristics that minimize risk and maximize early learning.

## Dependency Graph Construction

A dependency graph is the data structure that captures the relationships between capabilities: which capabilities must be complete before others can start, which can be parallelized, and which are independent. The graph is the input to the critical path analysis and the sequencing decisions. A dependency graph that is incomplete or incorrect produces a schedule that is incomplete or incorrect, and the errors propagate to the milestone plan.

The dependency graph has two types of edges: hard dependencies and soft dependencies. A hard dependency is a relationship where capability B cannot start until capability A is complete. A soft dependency is a relationship where capability B can start before capability A is complete, but the work is more efficient if A is done first. Hard dependencies are constraints; soft dependencies are preferences.

The distinction matters because hard dependencies constrain the schedule and soft dependencies do not. A schedule that treats soft dependencies as hard dependencies is over-constrained, with unnecessary serialization that reduces parallelism and extends the timeline. A schedule that treats hard dependencies as soft dependencies is under-constrained, with parallel work that discovers the dependency during integration and must be reworked.

| Dependency type | Definition | Schedule effect | Example |
|----------------|-----------|----------------|---------|
| Hard | B cannot start until A is complete | B is scheduled after A | Agent orchestrator requires state store |
| Soft | B is more efficient after A, but can start before | B can overlap with A | Test suite is easier after API is stable |
| External | B cannot start until a non-engineering dependency is resolved | B is gated on external input | Security review must complete before production |
| Circular | A depends on B and B depends on A | Schedule is impossible | Must be resolved by splitting a capability |

Circular dependencies are the most destructive dependency type, because they make the schedule impossible. A circular dependency means that capability A depends on capability B and capability B depends on capability A, so neither can start. Circular dependencies are usually a sign that the capability decomposition is wrong: the two capabilities should be merged, or one should be split to break the cycle.

The resolution of a circular dependency is to split one of the capabilities into a foundation and an extension. The foundation provides the interface that the other capability depends on, and the extension provides the implementation that depends on the other capability. The foundation is scheduled first, breaking the cycle: capability A-foundation is built, then capability B, then capability A-extension. The split is a decomposition decision, not a schedule decision, and it should be made in the capability map, not in the dependency graph.

### Dependency Identification Protocol

The dependency identification protocol is the procedure for building the dependency graph. The protocol has four steps, and each step produces a checked artifact. The protocol is not optional, because dependencies that are identified late are the most expensive source of schedule slippage.

Step one is the interface analysis. For each capability, the team identifies the interfaces it consumes and the interfaces it provides. An interface is a contract: a data format, an API, a protocol, or a file format. A capability that consumes an interface depends on the capability that provides it. The interface analysis produces a list of interface dependencies, each of which is a hard dependency.

Step two is the data flow analysis. For each capability, the team identifies the data it reads and the data it writes. A capability that reads data written by another capability depends on the writer, because the data must exist before the reader can process it. The data flow analysis produces a list of data dependencies, each of which is a hard dependency if the data is produced by engineering and an external dependency if the data is produced by a non-engineering process.

Step three is the integration analysis. For each pair of capabilities that share an interface or a data flow, the team identifies the integration test that verifies their interaction. The integration test is a soft dependency: the capabilities can be built independently, but the integration test requires both to be complete. The integration analysis produces a list of integration dependencies, each of which is a soft dependency that is resolved at the integration milestone.

Step four is the external dependency analysis. For each capability, the team identifies the external inputs it requires: vendor deliveries, security reviews, compliance sign-offs, infrastructure provisioning. The external dependency is a gate: the capability cannot proceed until the external input is provided. The external dependency analysis produces a list of external dependencies, each of which is tracked in the risk register and escalated if the external input is delayed.

### The Dependency Matrix

The dependency matrix is the tabular representation of the dependency graph. Each row is a capability, and each column is a dependency type. The matrix is the artifact that the team reviews for completeness, because a dependency that is not in the matrix is a dependency that will be discovered late.

| Capability | Hard dependencies | Soft dependencies | External dependencies |
|-----------|-------------------|-------------------|----------------------|
| State store initialization | None | None | None |
| Agent orchestrator core | State store | None | None |
| LLM provider integration | None | State store (for caching) | LLM API credentials |
| Tool execution sandbox | None | Agent orchestrator core | Security review |
| Approval gate UI | Agent orchestrator core | State store | None |
| Telemetry pipeline | Agent orchestrator core | None | Monitoring infrastructure |
| Error handling framework | None | Agent orchestrator core | None |
| Configuration management | None | None | None |

The matrix reveals the system's dependency structure. The state store is the foundation: multiple capabilities depend on it, and it depends on nothing. The agent orchestrator core is the hub: it is depended on by multiple capabilities and it depends on the state store. The LLM provider is a leaf: it is depended on by the agent orchestrator but it depends on nothing internal (it depends on external credentials). The configuration management is independent: it has no dependencies and nothing depends on it, which means it can be built at any time.

The matrix also reveals the critical path. The critical path is the longest chain of hard dependencies: the path that determines the minimum project duration. In this matrix, the critical path is `state store -> agent orchestrator core -> approval gate UI`, because each is a hard dependency of the next. The telemetry pipeline and the error handling framework are not on the critical path, because their dependencies are soft, and they can be built in parallel with the critical path capabilities.

## Critical Path Method for Software Projects

The critical path method is the algorithm for finding the longest chain of hard dependencies in a dependency graph. The method was developed for construction projects, where the dependencies are physical: the roof cannot be built until the walls are complete. The method applies to software projects with the same logic: the integration cannot be tested until the components are built.

The critical path is the sequence of capabilities that determines the project's minimum duration. If every capability on the critical path is completed on schedule, the project completes on schedule. If any capability on the critical path is delayed, the project is delayed by the same amount. The critical path is the project's bottleneck, and the team's attention should be disproportionately on the critical path capabilities.

The method has two passes. The forward pass computes the earliest start and finish times for each capability, based on its dependencies. The backward pass computes the latest start and finish times, based on the project's target completion date. The difference between the earliest and latest times is the slack: the amount of time a capability can be delayed without delaying the project. A capability with zero slack is on the critical path.

| Capability | Duration | Earliest start | Earliest finish | Latest start | Latest finish | Slack |
|-----------|----------|---------------|----------------|-------------|--------------|-------|
| State store | 5 days | 0 | 5 | 0 | 5 | 0 |
| Agent orchestrator | 10 days | 5 | 15 | 5 | 15 | 0 |
| Approval gate UI | 7 days | 15 | 22 | 15 | 22 | 0 |
| LLM provider | 4 days | 0 | 4 | 11 | 15 | 11 |
| Tool sandbox | 6 days | 0 | 6 | 9 | 15 | 9 |
| Telemetry | 5 days | 15 | 20 | 17 | 22 | 2 |
| Error handling | 4 days | 0 | 4 | 18 | 22 | 18 |

The table shows the critical path method applied to a simple project. The critical path is `state store -> agent orchestrator -> approval gate UI`, with zero slack on each capability. The LLM provider has 11 days of slack, meaning it can be delayed by up to 11 days without affecting the project's completion date. The error handling has 18 days of slack, meaning it is the most flexible capability in the schedule.

The slack is the team's parallelization budget. A capability with high slack can be delayed, reassigned, or deprioritized without affecting the project's completion date. A capability with zero slack is the critical path, and the team should protect it from disruptions: assign the best engineers, monitor it daily, and escalate any risk immediately.

### Slack Allocation and Buffer Management

Slack is not free time. It is the schedule's buffer against uncertainty, and the team must manage it deliberately. A capability with 11 days of slack can absorb 11 days of delay, but if the team uses 8 days of the slack for other work, the buffer is reduced to 3 days, and the capability becomes a near-critical-path item.

The buffer management protocol has three rules. First, the team does not commit slack to other work without explicit approval. The slack is the buffer, not the capacity. Second, the team monitors slack consumption: if a capability's slack drops below 20 percent of its original value, it is flagged as at-risk. Third, the team does not let slack mask a dependency: a capability that starts late because its slack was consumed is a capability that is late, even if the project's completion date is not affected.

The 20 percent threshold is the trigger for a re-planning conversation. When a capability's slack drops below 20 percent, the team evaluates whether the remaining buffer is sufficient for the remaining risk. If the risk has increased -- a new dependency has been discovered, a team member has left -- the team may need to re-plan: move the capability to the critical path, allocate more resources, or adjust the downstream milestones.

## Sequencing Heuristics: Risk-First vs Value-First

Sequencing heuristics are the rules of thumb that the team uses to order capabilities when the dependency graph allows flexibility. The dependency graph constrains the order -- some capabilities must come before others -- but within the constraints, the team has freedom to choose the order. The two primary heuristics are risk-first and value-first.

Risk-first sequencing prioritizes the capabilities with the highest risk, because the highest-risk capabilities are the most likely to fail, and failing early is cheaper than failing late. A high-risk capability that is scheduled first and fails reveals the risk while there is time to recover. A high-risk capability that is scheduled last and fails reveals the risk when recovery is impossible.

Value-first sequencing prioritizes the capabilities with the highest value, because the highest-value capabilities are the ones that the stakeholders care about most. A high-value capability that is scheduled first produces a demonstrable result that the stakeholders can see, which builds confidence and secures the team's mandate to continue.

| Heuristic | Priority | Advantage | Disadvantage |
|-----------|---------|-----------|--------------|
| Risk-first | Highest risk first | Early failure discovery, cheaper recovery | Low early visibility, stakeholder impatience |
| Value-first | Highest value first | Early stakeholder buy-in, visible progress | Late risk discovery, expensive recovery |
| Dependency-first | Dependency order | No rework, clean integration | May not align with risk or value |
| Complexity-first | Most complex first | Early learning, knowledge transfer | Low early visibility, high upfront cost |

The choice between risk-first and value-first depends on the project's risk profile and the stakeholder's risk tolerance. A project with high technical risk -- new technology, unproven architecture, uncertain feasibility -- should use risk-first, because the risk is the project's primary challenge, and discovering it late is the project's primary failure mode. A project with low technical risk but high stakeholder scrutiny -- a rebuild of an existing system, a compliance-driven migration -- should use value-first, because the stakeholder confidence is the project's primary challenge, and losing it early is the project's primary failure mode.

The most common mistake is to use value-first when risk-first is appropriate. The team schedules the highest-value capability first, produces a demo that impresses the stakeholders, and discovers the technical risk during the integration phase, when the risk is most expensive to address. The remedy is to assess the project's risk profile before choosing the heuristic, and to switch heuristics if the risk profile changes.

### The Hybrid Sequencing Strategy

The hybrid strategy combines risk-first and value-first, using risk-first for the high-risk capabilities and value-first for the low-risk capabilities. The strategy is: schedule the high-risk capabilities first to discover the risk, then schedule the high-value capabilities to produce visible progress, and fill the remaining time with the low-risk, low-value capabilities.

The hybrid strategy requires a risk-value matrix that classifies each capability on both dimensions. The matrix has four quadrants: high-risk high-value, high-risk low-value, low-risk high-value, and low-risk low-value.

| Quadrant | Sequencing | Rationale |
|----------|-----------|-----------|
| High-risk, high-value | First | Discover risk early, deliver value early |
| High-risk, low-value | Second | Discover risk early, defer value |
| Low-risk, high-value | Third | Deliver value, no risk to discover |
| Low-risk, low-value | Last | Fill remaining capacity |

The high-risk high-value quadrant is the most important: these are the capabilities that are both the project's biggest challenge and its biggest opportunity. They should be scheduled first, because they address both the risk and the value, and their success or failure determines the project's trajectory. A high-risk high-value capability that succeeds early builds confidence and de-risks the remaining work. A high-risk high-value capability that fails early triggers a re-planning conversation while recovery is still possible.

The high-risk low-value quadrant is the second priority. These are the capabilities that are the project's biggest challenge but not its biggest opportunity -- infrastructure, tooling, platform capabilities. They should be scheduled second, because they address the risk without producing visible value. Their success de-risks the remaining work, and their failure triggers a re-planning conversation.

## Parallelization Limits in Agent System Development

Parallelization is the practice of scheduling multiple capabilities simultaneously, using multiple engineers or teams. Parallelization reduces the project's duration, but it is limited by the dependency graph, the communication overhead, and the integration complexity.

The dependency graph limits parallelization by determining which capabilities can be built simultaneously. Capabilities with no hard dependencies between them can be parallelized. Capabilities with hard dependencies must be serialized. The parallelization limit is the width of the dependency graph at its widest point: the maximum number of capabilities that can be built simultaneously without violating any hard dependency.

| Limit | Cause | Mitigation |
|-------|-------|-----------|
| Dependency width | Hard dependencies serialize capabilities | Split capabilities to increase parallelism |
| Communication overhead | Coordination cost grows with team size | Limit team size, use interface contracts |
| Integration complexity | More parallel work means more integration points | Sandwich integration, early integration milestones |
| Knowledge sharing | Parallel teams may duplicate solutions | Shared design sessions, architecture review |

The communication overhead limit is the most insidious, because it is invisible until it is too late. Adding engineers to a project increases the communication cost: each pair of engineers must coordinate, and the number of pairs grows quadratically with the team size. A 4-engineer team has 6 pairs, a 10-engineer team has 45 pairs, and a 20-engineer team has 190 pairs. The communication cost can exceed the engineering cost, and the project slows down despite the additional capacity.

The mitigation is to limit the team size and use interface contracts to reduce the coordination overhead. An interface contract is a specification of the interface between two capabilities: the data format, the API, the error handling, and the test cases. When two engineers work on capabilities that share an interface, the interface contract is the coordination mechanism: each engineer implements to the contract, and the integration test verifies that both implementations comply.

### The Integration Complexity Limit

Integration complexity is the cost of connecting parallel capabilities. Each pair of parallel capabilities has an integration point, and the number of integration points grows quadratically with the number of capabilities. The integration cost can exceed the development cost, and the project slows down despite the parallelization.

The mitigation is the sandwich integration strategy. The sandwich strategy integrates early and often, with an integration milestone after every three to five capabilities are complete. The integration milestone tests whether the capabilities work together, and it catches integration issues while the capabilities are still in development, when the fix is cheap. A project that defers integration to the end has a single integration point with all capabilities, and the integration cost is maximal.

The sandwich strategy's cost is the integration milestone overhead: each milestone takes 1 to 2 days of engineering time, and a project with 10 milestones spends 10 to 20 days on integration. The cost is less than the cost of late integration, because late integration issues are more expensive to fix: the capabilities are complete, the engineers have moved on, and the fix requires re-opening completed work. The sandwich strategy trades integration milestone overhead for integration risk reduction, and the trade-off is favorable for most projects.

## Integration Order: Bottom-Up vs Top-Down vs Sandwich

The integration order is the sequence in which capabilities are integrated into the system. The three primary strategies are bottom-up, top-down, and sandwich. Each strategy has a different risk profile and a different learning profile.

Bottom-up integration starts with the lowest-level capabilities -- the state store, the data access layer, the utility functions -- and integrates upward, adding higher-level capabilities on top. The advantage is that the foundation is solid: the lowest-level capabilities are the most depended-on, and integrating them first means that the higher-level capabilities are built on a tested foundation. The disadvantage is that the system is not demonstrable until the top-level capabilities are integrated, which may be late in the project.

Top-down integration starts with the highest-level capabilities -- the user interface, the API endpoints, the orchestration logic -- and integrates downward, adding lower-level capabilities beneath. The advantage is that the system is demonstrable early: the top-level capabilities are the ones that the stakeholders see, and integrating them first produces a visible system that the stakeholders can evaluate. The disadvantage is that the foundation is simulated: the lower-level capabilities are stubbed or mocked, and the stubs may not accurately represent the real capabilities.

| Strategy | Start with | Advantage | Disadvantage |
|----------|-----------|-----------|--------------|
| Bottom-up | Lowest-level capabilities | Solid foundation, tested dependencies | Late visibility, stakeholder impatience |
| Top-down | Highest-level capabilities | Early visibility, stakeholder buy-in | Simulated foundation, stub risk |
| Sandwich | Middle-level capabilities | Balance of foundation and visibility | Requires interface stability |

The sandwich strategy is the hybrid: integrate both upward and downward from the middle-level capabilities. The middle-level capabilities are the ones that depend on the low-level and are depended on by the high-level. Integrating the middle-level first means that the integration proceeds in both directions: the high-level capabilities are integrated on top of the middle-level, and the low-level capabilities are integrated beneath. The advantage is a balance: the foundation is tested before the high-level capabilities are built, and the system is demonstrable before the low-level capabilities are complete.

The choice depends on the project's risk profile and the stakeholder's visibility needs. A project with high integration risk -- many dependencies, complex interfaces -- should use bottom-up, because the integration risk is the project's primary challenge, and building on a tested foundation reduces it. A project with high stakeholder visibility needs -- a customer-facing system, a demo-driven project -- should use top-down, because the stakeholder visibility is the project's primary challenge, and demonstrating the system early secures the mandate.

### The Stub Risk in Top-Down Integration

The stub risk is the risk that the stubs used in top-down integration do not accurately represent the real capabilities. A stub is a simplified implementation of a capability that returns hardcoded or simplified responses. The stub allows the higher-level capabilities to be built and tested without waiting for the lower-level capabilities, but the stub's behavior may differ from the real capability's behavior.

The stub risk is realized when the real capability is integrated and its behavior differs from the stub's. The difference may be in the response format, the error handling, the timing, or the edge cases. The higher-level capabilities, which were built and tested against the stub, may fail when the real capability is integrated, and the failure may require rework of the higher-level capabilities.

The mitigation is to make the stubs as realistic as possible and to document the stub's assumptions. A realistic stub returns the same response format as the real capability, handles the same error cases, and has the same timing characteristics (or at least the same order of magnitude). The assumptions are the differences between the stub and the real capability: the stub does not handle concurrent access, the stub does not persist state, the stub's response time is 1ms while the real capability's is 100ms. The assumptions are documented and reviewed when the real capability is integrated.

## Milestone Dependency Tables

Milestone dependency tables are the tabular representation of the relationships between milestones. Each milestone depends on one or more previous milestones, and the table captures the dependency and the consequence of the dependency's failure.

| Milestone | Depends on | Consequence of dependency failure | Recovery action |
|----------|-----------|-----------------------------------|----------------|
| M1: Core foundation | None | N/A | N/A |
| M2: Agent loop | M1 | Agent loop cannot start | Re-plan M1, delay M2 |
| M3: Tool integration | M1, M2 | Tools cannot be tested | Delay M3, simulate tools |
| M4: Security review | M2, M3 | Cannot proceed to production | Block production, prioritize review |
| M5: Performance validation | M2, M3 | Performance unknown | Run perf tests in staging |
| M6: Production deployment | M4, M5 | Cannot deploy | Block deployment, resolve gates |

The table shows a six-milestone project with dependencies that form a chain. M1 is the foundation, M2 depends on M1, M3 depends on M1 and M2, M4 and M5 depend on M2 and M3, and M6 depends on M4 and M5. The critical path is M1 -> M2 -> M3 -> M4 -> M6 (or M1 -> M2 -> M3 -> M5 -> M6, whichever is longer). M4 and M5 can be parallelized, because they depend on the same milestones and do not depend on each other.

The consequence column is the key field. It states what happens if the dependency fails: the downstream milestone cannot start, must be delayed, or must be simulated. The consequence determines the recovery action: re-plan the dependency, delay the downstream milestone, or simulate the dependency. The recovery action is the team's response to the failure, and it should be decided before the failure occurs, not after.

### Dependency Failure Scenarios

A dependency failure scenario is a planned response to a specific dependency's failure. The scenario has four components: the trigger, the detection, the response, and the recovery. The trigger is the condition that activates the scenario: the dependency's milestone is declared at-risk or slipped. The detection is the monitoring that detects the trigger: the weekly milestone review or the daily status check. The response is the immediate action: notify stakeholders, assess the blast radius, and decide whether to delay, simulate, or re-plan. The recovery is the path back to the original plan: the dependency's milestone is recovered, the downstream milestone is re-scheduled, or the project is re-planned.

The scenario planning is not pessimism. It is preparation. A team that has planned the failure scenarios can respond to a dependency failure in hours, because the response is already decided. A team that has not planned the failure scenarios responds in days, because the response must be negotiated under pressure. The scenario planning is the team's insurance against the most likely failures, and its cost is a few hours of planning that saves days of recovery.

## Sequencing Exercises and Worked Examples

The following exercises apply the sequencing concepts to realistic agent system scenarios. Each exercise presents a scenario, asks a question, and provides a worked solution with the reasoning.

### Exercise 1: The Circular Dependency

A team is building an agent system with three capabilities: the agent orchestrator, the state store, and the telemetry pipeline. The agent orchestrator depends on the state store for conversation context. The state store depends on the telemetry pipeline for query logging. The telemetry pipeline depends on the agent orchestrator for invocation events. The team has a circular dependency.

Question: How should the team resolve the circular dependency?

Solution: Split the telemetry pipeline into a foundation and an extension. The foundation is the event storage capability, which depends on nothing. The extension is the event publishing capability, which depends on the agent orchestrator for invocation events. The dependency chain becomes: state store depends on telemetry foundation (event storage), agent orchestrator depends on state store, telemetry extension depends on agent orchestrator. The cycle is broken because the telemetry foundation does not depend on the agent orchestrator.

The split changes the capability map but not the system's functionality. The event storage and event publishing are still part of the telemetry pipeline, but they are scheduled separately: the foundation first, the extension last. The split is a decomposition decision that should be made in the capability map, and the dependency graph is updated to reflect the split.

### Exercise 2: The Critical Path Compression

A team is building an agent system with the following capabilities and durations: state store (5 days), agent orchestrator (10 days), tool integration (7 days), security review (4 days), and performance validation (3 days). The dependencies are: agent orchestrator depends on state store, tool integration depends on agent orchestrator, security review depends on agent orchestrator and tool integration, and performance validation depends on agent orchestrator.

Question: What is the critical path, and how can it be compressed?

Solution: The critical path is `state store -> agent orchestrator -> tool integration -> security review`, with a total duration of 5 + 10 + 7 + 4 = 26 days. The performance validation is not on the critical path, because it depends only on the agent orchestrator (10 + 5 = 15 days) and has 26 - 15 - 3 = 8 days of slack.

The compression options are: reduce the state store duration by using an existing library (5 -> 2 days, saving 3 days), reduce the agent orchestrator duration by parallelizing two engineers (10 -> 6 days, saving 4 days), or reduce the tool integration duration by using a tool framework (7 -> 4 days, saving 3 days). The best compression is the agent orchestrator parallelization, because it saves 4 days and has no quality risk (the orchestrator is the same, just built faster with more engineers).

The compressed critical path is `state store -> agent orchestrator -> tool integration -> security review`, with a duration of 2 + 6 + 7 + 4 = 19 days. The compression saves 7 days, which is 27 percent of the original duration. The compression is not free: the agent orchestrator parallelization requires two engineers instead of one, which increases the communication overhead and the integration complexity.

### Exercise 3: The External Dependency Gate

A team is building an agent system that requires a security review before production deployment. The security review is performed by an external team that takes 10 business days, and the review cannot start until the system's security-relevant capabilities are complete. The team's milestone plan has the security review starting on day 20 and the production deployment on day 30.

Question: What is the risk, and how should the team mitigate it?

Solution: The risk is that the security review takes longer than 10 business days, delaying the production deployment. The mitigation has three steps. First, the team submits the security review request as early as possible -- on day 15, when the security-relevant capabilities are complete, not on day 20. Second, the team prepares the security review materials in advance: the threat model, the access control matrix, the data flow diagram, and the test results. Third, the team schedules a pre-review with the security team on day 18 to identify any blocking issues before the formal review.

The early submission gives the security team 15 business days instead of 10, which is a 50 percent buffer. The pre-review identifies blocking issues early, allowing the team to fix them before the formal review is complete. The combined mitigation reduces the risk of a delayed security review from high to moderate, and it provides a recovery path if the review still takes longer than expected.

### Exercise 4: The Slack Allocation

A team is building an agent system with four capabilities: the agent orchestrator (10 days, on critical path), the LLM provider (4 days, 11 days of slack), the tool sandbox (6 days, 9 days of slack), and the configuration management (3 days, 18 days of slack). The team has two engineers.

Question: How should the team allocate the two engineers across the four capabilities?

Solution: Engineer 1 is assigned to the critical path: the agent orchestrator, which has zero slack and must be protected. Engineer 2 is assigned to the non-critical capabilities, in order of decreasing risk: the tool sandbox (6 days, 9 days of slack), then the LLM provider (4 days, 11 days of slack), then the configuration management (3 days, 18 days of slack).

Engineer 2 completes the tool sandbox in 6 days, the LLM provider in 10 days (6 + 4), and the configuration management in 13 days (6 + 4 + 3). The tool sandbox's slack is 9 - 6 = 3 days after Engineer 2's work, which is sufficient. The LLM provider's slack is 11 - 4 = 7 days after Engineer 2's work, which is sufficient. The configuration management's slack is 18 - 3 = 15 days after Engineer 2's work, which is more than sufficient.

The allocation ensures that the critical path is protected by the best engineer, and the non-critical capabilities are built by the second engineer in order of decreasing risk. The allocation is not static: if the agent orchestrator encounters a problem, Engineer 2 can be reassigned to help, using the non-critical capabilities' slack to absorb the reassignment.

### Exercise 5: The Sandwich Integration Decision

A team is building an agent system with three layers: the data layer (state store, caching), the logic layer (agent orchestrator, tool integration), and the interface layer (API, UI). The team must choose an integration strategy.

Question: Which integration strategy should the team use, and why?

Solution: The team should use the sandwich strategy, integrating the logic layer first, then the data layer beneath, then the interface layer on top. The logic layer is the system's core, and integrating it first means that the data layer and the interface layer are built on a tested core. The data layer is integrated second, because the logic layer depends on it, and the integration verifies that the logic layer's data access works with the real data layer. The interface layer is integrated last, because the stakeholders see the interface, and integrating it last means that the stakeholder demo is on a fully integrated system.

The sandwich strategy is chosen over bottom-up because the stakeholder visibility need is high, and bottom-up would not produce a demonstrable system until the interface layer is integrated. The sandwich strategy is chosen over top-down because the integration risk is high, and top-down would require stubs for the data layer that may not accurately represent the real data layer's behavior. The sandwich strategy balances the integration risk and the stakeholder visibility need, and it is the appropriate choice for this project.

KEY: Chapter summary. Sequencing, dependencies, and critical path are the mechanisms that turn a capability map into a schedule: the dependency graph captures every inter-capability relationship, the critical path method identifies the longest chain of hard dependencies, the sequencing heuristics prioritize risk or value, the parallelization limits constrain the team's ability to compress the schedule, and the integration order determines whether the system is built on a tested foundation or a simulated one.

# Risk Gates and Readiness Criteria {{#ch-risk-gates}}

OBJECTIVES: Define binary risk gates that verify production readiness with automated and manual checks. || Construct a risk gate protocol that prevents unready systems from reaching production. || Distinguish the types of readiness -- security, performance, operational, and compliance -- and define gate criteria for each.

## The Risk Gate Protocol

A risk gate is a checkpoint that prevents a system from proceeding to the next phase until its readiness is verified. The gate is not a recommendation or a best practice. It is a hard stop: the system does not proceed until the gate is passed, and the gate is passed only when its criteria are met. The discipline of the gate is what makes it effective, because a gate that can be bypassed is not a gate.

The risk gate protocol has five elements. The first is the gate's position in the roadmap: the milestone at which the gate is checked. The second is the gate's criteria: the conditions that must be true for the gate to pass. The third is the gate's verification: the procedure for checking the criteria. The fourth is the gate's authority: the person who declares the gate passed or failed. The fifth is the gate's escalation: the procedure for requesting a bypass, which requires executive approval.

| Element | Purpose | Failure mode if missing |
|---------|---------|------------------------|
| Position | When the gate is checked | Gate checked at wrong time, too late or too early |
| Criteria | What must be true to pass | Vague criteria that cannot be verified |
| Verification | How the criteria are checked | Manual checks that are inconsistent or skipped |
| Authority | Who declares pass or fail | Unaccountable gates that no one owns |
| Escalation | How to request a bypass | Silent bypasses that erode the gate's authority |

The five elements are interdependent. A gate without a position is checked at the wrong time, producing either a false pass (the gate is checked before the system is ready) or a false fail (the gate is checked after the system has already proceeded). A gate without criteria is a gate that cannot be verified, because the team does not know what to check. A gate without verification is a gate that is checked inconsistently, because different engineers interpret the criteria differently. A gate without authority is a gate that no one owns, and that therefore drifts. A gate without escalation is a gate that is either never bypassed (creating a hard stop that may be inappropriate) or silently bypassed (eroding the gate's authority).

### Gate Position: The Milestone Boundary

The gate's position is the milestone at which the gate is checked. The position must be at a milestone boundary, not at an arbitrary point in the schedule, because the milestone boundary is the point at which the system's state changes: a set of capabilities is declared complete, and the system proceeds to the next set. The gate at the milestone boundary verifies that the completed capabilities are ready for the next phase.

The gate's position must be before the next phase begins, not after. A gate that is checked after the next phase has begun is a gate that has already failed, because the system has already proceeded without the gate's verification. The gate's position is the last step of the milestone, not the first step of the next milestone. The distinction is important: the gate is a prerequisite for the next milestone, not a consequence of the previous milestone.

### Gate Criteria: Binary and Testable

The gate's criteria must be binary and testable. Binary means each criterion is either true or false, with no partial credit. Testable means each criterion has a verification procedure that produces a repeatable result. A criterion that is not binary is a criterion that produces debate, because the team cannot agree on whether it is met. A criterion that is not testable is a criterion that cannot be verified, because the team has no procedure for checking it.

The criteria should be specific enough that two engineers can verify them independently and reach the same conclusion. `The system is secure` is not a criterion that two engineers can verify independently, because `secure` is a judgment. `The security scan (bandit, semgrep, pip-audit) passes with zero high-severity findings` is a criterion that two engineers can verify independently, because the scan produces a report that either has or does not have high-severity findings.

The criteria should cover the dimensions of readiness that are relevant to the milestone. A milestone that precedes a production deployment should have criteria for security, performance, operational, and compliance readiness. A milestone that precedes a integration test should have criteria for interface compliance, data compatibility, and error handling. The criteria are milestone-specific, and the team should define them when the milestone is planned, not when the gate is checked.

## Readiness Criteria: Defining Binary Gates

Readiness criteria are the specific, binary conditions that a risk gate checks. Each criterion is a proposition that can be tested, and the gate passes only when every criterion is true. The criteria are the gate's substance: without them, the gate is a calendar entry that no one respects.

The criteria are organized by readiness dimension. Each dimension has its own criteria, its own verification procedures, and its own authority. The dimensions are: security readiness, performance readiness, operational readiness, and compliance readiness. Each dimension is a separate gate, and the overall gate passes only when all dimension gates pass.

| Dimension | Criteria count | Verification | Authority |
|-----------|---------------|-------------|-----------|
| Security readiness | 8-12 criteria | Automated scan + manual review | Security reviewer |
| Performance readiness | 5-8 criteria | Load test + benchmark | Performance engineer |
| Operational readiness | 6-10 criteria | Runbook review + drill | Operations lead |
| Compliance readiness | 3-7 criteria | Policy review + audit | Compliance officer |

The criteria count is a guideline, not a rule. A dimension with too few criteria is a dimension with gaps in coverage. A dimension with too many criteria is a dimension where the verification takes longer than the work. The criteria count should be sufficient to cover the dimension's risks without becoming a bureaucratic burden.

### Security Readiness Criteria

Security readiness criteria verify that the system is secure against the threats that are relevant to its deployment. The criteria are specific to the system's threat model, but the following are the baseline criteria that apply to most agent systems.

| Criterion | Verification | Authority |
|-----------|-------------|-----------|
| No high-severity findings in static analysis | bandit, semgrep scan with zero high-severity | Security reviewer |
| No high-severity findings in dependency audit | pip-audit or safety scan with zero high-severity | Security reviewer |
| All secrets are redacted from logs and prompts | Redaction test suite passes | Security reviewer |
| All tool invocations are allow-listed | Tool allow-list test passes | Security reviewer |
| All authentication paths are tested | Auth test suite passes | Security reviewer |
| All input validation is tested | Input validation test suite passes | Security reviewer |
| No sensitive data in error messages | Error message review passes | Security reviewer |
| Threat model reviewed and signed off | Threat model document signed | Security reviewer |

The criteria are not exhaustive. A system with specific security requirements -- such as a system that processes payment data -- has additional criteria for those requirements. The criteria are the baseline, and the team adds criteria for the system's specific risks.

The `all secrets are redacted from logs and prompts` criterion is the criterion that is most often skipped and most often causes security incidents. The criterion is verified by the redaction test suite, which contains a corpus of known-sensitive strings and verifies that the redaction logic removes them. A team that skips this criterion is a team that has not tested its redaction logic, and the untested redaction logic is the most common source of secret leakage in production.

### Performance Readiness Criteria

Performance readiness criteria verify that the system meets its performance requirements under production load. The criteria are specific to the system's performance budget, but the following are the baseline criteria that apply to most agent systems.

| Criterion | Verification | Authority |
|-----------|-------------|-----------|
| P95 latency under budget under load | Load test with production-like traffic | Performance engineer |
| P99 latency under budget under load | Load test with production-like traffic | Performance engineer |
| No memory leaks under sustained load | 1-hour load test with memory monitoring | Performance engineer |
| No connection leaks under sustained load | 1-hour load test with connection monitoring | Performance engineer |
| Error rate under threshold under load | Load test with production-like traffic | Performance engineer |
| Resource usage under limits under load | CPU, memory, disk monitoring during load test | Performance engineer |

The P95 and P99 latency criteria are the most important performance criteria, because they measure the system's tail behavior, not its average behavior. A system with a good average latency but a bad tail latency is a system that most users experience as fast but some users experience as slow. The tail is where the performance problems hide, and the load test must measure it.

The `no memory leaks` criterion is verified by a 1-hour load test with memory monitoring. The test runs the system under production-like load for 1 hour and monitors the memory usage. If the memory usage grows linearly over the hour, there is a leak. If the memory usage is stable (after the initial warm-up), there is no leak. The test is not a guarantee -- a leak that manifests after 10 hours would not be caught -- but it catches the most common leaks.

### Operational Readiness Criteria

Operational readiness criteria verify that the system can be operated after deployment: that the runbooks are written, the alerts are configured, and the on-call team is trained. The criteria are the difference between a system that can be deployed and a system that can be operated, and the difference is where most production incidents originate.

| Criterion | Verification | Authority |
|-----------|-------------|-----------|
| Runbook for every alert | Alert-to-runbook mapping reviewed | Operations lead |
| Alert thresholds tuned to avoid noise | 1-week alert review with zero unactionable alerts | Operations lead |
| On-call rotation defined and trained | On-call team completes drill | Operations lead |
| Deployment procedure documented and tested | Deployment dry-run in staging | Operations lead |
| Rollback procedure documented and tested | Rollback dry-run in staging | Operations lead |
| Dashboard for system health | Dashboard reviewed with key metrics | Operations lead |
| Incident response procedure documented | IR procedure reviewed | Operations lead |
| Post-incident review template ready | Template reviewed | Operations lead |

The `runbook for every alert` criterion is the criterion that is most often skipped and most often causes operational failures. An alert without a runbook is an alert that the on-call engineer does not know how to respond to, and the response is either a guess or a page to the engineering team. The runbook is the procedure for responding to the alert: what to check, what to do, and when to escalate. An alert without a runbook is a alert that is not actionable, and an alert that is not actionable is noise that the on-call engineer learns to ignore.

The `rollback procedure documented and tested` criterion is the criterion that is most often skipped and most often causes deployment failures. A deployment without a rollback procedure is a deployment that cannot be undone, and if the deployment introduces a bug, the team must fix the bug forward, which may take hours or days. A rollback procedure that is documented but not tested is a rollback procedure that may not work, and the team discovers this during the deployment, when the rollback is needed most.

### Compliance Readiness Criteria

Compliance readiness criteria verify that the system complies with the regulatory and policy requirements that apply to its deployment. The criteria are specific to the system's regulatory environment, but the following are the baseline criteria that apply to most systems.

| Criterion | Verification | Authority |
|-----------|-------------|-----------|
| Data retention policy implemented | Retention test passes | Compliance officer |
| Data access logging implemented | Access log review passes | Compliance officer |
| Privacy policy matches data handling | Policy-data review passes | Compliance officer |
| Consent mechanism implemented | Consent flow test passes | Compliance officer |
| Data deletion request mechanism implemented | Deletion test passes | Compliance officer |

The compliance criteria are the most jurisdiction-specific. A system that operates in the European Union has GDPR criteria that a system operating in the United States does not. A system that processes health data has HIPAA criteria that a system processing non-health data does not. The team must identify the applicable regulations and define criteria for each, with the compliance officer's authority.

## Pre-Production Risk Audit

The pre-production risk audit is the comprehensive assessment that verifies the system's readiness across all dimensions. The audit is performed before the production deployment, and it produces a report that the gate authority reviews before declaring the gate passed or failed.

The audit has four phases. Phase one is the automated scan: the security scanner, the dependency auditor, and the performance test are run automatically, and their results are collected. Phase two is the manual review: the security reviewer, the performance engineer, the operations lead, and the compliance officer review the system against their dimension's criteria. Phase three is the drill: the on-call team responds to a simulated incident, verifying that the runbooks are usable and the alerts are actionable. Phase four is the report: the audit results are compiled into a report that the gate authority reviews.

| Phase | Duration | Output | Failure effect |
|-------|----------|--------|----------------|
| Automated scan | 30 minutes | Scan reports | Gate fails on any high-severity finding |
| Manual review | 2-4 hours | Review checklists | Gate fails on any unmet criterion |
| Drill | 1-2 hours | Drill report | Gate fails on any unactionable alert |
| Report | 1 hour | Audit report | Gate authority reviews report |

The audit's total duration is 4 to 8 hours, which is a significant time investment but is small compared to the cost of a production incident. The audit is the team's last chance to catch readiness gaps before the system is deployed, and the investment is justified by the cost of the incidents it prevents.

### The Drill: Simulated Incident Response

The drill is the most valuable phase of the audit, because it tests the system's operational readiness in a realistic scenario. The drill simulates an incident: an alert fires, the on-call engineer responds, and the response is evaluated against the runbook. The drill catches the operational gaps that the manual review misses, because the manual review checks whether the runbook exists, while the drill checks whether the runbook is usable.

The drill has three components. The first is the scenario: a realistic incident that the on-call team might face. The second is the execution: the on-call engineer responds to the alert, follows the runbook, and resolves the incident. The third is the evaluation: the drill observer evaluates the response against the runbook and records any gaps.

The scenario should be specific to the system's operational risks. For an agent system, a common scenario is `the LLM provider is unavailable`: the agent's invocations fail, the error rate spikes, and the on-call engineer must respond. The runbook for this alert should guide the engineer to check the provider's status, switch to the fallback provider if available, and communicate the degradation to the users. The drill verifies that the runbook is usable: the engineer can follow it, the steps are correct, and the resolution is effective.

## Security Readiness Gates

Security readiness gates are the specific gates that verify the system's security posture. The gates are not the same as the security readiness criteria: the criteria are the conditions, and the gates are the checkpoints that verify the conditions. The gates are positioned at the milestones where the security-relevant capabilities are complete.

The security gates are positioned at three points in the roadmap. The first is the architecture gate, which verifies the security architecture before implementation begins. The second is the implementation gate, which verifies the security implementation before integration. The third is the production gate, which verifies the security posture before deployment.

| Gate | Position | Criteria | Authority |
|------|---------|---------|-----------|
| Architecture gate | Before implementation | Threat model complete, security design reviewed | Security reviewer |
| Implementation gate | Before integration | Security tests pass, secrets redacted, tools allow-listed | Security reviewer |
| Production gate | Before deployment | Security scan clean, penetration test passed, audit reviewed | Security reviewer |

The architecture gate is the most important security gate, because it catches security design flaws before they are implemented. A security design flaw that is caught at the architecture gate costs hours to fix. A security design flaw that is caught at the production gate costs days or weeks, because the system must be re-architected, re-implemented, and re-tested. The architecture gate is the team's cheapest opportunity to fix security flaws, and the gate should be positioned before any implementation begins.

The implementation gate verifies that the security design was correctly implemented. The gate's criteria include the security test suite, the secret redaction test, and the tool allow-list test. The gate is positioned after the security-relevant capabilities are complete and before the integration phase, because the integration phase connects the capabilities and may introduce security gaps that were not present in isolation.

The production gate is the final security checkpoint. The gate's criteria include the security scan, the penetration test, and the audit review. The gate is positioned before the production deployment, and it is the last opportunity to catch security issues before the system is exposed to the real world.

### The Threat Model as a Gate Input

The threat model is the input to the architecture gate. The threat model identifies the system's threats, the attack surfaces, the trust boundaries, and the mitigations. The gate verifies that the threat model is complete: every component has been analyzed for threats, every trust boundary has been identified, and every mitigation has been defined.

The threat model is not a document that is written once and forgotten. It is a living document that is updated as the system evolves. Every new capability, every new dependency, and every new data flow triggers a threat model update. The update is reviewed at the next architecture gate, and the gate verifies that the update is complete.

The threat model's completeness is verified by a checklist: every component is analyzed, every data flow is traced, every trust boundary is identified, every threat is mitigated, and every mitigation is tested. The checklist is the gate's criteria, and the security reviewer verifies each item. A threat model that is not complete is a threat model that has gaps, and the gaps are the vulnerabilities that the production gate will not catch.

## Performance and Scale Readiness

Performance and scale readiness gates verify that the system meets its performance requirements and can scale to its expected load. The gates are positioned at the milestones where the performance-relevant capabilities are complete, and they are verified by load tests that simulate production traffic.

The performance gates have two levels. The first is the functional performance gate, which verifies that the system meets its latency and throughput requirements under normal load. The second is the scale performance gate, which verifies that the system meets its requirements under peak load and that it can scale to handle load growth.

| Gate | Load | Duration | Criteria |
|------|------|----------|---------|
| Functional performance | Normal load (1x expected) | 30 minutes | P95 latency, P99 latency, error rate |
| Scale performance | Peak load (3x expected) | 1 hour | P95 latency, P99 latency, error rate, resource limits |
| Endurance | Normal load (1x expected) | 24 hours | Memory leak, connection leak, disk growth |

The endurance gate is the most often skipped and most often causes production incidents. The endurance gate runs the system under normal load for 24 hours and monitors the resource usage. A system that passes the functional and scale gates but has a slow memory leak will pass the 30-minute and 1-hour tests but fail the 24-hour test. The endurance gate catches the slow leaks that the shorter tests miss.

The endurance gate's criteria are memory stability, connection stability, and disk growth. Memory stability means the memory usage does not grow unboundedly over 24 hours. Connection stability means the connection count does not grow unboundedly. Disk growth means the disk usage grows at the expected rate (log files, cached responses) and not faster (a bug that writes duplicate data).

### Load Test Design

The load test design is the procedure for creating a load test that accurately simulates production traffic. The design has four components. The first is the traffic profile: the distribution of request types, sizes, and inter-arrival times. The second is the load level: the number of concurrent users or requests per second. The third is the duration: the time the load test runs. The fourth is the monitoring: the metrics that are collected during the test.

The traffic profile should be derived from the production traffic, not from the team's assumptions. If the system is a new deployment with no production traffic, the team should derive the profile from the expected user behavior, validated by a user study or a prototype. The traffic profile should include the mix of request types (read vs write, short vs long), the distribution of request sizes, and the inter-arrival times (Poisson, uniform, bursty).

The load level should be the expected peak load, not the average load. A system that is tested at average load and deployed at peak load will fail, because the peak load stresses the system in ways that the average load does not. The load level should be 3x the expected average, which covers the peak with a safety margin.

## Operational Readiness: Runbooks and On-Call

Operational readiness is the dimension that is most often under-resourced and most often causes the most expensive incidents. A system that is secure, performant, and compliant but not operable is a system that the on-call team cannot keep running, and the incidents that result are longer, more damaging, and more costly than the incidents that a well-operated system would have.

The operational readiness gate has two components: the runbook library and the on-call drill. The runbook library is the collection of procedures for responding to every alert. The on-call drill is the exercise that verifies the runbooks are usable.

### The Runbook Library

The runbook library is the collection of procedures for responding to alerts. Each runbook corresponds to one alert, and it contains the procedure for diagnosing, mitigating, and resolving the alert. The runbook is not a general-purpose document; it is a specific, step-by-step procedure that the on-call engineer follows when the alert fires.

| Runbook section | Content | Purpose |
|----------------|---------|---------|
| Alert description | What the alert means | Quick context for the on-call engineer |
| Severity | The alert's severity level | Determines the response timeline |
| Diagnosis steps | How to identify the cause | Guides the engineer to the root cause |
| Mitigation steps | How to reduce the impact | Stabilizes the system while the cause is fixed |
| Resolution steps | How to fix the cause | Permanently resolves the alert |
| Escalation | Who to contact and when | Brings in additional expertise if needed |
| Post-resolution | What to verify after resolution | Confirms the fix is effective |

The runbook's value is not in its existence but in its usability. A runbook that exists but is not usable is a document that the on-call engineer reads and then ignores, because the steps do not work. The usability is verified by the on-call drill, which tests the runbook in a realistic scenario and catches the steps that are wrong, missing, or unclear.

The runbook's diagnosis steps should be specific and actionable. `Check the logs` is not a diagnosis step; it is a suggestion that the engineer might follow. `Run `tail -100 /var/log/agent/orchestrator.log` and look for `TimeoutError` entries` is a diagnosis step; it tells the engineer exactly what to do and what to look for. The specificity is what makes the runbook usable at 3am, when the engineer is tired and the system is down.

### The On-Call Drill

The on-call drill is the exercise that verifies the runbooks are usable. The drill has three components: the scenario, the execution, and the evaluation. The scenario is a realistic alert that the on-call team might face. The execution is the on-call engineer's response, following the runbook. The evaluation is the observer's assessment of the response.

The drill is not a test of the on-call engineer's skill. It is a test of the runbook's usability. If the engineer struggles to follow the runbook, the runbook is at fault, not the engineer. The drill's evaluation should identify the specific steps that were unclear, missing, or wrong, and the runbook should be updated to fix them.

The drill should be run before the production deployment and periodically after deployment. The pre-deployment drill verifies that the runbooks are ready for the first production incident, which is the most likely time for an incident. The post-deployment drills verify that the runbooks are still usable as the system evolves, because the runbooks may become stale as the system's behavior changes.

## Gate Verification: Automated and Manual Checks

Gate verification is the procedure for checking the gate's criteria. The verification is either automated or manual, and the gate's criteria determine which type is appropriate. A criterion that can be checked by a tool should be automated, because automated checks are repeatable, fast, and unbiased. A criterion that requires human judgment should be manual, because human judgment is necessary for criteria that involve context, nuance, or trade-offs.

| Check type | Criteria | Verification | Frequency |
|------------|---------|-------------|-----------|
| Automated | Static analysis, dependency audit, test suite | CI pipeline | Every commit |
| Automated | Load test, endurance test | Pre-production pipeline | Every release |
| Manual | Threat model review, runbook review | Human reviewer | Every release |
| Manual | Drill, penetration test | Human team | Every release |

The frequency column is important. Automated checks that run every commit catch issues early, when the fix is cheap. Automated checks that run every release catch issues that were introduced between releases, which may be too late if the release is imminent. Manual checks that run every release catch issues that the automated checks cannot, but they are expensive and should be reserved for the criteria that require human judgment.

The mix of automated and manual checks is the gate's verification strategy. A gate that is fully automated is a gate that misses the criteria that require human judgment. A gate that is fully manual is a gate that is slow, inconsistent, and prone to skipping. The right mix is automated for the criteria that can be automated and manual for the criteria that cannot.

### Automated Gate Checks in the CI Pipeline

The CI pipeline is the natural home for the automated gate checks. Every commit triggers the CI pipeline, which runs the test suite, the security scan, and the dependency audit. The results are collected and displayed, and a failing check blocks the merge. The CI pipeline is the first line of defense against issues that can be caught automatically.

The CI pipeline should include the following checks for an agent system:

| Check | Tool | Threshold | Gate |
|-------|------|-----------|------|
| Static analysis | bandit, semgrep | Zero high-severity | Implementation gate |
| Dependency audit | pip-audit, safety | Zero high-severity | Implementation gate |
| Test suite | pytest | 100 percent pass | Implementation gate |
| Lint | ruff | Zero errors | Implementation gate |
| Type check | mypy, pyright | Zero errors | Implementation gate |
| Secret scan | custom regex or pre-commit | Zero secrets | Implementation gate |
| Integration test | pytest integration suite | 100 percent pass | Integration gate |
| Load test | locust or k6 | P95 under budget | Production gate |

The secret scan is the check that is most often missing from the CI pipeline and most often causes security incidents. The secret scan checks the code for known-secret patterns: API keys, tokens, passwords. A commit that introduces a secret should be blocked by the scan, preventing the secret from reaching the repository. The scan should be run on every commit, and it should check the diff, not the entire repository, to keep the scan fast.

## Gate Bypass and Escalation Protocol

The gate bypass protocol is the procedure for requesting a gate bypass, which allows the system to proceed despite a gate failure. The bypass is not a routine action; it is an exception that requires executive approval and a documented rationale. The bypass protocol exists because some gate failures are acceptable under specific conditions, and the team needs a procedure for making that determination.

The bypass protocol has four steps. First, the gate authority documents the failure: which criterion failed, why it failed, and what the consequences of proceeding are. Second, the gate authority assesses the risk: what is the worst-case outcome of proceeding with the failure, and what is the probability of that outcome. Third, the gate authority requests executive approval: the executive reviews the failure and the risk assessment and decides whether to approve the bypass. Fourth, the bypass is recorded in the decision log: the date, the failure, the rationale, the approver, and the follow-up action.

| Step | Actor | Action | Output |
|------|-------|--------|--------|
| Document | Gate authority | Document the failure and consequences | Failure report |
| Assess | Gate authority | Assess the risk of proceeding | Risk assessment |
| Approve | Executive | Review and approve or deny the bypass | Approval or denial |
| Record | Gate authority | Record the bypass in the decision log | Decision log entry |

The bypass protocol's value is not in the bypasses it grants but in the bypasses it prevents. A team that has a bypass protocol uses it rarely, because the protocol makes every bypass visible and accountable. A team that does not have a bypass protocol bypasses gates silently, because there is no procedure for making the bypass visible. The silent bypass is the failure mode that the protocol prevents.

### The Follow-Up Action

The follow-up action is the commitment to address the gate failure after the bypass is granted. The bypass allows the system to proceed despite the failure, but the failure is not resolved; it is deferred. The follow-up action is the plan for resolving the failure, with a date and an owner.

The follow-up action is not optional. A bypass without a follow-up action is a permanent acceptance of the failure, which is not a bypass but a decision to not fix the issue. The follow-up action ensures that the failure is eventually resolved, and the bypass is a temporary exception, not a permanent state.

The follow-up action should have a date that is before the next gate. If the bypassed gate is the implementation gate, the follow-up action should be resolved before the production gate. If the bypassed gate is the production gate, the follow-up action should be resolved before the next release. The date ensures that the failure is not deferred indefinitely, and the owner ensures that the failure is not forgotten.

KEY: Chapter summary. Risk gates and readiness criteria are the binary checkpoints that prevent unready systems from reaching production: the gate protocol defines the position, criteria, verification, authority, and escalation for each gate; the readiness criteria define the specific conditions for security, performance, operational, and compliance readiness; the pre-production audit verifies all dimensions in a single assessment; and the bypass protocol ensures that every exception is visible, accountable, and followed up.


# Operating the System After Launch {{#ch-operating}}

OBJECTIVES: Operate a production agent system through its first 72 hours and beyond with checklists, runbooks, and escalation protocols. || Detect and respond to model quality drift, operational anomalies, and security incidents. || Evolve the system safely using post-incident reviews and controlled change protocols.

## The First 72 Hours: Stabilization

The first 72 hours after a production deployment are the most dangerous period in the system's lifecycle. The system is running on real data, serving real users, and exposed to real traffic patterns that the load tests did not fully simulate. The stabilization period is the team's opportunity to catch the issues that the pre-production gates missed, before they become incidents.

The stabilization period has three phases. The first 24 hours are the deployment phase: the system is deployed, the traffic is ramped, and the team monitors for deployment-related issues. The next 24 hours are the soak phase: the system runs under production load, and the team monitors for endurance-related issues. The final 24 hours are the stabilization phase: the system is declared stable, and the team transitions to the operational cadence.

| Phase | Hours | Focus | Team posture |
|-------|-------|-------|-------------|
| Deployment | 0-24 | Deployment verification, traffic ramp | Full team on standby |
| Soak | 24-48 | Endurance, memory, connections | On-call + engineering on call |
| Stabilization | 48-72 | Residual issues, transition to operations | On-call + engineering available |
| Operations | 72+ | Normal operations | On-call rotation |

The team posture column is the staffing model for each phase. During the deployment phase, the full team is on standby: every engineer is available to respond to issues, because the deployment is the highest-risk event. During the soak phase, the on-call engineer is primary and the engineering team is on call: the on-call engineer handles routine issues, and the engineering team is available for complex issues. During the stabilization phase, the on-call engineer is primary and the engineering team is available: the system is mostly stable, and the engineering team returns to their normal work.

### The Deployment Phase: Verification and Ramping

The deployment phase begins when the system is deployed to production and ends when the system is serving full production traffic. The phase has two activities: deployment verification and traffic ramping.

Deployment verification is the set of checks that confirm the deployment succeeded. The checks include: the system is running (health check passes), the configuration is correct (environment variables, feature flags), the dependencies are available (database, cache, LLM provider), and the initial requests succeed (smoke test passes). The deployment verification is the first thing the team does after the deployment, and any failure triggers a rollback.

| Check | Method | Failure action |
|------|--------|----------------|
| Health check | HTTP request to health endpoint | Rollback |
| Configuration | Verify environment variables and feature flags | Rollback |
| Dependencies | Ping database, cache, LLM provider | Rollback |
| Smoke test | Send 10 test requests through the system | Rollback |
| Alert check | Verify no alerts fired in first 5 minutes | Investigate, possible rollback |

The rollback is the deployment phase's safety net. If any check fails, the team rolls back to the previous version, which is known to be stable. The rollback is not a failure; it is the deployment procedure working as designed. A team that never rolls back is a team that is deploying risky changes without a safety net, and the first uncaught issue will be a production incident.

Traffic ramping is the gradual increase of production traffic to the new deployment. The ramping starts at 10 percent of traffic, increases to 50 percent after 30 minutes of clean operation, and reaches 100 percent after 1 hour of clean operation. The ramping allows the team to catch issues that only manifest under production load, while limiting the blast radius to a fraction of the user base.

| Ramp stage | Traffic percentage | Duration | Monitoring |
|------------|-------------------|----------|------------|
| Canary | 10 percent | 30 minutes | Error rate, latency, user complaints |
| Half | 50 percent | 30 minutes | Error rate, latency, user complaints |
| Full | 100 percent | Indefinite | Error rate, latency, user complaints |

The canary stage is the most important, because it is the first exposure to real traffic. The error rate and latency at the canary stage should match the pre-deployment load test results. If the error rate is higher or the latency is worse, the team investigates before proceeding to the half stage. A canary that shows problems is a canary that has done its job: it caught the issue before it affected the full user base.

### The Soak Phase: Endurance Under Load

The soak phase is the 24-hour period after the deployment reaches full traffic. The phase tests the system's endurance: memory stability, connection stability, and disk growth. The soak phase catches the issues that the deployment phase misses, because the deployment phase is too short to reveal slow leaks.

The soak phase's monitoring focuses on the resource usage trends. Memory usage should be stable after the initial warm-up, with no linear growth. Connection count should be stable, with no growth. Disk usage should grow at the expected rate, with no unexpected growth. The monitoring is continuous, and any anomaly triggers an investigation.

| Metric | Expected behavior | Anomaly | Action |
|--------|-------------------|---------|--------|
| Memory usage | Stable after warm-up | Linear growth | Investigate, possible restart |
| Connection count | Stable | Growth | Investigate, possible restart |
| Disk usage | Expected growth rate | Unexpected growth | Investigate, identify the writer |
| Error rate | Under threshold | Above threshold | Investigate, possible rollback |
| Latency | Under budget | Above budget | Investigate, possible rollback |

The `possible restart` action for memory and connection anomalies is the soak phase's mitigation. A restart clears the leak and restores the system to a stable state, but it does not fix the leak. The restart is a bandage that buys time for the engineering team to identify and fix the leak. A system that requires regular restarts is a system with a leak that has not been fixed, and the fix should be prioritized.

### The Stabilization Phase: Transition to Operations

The stabilization phase is the transition from the deployment posture to the operational posture. The team returns to their normal work, the on-call rotation takes over, and the system is treated as a production system rather than a deployment. The stabilization phase is the last opportunity to catch residual issues before the team's attention shifts.

The stabilization phase's activities are the residual issue triage and the operational handoff. The residual issue triage is the review of any issues that were identified during the deployment and soak phases but not yet resolved. The issues are prioritized: critical issues are fixed immediately, high-priority issues are scheduled for the next sprint, and low-priority issues are added to the backlog.

The operational handoff is the transfer of the system's operational responsibility from the deployment team to the on-call rotation. The handoff includes the runbook review, the alert review, and the known-issues list. The runbook review confirms that the runbooks are up to date with the deployment. The alert review confirms that the alerts are tuned and actionable. The known-issues list is the set of issues that the deployment team is aware of but has not fixed, and the on-call team needs to know about them.

## Operational Checklists and Runbooks

Operational checklists are the procedures that the on-call team follows to keep the system running. The checklists are not documentation; they are operational tools that the on-call engineer uses during their shift. The checklists cover the routine activities (deployment, scaling, backup) and the exceptional activities (incident response, recovery, escalation).

The checklist format is the structure that makes the checklist usable. A usable checklist has the following properties: it is short (10 to 20 items), it is specific (each item is a concrete action), it is verifiable (each item can be checked), and it is ordered (the items are in the order they should be performed). A checklist that is too long, too vague, unverifiable, or unordered is a checklist that the on-call engineer will not use.

| Checklist | Frequency | Items | Owner |
|-----------|-----------|-------|-------|
| Deployment | Per deployment | 15-20 | Engineering lead |
| Scaling | Per scaling event | 8-12 | Operations lead |
| Backup | Daily | 5-8 | Operations lead |
| Health check | Hourly (automated) | 10-15 | Monitoring system |
| Incident response | Per incident | 12-18 | On-call engineer |
| Post-incident review | Per incident | 10-15 | Engineering lead |
| Capacity review | Monthly | 8-12 | Operations lead |
| Security review | Quarterly | 15-20 | Security reviewer |

The health check checklist is the only checklist that is fully automated, because it runs hourly and no human can perform an hourly checklist reliably. The health check is a monitoring script that verifies the system's health: the health endpoint, the dependency endpoints, the error rate, the latency, and the resource usage. The script produces a report that is displayed on the operations dashboard, and any anomaly triggers an alert.

### The Deployment Checklist

The deployment checklist is the procedure for deploying a new version of the system to production. The checklist is followed for every deployment, whether it is a new feature, a bug fix, or a configuration change. The checklist ensures that the deployment is repeatable, verified, and reversible.

1. Verify the build passes in CI (all tests, lint, type check, security scan).

2. Verify the changelog is updated with the deployment's changes.

3. Verify the rollback procedure is documented and tested.

4. Verify the on-call team is aware of the deployment window.

5. Deploy the new version to the staging environment.

6. Run the smoke test suite in staging.

7. Deploy the new version to production.

8. Verify the health check passes in production.

9. Ramp traffic from 10 percent to 50 percent to 100 percent.

10. Monitor error rate, latency, and user complaints for 30 minutes.

11. If any issue is detected, roll back to the previous version.

12. If no issues are detected, declare the deployment successful.

13. Update the deployment log with the version, date, and changes.

14. Notify the on-call team that the deployment is complete.

15. Schedule any follow-up actions identified during the deployment.

The deployment checklist is not a suggestion. Each item is a step that has been proven to prevent a specific class of deployment failure. Skipping an item is accepting the risk of the failure that the item prevents. The team should document any skipped items and the rationale, because a skipped item that causes an incident is a process failure that should be addressed.

### The Incident Response Checklist

The incident response checklist is the procedure for responding to a production incident. The checklist is followed by the on-call engineer when an alert fires or a user reports an issue. The checklist ensures that the incident is detected, diagnosed, mitigated, resolved, and reviewed.

1. Acknowledge the alert within 5 minutes.

2. Assess the severity (SEV1, SEV2, SEV3) based on impact.

3. Create an incident channel and invite the response team.

4. Communicate the incident status to stakeholders (initial message).

5. Identify the affected component(s) from the alert and dashboards.

6. Check the recent deployment log for changes to the affected component.

7. Check the dependency status (LLM provider, database, cache).

8. Attempt to reproduce the issue in the staging environment.

9. Apply the mitigation from the runbook (if available).

10. If mitigation is not sufficient, escalate to the engineering team.

11. If the issue is SEV1, escalate to the incident commander and executive sponsor.

12. Resolve the root cause or apply a permanent fix.

13. Verify the system is stable (error rate, latency, user reports).

14. Close the incident channel and send the resolution message to stakeholders.

15. Schedule a post-incident review within 48 hours.

The incident response checklist's most important item is the communication item. An incident that is not communicated is an incident that the stakeholders discover through user complaints, which is the worst possible way to discover an incident. The initial message should be sent within 15 minutes of the alert, and it should state what is known, what is being done, and when the next update will be. The communication is not a courtesy; it is the stakeholder management that prevents the incident from becoming a crisis.

## Monitoring, Alerting, and Escalation

Monitoring is the collection of metrics that describe the system's health. Alerting is the notification that fires when a metric crosses a threshold. Escalation is the procedure for routing an alert to the person who can respond. The three are a pipeline: monitoring produces metrics, alerting produces notifications, escalation produces responses. The pipeline's quality determines the system's operational quality.

The monitoring system collects metrics across four dimensions: system metrics, application metrics, business metrics, and user experience metrics. System metrics describe the infrastructure: CPU, memory, disk, network. Application metrics describe the software: request count, error rate, latency, queue depth. Business metrics describe the business: user count, conversion rate, revenue. User experience metrics describe the user's experience: page load time, interaction latency, error encounters.

| Dimension | Metrics | Source | Alert threshold |
|-----------|---------|--------|----------------|
| System | CPU, memory, disk, network | Infrastructure monitoring | CPU greater than 80 percent for 10 minutes |
| Application | Request count, error rate, latency, queue depth | Application monitoring | Error rate greater than 1 percent for 5 minutes |
| Business | User count, conversion, revenue | Business analytics | User count drop greater than 30 percent for 15 minutes |
| User experience | Page load, interaction latency, error encounters | RUM, synthetic monitoring | Page load greater than 5 seconds for 10 minutes |

The alert threshold is the value that triggers the alert. The threshold must be tuned to avoid false positives (alerts that fire when the system is healthy) and false negatives (alerts that do not fire when the system is unhealthy). A threshold that is too low produces false positives that desensitize the on-call engineer. A threshold that is too high produces false negatives that miss real issues.

The tuning is an iterative process. The team sets an initial threshold based on the pre-production load test results, monitors the alert rate for 1 week, and adjusts the threshold to reduce false positives. A threshold that produces more than 2 false positives per week is too low. A threshold that produces zero alerts in 1 week may be too high, unless the system is genuinely stable.

### The Alert Fatigue Problem

Alert fatigue is the desensitization that occurs when the on-call engineer receives too many non-actionable alerts. The engineer learns to ignore alerts, and the real alerts are missed. Alert fatigue is the most common operational failure in monitoring systems, and it is caused by alert thresholds that are too low, alerts that are not actionable, and alerts that fire too frequently.

The alert fatigue mitigation has three steps. First, the team reviews every alert that fires and classifies it as actionable or non-actionable. An actionable alert is one that the on-call engineer can respond to with a specific action. A non-actionable alert is one that the engineer cannot respond to, because there is no action to take. Second, the team tunes the thresholds of the non-actionable alerts to reduce their frequency, or removes them entirely if they are never actionable. Third, the team ensures that every remaining alert has a runbook, so the engineer knows what to do when the alert fires.

The alert review is a weekly activity. The team reviews the previous week's alerts, classifies them, and tunes the thresholds. The review is not optional; it is the maintenance that keeps the alerting system useful. A team that does not review alerts is a team whose alerting system will degrade over time, as the system's behavior changes and the thresholds become stale.

### The Escalation Matrix

The escalation matrix is the procedure for routing an alert to the person who can respond. The matrix has two dimensions: severity and time. The severity determines the initial responder, and the time determines the escalation if the initial responder does not respond.

| Severity | Initial responder | Response time | Escalation |
|----------|-------------------|---------------|------------|
| SEV1 | On-call engineer | 5 minutes | Incident commander after 10 minutes |
| SEV2 | On-call engineer | 15 minutes | Engineering lead after 30 minutes |
| SEV3 | On-call engineer | 1 hour | Engineering lead after 4 hours |
| SEV4 | Backlog | Next sprint | No escalation |

The severity definitions are:

| Severity | Definition | Example |
|----------|-----------|---------|
| SEV1 | System down, data loss, security breach | LLM provider unavailable, all requests failing |
| SEV2 | Major degradation, partial outage | Error rate above 5 percent, latency above 2x budget |
| SEV3 | Minor degradation, workaround available | Intermittent errors, latency above 1.5x budget |
| SEV4 | Cosmetic, non-functional | UI glitch, documentation error |

The response time is the time within which the initial responder must acknowledge the alert. The escalation is the time after which the alert is escalated to the next level. The escalation is not optional; it is the procedure that ensures no alert is missed. If the on-call engineer does not respond within the response time, the alert is escalated to the engineering lead, and if the engineering lead does not respond, the alert is escalated to the incident commander.

The escalation matrix is automated. The alerting system is configured with the response times and the escalation paths, and the escalation is performed automatically by the system, not by the on-call engineer. The automation ensures that the escalation is not forgotten, which is the most common cause of missed alerts.

## Incident Response for Agent Systems

Agent systems have specific incident patterns that differ from traditional web applications. The incidents are not just infrastructure failures; they are also model quality failures, tool execution failures, and approval gate failures. The incident response for agent systems must account for these specific patterns.

The agent system incident types are:

| Incident type | Cause | Detection | Mitigation |
|--------------|-------|-----------|------------|
| Model quality degradation | Model update, prompt regression, distribution shift | Quality monitoring, user complaints | Rollback model, adjust prompt, retrain |
| LLM provider outage | Provider downtime, rate limiting, API change | Provider status, error rate spike | Fallback provider, cached responses, degradation mode |
| Tool execution failure | Tool API change, permission error, timeout | Error rate, timeout alerts | Disable tool, switch to safe mode, notify team |
| Approval gate failure | Gate logic bug, configuration error | Error rate, user reports | Bypass gate (emergency), fix gate logic |
| State corruption | Database error, concurrent write, schema migration | Data validation, integrity check | Restore from backup, replay from log |
| Security incident | Unauthorized access, secret leak, tool abuse | Security monitoring, audit log | Lock down system, rotate secrets, investigate |

The model quality degradation is the incident type that is unique to agent systems and that traditional incident response does not cover. A model quality degradation is not a system failure; the system is running, the requests are succeeding, but the outputs are wrong. The degradation is detected by quality monitoring -- the periodic evaluation of the model's output against the quality floor -- or by user complaints.

The model quality degradation's mitigation depends on the cause. If the cause is a model update (the provider deployed a new model version), the mitigation is to rollback to the previous model version, if the provider supports versioning. If the cause is a prompt regression (a prompt change degraded the output), the mitigation is to rollback the prompt change. If the cause is a distribution shift (the user's inputs changed in a way the model was not trained for), the mitigation is to retrain or fine-tune the model, which is a longer-term fix.

### The LLM Provider Outage Response

The LLM provider outage is the most common incident in agent systems, because the LLM provider is a third-party dependency that the team does not control. The provider's downtime, rate limiting, and API changes are all causes of outages that the team must respond to.

The LLM provider outage response has three levels. The first level is the fallback provider: if the primary provider is unavailable, the system switches to a secondary provider. The fallback is configured in advance, and the switch is automatic. The second level is the cached response: if both providers are unavailable, the system serves cached responses for known queries. The cached response is not as good as a fresh response, but it is better than no response. The third level is the degradation mode: if both providers and the cache are unavailable, the system enters a degradation mode that informs the user that the system is operating with reduced capability.

| Level | Condition | Response | User experience |
|-------|-----------|----------|----------------|
| Fallback | Primary provider unavailable | Switch to secondary provider | Same quality, possible higher latency |
| Cached | Both providers unavailable | Serve cached responses | Reduced quality, known queries only |
| Degraded | Providers and cache unavailable | Inform user of degraded mode | No AI responses, system still accessible |

The fallback provider is the most effective mitigation, because it provides the same quality of service with a different provider. The fallback requires that the team has a contract with a secondary provider, that the secondary provider's API is compatible with the primary's, and that the system's provider abstraction supports switching at runtime. A system that is tightly coupled to a single provider cannot use the fallback mitigation and must rely on the cached and degraded levels.

The aegis-agent system at `https://github.com/aminazimi42-coder/aegis-agent` demonstrates a variant of this pattern. The system's LLM provider abstraction supports two modes: an offline echo provider (the default, requiring no API key) and an optional HTTP provider (requiring a configured base URL and API key). The provider selection is environment-driven, and the system falls back to the echo provider if the HTTP provider is not configured. The LLM completions go through a safety layer that enforces a tool allow-list and redacts secrets, regardless of which provider is active. This design means the system is always operational -- the offline mode is the floor, not a failure state -- and the network is an enhancement, not a dependency.

### The Tool Execution Failure Response

The tool execution failure is the incident type that occurs when an agent invokes a tool and the tool fails. The failure may be due to an API change (the tool's API was updated and the agent's integration is no longer compatible), a permission error (the tool's permissions were changed and the agent no longer has access), or a timeout (the tool is slow and the agent's timeout fires).

The tool execution failure response has two levels. The first level is the safe mode: if a tool fails, the system disables the tool and informs the user that the tool is temporarily unavailable. The user can continue to use the system without the tool, and the system's other tools remain available. The second level is the tool replacement: if the tool is permanently unavailable, the system replaces it with an alternative tool or a manual procedure.

The safe mode is the most important mitigation, because it prevents a single tool failure from taking down the entire system. A system that does not have a safe mode is a system where a tool failure cascades into a system failure, because the agent's invocation fails and the error propagates to the user. The safe mode catches the error at the tool level, disabling the tool and allowing the system to continue with the remaining tools.

## Drift Detection and Model Quality Monitoring

Drift is the gradual degradation of a system's behavior over time. In agent systems, drift has two forms: model quality drift and operational drift. Model quality drift is the degradation of the LLM's output quality, caused by model updates, prompt regressions, or distribution shifts. Operational drift is the degradation of the system's operational characteristics, caused by configuration changes, dependency updates, or traffic pattern changes.

Drift detection is the process of monitoring the system's behavior for signs of drift. The detection is not a one-time activity; it is a continuous process that runs throughout the system's lifecycle. The detection uses two approaches: statistical monitoring and canary testing.

| Drift type | Detection method | Alert threshold | Mitigation |
|------------|-----------------|-----------------|------------|
| Model quality | Quality score trend | Score drops below quality floor | Rollback model, adjust prompt |
| Latency drift | P95 latency trend | Latency exceeds 1.5x budget | Investigate, scale, optimize |
| Error rate drift | Error rate trend | Error rate exceeds 1 percent | Investigate, rollback |
| Traffic pattern | Request distribution | Distribution shifts by more than 20 percent | Review, adjust capacity |
| Dependency drift | Dependency version | Version changes | Test, update |

Statistical monitoring tracks the system's metrics over time and alerts when the metrics deviate from the baseline. The baseline is the system's behavior during the stabilization period, and the alert fires when the current behavior deviates from the baseline by a defined amount. The deviation is not a single spike; it is a sustained trend, because a single spike may be a transient issue that resolves itself.

The quality score trend is the most important drift detection metric for agent systems. The quality score is the periodic evaluation of the LLM's output against the quality floor. The evaluation uses the same test set and rubric that were used in the pre-production quality assessment, and the score is tracked over time. A score that drops below the quality floor is a sign of model quality drift, and the team investigates the cause.

### The Canary Test Set

The canary test set is a small set of inputs that are run through the system periodically to detect quality drift. The test set is not the full quality assessment; it is a lightweight, fast subset that can be run hourly or daily. The canary test set catches the drift early, before it affects a significant number of users.

The canary test set should contain 10 to 20 inputs, sampled from the production distribution. The inputs should cover the system's main use cases, including the edge cases that are most sensitive to quality degradation. The canary test set should be run against the production system, not a staging environment, because the production system is the one that the users interact with.

The canary test set's results are compared to the baseline, and any deviation triggers an alert. The baseline is the canary test set's results from the stabilization period, and the alert fires when the current results deviate from the baseline by a defined amount. The deviation may be in the quality score (the rubric score drops) or in the output characteristics (the output length, format, or content changes).

| Canary metric | Baseline | Alert threshold | Action |
|---------------|----------|-----------------|--------|
| Quality score | Stabilization average | Drop greater than 10 percent | Investigate, possible rollback |
| Output length | Stabilization average | Change greater than 30 percent | Investigate, possible prompt regression |
| Error rate | Zero or baseline | Any error | Investigate, possible tool failure |
| Latency | Stabilization P95 | Exceeds 1.5x baseline | Investigate, possible provider issue |

The canary test set is the team's early warning system. A drift that is caught by the canary test set is a drift that is caught before it affects the user base. A drift that is not caught by the canary test set is a drift that is caught by user complaints, which is the most expensive way to discover a quality degradation.

## Post-Incident Review Protocol

The post-incident review is the procedure for learning from incidents. The review is not a blame assignment; it is a root cause analysis that identifies the systemic issues that caused the incident and the actions that will prevent recurrence. The review is conducted after every SEV1 and SEV2 incident, and it is conducted within 48 hours of the incident's resolution.

The post-incident review has five sections. The first is the incident summary: what happened, when it happened, and how long it lasted. The second is the timeline: the sequence of events from detection to resolution. The third is the root cause: the underlying issue that caused the incident, not the proximate cause. The fourth is the contributing factors: the conditions that made the incident possible. The fifth is the action items: the specific, assigned, and dated actions that will prevent recurrence.

| Section | Content | Owner |
|---------|---------|-------|
| Incident summary | What, when, duration, impact | Incident commander |
| Timeline | Events from detection to resolution | On-call engineer |
| Root cause | The underlying issue | Engineering lead |
| Contributing factors | Conditions that enabled the incident | Engineering lead |
| Action items | Specific, assigned, dated actions | Engineering lead |

The root cause analysis is the most important section, because it is the section that determines whether the incident will recur. A root cause that is not identified is a root cause that will cause another incident. A root cause that is identified but not addressed is a root cause that will cause another incident. The action items are the mechanism for addressing the root cause, and they must be specific, assigned, and dated.

The root cause is not the proximate cause. The proximate cause is the immediate trigger of the incident: a deploy introduced a bug, a provider went down, a configuration was wrong. The root cause is the underlying issue that allowed the proximate cause to produce an incident: the deploy was not tested, the provider was not redundant, the configuration was not validated. The root cause is the issue that, if fixed, prevents the incident from recurring, regardless of the proximate cause.

### The Five Whys Technique

The five whys technique is the root cause analysis method that asks `why` repeatedly until the root cause is identified. The technique starts with the proximate cause and asks `why did this happen?`. The answer is the next level of cause, and the technique asks `why did that happen?`. The process continues until the root cause is identified, which is typically the fifth `why`.

The five whys is not a rigid technique. Some incidents require three whys, others require seven. The number of whys is not the point; the point is to reach the root cause, which is the cause that is within the team's control and that, if fixed, prevents the incident from recurring. A cause that is not within the team's control (a vendor's outage) is not a root cause; it is a condition that the team must mitigate but cannot fix.

The five whys example for an LLM provider outage:

1. Why did the system become unavailable? The LLM provider's API returned 503 errors.

2. Why did the 503 errors cause unavailability? The system had no fallback provider.

3. Why was there no fallback provider? The fallback was not implemented because it was not a priority.

4. Why was it not a priority? The risk assessment did not identify LLM provider outage as a high-probability event.

5. Why did the risk assessment not identify it? The risk assessment did not include third-party dependency outage scenarios.

The root cause is the risk assessment process, not the LLM provider's outage. The fix is to update the risk assessment process to include third-party dependency outage scenarios, which will cause future risk assessments to identify LLM provider outages and prioritize fallback implementation.

### Action Item Tracking

Action items are the specific, assigned, and dated actions that address the root cause. Each action item has four properties: the action, the owner, the due date, and the verification. The action is the specific work that will be done. The owner is the person responsible. The due date is the date by which the action will be completed. The verification is the method by which the action's completion will be confirmed.

| Action item | Owner | Due date | Verification |
|------------|-------|----------|-------------|
| Add LLM provider outage to risk assessment template | Engineering lead | 1 week | Template updated and reviewed |
| Implement fallback provider for LLM completions | Backend engineer | 2 weeks | Fallback test passes |
| Add provider outage scenario to on-call drill | Operations lead | 1 week | Drill completed |
| Add provider status monitoring to dashboard | Operations lead | 1 week | Dashboard shows provider status |
| Document degradation mode in runbook | On-call engineer | 3 days | Runbook reviewed |

The action items are tracked in the issue tracker, not in a document. The tracking in the issue tracker ensures that the action items are visible, assigned, and progressed. A action item that is not in the issue tracker is an action item that will be forgotten, and the incident will recur.

The verification is the method for confirming that the action item is complete. The verification is not a review; it is a test or a check that produces a binary result. `Template updated and reviewed` is verified by the template existing and the review meeting's minutes. `Fallback test passes` is verified by the test suite's result. `Drill completed` is verified by the drill report. The verification ensures that the action item is not just completed but effective.

## Evolution: Safe Changes to Production Agent Systems

Evolution is the process of changing a production agent system after its initial deployment. The changes may be new features, bug fixes, model updates, prompt changes, or configuration changes. Every change carries risk, and the risk is higher in a production system than in a pre-production system, because the production system is serving real users.

The safe change protocol has four steps. First, the change is proposed with a rationale, an impact assessment, and a rollback plan. Second, the change is reviewed by the team, with the security reviewer for security-relevant changes and the operations lead for operational changes. Third, the change is deployed using the deployment checklist, with traffic ramping and monitoring. Fourth, the change is monitored for 72 hours, and any issue triggers a rollback.

| Step | Actor | Output | Gate |
|------|-------|--------|------|
| Propose | Engineer | Change proposal with rationale and rollback | Team review |
| Review | Team, security, operations | Approval or rejection | Review meeting |
| Deploy | On-call engineer | Deployment using checklist | Deployment gate |
| Monitor | On-call engineer | 72-hour monitoring report | Stabilization gate |

The change proposal is the document that describes the change and its rationale. The proposal has six sections: the change description, the rationale, the impact assessment, the rollback plan, the test plan, and the communication plan. The change description is the specific modification being made. The rationale is the reason for the change. The impact assessment is the evaluation of the change's effect on the system. The rollback plan is the procedure for undoing the change. The test plan is the set of tests that verify the change. The communication plan is the set of stakeholders who will be notified.

### Model Updates and Prompt Changes

Model updates and prompt changes are the most common changes to agent systems, and they are the changes with the highest quality risk. A model update may improve the average quality but degrade the tail quality, and a prompt change may improve one use case but degrade another. The risk is that the change is validated on average but fails on the edge cases.

The model update protocol has three steps. First, the update is evaluated on the canary test set, and the results are compared to the baseline. Second, the update is evaluated on the full quality assessment test set, and the results are compared to the quality floor. Third, the update is deployed with traffic ramping, and the quality is monitored for 72 hours.

| Step | Test | Threshold | Gate |
|------|------|-----------|------|
| Canary | 10-20 inputs on canary set | No regression from baseline | Proceed to full assessment |
| Full assessment | 50-200 inputs on full set | Quality floor met on all criteria | Proceed to deployment |
| Deployment | Production traffic | No quality drop in 72 hours | Stabilization gate |

The canary step is the first filter. If the canary test set shows a regression, the update is not deployed, and the team investigates the cause. The canary is fast (minutes) and catches the most obvious regressions. The full assessment is the second filter. If the full assessment shows a quality floor breach, the update is not deployed, and the team investigates the cause. The full assessment is slower (hours) but more thorough.

The 72-hour monitoring is the third filter. If the deployment shows a quality drop in the 72 hours after the update, the team rolls back to the previous model. The 72-hour window is the same as the stabilization period, because the model update is a deployment, and it follows the same protocol as any other deployment.

### The Prompt Regression Risk

Prompt changes are the changes that are most likely to cause quality regressions, because prompts are complex, sensitive, and difficult to test. A prompt change that improves one use case may degrade another, and the degradation may not be caught by the canary or the full assessment if the degraded use case is not in the test set.

The prompt regression risk is mitigated by the prompt change protocol. The protocol requires that every prompt change is evaluated on the full quality assessment test set, not just the canary. The full assessment catches the edge case regressions that the canary misses, because the full assessment has 50 to 200 inputs covering the system's full range of use cases.

The protocol also requires that the prompt change is documented in the decision log, with the rationale, the alternatives, and the assessment results. The documentation is the team's protection against re-litigating the change, because the decision log entry shows that the change was evaluated and the alternatives were considered. A prompt change that is not documented is a prompt change that will be challenged and potentially reverted, because the team does not have the context to defend it.

### Configuration Changes and Feature Flags

Configuration changes are the changes that modify the system's behavior without changing the code. The changes may be feature flag toggles, threshold adjustments, or routing rule changes. The configuration changes are lower risk than code changes, because they are reversible by toggling the configuration back. The risk is not zero, however, because a configuration change may have unintended consequences.

The feature flag is the tool for managing configuration changes safely. A feature flag is a toggle that enables or disables a feature at runtime, without redeployment. The flag allows the team to deploy the code for a feature but keep it disabled, and to enable it later when the team is ready. The flag also allows the team to disable a feature if it causes issues, without rolling back the deployment.

| Feature flag state | Traffic | Duration | Monitoring |
|-------------------|---------|----------|------------|
| Off | 0 percent | Until ready | None |
| Canary | 10 percent | 30 minutes | Error rate, latency, quality |
| Half | 50 percent | 30 minutes | Error rate, latency, quality |
| Full | 100 percent | Indefinite | Error rate, latency, quality |
| Emergency off | 0 percent | Immediate | Verification of rollback |

The feature flag protocol is the safe change protocol applied to configuration changes. The flag is toggled from `off` to `canary` to `half` to `full`, with monitoring at each stage. If any stage shows an issue, the flag is toggled back to `off`, which is the configuration equivalent of a rollback. The feature flag protocol is faster than the deployment protocol, because the flag toggle is instant, while the deployment rollback requires a redeployment.

The emergency off is the feature flag's safety net. If the feature causes a SEV1 incident, the flag is toggled to `off` immediately, without the canary or half stages. The emergency off is the configuration equivalent of an emergency rollback, and it is the fastest mitigation available for a feature that is causing an incident.

### The Change Advisory Board

The change advisory board is the team that reviews changes before they are deployed to production. The board is not a bureaucratic committee; it is a lightweight review that catches the changes that are too risky for the standard deployment protocol. The board reviews changes that meet one or more of the following criteria: the change affects more than 30 percent of the codebase, the change modifies a security-relevant component, the change modifies a data migration, or the change is deployed during a high-traffic period.

| Criterion | Board review | Standard protocol |
|----------|--------------|-------------------|
| Affects more than 30 percent of codebase | Yes | No |
| Modifies security-relevant component | Yes | No |
| Modifies data migration | Yes | No |
| Deployed during high-traffic period | Yes | No |
| All other changes | No | Yes |

The board's review is not a veto. The board reviews the change proposal, the impact assessment, and the rollback plan, and it either approves the change, requests modifications, or rejects the change. The rejection is rare, because the board's role is to ensure the change is safe, not to prevent changes. A change that the board rejects is a change that the board has determined is too risky for the current conditions, and the team must either modify the change or wait for better conditions.

The change advisory board's value is not in the changes it approves but in the changes it catches. A change that the board reviews and modifies is a change that the standard protocol would have deployed without review, and the modification may be the difference between a safe deployment and an incident. The board is the team's safety net for the changes that are too complex or too risky for the standard protocol.

### The Operational Maturity Model

The operational maturity model is the framework for assessing the team's operational readiness. The model has five levels, from ad hoc to optimized. Each level describes the team's operational practices, and the level determines the team's ability to operate the system safely.

| Level | Name | Practices | Risk |
|-------|------|-----------|------|
| 1 | Ad hoc | No runbooks, no monitoring, no on-call | High |
| 2 | Reactive | Runbooks for common alerts, basic monitoring, on-call rotation | Moderate |
| 3 | Proactive | Runbooks for all alerts, comprehensive monitoring, tuned alerts | Low |
| 4 | Managed | Automated remediation, capacity planning, drift detection | Very low |
| 5 | Optimimized | Predictive remediation, self-healing, continuous improvement | Minimal |

The model is not a judgment; it is a tool for self-assessment. The team uses the model to identify their current level and the practices that would move them to the next level. The movement is not mandatory; a team at level 2 may be sufficient for a system with low operational complexity. A team at level 1 is not sufficient for any production system, because the absence of runbooks and monitoring means that the first incident will be unmanaged.

The model's value is in the practices it identifies. A team that wants to move from level 2 to level 3 needs to add runbooks for all alerts, comprehensive monitoring, and tuned alerts. The practices are specific, actionable, and measurable. The team can assess their progress by counting the alerts with runbooks, the metrics that are monitored, and the false positive rate of the alerts.

### The Capacity Planning Cycle

Capacity planning is the process of forecasting the system's resource needs and provisioning the resources before they are needed. The process is not a one-time activity; it is a cycle that runs monthly, quarterly, and annually. The cycle ensures that the system has the resources it needs to handle its traffic, and that the resources are provisioned before the traffic arrives.

The capacity planning cycle has four steps. First, the team forecasts the traffic growth, based on the historical trend and the business forecast. Second, the team translates the traffic forecast into resource requirements: CPU, memory, disk, network, and LLM tokens. Third, the team compares the resource requirements to the current capacity and identifies the gap. Fourth, the team provisions the additional capacity to close the gap.

| Step | Input | Output | Frequency |
|------|-------|--------|-----------|
| Forecast | Historical traffic, business forecast | Traffic forecast | Monthly |
| Translate | Traffic forecast, resource model | Resource requirements | Monthly |
| Compare | Resource requirements, current capacity | Capacity gap | Monthly |
| Provision | Capacity gap, provisioning lead time | Additional capacity | Quarterly |

The provisioning lead time is the time between the provisioning request and the capacity availability. The lead time is the reason the cycle runs monthly and quarterly: the monthly forecast identifies the gap, and the quarterly provisioning closes it. A gap that is identified in the monthly forecast but not provisioned until the next quarterly cycle is a gap that may cause a capacity incident, because the traffic grows faster than the provisioning.

The LLM token capacity is the capacity dimension that is unique to agent systems. The token capacity is the number of tokens that the system can process per month, and it is limited by the LLM provider's rate limits and the team's budget. The token capacity forecast is based on the traffic forecast and the average token consumption per request, and the provisioning is the negotiation with the LLM provider for higher rate limits or the addition of a secondary provider.

## The Operational Dashboard

The operational dashboard is the visual display that the on-call engineer uses to monitor the system's health. The dashboard is not a collection of all metrics; it is a curated set of metrics that answer the question: is the system healthy? The dashboard's design determines the on-call engineer's ability to detect and diagnose issues.

The dashboard has three levels. The first level is the summary: a single screen that shows the system's overall health, with green, yellow, and red indicators for each dimension. The second level is the detail: a drill-down from the summary to the specific metrics that underlie each indicator. The third level is the diagnostic: a drill-down from the detail to the logs, traces, and events that explain the metric's value.

| Level | Content | Audience | Update frequency |
|-------|---------|----------|-----------------|
| Summary | Health indicators, top alerts, traffic | All stakeholders | 1 minute |
| Detail | Metrics by dimension, time series | On-call engineer | 30 seconds |
| Diagnostic | Logs, traces, events, queries | On-call engineer, engineering | Real-time |

The summary level is the level that the executive sponsor and the product owner look at. It answers the question: is the system up? The answer is a single indicator per dimension: green (healthy), yellow (degraded), red (down). The indicator is derived from the underlying metrics, and the derivation is transparent: the indicator is green if the error rate is under 1 percent and the latency is under budget, yellow if either is above threshold, and red if the error rate is above 5 percent or the system is unreachable.

The detail level is the level that the on-call engineer uses for diagnosis. It shows the time series of the key metrics: error rate, latency, throughput, resource usage. The time series shows the trend, which is the most important diagnostic signal. A metric that is stable and then spikes is a metric that was triggered by an event. A metric that drifts gradually is a metric that is degraded by a slow process. The trend determines the diagnostic approach: an event triggers a search for the change that caused it, and a drift triggers a search for the process that is causing it.

### The Golden Signals

The golden signals are the four metrics that are sufficient to assess the system's health at a glance. The signals are: latency, traffic, errors, and saturation. The four signals are the minimum set that answers the question: is the system healthy, and if not, where is the problem?

| Signal | Definition | Alert threshold | Dashboard display |
|--------|-----------|----------------|-------------------|
| Latency | Time to process a request | P95 greater than budget | Time series with budget line |
| Traffic | Number of requests per unit time | N/A (context metric) | Time series with forecast |
| Errors | Rate of failed requests | Greater than 1 percent | Time series with threshold line |
| Saturation | Fraction of resource capacity used | Greater than 80 percent | Time series with capacity line |

The latency signal is the most important signal, because it is the signal that the user experiences. A user who waits 30 seconds for a response is a user who is experiencing a problem, even if the error rate is zero. The latency signal should be measured at the P95 and P99, not the average, because the average hides the tail behavior that the user experiences.

The saturation signal is the signal that predicts future issues. A system that is at 80 percent saturation is a system that is one traffic spike away from a capacity issue. The saturation signal should be monitored for each resource: CPU, memory, disk, network, and connection pool. A resource that is saturated is a resource that is the bottleneck, and the bottleneck is the resource that limits the system's throughput.

## The Operational Cadence

The operational cadence is the set of recurring activities that keep the system running. The cadence is not a project plan; it is a routine that the on-call team follows. The cadence ensures that the system's health is monitored continuously, its capacity is planned proactively, and its incidents are reviewed systematically.

| Activity | Frequency | Duration | Owner |
|----------|-----------|----------|-------|
| Health check | Hourly (automated) | 1 minute | Monitoring system |
| Alert review | Daily | 15 minutes | On-call engineer |
| Standup | Daily | 15 minutes | On-call + engineering |
| Capacity review | Weekly | 30 minutes | Operations lead |
| Incident review | Per incident | 1 hour | Engineering lead |
| Post-incident review | Per incident | 1-2 hours | Engineering lead |
| Security review | Monthly | 2 hours | Security reviewer |
| Operational maturity assessment | Quarterly | 2 hours | Engineering lead |

The daily alert review is the activity that prevents alert fatigue. The on-call engineer reviews every alert that fired in the previous 24 hours, classifies it as actionable or non-actionable, and tunes the thresholds of the non-actionable alerts. The review takes 15 minutes and saves hours of unnecessary alert response over the week.

The weekly capacity review is the activity that prevents capacity incidents. The operations lead reviews the system's resource usage trend, compares it to the forecast, and identifies any gap between the actual usage and the provisioned capacity. The review takes 30 minutes and ensures that the system has the resources it needs to handle its traffic.

The monthly security review is the activity that prevents security drift. The security reviewer reviews the system's security posture, the dependency audit, the access control matrix, and the threat model. The review takes 2 hours and ensures that the system's security does not degrade over time, as new dependencies are added, new access patterns are introduced, and new threats emerge.

### The Quarterly Operational Maturity Assessment

The quarterly operational maturity assessment is the activity that measures the team's operational readiness against the maturity model. The assessment is a self-evaluation: the team reviews their practices against the model's levels and identifies their current level and the practices that would move them to the next level. The assessment is not a judgment; it is a planning tool that guides the team's operational improvement.

The assessment has four steps. First, the team reviews the model's levels and identifies the level that best describes their current practices. Second, the team identifies the practices that are missing from their current level but present in the next level. Third, the team prioritizes the missing practices by impact and effort. Fourth, the team commits to implementing the top two or three practices in the next quarter.

The assessment's value is not in the level it assigns but in the practices it identifies. A team that identifies their level as 2 and commits to implementing runbooks for all alerts and comprehensive monitoring is a team that is improving their operational readiness. A team that does not perform the assessment is a team whose operational readiness is unknown, and the unknown readiness is the most dangerous state, because the team does not know whether they can handle the next incident.

## The Long-Term Operational Discipline

The long-term operational discipline is the set of practices that the team maintains over the system's lifetime, not just during the initial deployment. The discipline is what distinguishes a system that is operable for years from a system that is operable for months. The practices are not new; they are the practices that have been described throughout this chapter, applied consistently over time.

The discipline has three components. The first is the maintenance discipline: the team maintains the runbooks, the alerts, the dashboards, and the monitoring as the system evolves. The second is the review discipline: the team reviews the incidents, the capacity, the security, and the maturity regularly. The third is the improvement discipline: the team identifies the practices that need improvement and commits to improving them.

The maintenance discipline is the most challenging, because it is the discipline that is most easily skipped. The runbooks are written during the initial deployment, and they are not updated as the system evolves. The alerts are tuned during the initial deployment, and they are not re-tuned as the traffic patterns change. The dashboards are designed during the initial deployment, and they are not updated as the system's components change. The maintenance discipline is the practice of keeping these artifacts current, and it requires dedicated time that is not allocated to feature development.

The review discipline is the discipline that catches the maintenance gaps. The alert review catches the alerts that are not tuned. The capacity review catches the capacity that is not provisioned. The security review catches the security that has drifted. The maturity assessment catches the practices that have lapsed. The review discipline is the team's feedback loop, and without it, the maintenance discipline degrades.

The improvement discipline is the discipline that raises the team's operational maturity over time. The team identifies the practices that need improvement, commits to implementing them, and tracks their implementation. The improvement discipline is the practice that moves the team from level 2 to level 3 and from level 3 to level 4, and each level reduces the risk of operational incidents.

The three disciplines are interdependent. The maintenance discipline keeps the artifacts current. The review discipline catches the maintenance gaps. The improvement discipline raises the practices that the maintenance and review disciplines operate. A team that practices all three disciplines is a team that can operate the system for years, through traffic growth, model updates, provider changes, and team turnover. A team that practices none is a team that will experience a major incident within months, and the incident will be the team's introduction to the discipline they should have been practicing all along.

KEY: Chapter summary. Operating a production agent system after launch requires the stabilization protocol for the first 72 hours, the operational checklists and runbooks for routine and exceptional activities, the monitoring and alerting pipeline for detection, the incident response protocol for agent-specific failure patterns, the drift detection and quality monitoring for sustained quality, the post-incident review for learning, and the safe change protocol for evolution -- all sustained by the long-term operational discipline of maintenance, review, and improvement.

## GLOSSARY

GLOSSARY: Critical path | The longest chain of hard dependencies in a dependency graph, determining the project's minimum duration.

GLOSSARY: Capability map | A list of 15 to 40 discrete, testable, schedulable capabilities derived from the system architecture, each with a measurable acceptance criterion and a dependency list.

GLOSSARY: Binary gate | A checkpoint that produces exactly one of two outcomes, pass or fail, with no partial credit, used to verify production readiness at milestone boundaries.

GLOSSARY: Quality floor | The minimum acceptable quality for a given task, measured by a test set and rubric, below which the agent's output is not useful.

GLOSSARY: Latency budget | The maximum acceptable latency for a given interaction, allocated across the system's components, with each component's allocation being the optimization target.

GLOSSARY: Risk gate | A checkpoint that prevents a system from proceeding to the next phase until its readiness is verified, with position, criteria, verification, authority, and escalation.

GLOSSARY: Fail-closed | A failure mode in which the system stops when a failure is detected, preventing any action that might be unsafe.

GLOSSARY: Fail-open | A failure mode in which the system continues with a degraded mode when a failure is detected, preserving availability at the cost of safety.

GLOSSARY: Drift | The gradual degradation of a system's behavior over time, including model quality drift and operational drift, detected by statistical monitoring and canary testing.

GLOSSARY: Canary test set | A small set of 10 to 20 inputs run through the system periodically to detect quality drift before it affects a significant number of users.

GLOSSARY: Stabilization period | The first 72 hours after a production deployment, divided into deployment, soak, and stabilization phases, during which the team monitors for deployment and endurance issues.

GLOSSARY: Sandwich integration | An integration strategy that starts with middle-level capabilities and integrates both upward and downward, balancing foundation testing and stakeholder visibility.

GLOSSARY: Slack | The amount of time a capability can be delayed without delaying the project's completion date, computed as the difference between earliest and latest start times.

GLOSSARY: Rationale carrier | A field on every roadmap entry that records the capability, dependency, and risk that determine the entry's position, enabling renegotiation when milestones slip.

GLOSSARY: Approval gate | A security boundary that requires human approval before an agent executes a tool with real-world consequences, preventing irreversible or high-impact actions without consent.

GLOSSARY: Feature flag | A runtime toggle that enables or disables a feature without redeployment, allowing safe deployment, traffic ramping, and emergency rollback.

GLOSSARY: Post-incident review | A root cause analysis conducted after every SEV1 and SEV2 incident, with a timeline, root cause, contributing factors, and action items.

GLOSSARY: Operational maturity model | A five-level framework for assessing the team's operational readiness, from ad hoc to optimized, used for self-assessment and improvement planning.

GLOSSARY: Golden signals | The four metrics sufficient to assess system health at a glance: latency, traffic, errors, and saturation.

GLOSSARY: Traffic ramping | The gradual increase of production traffic to a new deployment, from 10 percent to 50 percent to 100 percent, with monitoring at each stage.

## REFERENCES

1. Amin Azimi, Aegis Agent: A local-first FastAPI cognitive-twin for one senior operator. https://github.com/aminazimi42-coder/aegis-agent

2. Gene Kim, Kevin Behr, George Spafford, The Phoenix Project: A Novel about IT, DevOps, and Helping Your Business Win.

3. Gene Kim, Patrick Debois, John Willis, The DevOps Handbook: How to World-Class Reliability, Velocity, and Impact.

4. Charity Majors, Liz Fong-Jones, George Miranda, Observability Engineering: Achieving Production Confidence and Reliability.

5. SRE Team, Site Reliability Engineering: How Google Runs Production Systems.

6. John Allspaw, The Post-Incident Review: A Method for Learning from Incidents.

7. Tom DeMarco, Slack: Getting Past Burnout, Busywork, and the Myth of Total Efficiency.

8. Eliyahu Goldratt, The Critical Path: A Process for Ongoing Improvement.

9. Nancy Leveson, Engineering a Safer World: Systems Thinking Applied to Safety.

10. Richard Cook, How Complex Systems Fail.


## The Architecture Review Board as a Gate

The architecture review board is a checkpoint that verifies the architecture's coherence before the roadmap is finalized. The board is not a bureaucracy; it is a structured review that catches architectural inconsistencies before they become roadmap inconsistencies. The board consists of the architect, the engineering lead, the security reviewer, and one external reviewer who was not involved in the architecture's design.

The board reviews three artifacts. The first is the architecture document: the component diagram, the data flow diagram, the quality attributes, and the constraints. The second is the capability map: the list of capabilities, their acceptance criteria, and their dependencies. The third is the dependency graph: the capabilities and their hard, soft, and external dependencies. The board's review checks that the three artifacts are consistent: every component in the architecture has capabilities, every capability has an acceptance criterion, and every dependency is reflected in the graph.

| Artifact | Reviewer | Check | Failure effect |
|----------|----------|-------|----------------|
| Architecture document | External reviewer | Completeness, consistency | Architecture gaps become roadmap gaps |
| Capability map | Engineering lead | Coverage, granularity | Missing capabilities become missing milestones |
| Dependency graph | Architect | Correctness, completeness | Missing dependencies become hidden dependencies |
| Security design | Security reviewer | Threat model, boundaries | Security gaps become production risks |

The external reviewer's role is the most valuable, because the external reviewer has no investment in the architecture's design and can challenge assumptions that the design team accepts uncritically. The external reviewer asks the questions that the design team cannot ask, because the design team's assumptions are invisible to them. The external reviewer's questions are the architecture review board's primary output, and the answers are the architecture's primary improvement.

### The Architecture Review Output

The architecture review produces three outputs. The first is the review report: a document that lists the findings, the recommendations, and the follow-up actions. The second is the updated architecture: the architecture document, modified to address the findings. The third is the updated roadmap: the capability map and dependency graph, modified to reflect the updated architecture.

The review report is the artifact that the team consults throughout the project. It is not a one-time document; it is a living record that is updated as the architecture evolves. Every architecture change triggers a review report update, and the update is recorded in the change log. The review report's value is not in the findings it records but in the accountability it creates: a finding that is not addressed is a finding that will reappear in the next review, and the reappearing finding is a sign that the team is not addressing the architecture's issues.

| Output | Content | Owner | Update trigger |
|--------|---------|-------|----------------|
| Review report | Findings, recommendations, follow-up | External reviewer | Per review |
| Updated architecture | Architecture document | Architect | Per finding |
| Updated roadmap | Capability map, dependency graph | Engineering lead | Per architecture change |

The updated roadmap is the output that connects the architecture review to the implementation roadmap. Every architecture change may change the capability map, the dependency graph, or the milestone plan. The change is not automatic; it is a manual update that the engineering lead makes after the architecture is updated. The manual update is the team's opportunity to verify that the architecture change does not introduce new hidden dependencies or new cross-cutting gaps.

## The Handoff Protocol: From Design to Engineering

The handoff protocol is the procedure for transferring the architecture and roadmap from the design team to the engineering team. The handoff is not a document transfer; it is a knowledge transfer that ensures the engineering team understands the architecture's rationale, the roadmap's dependencies, and the milestone's gate criteria. A handoff that is a document transfer is a handoff that loses the rationale, and the lost rationale is the cause of the most expensive engineering mistakes.

The handoff has three components. The first is the document handoff: the architecture document, the capability map, the dependency graph, and the milestone plan are transferred to the engineering team. The second is the knowledge transfer: the design team walks the engineering team through the architecture, explaining the rationale for each decision and the alternatives that were considered. The third is the question and answer session: the engineering team asks questions about the architecture and the roadmap, and the design team answers them.

| Component | Duration | Output | Verification |
|-----------|----------|--------|-------------|
| Document handoff | 30 minutes | Documents transferred | Engineering team has access |
| Knowledge transfer | 2-4 hours | Rationale recorded | Engineering team can explain rationale |
| Q&A session | 1-2 hours | Questions answered | No outstanding questions |

The knowledge transfer is the most important component, because it is the component that carries the rationale. The architecture document states the decisions but not the reasoning. The capability map states the capabilities but not the priorities. The dependency graph states the dependencies but not the risks. The knowledge transfer carries the reasoning, the priorities, and the risks, and it is the component that the engineering team needs to execute the roadmap effectively.

The Q&A session is the verification that the knowledge transfer succeeded. If the engineering team has no questions, the knowledge transfer either was perfect or was not understood. A team that has no questions is a team that has not engaged with the material, and the Q&A session's purpose is to force the engagement. A team that has many questions is a team that is engaging, and the questions are the sign that the knowledge transfer is working.

### The Reverse Handoff: From Engineering to Design

The reverse handoff is the procedure for transferring the implementation experience back to the design team. The handoff is not a one-time event; it is a continuous feedback loop that keeps the design team informed of the implementation's realities. The implementation may reveal that the architecture's assumptions were wrong, that the capabilities are not as independent as the dependency graph suggests, or that the milestones are not as separable as the plan suggests.

The reverse handoff has two components. The first is the implementation report: a document that the engineering team writes at each milestone, describing what was built, what was different from the plan, and what was learned. The second is the design review: a meeting where the design team reviews the implementation report and updates the architecture and roadmap based on the findings.

| Component | Frequency | Output | Effect |
|-----------|-----------|--------|--------|
| Implementation report | Per milestone | What was built, differences, lessons | Design team learns from implementation |
| Design review | Per milestone | Updated architecture and roadmap | Architecture evolves with implementation |

The reverse handoff is the mechanism that prevents the architecture from becoming stale. An architecture that is not updated based on the implementation experience is an architecture that diverges from the system, and the divergence is the cause of the most expensive integration failures. The reverse handoff keeps the architecture current, and the current architecture is the architecture that the team can use to guide the remaining work.

## The Estimation Protocol

The estimation protocol is the procedure for estimating the duration of each capability and milestone. The estimation is not a guess; it is a structured judgment that uses the team's experience, the capability's complexity, and the dependency's uncertainty to produce a duration estimate with a confidence range.

The estimation has three methods. The first is the analogy method: the team estimates the duration based on similar capabilities that have been built before. The second is the decomposition method: the team decomposes the capability into smaller tasks, estimates each task, and sums the estimates. The third is the expert judgment method: the team's most experienced engineer estimates the duration based on their expertise.

| Method | When to use | Accuracy | Cost |
|--------|------------|----------|------|
| Analogy | Similar work exists | High if analogy is good | Low |
| Decomposition | Capability is complex | Moderate (sum of errors) | Moderate |
| Expert judgment | No analogy, cannot decompose | Variable (depends on expert) | Low |

The analogy method is the most accurate when a good analogy exists, because it uses the team's actual experience rather than their estimate. The analogy should be a capability that the team has built before, with similar complexity, similar dependencies, and similar technology. An analogy that is too loose (a web frontend analogy for a data pipeline) produces an estimate that is too optimistic or too pessimistic.

The decomposition method is the most accurate for complex capabilities, because it breaks the complexity into manageable pieces. The decomposition's accuracy depends on the task granularity: tasks that are too large have high estimation error, and tasks that are too small have high overhead. The right granularity is 1 to 3 days per task, which is the granularity at which the team can estimate with confidence.

The expert judgment method is the fallback when no analogy exists and the capability cannot be decomposed. The method's accuracy depends on the expert's experience and their calibration. An expert who has built similar systems is more accurate than an expert who has not. An expert who is calibrated (their past estimates are close to actual durations) is more accurate than an expert who is not.

### The Confidence Range

Every estimate should have a confidence range, not a single number. A single number is a false precision that implies more certainty than the team has. A confidence range is an honest statement about the estimate's uncertainty, and it is the input to the risk budget calculation.

The confidence range has three points: the optimistic estimate, the most likely estimate, and the pessimistic estimate. The optimistic estimate is the duration if everything goes well. The most likely estimate is the duration if the typical challenges are encountered. The pessimistic estimate is the duration if the major risks materialize.

| Estimate | Definition | Use |
|----------|-----------|-----|
| Optimistic | Everything goes well | Lower bound of risk budget |
| Most likely | Typical challenges | Target date |
| Pessimistic | Major risks materialize | Latest acceptable date |

The three-point estimate is the input to the PERT formula, which computes the expected duration as `(optimistic + 4 * most likely + pessimistic) / 6`. The PERT formula weights the most likely estimate more heavily than the optimistic and pessimistic, reflecting the assumption that the most likely outcome is more probable than the extremes. The PERT formula's output is the expected duration, which is the duration that the team uses for the target date.

The pessimistic estimate is the latest acceptable date, and the gap between the most likely and the pessimistic is the risk budget. The risk budget is the schedule's tolerance for the major risks, and it is the time that the team can absorb if the risks materialize. A risk budget of zero (most likely equals pessimistic) means that any risk materialization delays the project, and the team should either increase the pessimistic estimate or mitigate the risks to reduce their probability.

## The Team Capacity Model

The team capacity model is the procedure for translating the team's available hours into schedulable capacity. The model accounts for the team's size, the team's availability, and the team's velocity, and it produces the capacity that the roadmap uses to schedule capabilities.

The team's available hours are not the team's total hours. The available hours are the total hours minus the non-engineering time: meetings, code reviews, on-call, training, and administrative tasks. The non-engineering time is typically 20 to 40 percent of the total hours, depending on the team's structure and the project's phase.

| Deduction | Percentage | Description |
|-----------|-----------|-------------|
| Meetings | 10-15 percent | Standups, planning, reviews |
| Code review | 5-10 percent | Reviewing others' pull requests |
| On-call | 5-10 percent | Production support, incident response |
| Training | 2-5 percent | New technology, compliance training |
| Administrative | 3-5 percent | Reporting, HR, expense |
| Total deduction | 25-40 percent | Sum of all non-engineering time |

The team's velocity is the team's throughput: the amount of work that the team completes per unit time. The velocity is measured in story points, hours, or capabilities, and it is derived from the team's historical performance. A team that has completed 10 capabilities in 4 weeks has a velocity of 2.5 capabilities per week, and the roadmap uses this velocity to schedule future capabilities.

The velocity is not constant. It varies with the team's composition, the project's phase, and the external interruptions. A team that is in the implementation phase has a higher velocity than a team that is in the integration phase, because the integration phase involves more debugging and rework. A team that is disrupted by on-call incidents has a lower velocity than a team that is not, because the incidents consume engineering time.

### The Capacity Calculation

The capacity calculation is the procedure for translating the team's available hours into the roadmap's schedulable capacity. The calculation has four steps. First, the team's total hours are computed: team size times hours per engineer per week times weeks in the milestone. Second, the non-engineering time is deducted: total hours times the deduction percentage. Third, the available hours are computed: total hours minus non-engineering time. Fourth, the schedulable capacity is computed: available hours divided by the average hours per capability.

| Step | Input | Output | Example |
|------|-------|--------|---------|
| Total hours | Team size, hours/week, weeks | Total hours | 4 engineers * 40 hours * 2 weeks = 320 hours |
| Deduction | Total hours, deduction percentage | Non-engineering hours | 320 * 0.30 = 96 hours |
| Available | Total, non-engineering | Available hours | 320 - 96 = 224 hours |
| Capacity | Available, hours/capability | Schedulable capabilities | 224 / 40 = 5.6 capabilities |

The capacity calculation is not a commitment; it is a planning input. The roadmap uses the capacity to schedule capabilities, but the actual capacity may be different due to unexpected interruptions, scope changes, or velocity variations. The capacity calculation is the team's best estimate of what they can accomplish, and the roadmap should be adjusted if the actual capacity diverges from the estimate.

## The Stakeholder Negotiation Protocol

The stakeholder negotiation protocol is the procedure for resolving conflicts between stakeholders when their priorities diverge. The protocol is not a voting mechanism; it is a structured negotiation that uses the roadmap's rationale to find a resolution that all stakeholders can accept.

The negotiation has four steps. First, the stakeholders state their priorities and the rationale for their priorities. Second, the team identifies the conflicts: the capabilities that are prioritized by one stakeholder and deprioritized by another. Third, the team evaluates the conflicts against the roadmap's dependencies and risks. Fourth, the team proposes a resolution that addresses the highest-priority conflicts while respecting the dependency graph and the risk budget.

| Step | Input | Output | Duration |
|------|-------|--------|----------|
| State priorities | Stakeholder concerns | Priority list | 30 minutes |
| Identify conflicts | Priority list | Conflict list | 15 minutes |
| Evaluate | Conflict list, dependency graph | Conflict assessment | 30 minutes |
| Resolve | Assessment, risk budget | Resolution proposal | 30 minutes |

The resolution proposal is not a final decision; it is a starting point for the negotiation. The stakeholders review the proposal, challenge the assessment, and either accept the resolution or propose an alternative. The negotiation continues until a resolution is reached or the conflict is escalated to the executive sponsor.

The escalation is the protocol's safety valve. A conflict that cannot be resolved through negotiation is escalated to the executive sponsor, who makes the decision. The escalation is not a failure; it is the procedure for resolving conflicts that the team cannot resolve, and the executive sponsor's authority is the mechanism that prevents the conflict from blocking the project.

### The Priority Matrix

The priority matrix is the tool that structures the stakeholder negotiation. The matrix maps each capability to two dimensions: business value and technical risk. The business value is the stakeholder's assessment of the capability's contribution to the business goals. The technical risk is the engineering team's assessment of the capability's implementation risk.

| Priority quadrant | Business value | Technical risk | Sequencing |
|-------------------|---------------|----------------|------------|
| Quick wins | High | Low | Schedule first |
| Strategic bets | High | High | Schedule early, mitigate risk |
| Fill-ins | Low | Low | Schedule when capacity available |
| Time sinks | Low | High | Defer or descope |

The priority matrix is the input to the sequencing heuristics. The quick wins quadrant contains the capabilities that are high value and low risk, and they should be scheduled first because they deliver value quickly and cheaply. The strategic bets quadrant contains the capabilities that are high value and high risk, and they should be scheduled early because they require the most time for risk mitigation. The fill-ins quadrant contains the capabilities that are low value and low risk, and they should be scheduled when the team has available capacity between the higher-priority capabilities. The time sinks quadrant contains the capabilities that are low value and high risk, and they should be deferred or descoped because they consume resources without delivering proportional value.

The matrix is not a commitment; it is a negotiation tool. The stakeholders negotiate the placement of each capability in the matrix, and the negotiation is the process that aligns the stakeholders on the priorities. A capability that is placed in the quick wins quadrant by one stakeholder and the time sinks quadrant by another is a capability that the stakeholders need to discuss, and the discussion is the negotiation that the matrix facilitates.

## The Architecture Decision Record

The architecture decision record is the document that records each architectural decision and its rationale. The record is not a design document; it is a decision log that captures the decision, the alternatives, the rationale, and the status. The record is the team's institutional memory, and it is the artifact that future team members consult to understand why the system is the way it is.

The architecture decision record has seven fields. The first is the ID: a unique identifier for the decision. The second is the title: a short description of the decision. The third is the date: when the decision was made. The fourth is the status: active, superseded, or reversed. The fifth is the context: the conditions that led to the decision. The sixth is the decision: the choice that was made. The seventh is the consequences: the implications of the decision.

| Field | Content | Example |
|-------|---------|---------|
| ID | Unique identifier | ADR-007 |
| Title | Short description | Use SQLite for conversation context |
| Date | When decided | November 2026 |
| Status | Active, superseded, reversed | Active |
| Context | Conditions leading to decision | Single-user, local-first, offline operation |
| Decision | The choice made | Use SQLite with WAL mode |
| Consequences | Implications | No concurrent write support; single-process |

The architecture decision record's value is in its consequences field. The consequences field records the implications of the decision, including the limitations that the decision imposes. A decision to use SQLite for conversation context has the consequence that concurrent writes are not supported, which limits the system's ability to handle concurrent users. The consequence is not a problem; it is a constraint that the team has accepted, and the record is the team's acknowledgment of the constraint.

The status field is the field that keeps the record current. A decision that is superseded is not deleted; it is marked as superseded, with a reference to the superseding decision. The supersession chain is the record of how the architecture evolved, and it is the artifact that the team consults to understand the evolution. A decision that is reversed is marked as reversed, with a reference to the reversing decision and the rationale for the reversal.

## The Trade-off Reversal Protocol

The trade-off reversal protocol is the procedure for reversing a trade-off decision when the conditions that justified the decision change. The protocol is not a casual reconsideration; it is a structured process that verifies that the reversal is justified, assesses the reversal's impact, and records the reversal in the decision log.

The reversal protocol has four steps. First, the team identifies the condition change: what changed that makes the original decision no longer appropriate. Second, the team assesses the reversal's impact: what capabilities, milestones, and dependencies are affected by the reversal. Third, the team evaluates the alternatives: are there other options besides reversal that address the condition change. Fourth, the team records the reversal: the decision log entry, the rationale, and the follow-up actions.

| Step | Input | Output | Duration |
|------|-------|--------|----------|
| Identify change | Condition monitoring | Condition change report | 30 minutes |
| Assess impact | Change report, dependency graph | Impact assessment | 1-2 hours |
| Evaluate alternatives | Impact assessment | Alternative assessment | 1 hour |
| Record reversal | Assessment, decision log | Decision log entry | 30 minutes |

The reversal protocol's value is not in the reversals it produces but in the reversals it prevents. A team that has a reversal protocol uses it rarely, because the protocol makes every reversal visible and accountable. A team that does not have a reversal protocol reverses decisions silently, because there is no procedure for making the reversal visible. The silent reversal is the failure mode that the protocol prevents, because a silent reversal is a reversal that the team cannot learn from.

### The Condition Monitoring for Reversal

The condition monitoring is the process of tracking the conditions that justify each trade-off decision. The monitoring is not a continuous activity; it is a periodic review that checks whether the conditions have changed. The review is conducted at each milestone, and it covers the decisions that were made at previous milestones.

The condition monitoring has two components. The first is the condition tracker: a list of the conditions that justify each decision, with the current status of each condition. The second is the change detector: the procedure for identifying when a condition has changed, which triggers the reversal protocol.

| Condition | Decision | Current status | Change |
|-----------|---------|---------------|--------|
| Single-user deployment | Use SQLite | Still single-user | No change |
| Offline operation | Echo provider default | Still offline | No change |
| Under 1000 users | No caching layer | Now 1500 users | Changed -- assess reversal |
| Manual approval | Approval gate | Still manual | No change |

The condition monitoring is the team's early warning system for trade-off reversals. A condition that has changed is a condition that may require a reversal, and the monitoring is the process that identifies the change before it becomes a problem. A condition that is not monitored is a condition that changes silently, and the silent change is the condition that causes the most expensive reversals, because the team discovers the change only when the system fails.


## The Dependency Injection Pattern for Agent Systems

The dependency injection pattern is the architectural decision that determines how capabilities access their dependencies. The pattern is not a general-purpose design pattern; it is a specific decision for agent systems that affects testability, configurability, and deployment flexibility. The pattern has three variants: constructor injection, setter injection, and service locator.

Constructor injection provides dependencies as constructor parameters. The advantage is that the dependency is explicit and immutable: the capability cannot be created without its dependencies, and the dependencies cannot be changed after creation. The disadvantage is that the constructor signature grows with each dependency, which makes the capability harder to instantiate in tests and in configurations that do not need all dependencies.

| Pattern | Advantage | Disadvantage | Use when |
|---------|-----------|-------------|-----------|
| Constructor injection | Explicit, immutable | Verbose constructors | Production code, most capabilities |
| Setter injection | Flexible, testable | Mutable, implicit | Optional dependencies, test doubles |
| Service locator | Simple, dynamic | Implicit, hard to trace | Avoid in production code |

The service locator pattern is the anti-pattern for agent systems, because it makes dependencies implicit and hard to trace. A capability that uses a service locator does not declare its dependencies; it fetches them from a global registry at runtime. The implicit dependency is invisible to the dependency graph, which means the graph does not capture the relationship and the schedule does not account for it. The service locator pattern is the source of the most insidious hidden dependencies.

The constructor injection pattern is the recommended pattern for agent systems, because it makes every dependency explicit and immutable. The explicit dependency is visible in the constructor signature, which is visible to the dependency graph. The immutable dependency is fixed at construction time, which means the capability's behavior is deterministic and testable. The testability is the pattern's primary value: a capability with constructor-injected dependencies can be tested with mock dependencies, and the test is deterministic because the mocks are fixed at construction time.

### The Testability Advantage

The testability advantage of constructor injection is the advantage that most directly affects the roadmap. A capability that is testable with mock dependencies can be tested before its dependencies are complete, which means the capability can be scheduled independently of its dependencies. A capability that is not testable with mock dependencies must wait for its dependencies to be complete, which means the capability is serialized with its dependencies and the critical path is longer.

The testability advantage is the connection between the architectural decision and the schedule. A team that chooses constructor injection has shorter critical paths, because capabilities can be tested independently. A team that chooses the service locator has longer critical paths, because capabilities must wait for their dependencies. The architectural decision is a scheduling decision, and the team should make it with the schedule in mind.

## The Interface Stability Principle

The interface stability principle is the principle that interfaces between capabilities should be stable before the capabilities are built. The principle is the foundation of the sandwich integration strategy, because the sandwich strategy integrates capabilities through their interfaces, and unstable interfaces produce integration failures.

The interface stability is achieved by the interface-first development approach. In this approach, the interface is defined before the implementation, and the interface is reviewed and agreed upon by the teams that depend on it. The interface definition includes the data format, the API signature, the error handling, and the test cases. The interface is stable when the definition is reviewed and agreed upon, and the implementation is built to comply with the stable interface.

| Phase | Activity | Output | Gate |
|-------|----------|--------|------|
| Interface definition | Define data format, API, errors, tests | Interface specification | Interface review |
| Implementation | Build to specification | Capability implementation | Implementation gate |
| Integration | Connect through interface | Integrated system | Integration gate |

The interface-first development approach's advantage is that the integration is deterministic, because the interface is stable and the implementations comply with it. The integration test verifies compliance, and the test is a binary check: the implementation either complies or does not. A non-compliant implementation is a bug that is caught at the integration gate, not a design change that requires renegotiation.

The interface-first development approach's cost is the upfront design effort: the interface must be defined and reviewed before any implementation begins. The cost is higher than the build-first approach, where the interface is defined during implementation. The build-first approach's cost is higher integration effort, because the interface is unstable and the integration requires renegotiation. The interface-first approach trades upfront design effort for integration effort, and the trade-off is favorable for most agent systems, because the integration effort is more expensive than the design effort.

### The Interface Contract

The interface contract is the specification of the interface between two capabilities. The contract has four components: the data format, the API signature, the error handling, and the test cases. The data format is the structure of the data that passes through the interface. The API signature is the set of operations that the interface provides. The error handling is the set of errors that the interface can produce and the procedure for handling them. The test cases are the set of tests that verify the interface's compliance.

| Component | Content | Verification |
|-----------|---------|-------------|
| Data format | Schema, types, constraints | Schema validation test |
| API signature | Operations, parameters, return types | API compliance test |
| Error handling | Error codes, messages, recovery | Error handling test |
| Test cases | Input-output pairs, edge cases | Test suite |

The interface contract is the artifact that the two teams agree upon, and the contract is the reference for the integration. A disagreement about the interface is a disagreement about the contract, and the resolution is to update the contract. A contract that is not agreed upon is a contract that will cause integration failures, because the two teams have different expectations.

The test cases component is the most important component, because it is the component that makes the contract verifiable. A contract without test cases is a contract that cannot be verified, because the teams do not know what to test. A contract with test cases is a contract that can be verified by running the tests, and the test results are the binary gate for the integration.

## The Risk Register as a Living Document

The risk register is the document that tracks the project's risks throughout its lifecycle. The register is not a one-time artifact; it is a living document that is updated as risks are identified, mitigated, and resolved. The register's quality determines the team's ability to anticipate and respond to risks, and a register that is not maintained is a register that does not protect the project.

The risk register has six fields per risk. The first is the ID: a unique identifier. The second is the description: what the risk is. The third is the probability: the likelihood that the risk will materialize. The fourth is the impact: the consequence if the risk materializes. The fifth is the mitigation: the action that reduces the probability or impact. The sixth is the owner: the person responsible for the mitigation.

| Field | Content | Example |
|-------|---------|---------|
| ID | Unique identifier | RISK-012 |
| Description | What the risk is | LLM provider changes API without notice |
| Probability | Low, medium, high | Medium |
| Impact | Low, medium, high | High |
| Mitigation | Reducing action | Implement provider abstraction, add fallback |
| Owner | Responsible person | Backend engineer |

The risk register is reviewed at every milestone, and the review is the procedure that keeps the register current. The review has three activities. First, the team reviews the existing risks: are they still relevant, have their probabilities or impacts changed, have their mitigations been implemented. Second, the team identifies new risks: what risks have emerged since the last review. Third, the team retires resolved risks: what risks have been mitigated and can be removed from the register.

The probability and impact fields are the fields that determine the risk's priority. A risk with high probability and high impact is the highest priority, and its mitigation should be scheduled before the risk materializes. A risk with low probability and low impact is the lowest priority, and its mitigation can be deferred. The priority is not a judgment; it is a calculation: probability times impact, with each field scored on a 1 to 3 scale.

### The Risk Heat Map

The risk heat map is the visual representation of the risk register, with each risk plotted on a grid of probability versus impact. The heat map is the tool that the team uses to prioritize risks, because the visual representation makes the priorities clear in a way that the register's text does not.

| Probability \ Impact | Low (1) | Medium (2) | High (3) |
|----------------------|---------|------------|----------|
| High (3) | 3 - Monitor | 6 - Mitigate | 9 - Critical |
| Medium (2) | 2 - Accept | 4 - Monitor | 6 - Mitigate |
| Low (1) | 1 - Accept | 2 - Accept | 3 - Monitor |

The heat map's quadrants determine the risk response. The `critical` quadrant (9) contains the risks that are high probability and high impact, and they require immediate mitigation. The `mitigate` quadrant (6) contains the risks that are medium or high on one dimension, and they require scheduled mitigation. The `monitor` quadrant (3) contains the risks that are low on one dimension and medium on the other, and they require monitoring but not immediate action. The `accept` quadrant (1-2) contains the risks that are low on both dimensions, and they are accepted without mitigation.

The heat map is not a static document. It is updated at every milestone review, and the update reflects the risks' changing probabilities and impacts. A risk that was `monitor` at the last review may be `mitigate` at the current review, because the probability has increased or the impact has become clearer. The update is the team's opportunity to reassess the risks and adjust the mitigations.

## The Mitigation Strategy Selection

The mitigation strategy selection is the decision of how to respond to each risk. The four strategies are: avoid, mitigate, transfer, and accept. The selection depends on the risk's probability, impact, and the cost of the strategy.

The avoid strategy eliminates the risk by changing the plan to avoid the risk's cause. If the risk is `the LLM provider may change the API`, the avoid strategy is to use a provider that has a stable API guarantee. The avoid strategy is the most effective but also the most expensive, because it requires changing the plan.

The mitigate strategy reduces the risk's probability or impact without eliminating it. If the risk is `the LLM provider may change the API`, the mitigate strategy is to implement a provider abstraction that isolates the API changes. The mitigate strategy is the most common strategy, because it is effective and less expensive than avoidance.

| Strategy | Action | Cost | When to use |
|----------|--------|------|------------|
| Avoid | Change plan to eliminate risk | High | High probability, high impact, avoidable |
| Mitigate | Reduce probability or impact | Medium | Most risks |
| Transfer | Shift risk to another party | Variable | Insurable risks, vendor risks |
| Accept | Accept the risk without action | Zero | Low probability, low impact |

The transfer strategy shifts the risk to another party. If the risk is `the LLM provider may have downtime`, the transfer strategy is to use a provider with an SLA that compensates for downtime. The transfer strategy is appropriate for risks that can be shifted to a party that is better equipped to manage them, but it is not a true elimination, because the compensation does not cover the full impact.

The accept strategy is the strategy for risks that are too low to justify mitigation. The team accepts the risk and does not invest in mitigation, because the mitigation cost exceeds the risk's expected impact. The accept strategy is not a default; it is a deliberate decision that the team documents in the risk register.

## The Schedule Risk Assessment

The schedule risk assessment is the procedure for evaluating the schedule's risk profile. The assessment identifies the milestones that are most likely to slip, the dependencies that are most likely to be delayed, and the risks that are most likely to affect the schedule.

The assessment has three steps. First, the team identifies the schedule's risk points: the milestones with the least slack, the dependencies with the most uncertainty, and the capabilities with the highest implementation risk. Second, the team evaluates each risk point's probability and impact. Third, the team develops a mitigation plan for the high-priority risk points.

| Risk point | Type | Probability | Impact | Mitigation |
|------------|------|-------------|--------|------------|
| Agent orchestrator milestone | Low slack | High | High | Assign best engineers, daily monitoring |
| LLM provider integration | External dependency | Medium | High | Early integration, fallback provider |
| Security review | External dependency | Medium | High | Early submission, pre-review |
| Performance validation | Implementation risk | Medium | Medium | Load test in staging, early benchmark |
| Tool sandbox | Implementation risk | Low | Medium | Use existing framework, allocate extra time |

The schedule risk assessment is the input to the contingency planning. The contingency plan is the team's response to the schedule's risk points, and it is developed before the risk materializes. A contingency plan that is developed before the risk is the team's insurance, and a contingency plan that is developed after the risk is the team's crisis response.

### The Contingency Plan

The contingency plan is the document that describes the team's response to each high-priority schedule risk. The plan has four components: the trigger, the response, the resources, and the communication.

The trigger is the condition that activates the contingency plan. The trigger is specific and measurable, so that the team can detect it without ambiguity. `The agent orchestrator milestone slips by more than 3 days` is a specific trigger. `The milestone is late` is not a specific trigger, because `late` is ambiguous.

The response is the action that the team takes when the trigger fires. The response is specific and assigned, so that the team knows what to do and who does it. `Reassign two engineers from the telemetry pipeline to the agent orchestrator` is a specific response with an assigned owner. `Get more help` is not a specific response.

| Component | Content | Example |
|-----------|---------|---------|
| Trigger | Specific condition | Milestone slips by more than 3 days |
| Response | Specific action | Reassign 2 engineers from telemetry |
| Resources | What is needed | 2 engineers, 1 week |
| Communication | Who is notified | Engineering lead, executive sponsor |

The resources component is the resources that the response requires: engineers, time, budget, or external support. The resources are the cost of the contingency, and the team must verify that the resources are available before the contingency is needed. A contingency plan that requires resources that are not available is a contingency plan that cannot be executed, and it is no better than no plan.

The communication component is the stakeholders who are notified when the contingency is activated. The communication is the procedure for keeping the stakeholders informed, and it is the procedure that prevents the contingency from becoming a surprise. A contingency that is activated without communication is a contingency that the stakeholders discover through the milestone slip, which is the worst way to discover it.

## The Readiness Review Meeting

The readiness review meeting is the meeting at which the gate authority reviews the gate's criteria and declares the gate passed or failed. The meeting is not a discussion; it is a review of the evidence, and the evidence is the gate's verification results.

The meeting has four attendees: the gate authority, the engineering lead, the security reviewer, and the operations lead. The gate authority is the person who declares the gate passed or failed. The engineering lead presents the implementation evidence. The security reviewer presents the security evidence. The operations lead presents the operational evidence.

| Attendee | Role | Evidence presented |
|----------|------|-------------------|
| Gate authority | Decision-maker | Reviews all evidence, declares pass or fail |
| Engineering lead | Implementation | Test results, integration results, performance |
| Security reviewer | Security | Scan results, threat model, penetration test |
| Operations lead | Operations | Runbooks, drill results, alert review |

The meeting's agenda has four items. First, the engineering lead presents the implementation evidence: the test results, the integration results, and the performance results. Second, the security reviewer presents the security evidence: the scan results, the threat model, and the penetration test. Third, the operations lead presents the operational evidence: the runbooks, the drill results, and the alert review. Fourth, the gate authority reviews the evidence and declares the gate passed or failed.

The declaration is the meeting's output, and it is a binary decision. The gate is either passed or failed, and the declaration is recorded in the decision log. A passed gate authorizes the next phase. A failed gate blocks the next phase and triggers the remediation protocol: the team addresses the failed criteria and schedules a new readiness review.

### The Remediation Protocol

The remediation protocol is the procedure for addressing the criteria that failed the readiness review. The protocol has three steps. First, the team identifies the failed criteria and the root cause of each failure. Second, the team develops a remediation plan for each failure, with a specific action, an owner, and a due date. Third, the team schedules a new readiness review to verify the remediation.

The remediation plan is not a commitment to fix everything. It is a prioritized list of the failures that must be addressed before the gate can pass. The prioritization is based on the failure's impact: a security failure is higher priority than a performance failure, because the security failure's impact is higher. The prioritization ensures that the team addresses the most critical failures first, and the gate passes when the critical failures are resolved.

| Failure | Root cause | Remediation | Owner | Due date |
|---------|-----------|-------------|-------|----------|
| High-severity security scan finding | Insecure deserialization | Fix deserialization, add test | Security engineer | 3 days |
| Performance P95 over budget | N+1 query in orchestrator | Fix query, add benchmark | Backend engineer | 2 days |
| Runbook missing for alert A-007 | Runbook not written | Write runbook, test in drill | On-call engineer | 1 day |

The remediation protocol's value is not in the speed of remediation but in the discipline of the re-review. A team that remediates the failures but does not schedule a re-review is a team that assumes the remediation worked, and the assumption is the cause of the most expensive gate failures. The re-review is the verification that the remediation was effective, and the verification is the gate's integrity.

## The Production Deployment Checklist

The production deployment checklist is the comprehensive procedure for deploying the system to production. The checklist is the final gate, and it is the most important checklist in the project, because it is the last opportunity to catch issues before the system is exposed to real users.

1. Verify the readiness review passed (all gate criteria met).

2. Verify the deployment window is approved by the on-call team.

3. Verify the rollback procedure is documented and tested in staging.

4. Verify the monitoring is configured and alerts are active.

5. Verify the on-call team is staffed and trained.

6. Verify the communication plan is ready (stakeholder notification templates).

7. Deploy the new version to the staging environment.

8. Run the full smoke test suite in staging.

9. Review the deployment diff with the engineering lead.

10. Deploy the new version to production.

11. Verify the health check passes in production.

12. Ramp traffic from 10 percent to 50 percent to 100 percent.

13. Monitor error rate, latency, and user complaints for 30 minutes at each stage.

14. If any issue is detected, roll back to the previous version.

15. If no issues are detected, declare the deployment successful.

16. Update the deployment log with the version, date, changes, and outcome.

17. Send the deployment notification to the stakeholder distribution list.

18. Schedule the 72-hour stabilization monitoring.

19. Schedule the post-deployment review for 1 week after deployment.

The production deployment checklist is the synthesis of every protocol, gate, and procedure that has been described throughout this document. Each item is a checkpoint that prevents a specific class of deployment failure, and the checklist is the team's assurance that every checkpoint has been performed. A deployment that follows the checklist is a deployment that is repeatable, verified, and reversible, and these are the properties that distinguish a production deployment from a gamble.

### The Post-Deployment Review

The post-deployment review is the meeting that occurs 1 week after the deployment, and it is the team's opportunity to assess the deployment's outcome and identify any issues that emerged during the stabilization period. The review has three sections: the deployment assessment, the stabilization assessment, and the follow-up actions.

The deployment assessment evaluates the deployment process itself: did the checklist work, were there any issues during the deployment, was the rollback needed. The assessment is the team's feedback on the deployment procedure, and it is the input to the procedure's improvement.

The stabilization assessment evaluates the system's behavior during the 72-hour stabilization period: were there any incidents, were there any alerts, were there any user complaints. The assessment is the team's feedback on the system's production readiness, and it is the input to the system's improvement.

The follow-up actions are the specific, assigned, and dated actions that address the issues identified in the assessment. The actions are tracked in the issue tracker, and their completion is the team's commitment to improving the deployment procedure and the system's production readiness.

| Section | Content | Owner | Output |
|---------|---------|-------|--------|
| Deployment assessment | Did the checklist work, any issues | Engineering lead | Procedure improvements |
| Stabilization assessment | Incidents, alerts, complaints | On-call engineer | System improvements |
| Follow-up actions | Specific, assigned, dated actions | Engineering lead | Issue tracker entries |

The post-deployment review is the team's learning loop, and it is the mechanism that makes each deployment better than the last. A team that does not conduct post-deployment reviews is a team that repeats the same deployment mistakes, because the mistakes are not identified and addressed. A team that conducts post-deployment reviews is a team that learns from each deployment, and the learning is the team's accumulated production expertise.

## The Operational Runbook Catalog

The operational runbook catalog is the complete collection of runbooks for the agent system. The catalog is the on-call team's primary reference, and it is the artifact that the team consults during every incident. The catalog's completeness determines the on-call team's ability to respond to incidents, and an incomplete catalog is a catalog that leaves the on-call team without guidance for the incidents that are not covered.

The catalog is organized by alert type, with one runbook per alert. The catalog is not organized by component, because the on-call engineer responds to alerts, not to components. An alert that fires on the agent orchestrator may be caused by a database issue, a provider issue, or a configuration issue, and the runbook guides the engineer through the diagnosis regardless of the component.

| Alert type | Runbook | Severity | Response time |
|------------|---------|----------|---------------|
| LLM provider unavailable | R-001 | SEV1 | 5 minutes |
| High error rate | R-002 | SEV1 | 5 minutes |
| High latency | R-003 | SEV2 | 15 minutes |
| Memory usage high | R-004 | SEV2 | 15 minutes |
| Disk usage high | R-005 | SEV2 | 15 minutes |
| Tool execution failure | R-006 | SEV3 | 1 hour |
| Model quality degraded | R-007 | SEV2 | 15 minutes |
| Approval gate error | R-008 | SEV2 | 15 minutes |
| State corruption detected | R-009 | SEV1 | 5 minutes |
| Security alert | R-010 | SEV1 | 5 minutes |

The catalog's completeness is verified by the alert-to-runbook mapping: every alert that can fire has a corresponding runbook. The mapping is reviewed at every operational readiness gate, and any alert without a runbook is a gap that must be filled before the gate passes. The mapping is the gate's criterion, and the criterion is the team's assurance that the on-call team has guidance for every alert.

### The Runbook Template

The runbook template is the standard structure for every runbook in the catalog. The template ensures that every runbook has the same sections, in the same order, with the same level of detail. The consistency is what makes the catalog usable, because the on-call engineer knows where to find each section in every runbook.

The template has eight sections: alert description, severity, prerequisites, diagnosis steps, mitigation steps, resolution steps, escalation, and post-resolution. The alert description is a one-sentence summary of the alert. The severity is the alert's severity level. The prerequisites are the tools and access that the engineer needs to respond. The diagnosis steps are the procedure for identifying the cause. The mitigation steps are the procedure for reducing the impact. The resolution steps are the procedure for fixing the cause. The escalation is the procedure for bringing in additional expertise. The post-resolution is the procedure for verifying the fix.

| Section | Content | Length | Example |
|---------|---------|--------|---------|
| Alert description | One-sentence summary | 1 sentence | LLM provider returning 503 errors |
| Severity | SEV1, SEV2, SEV3 | 1 word | SEV1 |
| Prerequisites | Tools, access needed | 3-5 items | SSH access, provider dashboard |
| Diagnosis steps | Identify the cause | 5-10 steps | Check provider status, check error log |
| Mitigation steps | Reduce impact | 3-5 steps | Switch to fallback provider |
| Resolution steps | Fix the cause | 5-10 steps | Contact provider, file support ticket |
| Escalation | Who to contact | 2-3 people | Engineering lead, provider support |
| Post-resolution | Verify the fix | 3-5 steps | Run smoke test, monitor error rate |

The runbook template's value is in its consistency. An on-call engineer who has used one runbook can use any runbook, because the sections are in the same place. The consistency reduces the engineer's cognitive load during an incident, when the cognitive load is already high. The consistency is the template's primary contribution to the on-call team's effectiveness.

## The Capacity Planning Deep Dive

The capacity planning deep dive is the detailed procedure for forecasting the agent system's resource needs over the next quarter. The procedure is not a rough estimate; it is a structured forecast that uses the system's historical data, the business's growth projections, and the system's resource model to produce a capacity plan with confidence ranges.

The procedure has five steps. First, the team collects the historical resource data: the CPU, memory, disk, and network usage over the past 3 months, broken down by component. Second, the team collects the business growth projection: the expected user growth, the expected traffic growth, and the expected feature additions. Third, the team builds the resource model: the relationship between traffic and resource usage, derived from the historical data. Fourth, the team applies the growth projection to the resource model, producing the forecast resource usage. Fifth, the team compares the forecast to the current capacity and identifies the gap.

| Step | Input | Output | Duration |
|------|-------|--------|----------|
| Historical data | Monitoring data, 3 months | Resource usage by component | 2 hours |
| Growth projection | Business forecast | User and traffic growth | 1 hour |
| Resource model | Historical data | Traffic-to-resource ratios | 2 hours |
| Forecast | Model, projection | Forecast resource usage | 1 hour |
| Gap analysis | Forecast, current capacity | Capacity gap | 1 hour |

The resource model is the most important step, because it is the step that translates traffic growth into resource needs. The model is a set of ratios: CPU per request, memory per user, disk per conversation, tokens per invocation. The ratios are derived from the historical data, and they are the team's understanding of how the system's resource usage scales with traffic.

The ratios are not constant. They change as the system evolves, as new features are added, and as the user behavior changes. The team should update the ratios quarterly, using the most recent 3 months of historical data. The update ensures that the forecast reflects the system's current resource characteristics, not its historical characteristics.

### The LLM Token Forecast

The LLM token forecast is the capacity dimension that is unique to agent systems, and it is the dimension that is most often under-forecasted. The token forecast is the projection of the system's monthly token consumption, and it is the input to the budget planning and the provider negotiation.

The token forecast has two components: the request forecast and the token-per-request ratio. The request forecast is the projection of the number of requests per month, derived from the traffic growth projection. The token-per-request ratio is the average number of tokens consumed per request, derived from the historical data. The forecast is the product of the two: requests per month times tokens per request.

| Month | Requests | Tokens per request | Total tokens | Cost at 0.01 per 1K |
|------|----------|-------------------|-------------|---------------------|
| January | 100K | 2,500 | 250M | 2,500 |
| February | 120K | 2,500 | 300M | 3,000 |
| March | 150K | 2,700 | 405M | 4,050 |
| April | 180K | 2,700 | 486M | 4,860 |
| May | 220K | 2,800 | 616M | 6,160 |
| June | 260K | 2,800 | 728M | 7,280 |

The token-per-request ratio increases over time, because the system's prompts become more complex as features are added. The increase is the reason the forecast uses the most recent ratio, not the average ratio. A forecast that uses the average ratio underestimates the future consumption, because the average includes the earlier, simpler prompts that consumed fewer tokens.

The cost column is the budget input, and it is the number that the team takes to the finance team for budget approval. The cost is not just the token cost; it includes the provider's rate, the fallback provider's rate, and the overhead. The total cost is the team's monthly budget for LLM consumption, and the forecast is the team's projection of how the budget will grow.

## The Evolution Planning Cycle

The evolution planning cycle is the procedure for planning the system's evolution over its lifecycle. The cycle is not a one-time roadmap; it is a recurring planning process that adapts the system's direction based on its operational experience, its user feedback, and its business environment.

The cycle has three phases: the feedback collection, the direction setting, and the roadmap update. The feedback collection gathers the signals from the system's operation: incidents, user complaints, performance data, and quality metrics. The direction setting prioritizes the evolution directions: reliability improvements, performance optimizations, new features, and technical debt reduction. The roadmap update translates the priorities into a sequenced plan of changes.

| Phase | Input | Output | Frequency |
|-------|-------|--------|-----------|
| Feedback collection | Incidents, complaints, metrics | Feedback report | Monthly |
| Direction setting | Feedback report, business goals | Direction document | Quarterly |
| Roadmap update | Direction document | Updated roadmap | Quarterly |

The feedback collection is the phase that connects the operational experience to the evolution planning. A team that does not collect feedback is a team that evolves the system based on assumptions, not evidence. The assumptions are the source of the most expensive evolution mistakes, because the team invests in changes that the users do not need and neglects the changes that the users do need.

The direction setting is the phase that connects the business goals to the evolution planning. The business goals are the stakeholder's priorities, and the direction document is the team's translation of the priorities into evolution directions. The translation is not a one-to-one mapping; it is a judgment that balances the business goals with the technical realities, the user needs, and the operational constraints.

The roadmap update is the phase that connects the evolution directions to the implementation plan. The update is not a rewrite; it is an adjustment that adds new capabilities, removes obsolete ones, and re-sequences based on the new priorities. The adjustment preserves the roadmap's structure and rationale, and it records the changes in the change log.

### The Technical Debt Management

The technical debt management is the procedure for managing the system's technical debt: the shortcuts, the workarounds, and the suboptimal designs that accumulate over the system's lifecycle. The debt is not a failure; it is a consequence of the trade-offs that the team makes under schedule pressure. The management is the procedure for paying down the debt before it becomes unmanageable.

The debt management has three components: the debt inventory, the debt assessment, and the debt payment. The debt inventory is the list of the system's technical debts, each with a description, a location, and a cost. The debt assessment is the evaluation of each debt's urgency and the cost of not paying it. The debt payment is the allocation of engineering time to pay down the highest-urgency debts.

| Debt | Location | Urgency | Payment cost | Not-paying cost |
|------|----------|---------|-------------|----------------|
| No integration test for approval gate | approval_gate.py | High | 2 days | Gate failure in production |
| Hardcoded provider URL | llm_provider.py | Medium | 0.5 days | Cannot use fallback provider |
| No retry logic in tool executor | tool_executor.py | High | 1 day | Tool failures cascade to system failures |
| Monolithic orchestrator | orchestrator.py | Low | 5 days | Slow development, hard to test |

The debt payment is allocated at each quarterly evolution planning cycle. The team allocates 15 to 25 percent of their capacity to debt payment, which is the proportion that keeps the debt from growing while allowing new feature development. A team that allocates less than 15 percent is a team whose debt grows faster than they can pay it, and the growing debt is the system's eventual decline. A team that allocates more than 25 percent is a team whose debt has become unmanageable, and the high allocation is the sign that the team is in a debt crisis.

The debt payment is not a luxury. It is a maintenance activity that is as important as feature development, because the debt that is not paid is the debt that eventually blocks feature development. A system with high technical debt is a system where every new feature takes longer to build, because the debt increases the complexity of every change. The debt payment is the team's investment in the system's future development velocity, and the investment pays off in every subsequent feature.

## The Long-Term System Health Metrics

The long-term system health metrics are the set of metrics that the team tracks over the system's lifecycle to assess its health. The metrics are not the operational metrics (error rate, latency) that are monitored daily; they are the strategic metrics that are reviewed quarterly and that indicate the system's long-term trajectory.

| Metric | Target | Trend | Action if off-target |
|--------|--------|-------|---------------------|
| Test coverage | Above 80 percent | Stable or increasing | Add tests for uncovered code |
| Deployment frequency | Weekly or better | Stable or increasing | Remove deployment friction |
| Mean time to recovery | Under 1 hour | Stable or decreasing | Improve incident response |
| Change failure rate | Under 15 percent | Stable or decreasing | Improve deployment procedure |
| Technical debt ratio | Under 10 percent | Stable or decreasing | Allocate debt payment capacity |
| User satisfaction | Above 4 out of 5 | Stable or increasing | Investigate user complaints |
| System availability | Above 99.5 percent | Stable | Investigate outage causes |

The metrics are the DORA metrics (deployment frequency, lead time, change failure rate, mean time to recovery) supplemented with the agent system-specific metrics (technical debt ratio, user satisfaction, system availability). The DORA metrics are the industry-standard metrics for assessing a team's delivery performance, and the supplemental metrics are the agent system-specific metrics that assess the system's health.

The metrics are tracked over time, and the trend is more important than the absolute value. A metric that is stable at a good value is a healthy metric. A metric that is declining is a declining metric that requires investigation. A metric that is improving is an improving metric that confirms the team's improvement efforts. The trend is the team's feedback loop, and the feedback loop is the mechanism that drives the team's continuous improvement.

### The DORA Metrics for Agent Systems

The DORA metrics are the four metrics that assess a team's software delivery performance. The metrics are: deployment frequency, lead time for changes, change failure rate, and mean time to recovery. The metrics are industry-standard, and they apply to agent systems with the same interpretation as traditional software systems.

The deployment frequency is the frequency at which the team deploys to production. A high frequency indicates a team that can deploy safely and frequently, which is a sign of a mature deployment process. A low frequency indicates a team that deploys rarely, which is a sign of a risky deployment process where each deployment is a large, stressful event.

The lead time for changes is the time from a change being committed to it being deployed to production. A short lead time indicates a team that can deliver changes quickly, which is a sign of a efficient CI/CD pipeline. A long lead time indicates a team that delivers changes slowly, which is a sign of a bottlenecked pipeline or a conservative deployment process.

| Metric | Elite | High | Medium | Low |
|--------|-------|------|--------|-----|
| Deployment frequency | Multiple per day | Daily | Weekly | Monthly |
| Lead time | Under 1 hour | 1 day | 1 week | 1 month |
| Change failure rate | Under 15 percent | 16-30 percent | 16-30 percent | Over 30 percent |
| Mean time to recovery | Under 1 hour | Under 1 day | Under 1 day | Over 1 day |

The change failure rate is the percentage of deployments that cause a failure in production. A low rate indicates a team that deploys safely, which is a sign of a mature testing and deployment process. A high rate indicates a team that deploys unsafely, which is a sign of an immature testing process or a risky deployment process.

The mean time to recovery is the time from a production failure to its resolution. A short time indicates a team that can recover quickly, which is a sign of a mature incident response process. A long time indicates a team that recovers slowly, which is a sign of an immature incident response process or a system that is hard to operate.

The DORA metrics for agent systems have the same interpretation as for traditional systems, but the definitions may differ. The deployment frequency for an agent system may include model updates and prompt changes, which are deployments that affect the system's behavior without code changes. The change failure rate may include model quality regressions, which are failures that are not caught by the test suite but are detected by the quality monitoring.

## The Continuous Improvement Loop

The continuous improvement loop is the mechanism that ties together the operational discipline, the evolution planning, and the system health metrics. The loop is the team's process for learning from their experience and improving their practices over time. The loop is not a project; it is a culture, and the culture is what distinguishes a team that gets better from a team that stays the same.

The loop has four stages: measure, analyze, improve, and verify. The measure stage collects the system health metrics and the operational experience. The analyze stage identifies the areas for improvement. The improve stage implements the improvements. The verify stage confirms that the improvements were effective.

| Stage | Input | Output | Frequency |
|-------|-------|--------|-----------|
| Measure | System metrics, operational data | Metrics report | Monthly |
| Analyze | Metrics report | Improvement opportunities | Monthly |
| Improve | Opportunities | Implemented improvements | Quarterly |
| Verify | Improvements, metrics | Effectiveness assessment | Quarterly |

The measure stage is the stage that most teams skip, because it is the stage that produces data, not action. The data is the team's feedback, and the feedback is the input to the analysis. A team that does not measure is a team that improves based on gut feeling, and the gut feeling is biased toward the most recent and most vivid experiences, not the most important ones.

The analyze stage is the stage that converts the data into insights. The analysis identifies the patterns, the trends, and the anomalies in the data. The patterns are the recurring issues that indicate a systemic problem. The trends are the long-term changes that indicate a gradual degradation or improvement. The anomalies are the one-time events that indicate a specific incident or change.

The improve stage is the stage that converts the insights into actions. The improvement is the specific, assigned, and dated action that addresses the analysis's findings. The improvement is tracked in the issue tracker, and its completion is the team's commitment to the continuous improvement.

The verify stage is the stage that closes the loop. The verification confirms that the improvement was effective, by comparing the post-improvement metrics to the pre-improvement metrics. An improvement that does not improve the metrics is an improvement that was not effective, and the team should either revise the improvement or revert it. The verification is the loop's integrity, and the integrity is what makes the loop a learning process rather than a change process.

### The Learning Organization

The learning organization is the team culture that the continuous improvement loop produces. A learning organization is a team that learns from every experience: every incident, every deployment, every user complaint, and every metric. The learning is the team's accumulated knowledge, and the knowledge is the team's competitive advantage.

The learning organization is not a team that never makes mistakes. It is a team that makes mistakes, learns from them, and does not make the same mistake twice. The learning is the team's mechanism for converting mistakes into improvements, and the mechanism is the continuous improvement loop.

The learning organization is the endpoint of the operational discipline. The discipline starts with the runbooks, the alerts, and the dashboards. It continues with the post-incident reviews, the capacity planning, and the security reviews. It culminates in the continuous improvement loop, where the team's accumulated experience drives the system's evolution. The learning organization is the team that has internalized the discipline, and the internalization is what makes the discipline sustainable over the system's lifecycle.

KEY: Chapter summary. The long-term operational discipline is the culture that sustains the system over its lifecycle: the maintenance discipline keeps the artifacts current, the review discipline catches the gaps, the improvement discipline raises the maturity, the evolution planning cycle adapts the direction, the technical debt management prevents decline, the system health metrics track the trajectory, and the continuous improvement loop converts experience into expertise.


## The Cost of Delay Calculation

The cost of delay is the economic cost of a milestone's slippage, and it is the metric that converts schedule risk into financial risk. The cost of delay is the input to the risk-first sequencing heuristic, because it quantifies the consequence of a milestone's delay and allows the team to compare the cost of delay against the cost of mitigation.

The cost of delay has three components: the revenue impact, the opportunity cost, and the risk cost. The revenue impact is the revenue that is lost because the milestone is delayed. The opportunity cost is the value of the work that the team cannot do because they are working on the delayed milestone. The risk cost is the cost of the risks that are materialized because the milestone is delayed.

| Component | Calculation | Example |
|-----------|-------------|---------|
| Revenue impact | Daily revenue times delay days | 5000 per day times 10 days = 50,000 |
| Opportunity cost | Team daily rate times delay days | 2000 per day times 10 days = 20,000 |
| Risk cost | Probability times impact of delayed risks | 0.3 times 30,000 = 9,000 |
| Total cost of delay | Sum of components | 50,000 + 20,000 + 9,000 = 79,000 |

The cost of delay is the team's justification for mitigation investment. If the cost of delay is 79,000 and the mitigation costs 20,000, the mitigation is a positive investment: it costs 20,000 to save 79,000. If the mitigation costs 100,000, the mitigation is a negative investment: it costs more than it saves. The cost of delay is the decision metric that converts the schedule risk into a financial decision, and the financial decision is the one that the executive sponsor can evaluate.

### The Cost of Delay in Agent Systems

The cost of delay in agent systems has a unique component: the model quality cost. A delayed milestone may mean that the system is running on an outdated model, and the outdated model's quality may be lower than the current model's quality. The quality difference is the model quality cost, and it is the cost of the delayed model update.

The model quality cost is calculated as the difference between the current model's quality and the updated model's quality, multiplied by the number of users affected and the delay duration. The calculation is approximate, because the quality difference is not a precise number, but the approximation is sufficient for the decision: a model update that improves quality by 10 percent for 10,000 users over 30 days is a significant cost of delay, and the team should prioritize the update.

| Model quality cost | Calculation | Example |
|-------------------|-------------|---------|
| Quality improvement | Updated quality minus current quality | 85 percent minus 78 percent = 7 percent |
| Users affected | Active users during delay | 10,000 users |
| Delay duration | Days until model update | 30 days |
| Quality cost | Improvement times users times days | 7 percent times 10,000 times 30 = 2,100,000 user-quality-days |

The user-quality-days metric is not a dollar amount, but it is a measure of the user experience degradation that the delay causes. The team can convert it to a dollar amount by estimating the revenue impact of the quality degradation: a 7 percent quality degradation for 10,000 users over 30 days may reduce user retention by 2 percent, which at 10 per user per month is 2,000 in lost revenue. The conversion is approximate, but it is the approximation that makes the cost of delay concrete.

## The Dependency Risk Matrix

The dependency risk matrix is the tool that evaluates each dependency's risk and prioritizes the mitigation of the highest-risk dependencies. The matrix maps each dependency to two dimensions: the dependency's stability and the dependency's impact on the project.

The stability dimension is the likelihood that the dependency will change or fail. A dependency on a mature, stable library has low stability risk. A dependency on a new, rapidly evolving library has high stability risk. A dependency on a third-party API has medium stability risk, because the API may change or be deprecated.

The impact dimension is the consequence of the dependency's change or failure. A dependency that is deeply integrated into the system has high impact, because a change requires extensive rework. A dependency that is isolated behind an interface has low impact, because a change is contained to the interface adapter.

| Dependency | Stability | Impact | Risk | Mitigation |
|------------|-----------|--------|------|------------|
| SQLite | High stability | Medium impact | Low | None needed |
| LLM provider API | Medium stability | High impact | High | Provider abstraction, fallback |
| FastAPI | High stability | Low impact | Low | None needed |
| pytest | High stability | Low impact | Low | None needed |
| ReportLab | High stability | Medium impact | Low | None needed |
| Cloud hosting | Medium stability | High impact | High | Multi-region, fallback provider |

The matrix's high-risk dependencies are the dependencies that require mitigation. The LLM provider API and the cloud hosting are the high-risk dependencies, because they are medium stability and high impact. The mitigation for the LLM provider is the provider abstraction and the fallback provider. The mitigation for the cloud hosting is the multi-region deployment and the fallback provider.

The mitigation is not a one-time investment. It is a continuous maintenance activity, because the dependencies' stability and impact change over time. A dependency that was low risk may become high risk if the dependency's maintainer abandons it or the dependency's API changes. The matrix is reviewed at every milestone, and the review is the procedure that keeps the mitigation current.

### The Interface Isolation Mitigation

The interface isolation mitigation is the most effective mitigation for high-impact dependencies, because it contains the dependency's changes to a single component. The interface isolation wraps the dependency in an adapter that exposes a stable interface to the rest of the system, and the adapter handles the dependency's changes internally.

The interface isolation has three components: the interface, the adapter, and the test suite. The interface is the stable API that the rest of the system uses. The adapter is the implementation that translates between the interface and the dependency's API. The test suite is the set of tests that verify the adapter's compliance with the interface.

| Component | Purpose | Stability |
|-----------|---------|-----------|
| Interface | Stable API for the system | High -- changes only when the system's needs change |
| Adapter | Translates interface to dependency | Low -- changes when the dependency changes |
| Test suite | Verifies adapter compliance | High -- changes only when the interface changes |

The interface isolation's value is that the dependency's changes are contained to the adapter, which is a single component that the team can update without affecting the rest of the system. A dependency change that would require rework across the system becomes a change that requires rework in the adapter only, and the rework is proportional to the change's scope, not the system's size.

The interface isolation is the architectural pattern that the aegis-agent system at `https://github.com/aminazimi42-coder/aegis-agent` uses for its LLM provider dependency. The system's LLM provider abstraction exposes a stable interface (complete_safe for completions, redact_secrets for secret stripping) and has two adapters: the EchoProvider (offline, no API key) and the HttpProvider (online, requires API key and base URL). The provider selection is environment-driven, and the system falls back to the EchoProvider if the HttpProvider is not configured. The interface isolation means that adding a new provider requires only a new adapter, not changes to the rest of the system.

## The Verification Protocol for Production Readiness

The verification protocol for production readiness is the comprehensive procedure that verifies every dimension of readiness before the system is deployed. The protocol is the synthesis of the security, performance, operational, and compliance readiness gates, and it is the final checkpoint before the system is exposed to real users.

The protocol has seven steps, each with a specific verification procedure and a binary outcome. The steps are ordered by dependency: the security verification must pass before the performance verification, because the performance test cannot run safely on a system with security vulnerabilities. The operational verification must pass before the compliance verification, because the compliance verification requires the operational artifacts (runbooks, audit logs) to be in place.

1. Security verification: run the security scan (bandit, semgrep, pip-audit), verify zero high-severity findings, verify the secret redaction test passes, verify the tool allow-list test passes.

2. Performance verification: run the load test with production-like traffic, verify P95 latency under budget, verify P99 latency under budget, verify error rate under threshold.

3. Endurance verification: run the 1-hour endurance test, verify memory stability, verify connection stability, verify disk growth at expected rate.

4. Operational verification: verify every alert has a runbook, verify the on-call drill is completed, verify the deployment and rollback procedures are tested.

5. Compliance verification: verify the data retention policy is implemented, verify the access logging is implemented, verify the privacy policy matches the data handling.

6. Integration verification: run the full integration test suite, verify 100 percent pass, verify the integration test covers every interface.

7. Documentation verification: verify the architecture document is current, verify the decision log is current, verify the runbook catalog is complete.

Each step produces a binary outcome: pass or fail. A step that fails blocks the next step, and the team must remediate the failure before the protocol can proceed. The protocol is the team's assurance that every dimension of readiness has been verified, and the assurance is the gate authority's basis for declaring the system production-ready.

### The Verification Report

The verification report is the document that compiles the protocol's results. The report has one section per step, and each section contains the step's criteria, the verification procedure, the results, and the outcome. The report is the gate authority's input to the readiness review, and it is the artifact that the team consults to understand the system's readiness state.

| Step | Criteria | Result | Outcome |
|------|---------|--------|---------|
| Security | Zero high-severity findings | 0 findings | Pass |
| Performance | P95 under 2s, P99 under 5s | P95 1.2s, P99 3.1s | Pass |
| Endurance | Memory stable over 1 hour | Stable, no leak | Pass |
| Operational | All alerts have runbooks | 10/10 runbooks | Pass |
| Compliance | Data retention implemented | Verified | Pass |
| Integration | 100 percent test pass | 47/47 tests | Pass |
| Documentation | All docs current | All current | Pass |

The verification report's value is not in the pass outcomes but in the fail outcomes. A step that fails is a step that requires remediation, and the report is the team's guidance for the remediation. A report that shows all passes is a report that authorizes the deployment. A report that shows one or more failures is a report that blocks the deployment and triggers the remediation protocol.

The verification report is the final artifact of the pre-production process, and it is the bridge between the pre-production verification and the production deployment. The report is the evidence that the readiness review evaluates, and the readiness review is the gate that the deployment checklist references. The chain from the verification protocol to the readiness review to the deployment checklist is the team's assurance that the system is ready, and the assurance is the team's confidence that the deployment will succeed.

## The Production Readiness Decision Tree

The production readiness decision tree is the flowchart that the gate authority follows to determine whether the system is ready for production. The decision tree is not a replacement for the verification protocol; it is a summary that the gate authority uses to structure the readiness review.

The decision tree has seven nodes, one per verification step. Each node has two branches: pass (proceed to the next node) and fail (block the deployment and trigger remediation). The tree's root is the security verification, and the tree's leaf is the deployment authorization. The path from root to leaf passes through every verification step, and any failure blocks the path.

The decision tree's value is in its visibility. The tree is a single diagram that shows the entire production readiness process, and the diagram is the artifact that the stakeholders consult to understand the process. The visibility is the tree's contribution to the stakeholder communication, because the stakeholders can see the steps, the dependencies, and the gates without reading the full protocol.

| Node | Question | Pass branch | Fail branch |
|------|----------|-------------|-------------|
| 1. Security | Are there zero high-severity findings? | Go to 2 | Block, remediate |
| 2. Performance | Is latency under budget under load? | Go to 3 | Block, remediate |
| 3. Endurance | Is the system stable over 1 hour? | Go to 4 | Block, remediate |
| 4. Operational | Do all alerts have runbooks? | Go to 5 | Block, remediate |
| 5. Compliance | Is the data handling compliant? | Go to 6 | Block, remediate |
| 6. Integration | Does the integration suite pass? | Go to 7 | Block, remediate |
| 7. Documentation | Are all documents current? | Authorize deployment | Block, remediate |

The decision tree's fail branch is always `block, remediate`, because the production readiness is a binary state: the system is either ready or not. The decision tree does not have a `proceed with concerns` branch, because the concerns are the risks that the gates are designed to catch, and proceeding with concerns is the failure mode that the gates prevent.

The decision tree is the team's commitment to the binary gate discipline, and the commitment is the team's assurance that the system is ready when it is deployed. A team that follows the decision tree is a team that deploys only when the system is ready, and the deployment is the team's confidence that the system will succeed in production.


## The Monitoring Architecture for Agent Systems

The monitoring architecture for agent systems is the design that determines what metrics are collected, how they are aggregated, and how they are displayed. The architecture is not a generic monitoring design; it is specific to agent systems, because agent systems have metrics that traditional web applications do not: model quality, token consumption, tool invocation success, and approval gate throughput.

The monitoring architecture has three layers. The first layer is the collection layer: the agents and components that collect metrics at the source. The second layer is the aggregation layer: the pipeline that aggregates, filters, and stores the metrics. The third layer is the display layer: the dashboards and alerts that present the metrics to the on-call team.

| Layer | Components | Metrics | Storage |
|-------|-----------|---------|---------|
| Collection | Instrumented agents, middleware | Per-request metrics | In-memory, log files |
| Aggregation | Metrics pipeline, time-series database | Aggregated metrics | Time-series database |
| Display | Dashboards, alerting, reporting | Visualized metrics | Dashboard cache |

The collection layer is the layer that is most specific to agent systems, because the agent-specific metrics are collected at the agent level. The model quality metric is collected by the quality monitoring component, which evaluates the agent's output against the quality floor. The token consumption metric is collected by the LLM provider adapter, which counts the tokens consumed by each invocation. The tool invocation metric is collected by the tool executor, which tracks the success, failure, and duration of each tool call.

The agent-specific metrics are the metrics that traditional monitoring does not cover, and their absence is the monitoring gap that causes the most agent-system-specific incidents. A system that monitors error rate and latency but not model quality is a system that does not detect quality degradation, and the degradation is the incident that the monitoring should catch. The monitoring architecture must include the agent-specific metrics, and the inclusion is the architecture's acknowledgment that agent systems have monitoring needs that traditional systems do not.

### The Metrics Taxonomy

The metrics taxonomy is the classification of the system's metrics into categories that determine the metrics' collection, aggregation, and display. The taxonomy has four categories: system metrics, application metrics, business metrics, and agent metrics.

| Category | Metrics | Collection | Alert threshold |
|----------|---------|-------------|----------------|
| System | CPU, memory, disk, network | Infrastructure monitoring | 80 percent for 10 minutes |
| Application | Request count, error rate, latency | Application middleware | Error rate 1 percent, latency 2x budget |
| Business | User count, conversion, revenue | Business analytics | User drop 30 percent for 15 minutes |
| Agent | Quality score, token count, tool success | Agent instrumentation | Quality below floor, tool failure 5 percent |

The agent metrics category is the category that is unique to agent systems, and it is the category that the monitoring architecture must design for. The quality score is the metric that is most specific, because it requires a quality assessment component that evaluates the agent's output against the quality floor. The token count is the metric that drives the budget planning, and it is the metric that the finance team monitors. The tool success is the metric that indicates the agent's ability to execute its tools, and it is the metric that the on-call team monitors for tool failures.

The metrics taxonomy's value is in its completeness. A taxonomy that includes all four categories is a taxonomy that covers the system's full monitoring needs. A taxonomy that excludes the agent metrics is a taxonomy that leaves the agent-specific incidents undetected, and the undetected incidents are the most expensive incidents in agent systems.

## The Alert Design Principles

The alert design principles are the rules that govern the creation of alerts, ensuring that every alert is actionable, relevant, and timely. The principles are not optional; they are the design constraints that prevent alert fatigue and ensure that the on-call team can respond to every alert.

The first principle is actionability: every alert must have a corresponding runbook, and the runbook must describe a specific action that the on-call engineer can take. An alert without a runbook is an alert that the engineer cannot respond to, and the alert is noise that contributes to alert fatigue.

The second principle is relevance: every alert must correspond to a real issue that requires the on-call engineer's attention. An alert that fires for a transient issue that resolves itself is an alert that desensitizes the engineer, because the engineer learns that the alert does not require a response.

The third principle is timeliness: every alert must fire within a time frame that allows the on-call engineer to respond before the issue affects the users. An alert that fires after the users have already been affected is an alert that is too late, because the damage is already done.

| Principle | Question | Test |
|-----------|----------|------|
| Actionability | Is there a runbook with a specific action? | Runbook exists and is tested |
| Relevance | Does the alert correspond to a real issue? | Issue requires engineer attention |
| Timeliness | Does the alert fire before user impact? | Alert fires within detection window |
| Specificity | Does the alert identify the affected component? | Alert includes component and metric |
| Proportionality | Is the alert severity proportional to the impact? | SEV matches impact level |

The specificity principle is the principle that is most often violated, because many alerts are generic: `error rate is high` without identifying which component's error rate is high. The on-call engineer must investigate to identify the component, which adds time to the response. A specific alert -- `agent orchestrator error rate is above 5 percent` -- identifies the component and the metric, and the engineer can proceed directly to the runbook.

The proportionality principle is the principle that ensures the alert's severity matches the issue's impact. A SEV1 alert for a minor issue is an alert that over-mobilizes the team and desensitizes them to real SEV1 alerts. A SEV3 alert for a major issue is an alert that under-mobilizes the team and delays the response. The severity must be proportional to the impact, and the proportionality is the alert designer's judgment.

## The Incident Severity Classification

The incident severity classification is the procedure for assigning a severity level to an incident, based on its impact on the users and the business. The classification is not a judgment call; it is a structured assessment that uses the incident's characteristics to determine the severity.

The classification has four levels: SEV1, SEV2, SEV3, and SEV4. The levels are defined by the incident's impact: SEV1 is a system-wide outage, SEV2 is a major degradation, SEV3 is a minor degradation, and SEV4 is a cosmetic issue. The classification is the input to the escalation matrix, which determines the response timeline and the escalation path.

| Severity | Impact | Response time | Escalation | Example |
|----------|--------|--------------|------------|---------|
| SEV1 | System down, data loss | 5 minutes | Incident commander | All requests failing |
| SEV2 | Major degradation | 15 minutes | Engineering lead | Error rate above 5 percent |
| SEV3 | Minor degradation | 1 hour | Engineering lead | Intermittent errors |
| SEV4 | Cosmetic | Next sprint | No escalation | UI glitch |

The classification is performed by the on-call engineer at the time of the alert, and the classification is recorded in the incident log. The classification may be updated as the incident evolves: a SEV3 that worsens may be reclassified as a SEV2, and a SEV2 that is resolved may be reclassified as a SEV3. The reclassification is the team's acknowledgment that the incident's impact may change, and the change must be reflected in the response.

### The Severity Assessment Matrix

The severity assessment matrix is the tool that the on-call engineer uses to classify the incident. The matrix maps the incident's characteristics to a severity level, and the mapping is the engineer's guide to the classification.

The matrix has two dimensions: the number of users affected and the severity of the impact. The number of users is the scope of the incident: all users, a subset of users, or a single user. The severity of the impact is the degree of degradation: complete outage, major degradation, minor degradation, or no impact.

| Users \ Impact | Complete outage | Major degradation | Minor degradation | No impact |
|----------------|----------------|-------------------|-------------------|-----------|
| All users | SEV1 | SEV1 | SEV2 | SEV4 |
| Subset of users | SEV1 | SEV2 | SEV3 | SEV4 |
| Single user | SEV2 | SEV3 | SEV3 | SEV4 |
| No users | SEV3 | SEV4 | SEV4 | SEV4 |

The matrix is a guide, not a rule. The on-call engineer may deviate from the matrix based on the incident's specific characteristics: a single-user outage that affects a critical user (a major customer, an executive) may be classified as SEV2 rather than SEV3. The deviation is the engineer's judgment, and the judgment is the reason that the classification is performed by a human rather than an algorithm.

The matrix's value is in its consistency. An engineer who uses the matrix classifies similar incidents similarly, which produces a consistent severity distribution that the team can analyze. A team that classifies similar incidents differently is a team whose severity distribution is noisy, and the noise obscures the trends that the team needs to detect.
