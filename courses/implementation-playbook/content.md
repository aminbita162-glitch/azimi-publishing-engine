# About This Document {#ch-about}

OBJECTIVES: Name the seven chapters of the Implementation Playbook and state what each provides. || Understand how this document integrates the six preceding documents into a single operational reference. || Know the structure of each chapter and how to use the checklists, decision tables, and protocols.

## Who this document is for {#ch-about-audience}

This document is written for senior engineers and system architects who have read or are reading the six preceding documents in the Production Agent Systems series and need a single operational reference that ties them together. It assumes the reader has shipped at least one production system involving an AI agent, has confronted at least one of the failure modes described in the preceding documents, and is now responsible for taking a system from design through deployment to sustained operation.

The reader will find value in this document if they are in one or more of the following situations: they are about to begin implementing an agent system and need a phased sequence with gates; they are mid-implementation and need a decision framework for a specific trade-off; they are in production and need operational playbooks for incidents, cost management, and recovery; they are auditing an existing system and need a failure-pattern catalog with recovery procedures; or they are onboarding new engineers and need a reference that maps principles to the aegis-agent codebase.

## What this document covers {#ch-about-covers}

This document covers the integration and operationalization layer of a production agent system: the layer that sits above the six preceding documents and turns their individual concerns into a coherent implementation program. The six preceding documents address foundations, tooling contracts, security, evaluation, reliability, and deployment individually. This document addresses how those concerns interact, how to sequence their implementation, how to decide between competing approaches, how to operate the system day to day, how to recover from the failure patterns the preceding documents describe, and how to map every concern to a concrete reference implementation.

The seven chapters are:

TABLE: ch-about-toc | The seven chapters of this document
| Chapter | Title | Primary concern |
|:--------|:------|:----------------|
| 1 | End-to-End Implementation Sequence | Phasing the build with gates between phases |
| 2 | Integration of Previous Six Documents | Cross-document dependencies and gap analysis |
| 3 | Decision Frameworks for Real Projects | Architecture trade-offs with decision tables |
| 4 | Operational Playbooks and Runbooks | Daily operations, incidents, cost, security |
| 5 | Common Failure Patterns and Recovery | Failure catalog with recovery procedures |
| 6 | Mapping to aegis-agent as a Complete Reference | Full system mapping to a reference codebase |
| 7 | Checklists and Protocols | Operational artifacts for every lifecycle stage |

## How to read this document {#ch-about-reading}

Each chapter follows the same structure. It opens with **Why this exists**, which states the problem the chapter addresses and why it cannot be deferred or treated as a single-concern topic. It then gives **How it is executed**, which describes the concrete engineering practices that implement the chapter's principles in a real project. The body sections develop the ideas with examples, diagrams, decision tables, and protocols. Each chapter ends with a checklist and a protocol that can be lifted directly into a project.

The aegis-agent repository at `https://github.com/aminazimi42-coder/aegis-agent` is used as a living example throughout this document. Where a pattern from aegis-agent illustrates a principle, the relevant section describes the pattern and links to the repository. The repository is a local-first cognitive-twin CLI -- a single operator profile, six proposing specialists, and a human approval gate -- and its design choices illustrate implementation concerns because they were made under the constraints this document addresses: a single operator, local-first persistence, human approval before any action, and no external network calls without explicit configuration.

NOTE: This document is the seventh in the Production Agent Systems series. It references the six preceding documents by their chapter concerns, not by filename. A reader who has not read the preceding documents will still find this document self-contained, but the cross-references in Chapter 2 will be more useful with prior context.

## Labels and conventions {#ch-about-labels}

Every claim in this document carries a provenance label, listed in [[ch-about-labels-table]].

TABLE: ch-about-labels-table | Provenance labels used in this document
| Label | Meaning |
|:------|:-------|
| **PRINCIPLE** | A general engineering principle derived from established practice. |
| **REFERENCE PATTERN** | A pattern observed in a named, inspectable codebase. |
| **AEGIS PATTERN** | A pattern observed specifically in the aegis-agent repository. |
| **STANDARD** | A requirement derived from a published standard or framework. |
| **HYPOTHETICAL** | An invented scenario used for illustration, not a real deployment. |
| **OBSERVED** | A behavior observed in a specific system at a specific time. |

GLOSSARY: agent | A software system that perceives input, maintains state, selects actions, and executes them in an environment not fully under its control.
GLOSSARY: production | Deployed in an environment where failures have consequences: lost revenue, broken trust, violated compliance, or harm to a person.
GLOSSARY: approval gate | A control point at which a human reviews a proposed action before it executes.
GLOSSARY: tool contract | A specification of a tool's preconditions, postconditions, failure modes, and side effects.
GLOSSARY: runbook | A step-by-step operational procedure for a specific situation.
GLOSSARY: phase gate | A checkpoint between implementation phases that blocks progression until defined criteria are met.
GLOSSARY: decision framework | A structured method for choosing between competing approaches under constraints.
GLOSSARY: failure pattern | A recurring class of failure with a characteristic cause, symptom, and recovery procedure.

KEY: Chapter summary. This document integrates the six preceding Production Agent Systems documents into a single operational reference. It provides an end-to-end implementation sequence, cross-document integration, decision frameworks for real projects, operational playbooks, failure patterns with recovery, a complete mapping to the aegis-agent reference repository, and checklists and protocols for every lifecycle stage.

# End-to-End Implementation Sequence {#ch-sequence}

OBJECTIVES: Describe the six phases of implementation and the gate criteria between them. || Understand how to sequence the build of a production agent system from foundation to operation. || Be able to apply the phase-gate checklist to a real project.

## Why this exists {#ch-seq-why}

Building a production agent system is not a single-concern problem. The six preceding documents address six concerns -- foundations, tooling, security, evaluation, reliability, and deployment -- each with its own internal structure. But the concerns interact: a tooling decision constrains the security boundary, a reliability pattern affects the evaluation harness, a deployment choice changes the cost model, and an evaluation gap changes what failure modes are discoverable. A team that treats these concerns as independent work streams produces a system where each concern is addressed in isolation but the interactions are unmanaged, and the unmanaged interactions are where production failures cluster.

This chapter exists because the sequence matters as much as the content. Building the evaluation harness before the tool contracts are stable wastes effort when the tool surface changes. Building the deployment pipeline before the approval gate is tested produces a system that deploys but does not control. Building the security model after the tool layer is finished produces a system where security is bolted on rather than designed in. The phase sequence in this chapter is derived from the dependency ordering of the six concerns: each phase depends on the artifacts of the preceding phase, and no phase can be safely skipped.

**PRINCIPLE**: The implementation sequence must follow the dependency ordering of the concerns, not the team's comfort ordering. A team that is strong in deployment but weak in security will naturally deploy first and secure later, but the dependency ordering says security must come before deployment because deployment decisions are constrained by the security model.

## How it is executed {#ch-seq-how}

The implementation is organized into six phases, each with a gate that must pass before the next phase begins. The phases are: Foundation, Design, Build, Test, Deploy, and Operate. Each phase produces artifacts that the next phase consumes. The gate between phases is a checklist that verifies the artifacts exist and meet their quality criteria.

The sequence is not waterfall. Within each phase, the team iterates on the phase's concerns, but the gate prevents moving to the next phase until the current phase's artifacts are stable enough to build on. A phase may reveal that a preceding phase's artifact was wrong, in which case the team returns to the preceding phase, revises the artifact, and re-enters the current phase with the revised artifact. This is the only permitted form of rework: a phase does not skip forward, and a phase does not start until its gate is passed.

~~~diagram
type: flow
id: fig-seq-phases
caption: Six-phase implementation sequence with gates
node foundation: Foundation | process
node design: Design | process
node build: Build | process
node test: Test | process
node deploy: Deploy | process
node operate: Operate | process
edge foundation -> design: gate 1
edge design -> build: gate 2
edge build -> test: gate 3
edge test -> deploy: gate 4
edge deploy -> operate: gate 5
~~~

### Phase 1: Foundation {#ch-seq-p1}

The foundation phase establishes the system boundary, the scope of the agent's authority, the set of stakeholders, and the risk tolerance. The artifacts produced are: a system boundary document, a stakeholder map, a risk register, and a scope statement that names what the agent will and will not do.

The foundation phase is the first phase because every subsequent decision depends on the boundary. The tool surface is constrained by what the agent is authorized to do. The security model is constrained by what the agent is authorized to access. The deployment topology is constrained by where the agent's data lives. The evaluation harness is constrained by what success looks like for the agent's scope.

**AEGIS PATTERN**: The aegis-agent repository establishes its foundation in the interview phase. The Day-0 interview builds a tenant profile that defines the operator's identity, timezone, and consent boundaries. This profile is the foundation artifact: every subsequent component -- the six specialists that propose actions, the approval gate, the local execution path -- is constrained by what the profile authorizes. See `https://github.com/aminazimi42-coder/aegis-agent` and the interview module in `core/twin_interview.py`.

TABLE: ch-seq-p1-artifacts | Foundation phase artifacts
| Artifact | Description | Gate criterion |
|:--------|:------------|:----------------|
| System boundary document | Names what is inside and outside the agent | Reviewed by all stakeholders |
| Stakeholder map | Lists every role with authority over the agent | No role is unnamed |
| Risk register | Enumerates the top failure modes and their severity | Each risk has a mitigation owner |
| Scope statement | Defines what the agent will and will not do | Approved by the system owner |

### Phase 2: Design {#ch-seq-p2}

The design phase produces the architecture: the tool contracts, the state model, the approval gate specification, the security boundary, and the observability surface. The artifacts produced are: a tool contract for each tool, a state model document, an approval gate specification, a security threat model, and an observability plan.

The design phase depends on the foundation phase because the tool contracts are constrained by the system boundary, the security model is constrained by the risk register, and the observability plan is constrained by the stakeholder map -- different stakeholders need different views.

**AEGIS PATTERN**: The aegis-agent design phase produces the six specialist definitions (Alina, Kian, Bita, Aylin, Ahmad, Amin), each of which is a tool contract: a named role with a defined propose-only authority. The state model is the tenant profile and the action history. The approval gate is the hash-bound approve mechanism. The security boundary is the local-first constraint: no external network calls without explicit configuration. See the pipeline description in the repository README.

TABLE: ch-seq-p2-artifacts | Design phase artifacts
| Artifact | Description | Gate criterion |
|:--------|:------------|:----------------|
| Tool contracts | One contract per tool with preconditions and failure modes | Each contract reviewed by the tool owner |
| State model | Defines where state lives and how it is accessed | State backend selected and justified |
| Approval gate spec | Specifies who approves, what they see, and how they approve | Gate tested with a representative action |
| Security threat model | Enumerates threats and mitigations | Threat model reviewed by security owner |
| Observability plan | Defines metrics, logs, and traces | Plan reviewed by the operations owner |

### Phase 3: Build {#ch-seq-p3}

The build phase implements the design: the tool functions, the state backend, the approval gate, the security enforcement, and the observability instrumentation. The artifacts produced are: implemented tools, a working state backend, a functional approval gate, security enforcement code, and observability instrumentation.

The build phase depends on the design phase because the implementation follows the contracts. Building before designing produces tools that work but do not satisfy their contracts, which is the same as having no contracts.

**AEGIS PATTERN**: The aegis-agent build phase implements the six specialists in `core/twin_actions.py`, the approval gate in the API layer, and the local execution path that writes receipts under `AEGIS_DATA_DIR`. The security enforcement includes `complete_safe` and `redact_secrets` guards. The observability includes the status JSON with `duration_ms` and `http_token_cost` fields. Each of these is an artifact of the build phase, consuming the design phase's contracts.

### Phase 4: Test {#ch-seq-p4}

The test phase builds the evaluation harness, the regression suite, the security tests, and the reliability tests. The artifacts produced are: an evaluation harness with defined metrics, a regression suite that runs on every change, security tests that verify the security model, and reliability tests that verify the failure-handling patterns.

The test phase depends on the build phase because the tests exercise the implementation. Testing before building is not possible.

**AEGIS PATTERN**: The aegis-agent test phase runs `pytest -q` and `ruff check .` in CI on every push and pull request. The test suite covers the propose path, the approve path, the reject path, the execution path, and the receipt path. The CI configuration is in `.github/workflows/ci.yml`. See the repository for the test structure.

TABLE: ch-seq-p4-artifacts | Test phase artifacts
| Artifact | Description | Gate criterion |
|:--------|:------------|:----------------|
| Evaluation harness | Measures agent behavior against defined metrics | Metrics defined and baseline measured |
| Regression suite | Runs on every change, covers all critical paths | Suite passes on the current build |
| Security tests | Verify the security model and threat mitigations | All security tests pass |
| Reliability tests | Verify failure handling and recovery patterns | All reliability tests pass |

### Phase 5: Deploy {#ch-seq-p5}

The deploy phase establishes the deployment topology, the cost controls, the rate limits, and the rollout strategy. The artifacts produced are: a deployment topology document, a cost model with quotas, a rate-limit configuration, and a rollout plan.

The deploy phase depends on the test phase because the deployment is only meaningful once the system is verified. Deploying before testing produces a system that runs but whose behavior is unknown.

**AEGIS PATTERN**: The aegis-agent deployment is local-first: the system runs on `127.0.0.1:8741` with data under `$HOME/.aegis`. The cost control is the Echo default -- the offline default provider that uses no paid LLM tokens. The rate limit is the local quota ledger in `quota.json` under `AEGIS_DATA_DIR`. The rollout is `scripts/start_operator.sh`, the sole start path. See the repository for the deployment configuration.

### Phase 6: Operate {#ch-seq-p6}

The operate phase establishes the operational practices: the daily operations routine, the incident response procedure, the cost monitoring cadence, and the post-incident review process. The artifacts produced are: a daily operations runbook, an incident response runbook, a cost monitoring dashboard, and a post-incident review template.

The operate phase depends on the deploy phase because the operational practices are defined for the deployed system. Operating before deploying is not meaningful because the operational practices depend on the deployment topology.

TABLE: ch-seq-p6-artifacts | Operate phase artifacts
| Artifact | Description | Gate criterion |
|:--------|:------------|:----------------|
| Daily operations runbook | Covers startup, health check, shutdown | Runbook tested by the on-call engineer |
| Incident response runbook | Covers detection, triage, mitigation, resolution | Runbook tested with a simulated incident |
| Cost monitoring dashboard | Shows token usage, cost, and quota status | Dashboard reviewed by the cost owner |
| Post-incident review template | Captures timeline, root cause, and actions | Template reviewed by the operations owner |

## Phase gates {#ch-seq-gates}

Each phase gate is a checklist that must pass before the next phase begins. The gate is not a recommendation -- it is a blocking condition. If a gate fails, the team returns to the current phase and remediates the failing criterion.

TABLE: ch-seq-gates-table | Phase gate criteria
| Gate | From phase | To phase | Blocking criteria |
|:-----|:----------|:--------|:------------------|
| Gate 1 | Foundation | Design | Boundary, stakeholders, risks, scope all approved |
| Gate 2 | Design | Build | All contracts reviewed, state model selected, gate specified |
| Gate 3 | Build | Test | All tools implemented, state backend working, gate functional |
| Gate 4 | Test | Deploy | Evaluation harness measured, regression suite passing |
| Gate 5 | Deploy | Operate | Topology documented, cost controls active, rollout plan approved |
| Gate 6 | Operate | Ongoing | Runbooks tested, dashboard live, review template ready |

## End-to-end sequence diagram {#ch-seq-diagram}

The following diagram shows the complete sequence from foundation to operation, with the artifacts flowing between phases.

~~~diagram
type: flow
id: fig-seq-e2e
caption: End-to-end flow from foundation to operation
node req: Boundary and scope | actor
node arch: Tool contracts and state model | process
node impl: Implemented tools and gate | process
node eval: Evaluation harness and regression | process
node dep: Deployed system with cost controls | process
node ops: Runbooks and dashboards | process
edge req -> arch: gate 1 -- approved boundary
edge arch -> impl: gate 2 -- reviewed contracts
edge impl -> eval: gate 3 -- working build
edge eval -> dep: gate 4 -- passing tests
edge dep -> ops: gate 5 -- deployed system
~~~

## Decision table: phase selection under constraints {#ch-seq-decision}

In practice, teams face constraints that compress the timeline: a deadline, a budget cap, a team-size limitation, or a regulatory deadline. The following table guides the decision when a constraint compresses one or more phases.

TABLE: ch-seq-constraints | Phase compression under constraints
| Constraint | Effect on phases | Permitted compression | Forbidden compression |
|:-----------|:----------------|:---------------------|:----------------------|
| Tight deadline | All phases compressed | Combine build and test iterations | Skip foundation or design |
| Budget cap | Build and deploy constrained | Use local-first, Echo default | Skip security or evaluation |
| Small team | All phases affected | Combine phases 1 and 2 | Skip the gate review |
| Regulatory deadline | Security and evaluation prioritized | Move security to phase 1 | Skip evaluation or reliability |

NOTE: No constraint justifies skipping the foundation phase. The foundation phase is the cheapest phase -- it produces documents, not code -- and every subsequent phase depends on its artifacts. A team that skips foundation will spend more time in rework than the foundation phase would have cost.

## Protocol: phase gate review {#ch-seq-protocol}

PROTOCOL: Phase gate review. Follow this protocol at every phase gate.

1. The phase owner presents the phase artifacts to the review board.
2. The review board checks each gate criterion against the artifact.
3. For each criterion, the board records PASS, FAIL, or NEEDS REVISION.
4. If any criterion is FAIL, the phase is not complete. The owner remediates and re-presents.
5. If any criterion is NEEDS REVISION, the owner revises the artifact and re-presents within the same phase.
6. All criteria must be PASS before the next phase begins.
7. The gate review is recorded in the project log with the date, the reviewers, and the outcome.

## Checklist: end-to-end implementation {#ch-seq-checklist}

- [ ] Foundation: system boundary document written and approved by all stakeholders
- [ ] Foundation: stakeholder map complete with no unnamed roles
- [ ] Foundation: risk register complete with mitigation owners assigned
- [ ] Foundation: scope statement approved by the system owner
- [ ] Gate 1: all foundation criteria PASS
- [ ] Design: tool contract for each tool written and reviewed
- [ ] Design: state model document written and state backend selected
- [ ] Design: approval gate specification written and tested with a representative action
- [ ] Design: security threat model written and reviewed
- [ ] Design: observability plan written and reviewed
- [ ] Gate 2: all design criteria PASS
- [ ] Build: all tools implemented per their contracts
- [ ] Build: state backend working and tested
- [ ] Build: approval gate functional and tested
- [ ] Build: security enforcement code implemented
- [ ] Build: observability instrumentation implemented
- [ ] Gate 3: all build criteria PASS
- [ ] Test: evaluation harness built and baseline measured
- [ ] Test: regression suite passing on current build
- [ ] Test: security tests passing
- [ ] Test: reliability tests passing
- [ ] Gate 4: all test criteria PASS
- [ ] Deploy: deployment topology documented
- [ ] Deploy: cost controls active and quota ledger configured
- [ ] Deploy: rate limits configured
- [ ] Deploy: rollout plan approved
- [ ] Gate 5: all deploy criteria PASS
- [ ] Operate: daily operations runbook tested by on-call
- [ ] Operate: incident response runbook tested with simulated incident
- [ ] Operate: cost monitoring dashboard live
- [ ] Operate: post-incident review template ready

KEY: Chapter summary. The implementation sequence has six phases -- Foundation, Design, Build, Test, Deploy, Operate -- each with a gate that blocks progression until defined artifacts exist and meet their criteria. The sequence follows the dependency ordering of the six concerns, not the team's comfort ordering. No phase is skipped, and rework is the only permitted form of revisiting a preceding phase.

# Integration of Previous Six Documents {#ch-integration}

OBJECTIVES: Map every preceding document to its role in the implementation sequence. || Identify cross-document dependencies and their failure modes. || Conduct a gap analysis against the complete implementation program.

## Why this exists {#ch-int-why}

The six preceding documents in the Production Agent Systems series each address a single concern: foundations, tooling, security, evaluation, reliability, and deployment. Each document is self-contained and can be read independently. But the implementation of a production agent system is not the concatenation of six independent documents -- the concerns interact, and the interactions are where the implementation effort and the production risk concentrate.

This chapter exists because the cross-document dependencies are the most common source of implementation failure. A team that reads each document independently will address each concern independently, and the interactions -- where the tool contract constrains the security boundary, where the evaluation harness depends on the observability surface, where the reliability pattern affects the deployment topology -- will be unmanaged. This chapter maps the dependencies, identifies the interaction points, and provides a gap analysis framework that treats the six documents as a system rather than a list.

**PRINCIPLE**: The integration of the six concerns is not the sum of six independent efforts. It is a system of interacting parts, and the interaction design is the highest-leverage activity in the implementation program.

## How it is executed {#ch-int-how}

The integration is executed in three steps: first, map each document to the implementation phase where its artifacts are produced; second, identify the cross-document dependencies at each phase boundary; third, run a gap analysis that checks whether the artifacts from each document are present and consistent with the artifacts from the documents it depends on.

### Document map {#ch-int-map}

The following table maps each of the six preceding documents to the implementation phase where its primary artifacts are produced and the phase where its artifacts are consumed by downstream concerns.

TABLE: ch-int-docmap | Document-to-phase mapping
| Document | Primary concern | Produces artifacts in phase | Consumed by phase |
|:--------|:----------------|:--------------------------|:-----------------|
| Foundations of Production Agents | System boundary, primitives, failure modes | Foundation | Design, Build |
| Tooling and Integration Contracts | Tool contracts, external integration | Design | Build, Test |
| Security and Governance | Threat model, credential isolation, audit | Design | Build, Deploy |
| Evaluation and Observability | Metrics, traces, regression harness | Test | Deploy, Operate |
| Reliability and Failure Semantics | Failure handling, recovery, circuit breakers | Build, Test | Deploy, Operate |
| Deployment and Cost Control | Topology, quotas, rate limits, scaling | Deploy | Operate |

### Cross-document dependencies {#ch-int-deps}

The cross-document dependencies are the interaction points where the artifact from one document constrains or enables the artifact from another. The following table lists every cross-document dependency, the direction of the constraint, and the failure mode if the dependency is not managed.

TABLE: ch-int-deps-table | Cross-document dependencies and their failure modes
| From document | To document | Dependency | Failure mode if unmanaged |
|:-------------|:-----------|:-----------|:--------------------------|
| Foundations | Tooling | System boundary constrains tool surface | Tools exceed authorized scope |
| Foundations | Security | Risk register drives threat model | Unaddressed threats in production |
| Tooling | Security | Tool contracts define attack surface | Security model misses tool-based vectors |
| Tooling | Evaluation | Tool contracts define test cases | Evaluation harness misses tool edge cases |
| Security | Deployment | Security model constrains topology | Deployment violates security boundary |
| Evaluation | Reliability | Metrics define reliability targets | Reliability patterns address wrong failures |
| Reliability | Deployment | Failure handling constrains rollout | Deployment cannot recover from failures |
| Deployment | Evaluation | Cost model constrains evaluation budget | Evaluation is too expensive to run |
| Reliability | Evaluation | Failure patterns need test coverage | Reliability gaps are untested |

NOTE: The dependency graph is not linear. The evaluation document depends on the tooling document for test cases, but the tooling document also depends on the evaluation document for evaluation criteria. This circularity is resolved by iterating: the first pass produces a draft tool contract and a draft evaluation plan, and the second pass refines each based on the other. The gate between design and build is where this refinement is verified.

### Dependency diagram {#ch-int-diagram}

The following diagram shows the cross-document dependencies as a directed graph. An arrow from document A to document B means A produces an artifact that B depends on.

~~~diagram
type: flow
id: fig-int-deps
caption: Cross-document dependency graph
node found: Foundations | process
node tool: Tooling | process
node secu: Security | process
node eval: Evaluation | process
node reli: Reliability | process
node depl: Deployment | process
edge found -> tool: boundary constrains tools
edge found -> secu: risks drive threats
edge tool -> secu: contracts define surface
edge tool -> eval: contracts define tests
edge secu -> depl: model constrains topology
edge reli -> depl: handling constrains rollout
edge depl -> eval: cost model constrains budget
edge reli -> eval: patterns need coverage
~~~

## Gap analysis {#ch-int-gap}

A gap analysis checks whether the artifacts from each document are present and consistent with the artifacts from the documents they depend on. The gap analysis is run at each phase gate, not just at the end. The following table defines the gap analysis criteria for each document at each gate.

TABLE: ch-int-gap-g1 | Gap analysis at Gate 1 (Foundation to Design)
| Document | Artifact checked | Criterion |
|:--------|:----------------|:----------|
| Foundations | System boundary document | Present and approved |
| Foundations | Risk register | Present with mitigation owners |
| Foundations | Scope statement | Present and approved |
| Tooling | Tool inventory | Draft tool list from boundary |
| Security | Threat model draft | Started from risk register |

TABLE: ch-int-gap-g2 | Gap analysis at Gate 2 (Design to Build)
| Document | Artifact checked | Criterion |
|:--------|:----------------|:----------|
| Tooling | Tool contracts | All contracts written and reviewed |
| Security | Threat model | Complete and reviewed |
| Security | Credential plan | Credentials isolated per tool |
| Evaluation | Metrics plan | Metrics defined from tool contracts |
| Reliability | Failure mode list | Derived from risk register and tool contracts |

TABLE: ch-int-gap-g3 | Gap analysis at Gate 3 (Build to Test)
| Document | Artifact checked | Criterion |
|:--------|:----------------|:----------|
| Tooling | Implemented tools | Match contracts |
| Security | Security enforcement | Code implemented and unit-tested |
| Evaluation | Evaluation harness | Built and ready for baseline |
| Reliability | Failure handling | Code implemented for each failure mode |

TABLE: ch-int-gap-g4 | Gap analysis at Gate 4 (Test to Deploy)
| Document | Artifact checked | Criterion |
|:--------|:----------------|:----------|
| Evaluation | Baseline metrics | Measured and recorded |
| Reliability | Regression suite | Passing on current build |
| Security | Security tests | All passing |
| Deployment | Topology document | Written and approved |

TABLE: ch-int-gap-g5 | Gap analysis at Gate 5 (Deploy to Operate)
| Document | Artifact checked | Criterion |
|:--------|:----------------|:----------|
| Deployment | Cost controls | Active and quota ledger configured |
| Deployment | Rate limits | Configured and tested |
| Evaluation | Dashboard | Live and showing metrics |
| Reliability | Incident runbook | Tested with simulated incident |

## Integration patterns {#ch-int-patterns}

The cross-document dependencies require integration patterns -- mechanisms that connect the artifacts from one document to the artifacts of another. The following patterns are the most common.

**Pattern 1: Boundary-to-contract mapping.** The system boundary document from the Foundations document names what the agent is authorized to do. Each item in the boundary maps to one or more tool contracts in the Tooling document. The mapping is a table: boundary item to tool contract, with a column for "verified" that is checked when the tool contract is reviewed against the boundary item.

**AEGIS PATTERN**: In the aegis-agent repository, the boundary is the tenant profile built during the interview, and the tools are the six specialists. Each specialist is constrained by the profile: the profile defines the operator's identity, timezone, and consent boundaries, and each specialist's proposals are filtered by those boundaries. The mapping is implicit in the code but explicit in the design: the interview output is the boundary, and the specialist definitions are the tool contracts. See `https://github.com/aminazimi42-coder/aegis-agent`.

**Pattern 2: Risk-to-threat mapping.** The risk register from the Foundations document enumerates the top failure modes and their severity. Each risk maps to one or more threats in the Security document's threat model. The mapping is a table: risk to threat, with a column for the mitigation in the security code and a column for the test that verifies the mitigation.

**Pattern 3: Contract-to-test mapping.** Each tool contract in the Tooling document defines preconditions, postconditions, and failure modes. Each contract maps to one or more test cases in the Evaluation document's regression suite. The mapping is a table: contract clause to test case, with a column for the test type (positive, negative, edge) and a column for the coverage status.

**Pattern 4: Failure-to-runbook mapping.** Each failure mode in the Reliability document maps to a recovery procedure in the operational runbook from the Deployment document. The mapping is a table: failure mode to runbook step, with a column for the detection signal and a column for the verification step.

TABLE: ch-int-patterns-table | Integration patterns and their mappings
| Pattern | From document | To document | Mapping artifact |
|:--------|:-------------|:-----------|:-----------------|
| Boundary-to-contract | Foundations | Tooling | Boundary-to-tool table |
| Risk-to-threat | Foundations | Security | Risk-to-threat table |
| Contract-to-test | Tooling | Evaluation | Contract-to-test table |
| Failure-to-runbook | Reliability | Deployment | Failure-to-runbook table |
| Cost-to-evaluation | Deployment | Evaluation | Budget-to-metrics table |

## Protocol: cross-document gap review {#ch-int-protocol}

PROTOCOL: Cross-document gap review. Run this protocol at every phase gate.

1. List the documents whose primary artifacts are produced in the current phase.
2. For each document, list the artifacts expected at this gate.
3. For each artifact, check the cross-document dependencies from the gap analysis tables.
4. For each dependency, verify the upstream artifact is present and consistent.
5. Record PASS, FAIL, or NEEDS REVISION for each dependency.
6. If any dependency is FAIL, the upstream artifact is missing or inconsistent. Return to the upstream phase.
7. If any dependency is NEEDS REVISION, the upstream artifact exists but needs updating. Revise within the current phase.
8. All dependencies must be PASS before the next phase begins.

## Checklist: integration completeness {#ch-int-checklist}

- [ ] Foundations: system boundary document present and approved
- [ ] Foundations: risk register present with mitigation owners
- [ ] Tooling: every boundary item has at least one tool contract
- [ ] Tooling: every tool contract has preconditions, postconditions, and failure modes
- [ ] Security: every risk in the register has a corresponding threat in the model
- [ ] Security: every threat has a mitigation and a test
- [ ] Evaluation: every tool contract has at least one test case in the regression suite
- [ ] Evaluation: baseline metrics measured and recorded
- [ ] Reliability: every failure mode has a handling pattern and a test
- [ ] Reliability: every failure mode has a recovery procedure in the runbook
- [ ] Deployment: cost model is consistent with the evaluation budget
- [ ] Deployment: rate limits are consistent with the reliability targets
- [ ] All cross-document dependencies verified at each gate

KEY: Chapter summary. The six preceding documents interact through cross-document dependencies: the boundary constrains the tool surface, the risk register drives the threat model, the tool contracts define the test cases, and the failure modes define the runbook procedures. A gap analysis at each phase gate verifies the artifacts are present and consistent. The integration is a system of interacting parts, not a list of independent concerns.

# Decision Frameworks for Real Projects {#ch-decisions}

OBJECTIVES: Apply structured decision frameworks to the architecture trade-offs in a production agent system. || Use decision tables to choose between competing approaches under constraints. || Understand when to deviate from defaults and what the deviation costs.

## Why this exists {#ch-dec-why}

Every production agent system faces a set of architecture decisions that cannot be avoided and cannot be deferred. Where does state live? How is approval enforced? What is the tool surface? How is the LLM provider configured? What is the deployment topology? These decisions interact: the state backend constrains the deployment topology, the approval gate constrains the tool surface, the LLM provider constrains the cost model. A team that makes these decisions independently, without a framework that captures the interactions, produces a system where the decisions are locally optimal but globally inconsistent.

This chapter exists because the decisions are not independent and the frameworks must account for the interactions. Each framework in this chapter is a decision table that names the options, the constraints, the trade-offs, and the cost of each choice. The frameworks are derived from the patterns in the six preceding documents and from the design choices observed in the aegis-agent repository.

**PRINCIPLE**: Every architecture decision in a production agent system has a cost that is paid at a different time. A decision that is cheap to make in design may be expensive to change in deployment. The frameworks in this chapter name the cost of each choice at each phase so the team can make informed trade-offs.

## How it is executed {#ch-dec-how}

Each decision framework is applied at the design phase, where the architecture is decided. The framework is a table with columns for the option, the constraint, the trade-off, the cost at design, the cost at build, and the cost at operation. The team fills the table for each decision and selects the option with the best trade-off profile for their constraints.

### Build, buy, or extend {#ch-dec-build-buy}

The first decision is whether to build the agent system from scratch, buy a hosted platform, or extend an existing framework. This decision constrains every subsequent decision because it determines the team's control over the tool surface, the security model, the observability surface, and the cost model.

TABLE: ch-dec-bbe | Build, buy, or extend decision matrix
| Option | Control | Time to first deploy | Security control | Cost model | Best when |
|:-------|:-------|:--------------------|:----------------|:-----------|:----------|
| Build from scratch | Full | Slow (weeks to months) | Full | Fixed (engineering cost) | Security or compliance requires full control |
| Buy hosted platform | Low | Fast (days to weeks) | Provider-dependent | Variable (per-request) | Speed matters more than control |
| Extend framework | Medium | Medium (weeks) | Shared with framework | Mixed | Core logic is standard, edge cases are custom |

**AEGIS PATTERN**: The aegis-agent repository chose "build from scratch" because the security model -- local-first, human approval, no external network calls -- required control that no hosted platform provided. The cost was engineering time; the benefit was a system where every security property is verifiable in the codebase. See `https://github.com/aminazimi42-coder/aegis-agent`.

EXAMPLE: A team building an internal tool-summarization agent for a regulated industry chooses "build from scratch" because the regulator requires that no agent data leaves the corporate network. The constraint makes "buy" impossible and "extend" risky because the framework's data flow must be audited line by line. The cost is six months of engineering; the benefit is a system that passes the regulatory audit on the first try.

EXAMPLE: A team building a customer-support agent for a consumer product chooses "buy hosted platform" because the time to market is the primary constraint and the security model is standard: the agent reads customer messages and writes responses, with no access to internal systems. The cost is a per-request fee; the benefit is a deployment in two weeks.

### Local-first versus cloud {#ch-dec-local-cloud}

The second decision is whether the system runs locally on the operator's machine or in a cloud environment. This decision constrains the security model, the cost model, and the deployment topology.

TABLE: ch-dec-lc | Local-first versus cloud decision matrix
| Dimension | Local-first | Cloud |
|:----------|:-----------|:------|
| Data residency | Data stays on the operator's machine | Data is on the provider's infrastructure |
| Network surface | No external network calls by default | Network calls are the default |
| Cost model | Fixed (engineering, hardware) | Variable (compute, storage, egress) |
| Scaling | Limited to one machine | Scales with cloud resources |
| Security boundary | Operating system and file system | Cloud IAM and network policies |
| Observability | Local logs and files | Cloud monitoring and tracing |
| Failure domain | Single machine | Cloud region or availability zone |

**AEGIS PATTERN**: The aegis-agent repository is local-first: data stays under `$HOME/.aegis` or `AEGIS_DATA_DIR`, the system runs on `127.0.0.1:8741`, and the default LLM provider is Echo -- an offline provider that uses no network calls. The cloud is available as an optional HTTP adapter, but it is not the default and it falls back to Echo when unreachable. This design makes the security boundary the operating system and file system, not a cloud IAM policy. See the repository README for the local-first design rationale.

EXAMPLE: A team building a financial advisory agent chooses local-first because the agent processes client portfolios that must not leave the analyst's machine. The cost is that the agent cannot scale beyond one analyst; the benefit is that the security audit is a file-system permission check, not a cloud IAM review.

EXAMPLE: A team building a content moderation agent chooses cloud because the agent processes thousands of user submissions per hour and the scaling requirement is beyond what a single machine can handle. The cost is a cloud IAM review and a network security audit; the benefit is automatic scaling and a managed observability stack.

### Single-tenant versus multi-tenant {#ch-dec-tenant}

The third decision is whether the system serves one tenant or many. This decision constrains the state model, the security model, and the cost model.

TABLE: ch-dec-st | Single-tenant versus multi-tenant decision matrix
| Dimension | Single-tenant | Multi-tenant |
|:----------|:-------------|:-------------|
| State isolation | Full (one data directory) | Shared infrastructure, isolated data |
| Security boundary | Operating system | Tenant boundary in the application |
| Cost model | Fixed per tenant | Shared infrastructure cost |
| Complexity | Low | High (tenant routing, isolation, quotas) |
| Failure domain | One tenant | All tenants (shared infrastructure) |
| Compliance | Simple (one tenant) | Complex (per-tenant audit) |

**AEGIS PATTERN**: The aegis-agent repository is single-tenant: one operator, one profile, one data directory. The tenant binding is explicit in the entitlement file -- a signed local file that is tenant-bound so a foreign tenant's entitlement never applies. The multi-tenant complexity is avoided because the system serves one operator. The trade-off is that the system does not scale to multiple operators without a redesign. See the repository for the tenant binding mechanism.

### Approval gate design {#ch-dec-gate}

The fourth decision is how the approval gate is designed: who approves, what they see, and how the approval is bound to the action. This decision constrains the security model, the tool surface, and the operational protocol.

TABLE: ch-dec-gate-table | Approval gate design decision matrix
| Dimension | Human-in-the-loop | Human-on-the-loop | Autonomous |
|:----------|:-----------------|:------------------|:-----------|
| Approval | Every action | Sampled or policy-based | None |
| Latency | Human response time | Near-real-time | Machine speed |
| Risk | Low (human catches errors) | Medium (sampling may miss) | High (no human check) |
| Cost | Human time per action | Human time per sample | Engineering and evaluation cost |
| Best when | Actions are consequential | Volume is high, risk is moderate | Risk is low and well-understood |

**AEGIS PATTERN**: The aegis-agent repository uses human-in-the-loop: every action requires an explicit Approve click from the operator. The approval is bound to the SHA-256 digest of the action payload -- a hash-bound approve -- so the operator approves a specific action, not a class of actions. The approval is recorded with the actor and timestamp. The trade-off is that the system cannot execute without the operator present; the benefit is that no action executes without human review. See `https://github.com/aminazimi42-coder/aegis-agent` for the hash-bound approve mechanism.

EXAMPLE: A team building an agent that sends customer emails chooses human-in-the-loop for the send action because the cost of a wrong email is a customer trust violation. The latency cost is acceptable because the volume is ten emails per day.

EXAMPLE: A team building an agent that classifies support tickets chooses autonomous for the classification action because the risk is low (the classification is reviewed by a human later) and the volume is high (thousands per day). The cost is an evaluation harness that verifies the classification accuracy; the benefit is real-time classification.

### State backend selection {#ch-dec-state}

The fifth decision is where state lives: a local file system, a relational database, a document store, or a key-value store. This decision constrains the deployment topology, the reliability model, and the operational protocol.

TABLE: ch-dec-state-table | State backend decision matrix
| Backend | Isolation | Durability | Query | Operational cost | Best when |
|:-------|:---------|:----------|:------|:-----------------|:----------|
| Local file system | Full (one machine) | Machine-dependent | File scan | Low | Local-first, small data |
| SQLite | Full (one file) | File-system | SQL | Low | Local-first, structured data |
| PostgreSQL | Shared (database) | Database replication | SQL | Medium | Cloud, relational data |
| Redis | Shared (cluster) | Memory or persistence | Key-value | Medium | Cache, session state |
| DynamoDB | Shared (cloud) | Cloud-managed | Key-value | Low (managed) | Cloud, high-scale KV |

**AEGIS PATTERN**: The aegis-agent repository uses SQLite under `AEGIS_DATA_DIR` for persistence and local markdown files for receipts and work products. The state model is simple: a tenant profile, an action history, and a quota ledger. The SQLite database handles structured queries; the markdown files handle human-readable artifacts. The trade-off is that the state is limited to one machine; the benefit is that the state is inspectable with standard tools and the durability is the file system's. See the repository for the persistence model.

### LLM provider strategy {#ch-dec-llm}

The sixth decision is how the LLM provider is configured: which provider, what model, what fallback, and what cost control. This decision constrains the cost model, the reliability model, and the evaluation harness.

TABLE: ch-dec-llm-table | LLM provider strategy decision matrix
| Strategy | Default provider | Fallback | Cost control | Best when |
|:---------|:---------------|:---------|:-------------|:----------|
| Local-first with Echo | Offline Echo | None | Zero cost | Development, testing, demos |
| Single provider | One cloud LLM | Echo or error | API quota | Production with known provider |
| Multi-provider | Primary cloud | Secondary cloud | Per-provider quota | Production requiring availability |
| Provider-agnostic | Configurable | Configurable | Global quota | Production requiring flexibility |

**AEGIS PATTERN**: The aegis-agent repository uses a provider-agnostic strategy with Echo as the default. The `EchoProvider` is the offline default -- it uses no paid LLM tokens. The optional HTTP adapter allows a cloud LLM to be configured via environment variables, but it falls back to Echo when the cloud is unreachable. The `AGENT_LLM_BACKEND=ollama` alias provides an alternative local HTTP path. The quota ledger in `quota.json` tracks a monthly allowance, and remaining zero keeps `complete_safe` on Echo. See the repository for the provider abstraction and the quota ledger.

EXAMPLE: A team building a production agent with a strict monthly budget chooses single-provider with a per-request cost cap. The cost control is a quota ledger that decrements on each request and falls back to a cached response when the quota is exhausted. The trade-off is that the agent degrades to cached responses at month-end; the benefit is that the monthly cost is bounded.

### Tool surface design {#ch-dec-tools}

The seventh decision is how the tool surface is designed: how many tools, what granularity, what authorization, and what failure handling. This decision constrains the security model, the evaluation harness, and the reliability patterns.

TABLE: ch-dec-tools-table | Tool surface design decision matrix
| Dimension | Fine-grained | Coarse-grained |
|:----------|:------------|:---------------|
| Tool count | Many small tools | Few large tools |
| Authorization | Per-tool authorization | Per-surface authorization |
| Failure isolation | One tool fails, others continue | One tool fails, surface fails |
| Evaluation | Many test cases per tool | Few test cases, each complex |
| Security | Many attack surfaces to audit | Few attack surfaces, each complex |
| Composability | High (tools compose) | Low (tools are monolithic) |

**AEGIS PATTERN**: The aegis-agent repository uses a coarse-grained tool surface: six specialists, each with a defined propose-only authority. The tools are the specialists (Alina, Kian, Bita, Aylin, Ahmad, Amin), and each proposes actions within its domain. The authorization is per-specialist: each specialist can only propose, not execute. The failure isolation is high because a specialist's failure does not affect the other specialists. See the repository for the specialist definitions.

### Decision protocol {#ch-dec-protocol}

PROTOCOL: Architecture decision protocol. Follow this protocol for each architecture decision.

1. Name the decision and the phase where it is made.
2. List the options from the decision table.
3. List the constraints from the project context.
4. For each option, evaluate the trade-off against each constraint.
5. Record the cost at each phase: design, build, operation.
6. Select the option with the best trade-off profile.
7. Record the decision in the architecture decision record with the date, the decision-maker, and the rationale.
8. If the decision is reversed later, record the reversal and the reason in the same record.

## Decision record template {#ch-dec-record}

Every architecture decision should be recorded in an architecture decision record (ADR). The following template is the minimum structure.

TABLE: ch-dec-adr | Architecture decision record template
| Field | Value |
|:------|:------|
| Decision ID | Unique identifier (e.g., ADR-001) |
| Date | Date the decision was made |
| Decision-maker | Person or role who made the decision |
| Decision | The option selected |
| Options considered | The other options evaluated |
| Constraints | The constraints that drove the decision |
| Rationale | Why this option was selected |
| Cost at design | Engineering time in the design phase |
| Cost at build | Engineering time in the build phase |
| Cost at operation | Operational cost in production |
| Reversal criteria | Conditions under which the decision should be revisited |

EXAMPLE: ADR-001: State backend. Decision: SQLite. Options considered: SQLite, PostgreSQL, Redis. Constraints: local-first, single-tenant, no network calls. Rationale: SQLite is local, requires no network, and provides SQL queries for the structured data. Cost at design: two hours. Cost at build: one day (schema, migrations). Cost at operation: near-zero (file-system backups). Reversal criteria: if the system becomes multi-tenant, switch to PostgreSQL.

## Checklist: decision framework completeness {#ch-dec-checklist}

- [ ] Build, buy, or extend decision made and recorded
- [ ] Local-first versus cloud decision made and recorded
- [ ] Single-tenant versus multi-tenant decision made and recorded
- [ ] Approval gate design decision made and recorded
- [ ] State backend selection decision made and recorded
- [ ] LLM provider strategy decision made and recorded
- [ ] Tool surface design decision made and recorded
- [ ] Every decision has an ADR with date, decision-maker, and rationale
- [ ] Every decision has a reversal criteria field
- [ ] Decisions are consistent with the cross-document dependencies from Chapter 2

KEY: Chapter summary. Seven architecture decisions shape a production agent system: build versus buy, local versus cloud, single versus multi-tenant, approval gate design, state backend, LLM provider, and tool surface. Each decision is a trade-off with costs at different phases. A decision framework with a decision table and an ADR template makes the trade-offs explicit and the decisions reversible with a recorded rationale.

# Operational Playbooks and Runbooks {#ch-ops}

OBJECTIVES: Apply operational playbooks for daily operations, incident response, cost management, and security incidents. || Use runbooks as step-by-step procedures for specific operational situations. || Understand the escalation protocol and when to invoke it.

## Why this exists {#ch-ops-why}

A production agent system is not finished when it is deployed. It is finished when the operational practices are in place, tested, and ready to execute without improvisation. The six preceding documents address the design and implementation concerns; this chapter addresses the operational concerns that arise when the system is running and when things go wrong.

This chapter exists because operational improvisation is the most common cause of prolonged outages and cost overruns in agent systems. An operator who encounters an incident for the first time, without a tested runbook, will improvise a response that is slower, riskier, and more error-prone than a tested procedure. The runbooks in this chapter are not documentation -- they are operational procedures that are tested with simulated incidents and refined until they work under pressure.

**PRINCIPLE**: A runbook that has not been tested with a simulated incident is not a runbook. It is a draft. The operational phase is not complete until every runbook has been exercised at least once in a simulation.

## How it is executed {#ch-ops-how}

The operational layer is executed through four runbooks: daily operations, incident response, cost management, and security incident response. Each runbook is a numbered procedure with a defined trigger, a defined exit condition, and a defined escalation path. The runbooks are tested in the operate phase and refined based on the test results.

### Daily operations runbook {#ch-ops-daily}

The daily operations runbook covers the routine procedures that an operator performs every day: startup, health check, monitoring review, and shutdown.

TABLE: ch-ops-daily-table | Daily operations runbook
| Step | Action | Verification | Time |
|:-----|:-------|:-------------|:-----|
| 1 | Start the system | Health endpoint returns 200 | Under 30 seconds |
| 2 | Check the health endpoint | `/health` returns status JSON | 10 seconds |
| 3 | Review the metrics dashboard | Token usage within quota | 2 minutes |
| 4 | Review the action log | No unexpected actions | 5 minutes |
| 5 | Verify the approval gate | Test action requires approval | 1 minute |
| 6 | Shut down the system | Health endpoint returns 503 | Under 10 seconds |

**AEGIS PATTERN**: The aegis-agent daily start is `scripts/start_operator.sh` with `AEGIS_DATA_DIR` set, binding to `127.0.0.1:8741`. The health check is the local `/health` probe. The operator page shows the local tier and expiry, or the Echo-limited phrase when the entitlement file is missing, expired, mutated, or bound to another tenant. The shutdown is the Quit Engine button, which POSTs `/api/v1/twin/quit` and sends SIGTERM to the process on port 8741. See `https://github.com/aminazimi42-coder/aegis-agent` for the start and quit procedures.

### Incident response runbook {#ch-ops-incident}

The incident response runbook covers the procedures for detecting, triaging, mitigating, and resolving incidents. An incident is any event that degrades the system's ability to serve its purpose: an elevated error rate, a cost spike, a security event, or a functional failure.

TABLE: ch-ops-incident-table | Incident response runbook
| Step | Action | Trigger | Exit condition |
|:-----|:-------|:-------|:----------------|
| 1 | Detect | Alert fires or operator observes degradation | Incident is confirmed |
| 2 | Triage | Classify severity (S1, S2, S3, S4) | Severity is assigned |
| 3 | Communicate | Notify stakeholders per severity | All notified |
| 4 | Mitigate | Apply the mitigation from the failure catalog | Degradation is stopped |
| 5 | Resolve | Fix the root cause | System is healthy |
| 6 | Review | Write a post-incident review | Review is approved |

The severity levels are defined as follows:

TABLE: ch-ops-severity-table | Incident severity levels
| Level | Definition | Response time | Escalation |
|:------|:-----------|:--------------|:-----------|
| S1 | System is down or data is at risk | Immediate | On-call plus backup |
| S2 | Major feature is broken | Under 30 minutes | On-call |
| S3 | Minor feature is degraded | Under 2 hours | On-call |
| S4 | Cosmetic or non-urgent | Next business day | Ticket |

EXAMPLE: An agent system that sends customer emails experiences an S2 incident: the email tool returns a 500 error on every call. The on-call engineer follows the incident response runbook: detects the error from the monitoring dashboard, classifies it as S2 (major feature broken), notifies the team lead, mitigates by disabling the email tool (the agent continues to propose but cannot execute), resolves by fixing the SMTP configuration, and writes a post-incident review documenting the timeline and the root cause.

EXAMPLE: An agent system that processes financial transactions experiences an S1 incident: the cost spike alert fires because the LLM provider changed its pricing model and the daily cost is ten times the expected amount. The on-call engineer follows the incident response runbook: detects the cost spike from the cost monitoring dashboard, classifies it as S1 (data is at risk because the budget is exhausted), notifies the system owner, mitigates by switching to the Echo fallback provider, resolves by updating the cost model with the new pricing, and writes a post-incident review recommending a pricing-change alert.

### Cost management runbook {#ch-ops-cost}

The cost management runbook covers the procedures for monitoring, controlling, and adjusting the cost of running the agent system. Cost is a first-class operational concern because agent systems consume variable resources (LLM tokens) that can spike without warning.

TABLE: ch-ops-cost-table | Cost management runbook
| Step | Action | Frequency | Trigger |
|:-----|:-------|:----------|:--------|
| 1 | Review the cost dashboard | Daily | Routine |
| 2 | Check the quota ledger | Daily | Routine |
| 3 | Compare actual vs. budgeted | Weekly | Routine |
| 4 | Adjust quotas if needed | Monthly | Budget review |
| 5 | Alert on cost spike | Real-time | Cost exceeds threshold |
| 6 | Switch to fallback provider | Real-time | Quota exhausted |

**AEGIS PATTERN**: The aegis-agent cost management uses a local `quota.json` under `AEGIS_DATA_DIR` that tracks a monthly allowance. When the remaining quota is zero, `complete_safe` stays on Echo -- the offline default that uses no paid LLM tokens. The `http_token_cost` field in the status JSON reports the token cost as an integer that is zero on Echo, providing a real-time cost signal without cloud billing. The trade-off is that the agent degrades to Echo quality when the quota is exhausted; the benefit is that the monthly cost is bounded. See the repository for the quota ledger and the cost reporting.

EXAMPLE: A team operating a content-generation agent reviews the cost dashboard daily. On a Tuesday, the dashboard shows a 300 percent increase in daily token usage. The engineer follows the cost management runbook: reviews the quota ledger, finds the quota is 60 percent consumed with 18 days remaining in the cycle, adjusts the daily cap to extend the quota, and adds a cost-spike alert at 200 percent of the daily average. The root cause is a change in the content template that increased the average prompt length.

### Security incident response runbook {#ch-ops-security}

The security incident response runbook covers the procedures for responding to security events: unauthorized access, secret leakage, tool misuse, or approval gate bypass.

TABLE: ch-ops-security-table | Security incident response runbook
| Step | Action | Trigger | Exit condition |
|:-----|:-------|:-------|:----------------|
| 1 | Detect | Alert or audit log shows unauthorized action | Incident is confirmed |
| 2 | Contain | Disable the affected tool or path | Unauthorized action is stopped |
| 3 | Assess | Determine the scope of the breach | Scope is documented |
| 4 | Eradicate | Remove the vulnerability | Vulnerability is fixed |
| 5 | Recover | Restore the system to a known-good state | System is verified |
| 6 | Review | Write a security post-incident review | Review is approved |
| 7 | Notify | Notify affected parties per policy | All parties notified |

NOTE: The security incident response runbook differs from the general incident response runbook in two ways: containment comes before assessment (to prevent further unauthorized actions), and notification is an explicit step (because security incidents may have regulatory or contractual notification obligations).

**AEGIS PATTERN**: The aegis-agent security model includes `complete_safe` and `redact_secrets` guards that prevent secrets from entering the agent's output. The tool-output writes are caged to `AEGIS_DATA_DIR` -- writes are rejected unless the resolved path is inside the data directory, preventing escape into the git worktree or the file system. The approval gate binds approvals to the SHA-256 of the action payload, preventing an approval from being replayed for a different action. The local entitlement file is tenant-bound and signed, so a foreign tenant's entitlement never applies. See `https://github.com/aminazimi42-coder/aegis-agent` for the security guards and the caged writes.

### Deployment runbook {#ch-ops-deploy}

The deployment runbook covers the procedures for deploying a new version of the agent system: pre-deployment checks, the deployment itself, post-deployment verification, and rollback.

TABLE: ch-ops-deploy-table | Deployment runbook
| Step | Action | Verification | Time |
|:-----|:-------|:-------------|:-----|
| 1 | Run the regression suite | All tests pass | 10 minutes |
| 2 | Build the PDF or artifact | Build exits 0 | 5 minutes |
| 3 | Verify the audit | All 16 checks pass | 2 minutes |
| 4 | Deploy the new version | Health endpoint returns 200 | Under 5 minutes |
| 5 | Run the smoke tests | Smoke tests pass | 5 minutes |
| 6 | Monitor for 30 minutes | No alerts fire | 30 minutes |
| 7 | If any check fails, roll back | Rollback procedure executed | Under 5 minutes |

### Rollback runbook {#ch-ops-rollback}

The rollback runbook covers the procedures for reverting to the previous version when the deployment fails or the new version causes issues.

TABLE: ch-ops-rollback-table | Rollback runbook
| Step | Action | Verification |
|:-----|:-------|:-------------|
| 1 | Detect the failure | Alert or smoke test failure |
| 2 | Decide to roll back | On-call engineer approves |
| 3 | Revert to the previous version | Health endpoint returns 200 |
| 4 | Verify the state | State is at the previous version |
| 5 | Notify the team | Rollback is communicated |
| 6 | Investigate the failure | Root cause is documented |

EXAMPLE: A team deploys a new version of the agent system. The regression suite passes, the build exits 0, and the audit passes. The deployment succeeds and the health endpoint returns 200. But during the 30-minute monitoring window, the error rate increases from 0.1 percent to 5 percent. The on-call engineer decides to roll back, reverts to the previous version, verifies the state, notifies the team, and investigates the root cause: a change in the tool contract validation that rejected valid inputs from a specific tool.

### Escalation protocol {#ch-ops-escalation}

The escalation protocol defines who is notified and when during an incident. The protocol is a table that maps severity to the escalation path.

TABLE: ch-ops-escalation-table | Escalation protocol
| Severity | First responder | Second responder | Third responder | Notification window |
|:---------|:---------------|:----------------|:---------------|:--------------------|
| S1 | On-call engineer | System owner | Engineering manager | Immediate |
| S2 | On-call engineer | System owner | -- | 30 minutes |
| S3 | On-call engineer | -- | -- | 2 hours |
| S4 | On-call engineer | -- | -- | Next business day |

PROTOCOL: Escalation protocol. Follow this protocol when an incident is detected.

1. The on-call engineer is the first responder for every incident.
2. For S1 incidents, the on-call engineer immediately escalates to the system owner and the engineering manager.
3. For S2 incidents, the on-call engineer escalates to the system owner if the incident is not resolved within 30 minutes.
4. For S3 and S4 incidents, the on-call engineer handles the incident and logs it in the ticket system.
5. Every escalation is recorded with the time, the person escalated to, and the reason.
6. No incident is closed without a post-incident review, regardless of severity.

## Protocol: runbook testing {#ch-ops-testing}

PROTOCOL: Runbook testing protocol. Follow this protocol in the operate phase.

1. Select a runbook to test (daily operations, incident response, cost, security, deployment, rollback).
2. Create a simulated scenario that triggers the runbook.
3. Execute the runbook step by step, recording the time for each step.
4. Record any step that fails, is unclear, or takes longer than expected.
5. Revise the runbook based on the test results.
6. Re-test the revised runbook.
7. The runbook is considered tested when it can be executed without revision.
8. Repeat for every runbook.

## Checklist: operational readiness {#ch-ops-checklist}

- [ ] Daily operations runbook written and tested
- [ ] Incident response runbook written and tested with a simulated incident
- [ ] Cost management runbook written and tested with a simulated cost spike
- [ ] Security incident response runbook written and tested with a simulated security event
- [ ] Deployment runbook written and tested with a real deployment
- [ ] Rollback runbook written and tested with a simulated deployment failure
- [ ] Escalation protocol defined with severity levels and notification windows
- [ ] Every runbook has a defined trigger, exit condition, and escalation path
- [ ] Post-incident review template ready and reviewed
- [ ] All runbooks tested in the operate phase before the system goes live

KEY: Chapter summary. The operational layer consists of six runbooks: daily operations, incident response, cost management, security incident response, deployment, and rollback. Each runbook is a tested procedure with a trigger, an exit condition, and an escalation path. An untested runbook is a draft, not a runbook. The escalation protocol maps severity to the notification path. No incident is closed without a post-incident review.

# Common Failure Patterns and Recovery {#ch-failures}

OBJECTIVES: Identify the common failure patterns in production agent systems. || Apply the recovery procedure for each failure pattern. || Use the post-incident review template to capture root causes and preventive actions.

## Why this exists {#ch-fail-why}

The failure modes of a production agent system are not random. They cluster into patterns that recur across systems, teams, and deployment topologies. The six preceding documents describe the failure modes of each concern individually -- the Foundations document describes boundary failures, the Tooling document describes tool contract violations, the Security document describes credential leakage, the Evaluation document describes metric blindness, the Reliability document describes cascade failures, and the Deployment document describes cost overruns. This chapter integrates those failure modes into a unified catalog with recovery procedures.

This chapter exists because the recovery procedure for a failure pattern is more useful than the failure description alone. A team that knows the failure pattern but does not have a tested recovery procedure will improvise under pressure, and improvisation under pressure is the most common cause of prolonged outages. The recovery procedures in this chapter are the operational counterpart to the runbooks in Chapter 4 -- they are the specific steps for each failure pattern, not the general incident response protocol.

**PRINCIPLE**: Every failure pattern has a recovery procedure. The recovery procedure is tested before the failure occurs, not during it. A team that waits for the failure to occur before writing the recovery procedure will lose time that the failure cannot afford.

## How it is executed {#ch-fail-how}

The failure catalog is organized into seven pattern classes, each with a cause, a symptom, a detection signal, a recovery procedure, and a prevention measure. The recovery procedures are referenced by the incident response runbook in Chapter 4: when an incident is classified, the on-call engineer looks up the failure pattern and executes the recovery procedure.

### Failure pattern catalog {#ch-fail-catalog}

TABLE: ch-fail-catalog-table | Failure pattern catalog
| ID | Pattern | Cause | Symptom | Severity |
|:---|:--------|:------|:--------|:---------|
| F1 | Silent execution failure | Tool returns success but action fails | Action appears complete but is not | S2 |
| F2 | Approval bypass | Action executes without approval | Audit log shows unapproved execution | S1 |
| F3 | Cost runaway | LLM usage spikes without limit | Daily cost exceeds budget | S1 |
| F4 | Secret leakage | Secret appears in agent output or logs | Secret in plaintext in logs or receipts | S1 |
| F5 | State corruption | State becomes inconsistent | Agent uses stale or wrong data | S2 |
| F6 | Tool misuse | Tool called with invalid inputs | Tool returns error or wrong result | S3 |
| F7 | Cascade failure | One tool's failure triggers others | Multiple tools fail in sequence | S2 |

### F1: Silent execution failure {#ch-fail-f1}

A silent execution failure occurs when a tool returns a success status but the action it was supposed to perform did not complete. The cause is usually a missing postcondition check in the tool contract: the tool returns success based on the API response code, but the API returned success without performing the action (a known behavior in some email APIs, file systems, and message queues).

TABLE: ch-fail-f1-table | F1 -- Silent execution failure
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing postcondition verification in the tool |
| Symptom | Action appears complete but the effect is absent |
| Detection | Post-execution verification check fails |
| Recovery | Re-execute the action with postcondition verification |
| Prevention | Add postcondition checks to every tool contract |

**AEGIS PATTERN**: The aegis-agent repository prevents silent execution failures by writing a local markdown receipt under `AEGIS_DATA_DIR` for every approved action. The receipt is the postcondition: if the receipt is not written, the action did not complete. The `receipts/{action_id}.md` file is the evidence that the action executed. The tool-output writes are caged to `AEGIS_DATA_DIR`, so a write that escapes the data directory is rejected, providing a structural guard against silent failures. See `https://github.com/aminazimi42-coder/aegis-agent`.

EXAMPLE: An agent system sends customer notifications via an email API that returns 200 even when the email is queued but not sent. The tool contract does not verify the postcondition (email delivered). The operator sees a success status in the dashboard, but the customer never receives the email. Recovery: re-send the email with a postcondition check that verifies delivery via the API's delivery status endpoint. Prevention: update the tool contract to require delivery verification, not just API success.

### F2: Approval bypass {#ch-fail-f2}

An approval bypass occurs when an action executes without the required human approval. The cause is usually a missing or incorrect authorization check in the execution path: the approval gate is present in the primary path but absent in a secondary path, or the approval is cached and reused for a different action.

TABLE: ch-fail-f2-table | F2 -- Approval bypass
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing authorization check on a code path |
| Symptom | Audit log shows an action without an approval record |
| Detection | Audit log review or automated alert |
| Recovery | Disable the affected path, review all actions on that path |
| Prevention | Bind every approval to the action hash; check on every path |

**AEGIS PATTERN**: The aegis-agent repository prevents approval bypass by binding approvals to the SHA-256 digest of the action payload. The approval is not for a class of actions -- it is for a specific action with a specific payload. A different payload requires a new approval, even if the action type is the same. The approve and reject notes write a feedback row with the actor and timestamp, creating an audit trail for every approval decision. See the repository for the hash-bound approve mechanism.

EXAMPLE: An agent system has two execution paths: a primary path that requires approval and a maintenance path that bypasses approval for system updates. A bug in the routing logic sends a production action through the maintenance path, executing it without approval. Recovery: disable the maintenance path, review all actions that used it, and re-approve any that should have been approved. Prevention: add the authorization check to every path, not just the primary path.

### F3: Cost runaway {#ch-fail-f3}

A cost runaway occurs when the LLM usage spikes without a limit, causing the daily or monthly cost to exceed the budget. The cause is usually a missing or incorrect quota check, a change in the LLM provider's pricing, or a loop in the agent's logic that makes repeated calls.

TABLE: ch-fail-f3-table | F3 -- Cost runaway
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing quota check, pricing change, or logic loop |
| Symptom | Daily cost exceeds the budget or the historical average |
| Detection | Cost monitoring alert or dashboard review |
| Recovery | Switch to the fallback provider, cap the quota |
| Prevention | Quota ledger, cost-spike alert, fallback provider |

**AEGIS PATTERN**: The aegis-agent repository prevents cost runaway with a local `quota.json` under `AEGIS_DATA_DIR` that tracks a monthly allowance. When the remaining quota is zero, `complete_safe` stays on Echo -- the offline default that uses zero paid tokens. The `http_token_cost` field in the status JSON reports the token cost as an integer that is zero on Echo. The trade-off is that the agent degrades to Echo quality when the quota is exhausted; the benefit is a bounded monthly cost. See the repository for the quota ledger and the Echo fallback.

EXAMPLE: An agent system that summarizes customer feedback enters a logic loop: the summarization tool calls itself recursively on its own output, making thousands of LLM calls per hour. The cost monitoring alert fires when the daily cost exceeds the threshold. Recovery: switch to the Echo fallback provider, fix the loop by adding a recursion depth limit to the tool contract, and re-enable the cloud provider. Prevention: add a depth limit to the tool contract and a per-action call count to the quota ledger.

### F4: Secret leakage {#ch-fail-f4}

Secret leakage occurs when a secret (API key, password, token, credential) appears in the agent's output, logs, or receipts. The cause is usually a missing redaction step in the output pipeline or a tool that returns secret values in its output.

TABLE: ch-fail-f4-table | F4 -- Secret leakage
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing redaction in the output pipeline |
| Symptom | Secret in plaintext in logs, receipts, or agent output |
| Detection | Secret scanner on logs and receipts |
| Recovery | Rotate the leaked secret, audit all logs for exposure |
| Prevention | Redact secrets before logging; caged tool output |

**AEGIS PATTERN**: The aegis-agent repository prevents secret leakage with `redact_secrets` -- a guard that strips secrets from the agent's output before it is written or displayed. The `complete_safe` guard ensures that the completion is safe before it is returned. The tool-output writes are caged to `AEGIS_DATA_DIR`, so a write that attempts to escape the data directory is rejected. The entitlement file is signed and tenant-bound, and a missing, expired, or mutated file stays Echo-limited. See `https://github.com/aminazimi42-coder/aegis-agent` for the redaction and caged-write mechanisms.

EXAMPLE: An agent system that manages cloud infrastructure has a tool that returns the current configuration, including the API keys in the configuration file. The tool does not redact the API keys, and they appear in the agent's output and the audit log. Recovery: rotate all exposed API keys, purge the audit log, and add a redaction step to the tool's output pipeline. Prevention: add `redact_secrets` to the tool contract's postcondition.

### F5: State corruption {#ch-fail-f5}

State corruption occurs when the agent's state becomes inconsistent: the state reflects an action that did not complete, or it does not reflect an action that did complete. The cause is usually a partial write, a race condition, or a missing transaction boundary.

TABLE: ch-fail-f5-table | F5 -- State corruption
| Aspect | Detail |
|:-------|:-------|
| Cause | Partial write, race condition, or missing transaction |
| Symptom | Agent uses stale, wrong, or inconsistent data |
| Detection | State consistency check or unexpected agent behavior |
| Recovery | Restore from the last known-good state |
| Prevention | Atomic writes, transaction boundaries, consistency checks |

**AEGIS PATTERN**: The aegis-agent repository prevents state corruption by using a local SQLite database under `AEGIS_DATA_DIR` with transactional writes. The action history, the tenant profile, and the quota ledger are all stored in the database with appropriate transaction boundaries. The receipts are markdown files, each written atomically. The state is consistent because every write is atomic. See the repository for the persistence model.

EXAMPLE: An agent system that tracks customer orders has a race condition: two actions update the same order simultaneously, and the second write overwrites the first. The state is corrupted because the order reflects only the second action. Recovery: restore the order from the audit log by replaying the actions in order. Prevention: add a transaction boundary around the order update, or use optimistic locking with a version number.

### F6: Tool misuse {#ch-fail-f6}

Tool misuse occurs when a tool is called with inputs that violate its preconditions: a required parameter is missing, a parameter is the wrong type, or a parameter is outside the valid range. The cause is usually a missing or incorrect precondition check in the tool contract.

TABLE: ch-fail-f6-table | F6 -- Tool misuse
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing or incorrect precondition check |
| Symptom | Tool returns error or wrong result |
| Detection | Tool error rate increases |
| Recovery | Fix the input validation, re-run the affected actions |
| Prevention | Preconditions in every tool contract, input validation |

**AEGIS PATTERN**: The aegis-agent repository prevents tool misuse by defining each specialist with a constrained propose-only authority. Each specialist proposes actions within its domain, and the proposals are validated before they reach the approval gate. The propose confidence is a local 0-100 integer; scores below 40 ask a clarifying question, but the action still requires approval. The conflict-why line surfaces a receipt-backed reason when a new ask collides with a prior action. See the repository for the propose validation.

EXAMPLE: An agent system has a tool that sends emails with a required `to` parameter. The agent calls the tool without the `to` parameter, and the tool returns a generic error. The error rate increases. Recovery: add input validation to the tool that rejects calls without the `to` parameter with a clear error message. Prevention: add the precondition to the tool contract and validate inputs before the tool executes.

### F7: Cascade failure {#ch-fail-f7}

A cascade failure occurs when one tool's failure triggers failures in other tools that depend on it. The cause is usually a missing circuit breaker or bulkhead between tools, so a failure in one tool propagates to its dependents.

TABLE: ch-fail-f7-table | F7 -- Cascade failure
| Aspect | Detail |
|:-------|:-------|
| Cause | Missing circuit breaker or bulkhead between tools |
| Symptom | Multiple tools fail in sequence |
| Detection | Multiple tool failures in a short window |
| Recovery | Disable the failing tool, allow dependents to degrade |
| Prevention | Circuit breakers, bulkheads, fallback behavior |

EXAMPLE: An agent system has three tools: a data fetch tool, a processing tool, and a storage tool. The data fetch tool fails because the external API is down. The processing tool fails because it has no data to process. The storage tool fails because it has no processed data to store. All three tools are down, but only one is the root cause. Recovery: disable the data fetch tool, switch the processing and storage tools to a fallback that uses cached data. Prevention: add a circuit breaker to the data fetch tool that trips after three consecutive failures, and a fallback behavior to the processing and storage tools that uses cached data when the fetch tool is unavailable.

### Failure detection signals {#ch-fail-signals}

The detection of a failure pattern depends on the signals that the system emits. The following table maps each failure pattern to its primary detection signal.

TABLE: ch-fail-signals-table | Failure detection signals
| Pattern | Primary signal | Secondary signal | Alert threshold |
|:--------|:---------------|:-----------------|:-----------------|
| F1 | Postcondition check fails | Receipt missing | Any occurrence |
| F2 | Audit log shows unapproved action | Approval count mismatch | Any occurrence |
| F3 | Cost exceeds daily threshold | Quota remaining below 10 percent | 200 percent of daily average |
| F4 | Secret scanner finds a match | Unexpected output pattern | Any occurrence |
| F5 | State consistency check fails | Unexpected agent behavior | Any occurrence |
| F6 | Tool error rate increases | Error pattern in logs | 5 percent of calls |
| F7 | Multiple tools fail in sequence | Correlated failure timestamps | 3 or more in 5 minutes |

### Post-incident review template {#ch-fail-postmortem}

Every incident, regardless of severity, should produce a post-incident review. The following template is the minimum structure.

TABLE: ch-fail-postmortem-table | Post-incident review template
| Field | Value |
|:------|:------|
| Incident ID | Unique identifier |
| Date | Date of the incident |
| Severity | S1, S2, S3, or S4 |
| Detection time | When the incident was detected |
| Resolution time | When the incident was resolved |
| Duration | Time from detection to resolution |
| Summary | One-paragraph description |
| Timeline | Chronological list of events |
| Root cause | The underlying cause |
| Contributing factors | Factors that worsened the impact |
| Recovery actions | What was done to resolve |
| Prevention actions | What will be done to prevent recurrence |
| Follow-up items | Action items with owners and due dates |

EXAMPLE: Incident ID INC-2026-001. Date: 2026-03-15. Severity: S2. Detection time: 14:32. Resolution time: 15:45. Duration: 73 minutes. Summary: The email tool returned 500 errors for all calls between 14:32 and 15:45, causing the agent to propose but not execute email actions. Timeline: 14:32 -- alert fires; 14:35 -- on-call engineer acknowledges; 14:40 -- email tool disabled; 14:50 -- SMTP configuration checked; 15:10 -- configuration fixed; 15:20 -- email tool re-enabled; 15:45 -- monitoring window closed, no further errors. Root cause: the SMTP server's TLS certificate expired, and the email tool did not handle the TLS error gracefully. Contributing factors: no alert on certificate expiry, no fallback email provider. Recovery actions: disabled the email tool, updated the TLS certificate, re-enabled the tool. Prevention actions: add a certificate expiry alert 30 days before expiry, add a fallback email provider, add a graceful TLS error handler to the email tool. Follow-up items: certificate monitoring (owner: ops team, due: 2026-03-22), fallback provider evaluation (owner: engineering, due: 2026-04-01).

## Protocol: failure pattern response {#ch-fail-protocol}

PROTOCOL: Failure pattern response protocol. Follow this protocol when a failure is detected.

1. Identify the failure pattern from the catalog (F1 through F7).
2. Classify the severity using the incident severity table from Chapter 4.
3. Execute the recovery procedure for the identified pattern.
4. Record the incident in the incident log with the pattern ID and severity.
5. After resolution, write a post-incident review using the template.
6. Assign follow-up items with owners and due dates.
7. Review the follow-up items at the next operational review.

## Checklist: failure pattern readiness {#ch-fail-checklist}

- [ ] Failure pattern catalog documented for F1 through F7
- [ ] Recovery procedure written and tested for each pattern
- [ ] Detection signals configured for each pattern
- [ ] Alert thresholds set for each pattern
- [ ] Post-incident review template ready
- [ ] Every incident produces a post-incident review
- [ ] Follow-up items tracked with owners and due dates
- [ ] Root cause analysis conducted for every S1 and S2 incident
- [ ] Prevention actions implemented and verified
- [ ] Failure patterns reviewed at every operational review

KEY: Chapter summary. Seven failure patterns recur in production agent systems: silent execution failure, approval bypass, cost runaway, secret leakage, state corruption, tool misuse, and cascade failure. Each pattern has a cause, a symptom, a detection signal, a recovery procedure, and a prevention measure. The recovery procedures are tested before the failure occurs. Every incident produces a post-incident review with root cause, contributing factors, and prevention actions.

# Mapping to aegis-agent as a Complete Reference {#ch-aegis}

OBJECTIVES: Map every implementation concern from the preceding chapters to a concrete pattern in the aegis-agent repository. || Use the aegis-agent repository as a living reference for implementation decisions. || Understand the complete architecture of aegis-agent and how each component maps to the implementation sequence.

## Why this exists {#ch-aegis-why}

The six preceding documents and the five preceding chapters of this document describe the concerns of a production agent system at an abstract level: tool contracts, approval gates, security boundaries, evaluation harnesses, reliability patterns, and deployment topologies. Each concern is described with principles, decision frameworks, and checklists, but the translation from principle to code is the gap that this chapter fills.

This chapter exists because a concrete, inspectable reference implementation is the most efficient way to verify that an abstract principle has been correctly understood. A reader who has read the tool contract principles in the Tooling document and the approval gate design in Chapter 3 can verify their understanding by examining the corresponding code in the aegis-agent repository. The repository is not a production system for the reader's use case -- it is a local-first cognitive-twin for a single operator -- but its design choices illustrate the implementation patterns because they were made under the same constraints: a single operator, local-first persistence, human approval before any action, and no external network calls without explicit configuration.

**PRINCIPLE**: A reference implementation is not a template to copy. It is a concrete example to study. The value is in understanding why each design choice was made, not in reproducing the choice in a different context.

## How it is executed {#ch-aegis-how}

The mapping is executed as a table that connects each implementation concern to the aegis-agent component that implements it. The table is organized by the six phases of the implementation sequence from Chapter 1, so a reader can trace each concern from its phase to its reference implementation.

### Repository overview {#ch-aegis-overview}

The aegis-agent repository at `https://github.com/aminazimi42-coder/aegis-agent` is a local-first cognitive-twin CLI built with FastAPI. It serves a single operator: the operator's profile is built in a Day-0 interview, six specialists propose actions within their domains, the operator reviews and approves or rejects each proposed action, and approved actions execute locally, writing receipts under `AEGIS_DATA_DIR`. No action executes without human approval. No external network call is made unless the operator explicitly configures an HTTP adapter.

The repository structure is:

TABLE: ch-aegis-structure | aegis-agent repository structure
| Path | Purpose |
|:-----|:--------|
| `core/twin_interview.py` | Day-0 interview that builds the tenant profile |
| `core/twin_actions.py` | Six specialists that propose actions |
| `app/` | FastAPI application, API routes, operator page |
| `core/` | Core logic: providers, guards, security, state |
| `agents/` | Agent role definitions |
| `tests/` | Test suite: propose, approve, reject, execute, receipt |
| `scripts/` | Start operator, pack, build installer, codesign |
| `docs/` | Documentation |
| `infra/` | Infrastructure configuration |
| `charts/aegis-agent/` | Helm chart for deployment |

### Pipeline mapping {#ch-aegis-pipeline}

The aegis-agent pipeline has five stages: Interview, Propose, Digest and approve, Execute, and Receipt. The following table maps each stage to the implementation concern it addresses.

TABLE: ch-aegis-pipeline-table | Pipeline stage mapping
| Stage | Implementation concern | aegis-agent component | Phase |
|:------|:----------------------|:----------------------|:------|
| Interview | System boundary, tenant profile | `core/twin_interview.py` | Foundation |
| Propose | Tool surface, specialist authority | `core/twin_actions.py` | Design |
| Digest and approve | Approval gate, hash binding | API layer | Build |
| Execute | Local execution, caged writes | Execution path | Build |
| Receipt | Audit trail, postcondition | `receipts/{action_id}.md` | Build |

~~~diagram
type: flow
id: fig-aegis-pipeline
caption: aegis-agent pipeline from interview to receipt
node interview: Interview | actor
node propose: Six specialists propose | process
node approve: Human approval gate | decision
node execute: Local execution | process
node receipt: Markdown receipt | store
edge interview -> propose: tenant profile
edge propose -> approve: proposed action
edge approve -> execute: approved action
edge execute -> receipt: action receipt
~~~

### Foundation mapping {#ch-aegis-foundation}

The foundation phase in Chapter 1 produces the system boundary, the stakeholder map, the risk register, and the scope statement. In the aegis-agent repository, the foundation is the Day-0 interview that builds the tenant profile.

**AEGIS PATTERN**: The interview in `core/twin_interview.py` builds a tenant profile that defines the operator's identity, timezone, and consent boundaries. The profile is the foundation artifact: it is the system boundary (what the operator has consented to), the stakeholder map (the operator is the sole stakeholder), the risk register (the consent boundaries encode the risk tolerance), and the scope statement (the profile defines what the agent will and will not do for this operator). The profile survives restarts, so the foundation is durable. See `https://github.com/aminazimi42-coder/aegis-agent`.

TABLE: ch-aegis-foundation-table | Foundation mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| System boundary | Tenant profile | Identity, timezone, consent boundaries |
| Stakeholder map | Operator (sole stakeholder) | Single-tenant design |
| Risk register | Consent boundaries | Encoded in the profile |
| Scope statement | Specialist domains | Six domains, each propose-only |

### Design mapping {#ch-aegis-design}

The design phase in Chapter 1 produces the tool contracts, the state model, the approval gate specification, the security threat model, and the observability plan. In the aegis-agent repository, the design is the specialist definitions, the state model, the approval gate, the security model, and the status reporting.

**AEGIS PATTERN**: The six specialists (Alina, Kian, Bita, Aylin, Ahmad, Amin) are the tool surface. Each specialist has a defined domain and a propose-only authority: no specialist can execute, only propose. The state model is the tenant profile and the action history, stored in SQLite under `AEGIS_DATA_DIR`. The approval gate is the hash-bound approve: the operator approves a specific action by its SHA-256 digest, not a class of actions. The security model is the local-first constraint: no external network calls without explicit configuration, tool-output writes caged to `AEGIS_DATA_DIR`, secrets redacted by `redact_secrets`, and the `complete_safe` guard. The observability is the status JSON with `duration_ms` and `http_token_cost` fields. See the repository for each component.

TABLE: ch-aegis-design-table | Design mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| Tool contracts | Six specialists | Each with domain and propose-only authority |
| State model | SQLite under AEGIS_DATA_DIR | Tenant profile, action history, quota |
| Approval gate spec | Hash-bound approve | SHA-256 of the action payload |
| Security threat model | Local-first, caged writes | redact_secrets, complete_safe, AEGIS_DATA_DIR |
| Observability plan | Status JSON | duration_ms, http_token_cost |

### Build mapping {#ch-aegis-build}

The build phase in Chapter 1 implements the design: the tool functions, the state backend, the approval gate, the security enforcement, and the observability instrumentation. In the aegis-agent repository, the build is the implemented specialists, the SQLite persistence, the API routes, the security guards, and the status reporting.

**AEGIS PATTERN**: The build implements the six specialists in `core/twin_actions.py`, each with its propose-only logic. The approval gate is in the API layer: the operator POSTs an approval, the gate verifies the hash binding, and the approved action is recorded with the actor and timestamp. The security enforcement includes `complete_safe` (ensures the completion is safe), `redact_secrets` (strips secrets from output), and the caged writes (tool-output writes are rejected unless inside `AEGIS_DATA_DIR`). The observability reports `duration_ms` for the local process window and `http_token_cost` as an integer that is zero on Echo. See `https://github.com/aminazimi42-coder/aegis-agent`.

TABLE: ch-aegis-build-table | Build mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| Implemented tools | core/twin_actions.py | Six specialists, each propose-only |
| State backend | SQLite under AEGIS_DATA_DIR | Transactional writes |
| Approval gate | API layer | Hash-bound, actor and timestamp recorded |
| Security enforcement | complete_safe, redact_secrets | Guards on every output path |
| Observability | Status JSON | duration_ms, http_token_cost |

### Test mapping {#ch-aegis-test}

The test phase in Chapter 1 builds the evaluation harness, the regression suite, the security tests, and the reliability tests. In the aegis-agent repository, the test phase is the pytest suite and the CI configuration.

**AEGIS PATTERN**: The aegis-agent test phase runs `pytest -q` and `ruff check .` in CI on every push and pull request to `main`. The CI configuration is in `.github/workflows/ci.yml` and runs on Python 3.11. The test suite covers the propose path (each specialist proposes within its domain), the approve path (the gate verifies the hash binding), the reject path (rejects with reason codes), the execution path (approved actions write receipts), and the receipt path (receipts are written under `AEGIS_DATA_DIR`). See the repository for the test structure.

TABLE: ch-aegis-test-table | Test mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| Evaluation harness | Propose confidence, conflict-why | 0-100 confidence, receipt-backed reason |
| Regression suite | pytest -q in CI | Propose, approve, reject, execute, receipt |
| Security tests | Guard tests | complete_safe, redact_secrets, caged writes |
| Reliability tests | Fallback tests | Echo fallback when HTTP unreachable |

### Deploy mapping {#ch-aegis-deploy}

The deploy phase in Chapter 1 establishes the deployment topology, the cost controls, the rate limits, and the rollout strategy. In the aegis-agent repository, the deploy is the local-first topology, the Echo default, the quota ledger, and the start script.

**AEGIS PATTERN**: The aegis-agent deployment is local-first: the system runs on `127.0.0.1:8741` with data under `$HOME/.aegis` or `AEGIS_DATA_DIR`. The sole start path is `scripts/start_operator.sh`, which uses the project venv, exports `AEGIS_DATA_DIR`, and prints one English block. The cost control is the Echo default -- the offline provider that uses zero paid tokens. The rate limit is the local quota ledger in `quota.json`. The optional HTTP adapter (`AGENT_LLM_BACKEND=ollama`) is an alias for the same HTTP complete path and falls back to Echo when unreachable. The live demo is at `https://aegis-agent-haka.onrender.com` (health 200 observed 2026-09-15) but it is a demo, not the product; local data stays under `$HOME/.aegis`. See `https://github.com/aminazimi42-coder/aegis-agent`.

TABLE: ch-aegis-deploy-table | Deploy mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| Deployment topology | Local-first, 127.0.0.1:8741 | scripts/start_operator.sh |
| Cost model | Echo default, zero tokens | EchoProvider, quota.json |
| Rate limits | Quota ledger | Monthly allowance in quota.json |
| Rollout plan | Sole start path | start_operator.sh, no second launcher |

### Operate mapping {#ch-aegis-operate}

The operate phase in Chapter 1 establishes the daily operations, the incident response, the cost monitoring, and the post-incident review. In the aegis-agent repository, the operate phase is the operator page, the health probe, the status reporting, and the quit procedure.

**AEGIS PATTERN**: The aegis-agent operator page shows the local tier and expiry, or the Echo-limited phrase when the entitlement file is missing, expired, mutated, or bound to another tenant. The health probe is the local `/health` endpoint. The status JSON reports `duration_ms` and `http_token_cost`. The quit procedure POSTs `/api/v1/twin/quit`, which sends SIGTERM to the process on port 8741; a non-local caller is a typed deny. The approved actions stay visible on the operator page after refresh. The "Engine offline" banner shows when the local `/health` probe fails. The propose cards show a 0-100 confidence integer, and the last reject reason appears on the next card when a tenant has a stored reject note. See the repository for the operator page and the status reporting.

TABLE: ch-aegis-operate-table | Operate mapping
| Chapter 1 artifact | aegis-agent component | How it is implemented |
|:-------------------|:----------------------|:----------------------|
| Daily operations | start_operator.sh, /health | Health probe, operator page |
| Incident response | Engine offline banner | Honest degradation signal |
| Cost monitoring | http_token_cost in status | Zero on Echo, integer on HTTP |
| Post-incident review | Reject reason on next card | last_reject_reason field |

### Security mapping {#ch-aegis-security}

The security concerns from the Security document and Chapter 3 are mapped to the aegis-agent security mechanisms.

TABLE: ch-aegis-security-table | Security mapping
| Security concern | aegis-agent mechanism | How it works |
|:----------------|:----------------------|:-------------|
| Credential isolation | Environment or AEGIS_DATA_DIR | Keys never in the git tree |
| Output caging | Caged writes to AEGIS_DATA_DIR | Rejected if path escapes |
| Secret redaction | redact_secrets guard | Strips secrets before output |
| Completion safety | complete_safe guard | Ensures safe completion |
| Approval binding | SHA-256 of action payload | Hash-bound, not class-bound |
| Tenant binding | Signed entitlement file | Tenant-bound, no foreign application |
| Entitlement enforcement | Local file, Echo-limited fallback | Missing, expired, mutated = Echo |
| Remote license status | AEGIS_LICENSE_STATUS_URL | Labeled GET, default off, cannot unlock |

**AEGIS PATTERN**: The aegis-agent security model is defense-in-depth: multiple guards on every path. The `redact_secrets` guard strips secrets from output. The `complete_safe` guard ensures the completion is safe. The caged writes reject any write that escapes `AEGIS_DATA_DIR`. The hash-bound approve prevents replay. The signed entitlement file is tenant-bound and fails to Echo-limited when missing, expired, or mutated. The remote license status (`AEGIS_LICENSE_STATUS_URL`) is a labeled GET that defaults to off and can only confirm or report unreachable -- it never unlocks a tier when the local file is missing. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Observability mapping {#ch-aegis-obs}

The observability concerns from the Evaluation document and Chapter 4 are mapped to the aegis-agent observability mechanisms.

TABLE: ch-aegis-obs-table | Observability mapping
| Observability concern | aegis-agent mechanism | How it works |
|:---------------------|:----------------------|:-------------|
| Health | /health endpoint | Local health, not cloud SLA |
| Status | Status JSON | duration_ms, http_token_cost |
| Action audit | Approve/reject notes | Actor and timestamp per decision |
| Propose confidence | 0-100 integer on cards | Below 40 asks clarifying question |
| Conflict detection | Receipt-backed why line | Surfaces when new ask collides |
| Engine status | Offline banner on operator page | Honest degradation signal |
| Approved actions | Visible on operator page | Stay after refresh, no auto-execute |

### Reliability mapping {#ch-aegis-rel}

The reliability concerns from the Reliability document and Chapter 5 are mapped to the aegis-agent reliability mechanisms.

TABLE: ch-aegis-rel-table | Reliability mapping
| Reliability concern | aegis-agent mechanism | How it works |
|:--------------------|:----------------------|:-------------|
| Provider fallback | Echo fallback when HTTP unreachable | Offline default, no crash |
| Quota enforcement | Quota ledger in quota.json | Zero remaining = Echo |
| Durable profile | Day-0 interview survives restarts | Persistent tenant profile |
| Receipt durability | Markdown under AEGIS_DATA_DIR | Every action has a receipt |
| Approve/reject audit | Feedback row with actor and timestamp | Every decision is recorded |

### Cost mapping {#ch-aegis-cost}

The cost concerns from the Deployment document and Chapter 4 are mapped to the aegis-agent cost mechanisms.

TABLE: ch-aegis-cost-table | Cost mapping
| Cost concern | aegis-agent mechanism | How it works |
|:-------------|:----------------------|:-------------|
| Default cost | Echo provider, zero tokens | Offline default, no paid LLM |
| Token cost reporting | http_token_cost in status JSON | Integer, zero on Echo |
| Quota tracking | quota.json under AEGIS_DATA_DIR | Monthly allowance |
| Quota exhaustion | complete_safe stays on Echo | Bounded monthly cost |
| HTTP adapter cost | Optional, env-gated | Key in env or AEGIS_DATA_DIR, not git |

### Lesson map {#ch-aegis-lessons}

The following table summarizes the lessons that a reader can learn from studying the aegis-agent repository, organized by the chapter that the lesson applies to.

TABLE: ch-aegis-lessons-table | Lesson map
| Lesson | Chapter | aegis-agent pattern | Takeaway |
|:-------|:--------|:--------------------|:---------|
| Local-first as default | Ch 3 | Echo provider, 127.0.0.1:8741 | Security and cost are bounded by design |
| Hash-bound approval | Ch 3 | SHA-256 of action payload | Approve the specific, not the class |
| Caged writes | Ch 5 | Writes rejected outside AEGIS_DATA_DIR | Prevent secret leakage structurally |
| Receipt as postcondition | Ch 5 | receipts/{action_id}.md | Every action has evidence |
| Honest degradation | Ch 4 | Engine offline banner | Show the real state, not a green check |
| Quota as circuit breaker | Ch 5 | quota.json, Echo at zero | Cost runaway is prevented by design |
| Propose-only authority | Ch 3 | Six specialists, none execute | The agent proposes, the human decides |
| Tenant-bound entitlement | Ch 3 | Signed local file | A foreign entitlement never applies |
| Conflict surfacing | Ch 4 | last_reject_reason on next card | The operator sees why the prior card was rejected |
| Sole start path | Ch 4 | start_operator.sh only | No second engine launcher |

## Protocol: reference implementation study {#ch-aegis-protocol}

PROTOCOL: Reference implementation study protocol. Follow this protocol when studying the aegis-agent repository.

1. Read the repository README at `https://github.com/aminazimi42-coder/aegis-agent`.
2. Identify the component that maps to the implementation concern you are studying.
3. Read the component's source code and understand its design.
4. Compare the design to the principle in the preceding chapter.
5. Identify where the design deviates from the principle and why.
6. Record the deviation and the rationale in your architecture decision record.
7. Apply the principle in your context, not the aegis-agent design verbatim.

## Checklist: aegis-agent reference mapping {#ch-aegis-checklist}

- [ ] Repository README read and understood
- [ ] Pipeline stages mapped to implementation concerns
- [ ] Foundation: tenant profile understood as the boundary artifact
- [ ] Design: six specialists understood as the tool surface
- [ ] Build: hash-bound approve understood as the approval gate
- [ ] Test: CI configuration understood as the regression suite
- [ ] Deploy: local-first topology understood as the deployment
- [ ] Operate: operator page understood as the daily operations surface
- [ ] Security: caged writes and redaction understood as the security model
- [ ] Observability: status JSON understood as the metrics surface
- [ ] Reliability: Echo fallback understood as the provider fallback
- [ ] Cost: quota ledger understood as the cost control
- [ ] Every lesson from the lesson map reviewed and understood

The aegis-agent reference mapping is the bridge between principle and practice. A team that studies the repository after reading the preceding chapters will find that every abstract concern -- tool contracts, approval gates, security boundaries, observability surfaces, failure handling, cost controls -- has a concrete implementation in the codebase. The mapping is not a prescription for the team's own system; it is a verification that the principles are implementable and a demonstration of how the implementation choices interact. The most valuable outcome of the reference study is not the identification of patterns to copy but the identification of deviations to understand: where the aegis-agent design diverges from the principle and why the divergence is justified by the aegis-agent context.

KEY: Chapter summary. The aegis-agent repository is a complete reference implementation that maps to every implementation concern in this document. The pipeline (interview, propose, approve, execute, receipt) maps to the six implementation phases. The security model (caged writes, redaction, hash-bound approval) maps to the security concerns. The cost model (Echo default, quota ledger) maps to the cost concerns. The reference is studied for understanding, not copied verbatim -- the value is in the design rationale, not the code.

# Checklists and Protocols {#ch-checklists}

OBJECTIVES: Apply the master implementation checklist to a production agent system. || Use operational protocols for every lifecycle stage. || Understand the release readiness protocol and when the system is ready for production.

## Why this exists {#ch-check-why}

The preceding six chapters describe what to do at each stage of the implementation program. This chapter describes how to verify it is done. The checklists and protocols in this chapter are the operational artifacts that turn the principles of the preceding chapters into repeatable, auditable procedures.

This chapter exists because a principle that is not verified is a principle that is not followed. A team that reads the tool contract principles but does not check whether their tool contracts satisfy those principles will produce contracts that are incomplete, inconsistent, or absent. The checklists in this chapter are the verification mechanism: each checklist item is a binary check that can be answered yes or no, and the answer is evidence that the principle was followed.

**PRINCIPLE**: A checklist is not a suggestion. It is a blocking condition. If a checklist item is not satisfied, the system is not ready for the next stage. The checklists in this chapter are the operational equivalent of the phase gates in Chapter 1 -- they are the gates, expressed as items that can be checked.

## How it is executed {#ch-check-how}

The checklists and protocols are organized by lifecycle stage: pre-implementation, pre-deployment, post-deployment, and release readiness. Each stage has a master checklist and one or more protocols. The master checklist is a superset of the phase-gate checklists from Chapter 1 and the failure-pattern checklist from Chapter 5 -- it consolidates every check from every chapter into a single list that can be used as a final review.

### Master implementation checklist {#ch-check-master}

The master implementation checklist consolidates every check from Chapters 1 through 6 into a single list. It is organized by lifecycle stage and can be used as a final review before the system goes to production.

TABLE: ch-check-master-foundation | Master checklist -- Foundation stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M01 | System boundary document written and approved | 1 | Gate 1 |
| M02 | Stakeholder map complete with no unnamed roles | 1 | Gate 1 |
| M03 | Risk register complete with mitigation owners | 1 | Gate 1 |
| M04 | Scope statement approved by the system owner | 1 | Gate 1 |
| M05 | Every boundary item has at least one tool contract | 2 | Gate 2 |
| M06 | Every risk has a corresponding threat in the model | 2 | Gate 2 |

TABLE: ch-check-master-design | Master checklist -- Design stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M10 | Tool contract for each tool written and reviewed | 1 | Gate 2 |
| M11 | State model document written and backend selected | 1 | Gate 2 |
| M12 | Approval gate specification written and tested | 1 | Gate 2 |
| M13 | Security threat model written and reviewed | 1 | Gate 2 |
| M14 | Observability plan written and reviewed | 1 | Gate 2 |
| M15 | Every tool contract has preconditions and failure modes | 2 | Gate 2 |
| M16 | Every threat has a mitigation and a test | 2 | Gate 2 |

TABLE: ch-check-master-build | Master checklist -- Build stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M20 | All tools implemented per their contracts | 1 | Gate 3 |
| M21 | State backend working and tested | 1 | Gate 3 |
| M22 | Approval gate functional and tested | 1 | Gate 3 |
| M23 | Security enforcement code implemented | 1 | Gate 3 |
| M24 | Observability instrumentation implemented | 1 | Gate 3 |
| M25 | Every tool contract has at least one test case | 2 | Gate 3 |
| M26 | Caged writes verified for every tool | 6 | Gate 3 |
| M27 | Secret redaction verified for every output path | 6 | Gate 3 |

TABLE: ch-check-master-test | Master checklist -- Test stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M30 | Evaluation harness built and baseline measured | 1 | Gate 4 |
| M31 | Regression suite passing on current build | 1 | Gate 4 |
| M32 | Security tests passing | 1 | Gate 4 |
| M33 | Reliability tests passing | 1 | Gate 4 |
| M34 | Every failure mode has a handling pattern and a test | 2 | Gate 4 |
| M35 | Echo fallback tested when HTTP provider unreachable | 6 | Gate 4 |
| M36 | Quota exhaustion tested with Echo degradation | 6 | Gate 4 |

TABLE: ch-check-master-deploy | Master checklist -- Deploy stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M40 | Deployment topology documented | 1 | Gate 5 |
| M41 | Cost controls active and quota ledger configured | 1 | Gate 5 |
| M42 | Rate limits configured and tested | 1 | Gate 5 |
| M43 | Rollout plan approved | 1 | Gate 5 |
| M44 | Cost model consistent with evaluation budget | 2 | Gate 5 |
| M45 | Rate limits consistent with reliability targets | 2 | Gate 5 |

TABLE: ch-check-master-operate | Master checklist -- Operate stage
| ID | Check | Chapter | Gate |
|:---|:------|:--------|:-----|
| M50 | Daily operations runbook tested by on-call | 1 | Gate 6 |
| M51 | Incident response runbook tested with simulation | 1 | Gate 6 |
| M52 | Cost monitoring dashboard live | 1 | Gate 6 |
| M53 | Post-incident review template ready | 1 | Gate 6 |
| M54 | Security incident response runbook tested | 4 | Gate 6 |
| M55 | Deployment runbook tested with real deployment | 4 | Gate 6 |
| M56 | Rollback runbook tested with simulated failure | 4 | Gate 6 |
| M57 | Escalation protocol defined with severity levels | 4 | Gate 6 |
| M58 | Failure pattern catalog documented F1 through F7 | 5 | Gate 6 |
| M59 | Recovery procedure tested for each pattern | 5 | Gate 6 |
| M60 | Detection signals configured for each pattern | 5 | Gate 6 |

### Pre-deployment checklist {#ch-check-predep}

The pre-deployment checklist is the final review before the system goes to production. It is a superset of the master checklist items that are relevant to deployment.

TABLE: ch-check-predep-table | Pre-deployment checklist
| ID | Check | Pass criteria |
|:---|:------|:-------------|
| P01 | All M01 through M06 (foundation) checks PASS | All items verified |
| P02 | All M10 through M16 (design) checks PASS | All items verified |
| P03 | All M20 through M27 (build) checks PASS | All items verified |
| P04 | All M30 through M36 (test) checks PASS | All items verified |
| P05 | All M40 through M45 (deploy) checks PASS | All items verified |
| P06 | Regression suite passes on the production build | Exit code 0 |
| P07 | Security scan clean | No secrets in code or config |
| P08 | Cost model verified against current pricing | Budget within tolerance |
| P09 | Rollback plan tested | Rollback exits 0 |
| P10 | On-call rotation defined | At least two engineers |
| P11 | Monitoring dashboard live | All metrics visible |
| P12 | Alert thresholds set | All patterns covered |
| P13 | Incident response runbook tested | Simulation completed |
| P14 | Escalation protocol communicated | All stakeholders notified |
| P15 | Architecture decision records complete | Every decision has an ADR |

### Post-deployment checklist {#ch-check-postdep}

The post-deployment checklist verifies the system is operating correctly after deployment.

TABLE: ch-check-postdep-table | Post-deployment checklist
| ID | Check | Pass criteria |
|:---|:------|:-------------|
| Q01 | Health endpoint returns 200 | Within 30 seconds |
| Q02 | Monitoring dashboard shows metrics | All panels populated |
| Q03 | Alert thresholds active | No false positives in 24 hours |
| Q04 | Cost dashboard shows usage | Within expected range |
| Q05 | Quota ledger tracking usage | Decrements per action |
| Q06 | Audit log recording actions | Every action has a record |
| Q07 | Approval gate requiring approval | Test action blocked without approval |
| Q08 | Smoke tests passing | All critical paths covered |
| Q09 | No errors in 24-hour monitoring window | Error rate below threshold |
| Q10 | On-call engineer confirmed readiness | Verified and signed off |

### Security review protocol {#ch-check-security}

PROTOCOL: Security review protocol. Follow this protocol before deployment and at every security review.

1. List every tool in the system and its authorization scope.
2. For each tool, verify the preconditions are checked before execution.
3. For each tool, verify the postconditions are checked after execution.
4. Verify that every output path has secret redaction.
5. Verify that every write path is caged to the data directory.
6. Verify that the approval gate binds to the action hash, not the action type.
7. Verify that the audit log records every approval with actor and timestamp.
8. Verify that the entitlement or authorization file is tenant-bound.
9. Verify that credentials are in the environment or the data directory, not in the code.
10. Verify that the fallback provider activates when the primary is unreachable.
11. Run the security test suite and verify all tests pass.
12. Record the review result with the date, the reviewer, and any findings.

**AEGIS PATTERN**: The aegis-agent security model verifies all of the above. The `redact_secrets` guard covers every output path. The caged writes reject any write outside `AEGIS_DATA_DIR`. The hash-bound approve binds to the SHA-256 of the payload. The approve and reject notes record the actor and timestamp. The entitlement file is signed and tenant-bound. The credentials are in the environment or `AEGIS_DATA_DIR`, never in the git tree. The Echo fallback activates when the HTTP provider is unreachable. See `https://github.com/aminazimi42-coder/aegis-agent` for the security model.

### Operational readiness protocol {#ch-check-readiness}

PROTOCOL: Operational readiness protocol. Follow this protocol before the system goes live.

1. Verify the pre-deployment checklist (P01 through P15) is complete.
2. Run the full regression suite and verify all tests pass.
3. Build the system and verify the build exits 0.
4. Run the audit and verify all checks pass.
5. Deploy the system to the production topology.
6. Run the smoke tests and verify all pass.
7. Monitor for 30 minutes and verify no alerts fire.
8. Verify the cost dashboard shows expected usage.
9. Verify the quota ledger is tracking.
10. Verify the audit log is recording.
11. Verify the approval gate is blocking without approval.
12. Have the on-call engineer sign off on operational readiness.
13. Record the readiness decision with the date, the decision-maker, and the evidence.

### Incident response protocol {#ch-check-incident}

PROTOCOL: Incident response protocol. Follow this protocol when an incident is detected.

1. Detect the incident from the alert or the operator's observation.
2. Classify the severity (S1, S2, S3, S4) using the severity table.
3. Notify the stakeholders per the escalation protocol.
4. Identify the failure pattern (F1 through F7) from the catalog.
5. Execute the recovery procedure for the identified pattern.
6. Record the incident in the incident log with the pattern ID and severity.
7. After resolution, write a post-incident review using the template.
8. Assign follow-up items with owners and due dates.
9. Review the follow-up items at the next operational review.
10. No incident is closed without a post-incident review.

### Release readiness protocol {#ch-check-release}

PROTOCOL: Release readiness protocol. Follow this protocol before a release.

1. Verify the pre-deployment checklist (P01 through P15) is complete.
2. Verify the post-deployment checklist (Q01 through Q10) is complete.
3. Verify the operational readiness protocol has been followed.
4. Verify the security review protocol has been followed.
5. Verify the incident response protocol is documented and tested.
6. Verify the rollback runbook has been tested with a simulated failure.
7. Verify the cost model is consistent with the current pricing.
8. Verify the quota ledger is configured and the fallback provider is tested.
9. Verify every architecture decision has an ADR with a reversal criteria field.
10. Verify the cross-document dependencies from Chapter 2 are all satisfied.
11. Verify the aegis-agent reference mapping from Chapter 6 is understood by the team.
12. Have the system owner sign off on the release.
13. Record the release decision with the date, the decision-maker, and the evidence.

NOTE: The release readiness protocol is the final gate. No release proceeds without every item in this protocol verified. A release that proceeds with an unverified item is a release that has an unknown risk. The system owner bears the risk of an unverified item, not the engineering team.

### Architecture decision record index {#ch-check-adr-index}

Every architecture decision should have an ADR. The following table is an index of the ADRs that a typical production agent system should have, based on the decision frameworks in Chapter 3.

TABLE: ch-check-adr-index-table | Architecture decision record index
| ADR | Decision | Chapter | Reversal criteria |
|:---|:--------|:--------|:-------------------|
| ADR-001 | Build, buy, or extend | 3 | If requirements change beyond the framework |
| ADR-002 | Local-first versus cloud | 3 | If scaling requirements exceed one machine |
| ADR-003 | Single-tenant versus multi-tenant | 3 | If the system serves multiple operators |
| ADR-004 | Approval gate design | 3 | If the risk profile changes |
| ADR-005 | State backend selection | 3 | If the query requirements change |
| ADR-006 | LLM provider strategy | 3 | If the cost or reliability requirements change |
| ADR-007 | Tool surface design | 3 | If the agent's scope expands |
| ADR-008 | Observability stack | 4 | If the monitoring requirements change |
| ADR-009 | Cost control mechanism | 4 | If the pricing model changes |
| ADR-010 | Incident response procedure | 4 | If the team or severity definitions change |

### Cross-reference matrix {#ch-check-xref}

The following matrix cross-references every chapter in this document to the checklists and protocols that implement its concerns.

TABLE: ch-check-xref-table | Cross-reference matrix
| Chapter | Checklist | Protocol | Failure patterns |
|:--------|:----------|:---------|:-----------------|
| 1 -- Implementation sequence | ch-seq-checklist | ch-seq-protocol | -- |
| 2 -- Integration | ch-int-checklist | ch-int-protocol | -- |
| 3 -- Decision frameworks | ch-dec-checklist | ch-dec-protocol | -- |
| 4 -- Operational playbooks | ch-ops-checklist | ch-ops-testing, ch-ops-escalation | -- |
| 5 -- Failure patterns | ch-fail-checklist | ch-fail-protocol | F1 through F7 |
| 6 -- aegis-agent mapping | ch-aegis-checklist | ch-aegis-protocol | -- |
| 7 -- Checklists | ch-check-master through ch-check-release | All protocols | All |

### Master protocol index {#ch-check-protocol-index}

The following table indexes every protocol in this document for quick reference.

TABLE: ch-check-prot-index | Master protocol index
| Protocol | Chapter | Trigger | Exit condition |
|:--------|:--------|:-------|:----------------|
| Phase gate review | 1 | Phase completion | All criteria PASS |
| Cross-document gap review | 2 | Phase gate | All dependencies PASS |
| Architecture decision | 3 | Architecture trade-off | ADR recorded |
| Runbook testing | 4 | Operate phase | All runbooks tested |
| Escalation | 4 | Incident detection | Incident resolved |
| Failure pattern response | 5 | Failure detection | Incident resolved and reviewed |
| Reference implementation study | 6 | Architecture study | Deviation recorded |
| Security review | 7 | Pre-deployment | All checks PASS |
| Operational readiness | 7 | Pre-go-live | Owner sign-off |
| Incident response | 7 | Incident detection | Post-incident review complete |
| Release readiness | 7 | Pre-release | Owner sign-off |

## Decision table: when to apply each protocol {#ch-check-when}

The following table guides when to apply each protocol in the lifecycle of a production agent system.

TABLE: ch-check-when-table | Protocol application guide
| Lifecycle stage | Protocols to apply | Frequency |
|:----------------|:-------------------|:----------|
| Pre-implementation | Architecture decision, Reference study | Once per decision |
| Phase gate | Phase gate review, Cross-document gap review | Once per phase |
| Pre-deployment | Security review, Operational readiness | Once per release |
| Post-deployment | Post-deployment checklist | Once per deployment |
| Incident | Incident response, Failure pattern response | Per incident |
| Release | Release readiness | Once per release |
| Ongoing | Runbook testing, Escalation, Security review | Regular cadence |

## Checklist: final review {#ch-check-final}

- [ ] All master checklist items (M01 through M60) verified
- [ ] Pre-deployment checklist (P01 through P15) complete
- [ ] Post-deployment checklist (Q01 through Q10) complete
- [ ] Security review protocol followed and recorded
- [ ] Operational readiness protocol followed and recorded
- [ ] Incident response protocol documented and tested
- [ ] Release readiness protocol followed and recorded
- [ ] Every architecture decision has an ADR
- [ ] Every ADR has a reversal criteria field
- [ ] Cross-document dependencies verified
- [ ] aegis-agent reference mapping understood by the team
- [ ] All runbooks tested with simulated scenarios
- [ ] All failure patterns have tested recovery procedures
- [ ] All detection signals configured with alert thresholds
- [ ] Post-incident review template ready and reviewed
- [ ] System owner has signed off on the release

KEY: Chapter summary. The checklists and protocols in this chapter are the operational artifacts that turn principles into verified practice. The master checklist consolidates every check from Chapters 1 through 6 into a single list organized by lifecycle stage. The protocols define the procedures for security review, operational readiness, incident response, and release readiness. A checklist is a blocking condition, not a suggestion -- if an item is not satisfied, the system is not ready for the next stage.

## Phase interaction patterns {#ch-seq-interactions}

The six phases do not execute in isolation. Each phase interacts with the others through shared artifacts and feedback loops. Understanding these interactions is essential because the interactions are where implementation effort concentrates and where the most common errors occur.

TABLE: ch-seq-interactions-tbl | Phase interaction patterns
| Interaction | Upstream phase | Downstream phase | Artifact shared | Failure if ignored |
|:------------|:---------------|:-----------------|:----------------|:-------------------|
| Boundary to tool | Foundation | Design | System boundary document | Tools exceed scope |
| Tool to test | Design | Test | Tool contracts | Tests miss edge cases |
| Test to deploy | Test | Deploy | Regression suite | Untested code in production |
| Deploy to operate | Deploy | Operate | Runbooks | Operator improvises |
| Operate to design | Operate | Design | Post-incident reviews | Known issues recur |
| Security to build | Design | Build | Threat model | Security bolted on |

**PRINCIPLE**: The most important interaction is the feedback loop from Operate back to Design. Without it, the system degrades over time as known issues recur and new issues are not fed back into the design. The post-incident review is the artifact that closes this loop.

EXAMPLE: A team deploys an agent system and operates it for three months. During operation, the post-incident reviews identify a recurring failure pattern: the agent proposes actions that conflict with prior actions for the same tenant. The team feeds this back to the Design phase by adding a conflict-detection mechanism to the tool contracts. The next release includes the conflict detection, and the failure pattern disappears.

**AEGIS PATTERN**: The aegis-agent repository implements this feedback loop through the conflict-why line. When a new ask collides with a prior action for the same tenant, the Propose card surfaces a receipt-backed why line and a conflict tag. The why is receipt text, not a new model call, and Approve is still required. This mechanism was added in response to observed conflicts during operation -- it is the operational feedback loop implemented in the design. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Scaling the implementation sequence {#ch-seq-scaling}

The six-phase sequence scales from a single-engineer project to a multi-team program. The scaling does not change the sequence -- it changes the depth of each phase and the number of people involved in each gate review.

TABLE: ch-seq-scaling-tbl | Phase scaling across team sizes
| Team size | Phase depth | Gate review | Artifacts | Duration |
|:----------|:------------|:-------------|:----------|:---------|
| 1 engineer | Shallow | Self-review | Brief notes | 1-2 weeks |
| 2-5 engineers | Medium | Peer review | Formal docs | 3-6 weeks |
| 5-15 engineers | Deep | Board review | Full artifacts | 6-12 weeks |
| 15+ engineers | Very deep | External review | Full program | 12+ weeks |

NOTE: The phase depth does not change the gate criteria. A single-engineer project still needs a system boundary, a tool contract, and an approval gate -- the difference is that the single engineer writes them for their own review rather than for a board. A gate review by the engineer themselves is still a gate -- the criteria are the same, the reviewer is different.

## Implementation anti-patterns {#ch-seq-antipatterns}

The following anti-patterns are the most common ways teams deviate from the implementation sequence. Each anti-pattern has a characteristic symptom and a corrective action.

TABLE: ch-seq-antipatterns-tbl | Implementation anti-patterns
| Anti-pattern | Description | Symptom | Correction |
|:------------|:------------|:--------|:-----------|
| Skip foundation | Start with build, add boundary later | Tools exceed scope, stakeholders unnamed | Return to Foundation, write the boundary |
| Design in build | Write contracts during implementation | Contracts match code, not intent | Return to Design, write contracts first |
| Test in production | Run the evaluation in production | Production incidents from untested paths | Return to Test, build the harness |
| Deploy without test | Deploy before the regression suite passes | Production bugs from known paths | Return to Test, run the suite |
| Operate without runbooks | Operate without tested procedures | Improvised responses, prolonged outages | Return to Operate, test the runbooks |
| No feedback loop | Operate without post-incident reviews | Known issues recur | Add post-incident reviews |

EXAMPLE: A team skips the foundation phase because the deadline is tight. They start building immediately. After two weeks, the tool surface has grown to 15 tools, three of which exceed the intended scope. The stakeholder map is empty, and the risk register does not exist. The team returns to the foundation phase, writes the boundary, and discovers that 5 of the 15 tools are outside the boundary. The correction takes one week; the skipped foundation phase would have taken two days.

## Protocol: implementation sequence adaptation {#ch-seq-adaptation}

PROTOCOL: Implementation sequence adaptation. Follow this protocol when adapting the sequence to a constrained project.

1. Identify the constraint (deadline, budget, team size, regulatory).
2. Identify which phases can be compressed (build and test) and which cannot (foundation and design).
3. Compress the compressible phases by combining iterations, not by skipping gates.
4. Maintain the gate review at each phase boundary, even if the review is self-review.
5. Record the compression in the project log with the constraint and the phases affected.
6. After the constrained release, return to the normal sequence for the next release.
7. No compression skips the foundation phase or the security review.

## Integration anti-patterns {#ch-int-antipatterns}

The integration of the six preceding documents has its own anti-patterns -- ways that teams fail to manage the cross-document dependencies. Each anti-pattern has a characteristic symptom and a corrective action.

TABLE: ch-int-antipatterns-tbl | Integration anti-patterns
| Anti-pattern | Description | Symptom | Correction |
|:------------|:------------|:--------|:-----------|
| Siloed concerns | Each concern handled by a separate team with no coordination | Interactions are unmanaged | Cross-team dependency review at each gate |
| Deferred integration | Integrate at the end, not at each gate | Late-stage integration failures | Integrate at every phase gate |
| Contract drift | Tool contracts change without updating the evaluation | Tests are stale | Contract-to-test mapping checked at each gate |
| Security afterthought | Security added after the build | Security bolted on, gaps in the model | Security in the Design phase, reviewed at Gate 2 |
| Evaluation without budget | Evaluation runs without a cost model | Evaluation is too expensive | Cost-to-evaluation mapping at Gate 5 |

EXAMPLE: A team has a tooling team and a security team working in parallel. The tooling team writes 12 tool contracts without consulting the security team. At the build phase, the security team discovers that 4 of the 12 tools have security implications that were not addressed in the threat model. The correction is to return to the Design phase, update the threat model, and add security mitigations for the 4 tools. The cost is two weeks of rework; the prevention is a cross-team dependency review at Gate 2.

## Dependency depth analysis {#ch-int-depth}

Not all cross-document dependencies are equally important. Some dependencies are load-bearing -- if they fail, the system fails. Others are quality-enhancing -- if they fail, the system degrades but does not fail. The following table classifies each dependency by its depth.

TABLE: ch-int-depth-tbl | Dependency depth classification
| Dependency | Depth | Impact if unmanaged | Priority |
|:-----------|:-----|:-------------------|:---------|
| Boundary to tool | Load-bearing | Tools exceed authorized scope | Critical |
| Risk to threat | Load-bearing | Unaddressed threats in production | Critical |
| Tool to security | Load-bearing | Security model misses tool vectors | Critical |
| Tool to evaluation | Quality-enhancing | Evaluation misses tool edge cases | High |
| Security to deployment | Load-bearing | Deployment violates security boundary | Critical |
| Evaluation to reliability | Quality-enhancing | Reliability addresses wrong failures | High |
| Reliability to deployment | Load-bearing | Deployment cannot recover | Critical |
| Deployment to evaluation | Quality-enhancing | Evaluation is too expensive | Medium |
| Reliability to evaluation | Quality-enhancing | Reliability gaps are untested | High |

NOTE: Load-bearing dependencies must be verified at every gate. Quality-enhancing dependencies should be verified at every gate but may be deferred to the next gate if the current gate is under time pressure. No load-bearing dependency is ever deferred.

## Protocol: integration audit {#ch-int-audit}

PROTOCOL: Integration audit protocol. Follow this protocol at the end of the implementation program.

1. List every cross-document dependency from the dependency table.
2. For each dependency, verify the upstream artifact is present and consistent.
3. For each load-bearing dependency, verify the downstream artifact is consistent with the upstream.
4. For each quality-enhancing dependency, verify the downstream artifact exists and is consistent.
5. Record the audit result with PASS, FAIL, or DEFERRED for each dependency.
6. No load-bearing dependency may be DEFERRED.
7. The audit is signed by the system owner before the release proceeds.

## Checklist: integration depth {#ch-int-depth-checklist}

- [ ] Every load-bearing dependency verified at every gate
- [ ] Every quality-enhancing dependency verified at Gate 2 and Gate 4
- [ ] No load-bearing dependency deferred
- [ ] Integration anti-patterns reviewed and none present
- [ ] Dependency depth analysis documented
- [ ] Integration audit completed and signed by the system owner

## Decision framework interaction matrix {#ch-dec-interaction}

The seven architecture decisions from Chapter 3 do not interact in isolation. Each decision constrains or enables other decisions, and the interactions must be understood before the decisions are made. The following matrix shows which decisions interact and how.

TABLE: ch-dec-interaction-tbl | Decision interaction matrix
| Decision | Constrains | Is constrained by | Interaction |
|:--------|:----------|:-------------------|:------------|
| Build vs buy | Tool surface, State backend, LLM provider | -- | Determines control over all downstream decisions |
| Local vs cloud | State backend, Cost model, Observability | Build vs buy | Cloud requires buy; local-first requires build |
| Single vs multi-tenant | State backend, Security model, Cost model | Build vs buy, Local vs cloud | Multi-tenant requires cloud and buy |
| Approval gate | Tool surface, Security model | Build vs buy | Buy may limit gate customization |
| State backend | Deployment topology, Reliability | Local vs cloud, Single vs multi-tenant | Cloud and multi-tenant require managed backend |
| LLM provider | Cost model, Reliability, Evaluation | Local vs cloud | Local-first enables Echo; cloud enables provider |
| Tool surface | Security model, Evaluation, Reliability | Approval gate, Build vs buy | Fine-grained surface needs more evaluation |

**PRINCIPLE**: The decisions are not independent. A team that makes them independently will produce a set of locally optimal decisions that are globally inconsistent. The interaction matrix is the tool that reveals the inconsistencies before they are built.

EXAMPLE: A team decides to use a hosted LLM platform (buy), local-first deployment, and a fine-grained tool surface. The interaction matrix reveals a conflict: a hosted platform may not support the fine-grained tool surface because the platform's API may not expose the needed hooks. The team resolves the conflict by either switching to "extend" (extending a framework that supports the hooks) or reducing the tool surface granularity.

## Decision reversal costs {#ch-dec-reversal}

Every architecture decision has a reversal cost -- the cost of changing the decision after it has been made and implemented. The reversal cost is not the same as the implementation cost; some decisions are cheap to implement but expensive to reverse, and others are expensive to implement but cheap to reverse.

TABLE: ch-dec-reversal-tbl | Decision reversal costs
| Decision | Implementation cost | Reversal cost | Reversal difficulty |
|:--------|:-------------------|:--------------|:---------------------|
| Build vs buy | High (build) or low (buy) | Very high | Switching from buy to build requires full rewrite |
| Local vs cloud | Medium | High | Moving from local to cloud requires data migration |
| Single vs multi-tenant | Low (single) or high (multi) | Very high | Adding tenants to a single-tenant system is a redesign |
| Approval gate | Medium | High | Changing the gate model requires audit trail migration |
| State backend | Low to medium | High | Migrating state requires data migration and downtime |
| LLM provider | Low (config) | Low | Switching providers is a configuration change |
| Tool surface | Medium | High | Changing granularity requires contract and test rewrite |

**PRINCIPLE**: The decisions with the highest reversal cost should be made first and with the most analysis. The decisions with the lowest reversal cost can be made later and with less analysis. The LLM provider decision has the lowest reversal cost because it is a configuration change; the build vs buy decision has the highest because it requires a full rewrite.

## Decision framework for regulated industries {#ch-dec-regulated}

In regulated industries (financial services, healthcare, government), the decision frameworks are constrained by compliance requirements that override the default trade-offs. The following table shows how the framework adapts for regulated industries.

TABLE: ch-dec-regulated-tbl | Decision framework for regulated industries
| Decision | Default | Regulated industry | Constraint |
|:--------|:--------|:-------------------|:-----------|
| Build vs buy | Buy for speed | Build for control | Data residency requirement |
| Local vs cloud | Cloud for scale | Local-first for audit | Data must not leave the network |
| Single vs multi-tenant | Depends on scale | Single-tenant for isolation | Tenant data must not co-mingle |
| Approval gate | Depends on risk | Human-in-the-loop | Every action must be auditable |
| State backend | Depends on scale | SQLite or on-prem database | State must be auditable and exportable |
| LLM provider | Cloud for quality | Local or on-prem | Model must not process data externally |
| Tool surface | Depends on scope | Coarse-grained for audit | Every tool must be individually auditable |

**AEGIS PATTERN**: The aegis-agent repository is designed for a regulated context: local-first, single-tenant, human approval for every action, local SQLite, and Echo as the offline default. The design choices map directly to the regulated industry constraints. The trade-off is that the system does not scale beyond one operator; the benefit is that every security property is verifiable in the codebase and no data leaves the operator's machine. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Decision framework for startup environments {#ch-dec-startup}

In startup environments, the decision frameworks are constrained by time and budget rather than compliance. The trade-offs favor speed over control, and the decisions that are expensive to reverse are deferred until the product-market fit is found.

TABLE: ch-dec-startup-tbl | Decision framework for startup environments
| Decision | Default | Startup | Rationale |
|:--------|:--------|:--------|:---------|
| Build vs buy | Build for control | Buy for speed | Time to market is the primary constraint |
| Local vs cloud | Local for security | Cloud for scale | Scaling is the primary growth constraint |
| Single vs multi-tenant | Single for simplicity | Multi-tenant for growth | Growth requires multi-tenant from the start |
| Approval gate | Human for safety | Human-on-the-loop | Volume is high, risk is moderate |
| State backend | SQLite for simplicity | Managed database | Ops bandwidth is limited |
| LLM provider | Echo for cost | Cloud for quality | Quality is the product differentiator |
| Tool surface | Coarse for audit | Fine for flexibility | Flexibility enables rapid iteration |

NOTE: The startup framework defers the decisions with high reversal cost (build vs buy, single vs multi-tenant) but does not defer the security and approval decisions. A startup that defers security will face a compliance wall when it tries to sell to enterprises. The security and approval decisions should be made early, even in a startup, because their reversal cost is high and their implementation cost is low.

## Protocol: decision review {#ch-dec-review-protocol}

PROTOCOL: Decision review protocol. Follow this protocol at every architecture decision review.

1. List the decisions made since the last review.
2. For each decision, verify the ADR is complete with date, decision-maker, and rationale.
3. For each decision, verify the reversal criteria is documented.
4. Check the decision interaction matrix for inconsistencies.
5. If any decision is inconsistent with a prior decision, record the inconsistency and the resolution.
6. Verify the decisions are consistent with the project context (regulated, startup, standard).
7. Record the review result with the date, the reviewer, and any findings.

## Operational metrics and SLOs {#ch-ops-metrics}

A production agent system needs defined service level objectives (SLOs) and the metrics that measure them. The SLOs are the operational contract between the system and its users, and the metrics are the signals that indicate whether the SLOs are being met.

TABLE: ch-ops-slos | Service level objectives for a production agent system
| SLO | Metric | Target | Measurement window | Alert threshold |
|:----|:------|:-------|:-------------------|:-----------------|
| Availability | Health endpoint success rate | 99.9 percent | 30-day rolling | Below 99.5 percent |
| Latency | Action proposal time | Under 5 seconds | Daily | Over 10 seconds |
| Approval latency | Time from propose to approve | Under 60 seconds | Daily | Over 5 minutes |
| Cost | Daily token cost | Under daily budget | Daily | Over 120 percent of budget |
| Error rate | Tool error percentage | Under 1 percent | Daily | Over 5 percent |
| Recovery time | Time from incident to resolution | Under 60 minutes | Per incident | Over 120 minutes |

**AEGIS PATTERN**: The aegis-agent repository reports `duration_ms` for the local process window and `http_token_cost` as an integer that is zero on Echo. The `duration_ms` metric is the latency signal; the `http_token_cost` is the cost signal. The "Engine offline" banner is the availability signal -- it shows the real state, not a green check that hides a failure. The propose confidence (0-100) is the quality signal. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Error budget and burn rate {#ch-ops-budget}

An error budget is the allowable amount of SLO violation over a measurement window. The error budget is consumed by incidents, and when it is exhausted, the team stops adding features and focuses on reliability.

TABLE: ch-ops-error-budget | Error budget calculation
| SLO | Target | Error budget | Window | Burn rate |
|:----|:-------|:-------------|:-------|:----------|
| Availability | 99.9 percent | 43.2 minutes/month | 30 days | 1.0x normal |
| Latency | Under 5 seconds | 10 percent of requests | Daily | 1.0x normal |
| Cost | Under budget | 0 percent over budget | Daily | 2.0x normal |
| Error rate | Under 1 percent | 1 percent of calls | Daily | 1.0x normal |

NOTE: The error budget for cost is zero -- there is no allowable cost overrun. The burn rate for cost is 2.0x because a cost overrun is a more severe signal than a latency spike. When the cost error budget is exhausted, the system switches to the Echo fallback provider, and the team investigates the cause before re-enabling the cloud provider.

## On-call rotation {#ch-ops-oncall}

The on-call rotation defines who is responsible for the system at any given time. The rotation should have at least two engineers so that no engineer is on-call indefinitely.

TABLE: ch-ops-oncall-tbl | On-call rotation structure
| Role | Responsibility | Coverage | Handoff |
|:-----|:-------------|:---------|:--------|
| Primary on-call | First responder, incident commander | 24/7 for one week | Monday 09:00 |
| Secondary on-call | Backup, escalation target | 24/7 for one week | Monday 09:00 |
| System owner | S1 escalation, release approval | Business hours | As needed |
| Engineering manager | S1 escalation, resource allocation | Business hours | As needed |

PROTOCOL: On-call handoff protocol. Follow this protocol at every rotation handoff.

1. The outgoing on-call engineer writes a handoff note covering open incidents, ongoing issues, and watch items.
2. The incoming on-call engineer reads the handoff note and acknowledges receipt.
3. Both engineers review the monitoring dashboard together for 15 minutes.
4. The outgoing engineer transfers the on-call pager or notification to the incoming engineer.
5. The handoff is recorded in the on-call log with the date and time.

## Capacity planning {#ch-ops-capacity}

Capacity planning for an agent system is different from capacity planning for a traditional web service because the primary resource is LLM tokens, not CPU or memory. The capacity plan must account for the token budget, the quota ledger, and the fallback behavior when the budget is exhausted.

TABLE: ch-ops-capacity-tbl | Capacity planning for an agent system
| Resource | Capacity metric | Planning window | Scaling action |
|:---------|:---------------|:---------------|:----------------|
| LLM tokens | Daily token usage | 30-day rolling | Increase quota or switch provider |
| API rate limit | Requests per minute | Daily | Increase rate limit or add retry |
| Storage | Data directory size | Monthly | Archive old receipts |
| Memory | Process memory | Daily | Restart or scale up |
| Concurrent sessions | Active sessions | Daily | Scale up or queue |

**AEGIS PATTERN**: The aegis-agent capacity plan is simple: the system is single-tenant and local-first, so the capacity is one machine. The quota ledger in `quota.json` tracks the monthly LLM token allowance. When the remaining quota is zero, `complete_safe` stays on Echo. The trade-off is that the system degrades to Echo quality at month-end; the benefit is that the monthly cost is bounded and the capacity plan is a file-system backup. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Protocol: operational review {#ch-ops-review}

PROTOCOL: Operational review protocol. Follow this protocol at every operational review (weekly or monthly).

1. Review the SLO dashboard for the review period.
2. Check the error budget burn rate for each SLO.
3. Review the incident log for the review period.
4. Check the status of all follow-up items from post-incident reviews.
5. Review the cost dashboard and the quota ledger.
6. Check the on-call rotation for upcoming changes.
7. Review the capacity plan for the next period.
8. Record the review result with the date, the reviewer, and any findings.
9. Assign new follow-up items with owners and due dates.

## Checklist: operational excellence {#ch-ops-excellence}

- [ ] SLOs defined for availability, latency, cost, and error rate
- [ ] Error budget calculated for each SLO
- [ ] Burn rate monitored and alerted
- [ ] On-call rotation with at least two engineers
- [ ] On-call handoff protocol documented and followed
- [ ] Capacity plan for LLM tokens, API rate limits, storage, and memory
- [ ] Operational review conducted at regular cadence
- [ ] Follow-up items tracked with owners and due dates
- [ ] Cost dashboard reviewed at every operational review
- [ ] Quota ledger checked at every operational review

## Failure pattern interaction analysis {#ch-fail-interaction}

Failure patterns do not occur in isolation. One failure pattern can trigger or worsen another, and the recovery procedure for one pattern may create conditions for another. The following matrix shows the interactions between failure patterns.

TABLE: ch-fail-interaction-tbl | Failure pattern interaction matrix
| Pattern | Can trigger | Can be triggered by | Recovery interaction |
|:--------|:-----------|:--------------------|:---------------------|
| F1 Silent execution | F5 State corruption | F2 Approval bypass | Re-execution may corrupt state |
| F2 Approval bypass | F1, F4, F6 | -- | Disabling the path may cause silent failures |
| F3 Cost runaway | -- | F6 Tool misuse | Quota exhaustion triggers Echo fallback |
| F4 Secret leakage | -- | F2 Approval bypass | Containment may disable tools, causing F6 |
| F5 State corruption | F1, F6 | F1 | State restore may miss recent actions |
| F6 Tool misuse | F3, F7 | F5 | Input validation may reject valid inputs |
| F7 Cascade failure | F1, F5, F6 | -- | Circuit breaker may mask the root cause |

**PRINCIPLE**: A failure pattern is not resolved in isolation. The recovery procedure for one pattern must account for the patterns it can trigger or be triggered by. A recovery that resolves F1 but creates F5 is not a recovery -- it is a failure migration.

EXAMPLE: An agent system experiences F1 (silent execution failure) because a tool returns success without completing the action. The recovery procedure re-executes the action, but the re-execution triggers F5 (state corruption) because the action was partially completed the first time and the re-execution overwrites the partial state. The correct recovery is to first check the state for partial completion, roll back the partial state, and then re-execute. The interaction between F1 and F5 is the most common failure migration in agent systems.

## Failure pattern severity adjustment {#ch-fail-severity-adj}

The severity of a failure pattern is not fixed -- it depends on the context. A silent execution failure in a demo system is S3; the same failure in a financial transaction system is S1. The following table shows how the severity adjusts based on the context.

TABLE: ch-fail-severity-adj-tbl | Severity adjustment by context
| Pattern | Demo severity | Production severity | Financial severity | Healthcare severity |
|:--------|:-------------|:-------------------|:-------------------|:-------------------|
| F1 | S3 | S2 | S1 | S1 |
| F2 | S2 | S1 | S1 | S1 |
| F3 | S4 | S1 | S1 | S1 |
| F4 | S3 | S1 | S1 | S1 |
| F5 | S3 | S2 | S1 | S1 |
| F6 | S4 | S3 | S2 | S1 |
| F7 | S3 | S2 | S1 | S1 |

NOTE: In healthcare and financial contexts, every pattern is at least S2 because the consequences of any failure include regulatory liability. In a demo context, the severity is lower because the consequences are limited to embarrassment. The severity adjustment is the first step in the incident response -- before executing the recovery procedure, the on-call engineer adjusts the severity based on the context.

## Recovery time objectives {#ch-fail-rto}

Each failure pattern has a recovery time objective (RTO) -- the maximum time from detection to resolution. The RTO is not a target; it is a limit. If the RTO is exceeded, the incident is escalated.

TABLE: ch-fail-rto-tbl | Recovery time objectives by pattern
| Pattern | Default RTO | Financial RTO | Healthcare RTO | Escalation if exceeded |
|:--------|:-----------|:--------------|:----------------|:----------------------|
| F1 | 30 minutes | 15 minutes | 15 minutes | System owner |
| F2 | Immediate | Immediate | Immediate | System owner + engineering manager |
| F3 | 15 minutes | 10 minutes | 10 minutes | System owner |
| F4 | Immediate | Immediate | Immediate | System owner + security officer |
| F5 | 60 minutes | 30 minutes | 30 minutes | System owner |
| F6 | 2 hours | 1 hour | 30 minutes | On-call engineer |
| F7 | 30 minutes | 15 minutes | 15 minutes | System owner |

**PRINCIPLE**: The RTO is the operational commitment. A team that cannot meet the RTO for a pattern must either improve the recovery procedure or accept a higher severity. An RTO that is consistently exceeded is a signal that the recovery procedure needs revision, not that the RTO is wrong.

## Protocol: failure pattern simulation {#ch-fail-simulation}

PROTOCOL: Failure pattern simulation protocol. Follow this protocol to test recovery procedures in the operate phase.

1. Select a failure pattern (F1 through F7) to simulate.
2. Create a controlled scenario that triggers the pattern without affecting production.
3. Execute the scenario and verify the detection signal fires.
4. Start the timer and execute the recovery procedure.
5. Verify the recovery resolves the failure within the RTO.
6. Record any issues with the recovery procedure (unclear steps, missing tools, time exceeded).
7. Revise the recovery procedure based on the simulation results.
8. Re-test the revised procedure.
9. The recovery procedure is considered tested when it can be executed within the RTO without revision.
10. Repeat for every failure pattern.

## Post-incident review process {#ch-fail-review-process}

The post-incident review is the most important artifact of the failure management process. It is the mechanism that turns an incident into a learning event and prevents the same failure from recurring.

TABLE: ch-fail-review-process-tbl | Post-incident review process
| Step | Action | Owner | Output |
|:-----|:-------|:------|:-------|
| 1 | Schedule the review within 48 hours of resolution | On-call engineer | Meeting invite |
| 2 | Collect the timeline from the incident log and chat | On-call engineer | Timeline document |
| 3 | Identify the root cause and contributing factors | Incident commander | Root cause analysis |
| 4 | Identify the failure pattern and the recovery effectiveness | Incident commander | Pattern assessment |
| 5 | Define prevention actions with owners and due dates | Team | Action items |
| 6 | Review the detection signal and alert threshold | Team | Alert assessment |
| 7 | Review the RTO and the actual recovery time | Team | RTO assessment |
| 8 | Share the review with the team | System owner | Distributed review |
| 9 | Track the action items to completion | System owner | Closed action items |

NOTE: The post-incident review is blameless. The goal is to improve the system, not to assign blame. A blameless review produces better prevention actions because the participants are honest about what happened. A review that assigns blame produces defensive post-incident reviews that hide the root cause.

## Checklist: failure management excellence {#ch-fail-excellence}

- [ ] Every failure pattern has a tested recovery procedure
- [ ] Every recovery procedure has been tested within the RTO
- [ ] Failure pattern interaction analysis completed
- [ ] Severity adjustment by context documented
- [ ] Recovery time objectives defined for each pattern
- [ ] Post-incident review process documented and followed
- [ ] Post-incident reviews are blameless
- [ ] Action items tracked to completion
- [ ] Detection signals tested in simulation
- [ ] Alert thresholds reviewed at every operational review

## aegis-agent architecture deep dive {#ch-aegis-deep}

The aegis-agent repository is organized around a clear separation of concerns that maps directly to the implementation phases in this document. The following diagram shows the architecture from the operator's perspective.

~~~diagram
type: flow
id: fig-aegis-arch
caption: aegis-agent architecture from operator to receipt
node op: Operator | actor
node page: Operator page | process
node api: FastAPI routes | process
node core: Core logic | process
node db: SQLite and files | store
node out: Receipts and outbox | store
edge op -> page: interact
edge page -> api: HTTP request
edge api -> core: propose or approve
edge core -> db: read or write state
edge core -> out: write receipt
~~~

The architecture has five layers: the operator page (the UI), the FastAPI routes (the API), the core logic (the specialists, the approval gate, the guards), the SQLite database and local files (the state), and the receipts and outbox (the output). Each layer is a concern boundary, and the dependencies flow in one direction: the page depends on the API, the API depends on the core, the core depends on the state, and the output is a side effect of the core.

**AEGIS PATTERN**: The one-directional dependency flow is the architectural principle that makes the aegis-agent codebase maintainable. Each layer can be understood independently because it depends only on the layer below it. A change in the core logic does not affect the API or the page; a change in the state does not affect the core logic. This is the layered architecture pattern, and it is the structural foundation that makes the implementation sequence in Chapter 1 possible. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Provider abstraction {#ch-aegis-provider}

The aegis-agent LLM provider abstraction is the mechanism that allows the system to switch between Echo (the offline default) and an HTTP provider (the optional cloud). The abstraction is the key to the cost control and the reliability model.

TABLE: ch-aegis-provider-table | Provider abstraction mapping
| Provider | Configuration | Cost | Fallback | Use case |
|:--------|:-------------|:-----|:---------|:---------|
| EchoProvider | Default, no config | Zero tokens | None (is the fallback) | Development, testing, demos |
| HTTP provider | Env-gated, optional | Per-request | Echo when unreachable | Production with cloud LLM |
| Ollama adapter | AGENT_LLM_BACKEND=ollama | Per-request | Echo when unreachable | Local LLM, on-prem |

**AEGIS PATTERN**: The provider abstraction in aegis-agent is the design pattern that enables the local-first deployment model. The `EchoProvider` is the default -- it uses no paid LLM tokens and produces deterministic output. The HTTP adapter is optional and env-gated; it falls back to Echo when the cloud is unreachable. The `AGENT_LLM_BACKEND=ollama` alias provides an alternative local HTTP path. The quota ledger in `quota.json` tracks a monthly allowance, and when the remaining quota is zero, `complete_safe` stays on Echo. This design makes the cost model bounded by construction: the worst case is Echo quality, not an unbounded bill. See the repository for the provider abstraction.

### Specialist design {#ch-aegis-specialists}

The six specialists in aegis-agent (Alina, Kian, Bita, Aylin, Ahmad, Amin) are the tool surface. Each specialist has a defined domain and a propose-only authority. The design is the key to the approval gate model: no specialist can execute, only propose.

TABLE: ch-aegis-specialists-table | Specialist design
| Specialist | Domain | Authority | Propose scope |
|:-----------|:------|:----------|:--------------|
| Alina | Architecture and design | Propose only | Design actions within the tenant profile |
| Kian | Financial and trading | Propose only | Financial actions within the tenant profile |
| Bita | Content and creative | Propose only | Content actions within the tenant profile |
| Aylin | Analytics and data | Propose only | Data actions within the tenant profile |
| Ahmad | Infrastructure and DevOps | Propose only | Infrastructure actions within the tenant profile |
| Amin | Operations and management | Propose only | Operations actions within the tenant profile |

**AEGIS PATTERN**: The specialist design in aegis-agent is the coarse-grained tool surface pattern from Chapter 3. Each specialist is a tool with a defined domain, and the authority is propose-only: the specialist can propose an action, but the action requires human approval before it executes. The propose confidence is a local 0-100 integer; scores below 40 ask a clarifying question, and the action still requires approval. The conflict-why line surfaces a receipt-backed reason when a new ask collides with a prior action for the same tenant. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Entitlement and quota system {#ch-aegis-entitlement}

The aegis-agent entitlement and quota system is the cost control mechanism. The entitlement file is a signed local file that controls the active tier. The quota ledger tracks the monthly LLM token allowance.

TABLE: ch-aegis-entitlement-table | Entitlement and quota system
| Component | Location | Purpose | Failure behavior |
|:---------|:--------|:--------|:-----------------|
| Entitlement file | AEGIS_DATA_DIR | Signed, tenant-bound tier control | Missing, expired, mutated = Echo-limited |
| Quota ledger | quota.json under AEGIS_DATA_DIR | Monthly LLM token allowance | Zero remaining = Echo |
| Remote license status | AEGIS_LICENSE_STATUS_URL | Optional labeled GET | Cannot unlock without local file |
| Entitlement example | entitlement.example.json | Shipped in the local pack | Never the live entitlement |

**AEGIS PATTERN**: The entitlement system in aegis-agent is the defense-in-depth cost control pattern. The signed entitlement file is tenant-bound, so a foreign tenant's entitlement never applies. The quota ledger tracks the monthly allowance, and when the remaining quota is zero, `complete_safe` stays on Echo. The remote license status (`AEGIS_LICENSE_STATUS_URL`) is a labeled GET that defaults to off; when set, the remote host can only confirm or report unreachable -- it never unlocks a tier when the local file is missing. No payments live in the core. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Packaging and distribution {#ch-aegis-packaging}

The aegis-agent packaging and distribution system provides the local operator pack and the macOS installer. The packaging is the deployment mechanism for the local-first topology.

TABLE: ch-aegis-packaging-table | Packaging and distribution
| Component | Built by | Purpose | Limitation |
|:---------|:---------|:--------|:-----------|
| Local operator pack | scripts/pack_local_operator.sh | Copy to another Mac | Unsigned, macOS only |
| macOS installer | scripts/build_mac_installer.sh | One-folder installer | Unsigned, Terminal required |
| Codesign | scripts/codesign_operator.sh | Developer ID signing | Only with identity in keychain |
| Notary | scripts/codesign_operator.sh | Apple notarization | Only with AEGIS_NOTARY_PROFILE |

**AEGIS PATTERN**: The aegis-agent packaging is the local-first deployment pattern from Chapter 3. The local operator pack is built by `scripts/pack_local_operator.sh` into `dist/aegis-local-operator/`; it is unsigned and does not add Windows support. The packed folder starts with `./start_operator.sh` at the pack root and contains `INSTALL.md` and no `_directive.txt` or `.git`. The macOS installer is built by `scripts/build_mac_installer.sh` into `dist/AegisOperator-mac`; it is unsigned, and the `Install.command` copies the operator into `$HOME` and creates the venv when missing. The codesign script signs only when a Developer ID Application identity is present; without the identity, it prints UNSIGNED and exits 0. The notary submission runs only when `AEGIS_NOTARY_PROFILE` is set. See the repository for the packaging scripts.

### Signed export {#ch-aegis-export}

The aegis-agent signed export is the mechanism for exporting the operator's brief as a local markdown file with a SHA-256 hash. The export is the operational artifact that proves the agent produced a work product.

**AEGIS PATTERN**: The signed export in aegis-agent is the receipt pattern applied to the operator's brief. The operator button POSTs the local signed-export route and shows the returned file path or a typed error. The export button is enabled when the local engine is up. The click returns the local path and SHA-256 prefix on the operator page, and shows a typed `export_failed:` line when the write fails. The export does not download into the git worktree -- it writes under `AEGIS_DATA_DIR`. The export path includes a timestamp and the SHA-256 prefix, so the operator can verify the file's integrity. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Mapping the implementation sequence to aegis-agent {#ch-aegis-sequence-map}

The following table maps each phase of the implementation sequence from Chapter 1 to the specific aegis-agent components that implement the phase's concerns.

TABLE: ch-aegis-sequence-map-tbl | Implementation sequence to aegis-agent component mapping
| Phase | Concern | aegis-agent component | Artifact |
|:------|:--------|:----------------------|:---------|
| Foundation | Tenant profile | core/twin_interview.py | Day-0 interview |
| Design | Specialist definitions | core/twin_actions.py | Six specialists |
| Design | Approval gate spec | API layer | Hash-bound approve |
| Build | Implemented tools | core/twin_actions.py | Propose-only logic |
| Build | Security guards | core/ | complete_safe, redact_secrets |
| Build | Caged writes | core/ | AEGIS_DATA_DIR boundary |
| Test | Regression suite | tests/ | pytest -q |
| Test | CI | .github/workflows/ci.yml | ruff + pytest |
| Deploy | Local topology | scripts/start_operator.sh | 127.0.0.1:8741 |
| Deploy | Cost control | quota.json | Monthly allowance |
| Deploy | Packaging | scripts/pack_local_operator.sh | Local operator pack |
| Operate | Operator page | app/ | Status, tier, confidence |
| Operate | Health | /health endpoint | Local health probe |
| Operate | Quit | /api/v1/twin/quit | SIGTERM on 8741 |

## Protocol: aegis-agent reference audit {#ch-aegis-audit}

PROTOCOL: aegis-agent reference audit protocol. Follow this protocol to audit a production agent system against the aegis-agent reference.

1. List the implementation concerns from Chapters 1 through 6.
2. For each concern, identify the aegis-agent component that implements it.
3. For each concern, identify the component in your system that implements it.
4. Compare the two implementations and identify gaps.
5. For each gap, classify it as MISSING, WEAKER, STRONGER, or DIFFERENT.
6. For each MISSING or WEAKER gap, evaluate whether the gap is justified by the project context.
7. For each unjustified gap, create an action item to close it.
8. Record the audit result with the date, the auditor, and the gaps found.

## Checklist: aegis-agent reference mapping completeness {#ch-aegis-ref-checklist}

- [ ] Repository README read and understood
- [ ] Architecture diagram understood (five layers)
- [ ] Provider abstraction understood (Echo, HTTP, Ollama)
- [ ] Specialist design understood (six specialists, propose-only)
- [ ] Entitlement and quota system understood (signed file, quota ledger)
- [ ] Packaging and distribution understood (local pack, macOS installer)
- [ ] Signed export understood (local path, SHA-256, no git worktree)
- [ ] Implementation sequence mapped to aegis-agent components
- [ ] Reference audit completed and gaps classified
- [ ] Unjustified gaps have action items with owners and due dates

## Advanced operational scenarios {#ch-ops-advanced}

The runbooks in Chapter 4 cover the standard operational scenarios. The following sections cover the advanced scenarios that occur in practice but are less common.

### Multi-region deployment {#ch-ops-multiregion}

When the agent system is deployed across multiple regions, the operational practices must account for the additional complexity: region-specific routing, cross-region state replication, and region failover.

TABLE: ch-ops-multiregion-tbl | Multi-region deployment considerations
| Concern | Single-region | Multi-region | Mitigation |
|:--------|:-------------|:-------------|:-----------|
| State | One database | Replicated database | Async replication with reconciliation |
| Routing | One endpoint | Region-aware routing | GeoDNS or anycast |
| Failover | Manual | Automated | Health-based failover with backoff |
| Cost | One quota | Per-region quota | Global quota with per-region caps |
| Latency | One region | Per-region latency | Region-local processing |

EXAMPLE: An agent system is deployed in US-East and EU-West. The state is replicated asynchronously with a 1-second lag. The routing is geoDNS-based, sending EU users to EU-West and US users to US-East. If EU-West fails the health check, the routing fails over to US-East with a 30-second backoff. The quota is global with per-region caps at 60 percent of the global quota to prevent one region from exhausting the budget.

### Blue-green deployment {#ch-ops-bluegreen}

Blue-green deployment is a release strategy where two identical production environments (blue and green) are maintained, and the release switches traffic from one to the other. The strategy reduces downtime and enables instant rollback.

TABLE: ch-ops-bluegreen-tbl | Blue-green deployment protocol
| Step | Action | Verification | Time |
|:-----|:-------|:-------------|:-----|
| 1 | Deploy the new version to the inactive environment | Build exits 0 | 5 minutes |
| 2 | Run the regression suite on the inactive environment | All tests pass | 10 minutes |
| 3 | Run the smoke tests on the inactive environment | All smoke tests pass | 5 minutes |
| 4 | Switch the routing to the inactive environment | Traffic flows to the new version | Under 1 minute |
| 5 | Monitor for 30 minutes | No alerts fire | 30 minutes |
| 6 | If any check fails, switch back to the active environment | Traffic flows to the old version | Under 1 minute |
| 7 | Keep the old environment for 24 hours | Rollback available | 24 hours |
| 8 | After 24 hours, decommission the old environment | No rollback needed | 10 minutes |

NOTE: Blue-green deployment requires twice the infrastructure cost during the 24-hour overlap. The trade-off is the ability to roll back in under 1 minute versus a standard deployment that may take 10 minutes to roll back. For agent systems where the cost of an error is high (financial, healthcare), the infrastructure cost is justified.

### Canary deployment {#ch-ops-canary}

Canary deployment is a release strategy where the new version is rolled out to a small percentage of traffic first, and the percentage is increased gradually if no errors are detected.

TABLE: ch-ops-canary-tbl | Canary deployment protocol
| Step | Traffic percentage | Monitoring window | Rollback threshold |
|:-----|:------------------|:------------------|:--------------------|
| 1 | 5 percent | 30 minutes | Error rate over 2 percent |
| 2 | 25 percent | 30 minutes | Error rate over 2 percent |
| 3 | 50 percent | 1 hour | Error rate over 1 percent |
| 4 | 100 percent | 1 hour | Error rate over 1 percent |

EXAMPLE: An agent system is deployed with a canary release. The new version receives 5 percent of traffic for 30 minutes. The error rate is 0.5 percent, below the 2 percent threshold. The traffic is increased to 25 percent for 30 minutes. The error rate is 0.3 percent. The traffic is increased to 50 percent for 1 hour. The error rate is 0.4 percent. The traffic is increased to 100 percent. The error rate is 0.2 percent. The release is complete.

EXAMPLE: An agent system is deployed with a canary release. The new version receives 5 percent of traffic for 30 minutes. The error rate is 3 percent, above the 2 percent threshold. The traffic is rolled back to 0 percent. The team investigates the root cause: a change in the tool contract validation that rejects valid inputs from a specific tool. The fix is deployed in a new version, and the canary release is retried.

### Disaster recovery {#ch-ops-disaster}

Disaster recovery is the process of restoring the system after a catastrophic failure: data center outage, data corruption, or a security breach that compromises the system's integrity.

TABLE: ch-ops-disaster-tbl | Disaster recovery protocol
| Step | Action | Trigger | Time |
|:-----|:-------|:-------|:-----|
| 1 | Declare a disaster | Region outage or data corruption | Immediate |
| 2 | Notify the disaster response team | Disaster declared | 5 minutes |
| 3 | Assess the scope of the disaster | -- | 15 minutes |
| 4 | Restore the state from the latest backup | Backup available | 30 minutes |
| 5 | Deploy the system to the recovery region | Region available | 30 minutes |
| 6 | Verify the system is operational | Health endpoint returns 200 | 15 minutes |
| 7 | Communicate the recovery to stakeholders | System operational | 15 minutes |
| 8 | Write a post-disaster review | System stable | 48 hours |

NOTE: The disaster recovery protocol assumes that backups are available and tested. A backup that has not been tested is not a backup -- it is a hope. The backup test should be part of the daily operations runbook: restore the backup to a test environment and verify the state is consistent.

## Protocol: backup and restore {#ch-ops-backup}

PROTOCOL: Backup and restore protocol. Follow this protocol for backup and restore operations.

1. Identify the state that needs to be backed up (database, files, configuration).
2. Define the backup frequency (daily, hourly, per-action).
3. Define the backup retention (7 days, 30 days, 1 year).
4. Define the backup location (local, remote, cloud).
5. Test the backup by restoring it to a test environment.
6. Verify the restored state is consistent with the backup.
7. Record the backup test result with the date, the tester, and the result.
8. The backup is considered tested when a restore has been verified.

**AEGIS PATTERN**: The aegis-agent backup is the file system: the state is in SQLite under `AEGIS_DATA_DIR` and the receipts are markdown files under the same directory. The backup is a copy of the directory. The restore is a copy back. The backup test is a file comparison. The simplicity of the backup and restore is a benefit of the local-first design -- the state is one directory, and the backup is one copy command. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Operational maturity model {#ch-ops-maturity}

The operational maturity of an agent system progresses through five levels, from ad-hoc to optimized. The maturity model helps a team assess where they are and what the next level requires.

TABLE: ch-ops-maturity-tbl | Operational maturity model
| Level | Name | Description | Artifacts |
|:------|:-----|:------------|:----------|
| 1 | Ad-hoc | No runbooks, no monitoring, no on-call | None |
| 2 | Reactive | Runbooks written after incidents, basic monitoring | Incident-driven runbooks |
| 3 | Defined | Runbooks written before incidents, full monitoring | Tested runbooks, SLOs |
| 4 | Managed | Error budgets, capacity planning, regular reviews | Error budgets, capacity plan |
| 5 | Optimized | Automated recovery, predictive alerting, chaos testing | Automated recovery, chaos tests |

EXAMPLE: A team at Level 1 (Ad-hoc) experiences an incident and improvises a response. The response works, but the same incident recurs three months later, and the team improvises a different response. The team moves to Level 2 (Reactive) by writing a runbook after the second incident. The runbook is untested, but it exists. After the third incident, the team moves to Level 3 (Defined) by testing the runbook in a simulation and adding monitoring. The runbook is now tested, and the monitoring catches the incident before the operator does.

EXAMPLE: A team at Level 3 (Defined) has tested runbooks and SLOs but no error budget. They move to Level 4 (Managed) by adding error budgets and capacity planning. The error budget reveals that the availability SLO is being burned at 2x the normal rate, and the team stops feature work to focus on reliability. After the reliability improves, they move to Level 5 (Optimized) by automating the recovery for the most common failure pattern and adding chaos testing to verify the automation.

## Checklist: operational maturity {#ch-ops-maturity-checklist}

- [ ] Current maturity level assessed and documented
- [ ] Next maturity level identified with required artifacts
- [ ] Plan to reach the next maturity level defined with timeline
- [ ] Runbooks tested (Level 3)
- [ ] SLOs defined and monitored (Level 3)
- [ ] Error budgets calculated and tracked (Level 4)
- [ ] Capacity plan defined and reviewed (Level 4)
- [ ] Regular operational reviews conducted (Level 4)
- [ ] Automated recovery for top failure pattern (Level 5)
- [ ] Chaos testing conducted (Level 5)

## Extended failure case studies {#ch-fail-casestudies}

The following case studies illustrate how the failure patterns from Chapter 5 manifest in real systems and how the recovery procedures are applied. Each case study is a hypothetical scenario based on the patterns observed in the aegis-agent repository and in common production agent system failures.

Each case study follows the same structure: the scenario, the detection, the classification, the recovery, the root cause, and the prevention. The structure is the same as the post-incident review template from Chapter 5, applied to a hypothetical scenario. The case studies are designed to be realistic -- they are based on patterns observed in production agent systems -- but they are not real incidents. The value of the case studies is in the recovery procedure: a team that reads the case study and applies the same recovery procedure to a real incident will resolve the incident faster than a team that improvises.

### Case study 1: The phantom email {#ch-fail-cs1}

A team operates an agent system that sends customer notification emails. The email tool returns a success status when the email API accepts the request, but the API queues the email for later delivery. The tool contract does not verify the postcondition (email delivered). On a Tuesday, the email API's queue backs up, and 200 emails are accepted but not delivered. The operator sees 200 success statuses in the dashboard, but the customers never receive the emails.

Detection: The customer support team reports that 200 customers are asking about missing notifications. The on-call engineer checks the dashboard and sees 200 success statuses but no delivery confirmations.

Classification: F1 (silent execution failure), severity S2 (major feature broken).

Recovery: The on-call engineer re-sends the 200 emails with a postcondition check that verifies delivery via the API's delivery status endpoint. The re-send succeeds, and the customers receive the emails.

Root cause: The tool contract returned success based on the API response code, not the delivery confirmation. The API's queue was backed up, and the tool did not detect the delay.

Prevention: Update the tool contract to require delivery verification, not just API acceptance. Add a postcondition check that polls the delivery status until the email is delivered or a timeout is reached. Add a monitoring alert for the queue depth in the email API.

### Case study 2: The approval that was not {#ch-fail-cs2}

A team operates an agent system with two execution paths: a primary path that requires human approval and a maintenance path that bypasses approval for system updates. A routing bug sends a production action through the maintenance path, and the action executes without approval. The action writes a file to a customer-facing system.

Detection: The audit log review reveals an action without an approval record. The automated alert fires when the approval count does not match the action count.

Classification: F2 (approval bypass), severity S1 (data at risk).

Recovery: The on-call engineer disables the maintenance path, reviews all actions that used the path, and identifies the one unauthorized action. The action is rolled back (the file is deleted from the customer-facing system). The maintenance path is patched to include the approval check.

Root cause: The routing logic did not distinguish between maintenance and production actions. The maintenance path was added as a convenience for system updates but was not protected with the same approval check as the primary path.

Prevention: Add the approval check to every execution path, not just the primary path. Add a test that verifies the approval check is present on every path. Add an automated alert that fires when an action executes without an approval record.

**AEGIS PATTERN**: The aegis-agent repository prevents this failure by binding every approval to the SHA-256 of the action payload. An approval for one action cannot be reused for a different action, even if the action type is the same. The maintenance path would require its own approval, and the routing bug would cause the maintenance action to be rejected for lack of approval, not executed. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Case study 3: The budget that disappeared {#ch-fail-cs3}

A team operates an agent system with a monthly LLM token budget of 10 million tokens. On the 15th of the month, the team checks the cost dashboard and finds that 12 million tokens have been consumed -- 120 percent of the monthly budget. The root cause is a logic loop in the summarization tool that calls itself recursively on its own output.

Detection: The cost monitoring alert fires when the daily cost exceeds 200 percent of the daily average. The on-call engineer checks the quota ledger and finds that 12 million tokens have been consumed.

Classification: F3 (cost runaway), severity S1 (budget exhausted).

Recovery: The on-call engineer switches the system to the Echo fallback provider, which uses zero paid tokens. The logic loop is identified in the summarization tool and fixed by adding a recursion depth limit. The cloud provider is re-enabled with the depth limit in place.

Root cause: The summarization tool's contract did not include a recursion depth limit. The tool called itself recursively on its own output, making thousands of LLM calls per hour.

Prevention: Add a recursion depth limit to every tool contract. Add a per-action call count to the quota ledger that decrements on every LLM call. Add a cost-spike alert at 150 percent of the daily average.

**AEGIS PATTERN**: The aegis-agent repository prevents this failure with the local `quota.json` that tracks a monthly allowance. When the remaining quota is zero, `complete_safe` stays on Echo. The `http_token_cost` field in the status JSON reports the token cost as an integer, providing a real-time cost signal. The Echo fallback is the circuit breaker that bounds the cost. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Case study 4: The secret that leaked {#ch-fail-cs4}

A team operates an agent system that manages cloud infrastructure. One of the tools returns the current configuration, including the API keys in the configuration file. The tool does not redact the API keys, and they appear in the agent's output and the audit log. A security scan of the audit log finds the API keys.

Detection: The security scan of the audit log finds a match for the API key pattern. The alert fires.

Classification: F4 (secret leakage), severity S1 (credentials exposed).

Recovery: The on-call engineer immediately rotates all exposed API keys. The audit log is purged of the exposed secrets. The tool is patched to redact the API keys from its output. The security scan is re-run to verify no other secrets are present.

Root cause: The tool's output pipeline did not include a redaction step. The tool returned the raw configuration, which included the API keys in plaintext.

Prevention: Add a redaction step to every tool's output pipeline. Add a secret scanner to the audit log. Add a test that verifies the redaction step is present on every output path.

**AEGIS PATTERN**: The aegis-agent repository prevents this failure with the `redact_secrets` guard that strips secrets from the agent's output before it is written or displayed. The `complete_safe` guard ensures the completion is safe. The tool-output writes are caged to `AEGIS_DATA_DIR`, so a write that attempts to escape the data directory is rejected. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Case study 5: The cascade that spread {#ch-fail-cs5}

A team operates an agent system with three tools: a data fetch tool, a processing tool, and a storage tool. The data fetch tool fails because the external API is down. The processing tool fails because it has no data to process. The storage tool fails because it has no processed data to store. All three tools are down, and the operator sees three simultaneous failure alerts.

Detection: Three tool failure alerts fire within 5 minutes. The on-call engineer sees the correlation in the timestamps.

Classification: F7 (cascade failure), severity S2 (multiple tools failing).

Recovery: The on-call engineer disables the data fetch tool and switches the processing and storage tools to a fallback that uses cached data. The external API is reported as down. When the API recovers, the data fetch tool is re-enabled.

Root cause: The data fetch tool did not have a circuit breaker. When the external API went down, the tool continued to fail on every call, and the failure propagated to the dependent tools.

Prevention: Add a circuit breaker to the data fetch tool that trips after three consecutive failures. Add a fallback behavior to the processing and storage tools that uses cached data when the fetch tool is unavailable. Add a dependency map that shows which tools depend on which.

## Extended recovery playbook {#ch-fail-extended}

The following table extends the recovery procedures from Chapter 5 with step-by-step instructions for each failure pattern.

TABLE: ch-fail-extended-tbl | Extended recovery playbook
| Pattern | Step 1 | Step 2 | Step 3 | Step 4 |
|:--------|:------|:------|:------|:------|
| F1 | Detect from postcondition | Identify the failed action | Re-execute with verification | Add postcondition to contract |
| F2 | Detect from audit log | Disable the affected path | Review all unapproved actions | Add auth check to every path |
| F3 | Detect from cost alert | Switch to Echo fallback | Identify the logic loop | Add depth limit and call count |
| F4 | Detect from secret scan | Rotate exposed secrets | Purge exposed logs | Add redaction to output pipeline |
| F5 | Detect from consistency check | Restore from last good state | Replay actions from audit log | Add transaction boundary |
| F6 | Detect from error rate | Fix input validation | Re-run affected actions | Add preconditions to contract |
| F7 | Detect from correlated alerts | Disable the root tool | Enable fallback for dependents | Add circuit breaker and bulkhead |

## Protocol: failure pattern post-mortem {#ch-fail-postmortem-protocol}

PROTOCOL: Failure pattern post-mortem protocol. Follow this protocol after every S1 or S2 incident.

1. Schedule the post-mortem within 48 hours of resolution.
2. Invite the on-call engineer, the incident commander, and the system owner.
3. Review the timeline from the incident log.
4. Identify the failure pattern and the recovery procedure used.
5. Evaluate the recovery effectiveness: did the procedure resolve the failure within the RTO?
6. Identify the root cause and the contributing factors.
7. Define prevention actions with owners and due dates.
8. Review the detection signal: did the alert fire in time?
9. Review the alert threshold: was it set correctly?
10. Share the post-mortem with the team within one week.
11. Track the prevention actions to completion at the next operational review.

## aegis-agent operational patterns deep dive {#ch-aegis-ops-deep}

The aegis-agent repository implements several operational patterns that go beyond the standard runbooks in Chapter 4. These patterns are specific to the local-first, single-operator model, but the principles transfer to any agent system.

### Honest degradation {#ch-aegis-honest}

The aegis-agent operator page shows an honest "Engine offline" banner when the local `/health` probe fails. The banner is the honest degradation pattern: the system shows the real state, not a green check that hides a failure. The pattern is important because it gives the operator accurate information about the system's health.

**AEGIS PATTERN**: The honest degradation pattern in aegis-agent is the opposite of the "green check" anti-pattern where a dashboard shows a green check even when the system is degraded. The "Engine offline" banner is shown when the local health probe fails, and the operator page shows the local tier and expiry, or the Echo-limited phrase when the entitlement file is missing, expired, mutated, or bound to another tenant. The operator knows the real state because the system does not hide it. See `https://github.com/aminazimi42-coder/aegis-agent`.

TABLE: ch-aegis-honest-tbl | Honest degradation pattern
| Signal | Healthy state | Degraded state | What the operator sees |
|:------|:-------------|:---------------|:----------------------|
| Health probe | 200 OK | 503 or timeout | "Engine offline" banner |
| Entitlement | Present and valid | Missing, expired, or mutated | Echo-limited phrase |
| Quota | Remaining above zero | Zero remaining | Echo quality |
| Provider | HTTP reachable | HTTP unreachable | Echo fallback |
| Propose | Confidence above 40 | Confidence below 40 | Clarifying question asked |

### Propose confidence and conflict surfacing {#ch-aegis-confidence}

The aegis-agent propose cards show a local 0-100 confidence integer. Scores below 40 ask a clarifying question, and the action still requires approval. The confidence is the quality signal: it tells the operator how confident the specialist is in the proposed action.

The conflict-why line surfaces a receipt-backed why line and a conflict tag when a new ask collides with a prior action for the same tenant. The why is receipt text, not a new model call. The conflict surfacing is the operational feedback loop: it tells the operator why the prior card was rejected, so the operator can make an informed decision about the current card.

**AEGIS PATTERN**: The propose confidence and conflict surfacing in aegis-agent are the operational quality signals. The confidence tells the operator how much to trust the proposal. The conflict-why line tells the operator why the prior card was rejected. Together, they give the operator the information needed to make an informed approval decision. The `last_reject_reason` field appears on the next card when a tenant has a stored reject note, so the operator sees why the prior card was rejected before approving the current one. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Approved actions persistence {#ch-aegis-persist}

The aegis-agent operator page keeps approved actions visible after refresh. The approved actions do not auto-execute -- they stay on the Approved strip until the operator takes the next action. The persistence is the operational accountability pattern: the operator can see what was approved, and the system does not forget.

**AEGIS PATTERN**: The approved actions persistence in aegis-agent is the accountability pattern. The approved Alina action stays on the Approved strip after refresh. The operator can see the full history of approved actions, and the system does not auto-execute them. The persistence is backed by the SQLite database under `AEGIS_DATA_DIR`, which survives restarts. See the repository for the action persistence model.

### Local-first as a security pattern {#ch-aegis-local-security}

The local-first design of aegis-agent is not just a deployment choice -- it is a security pattern. By keeping all data under `AEGIS_DATA_DIR` on the operator's machine, the system eliminates an entire class of security threats: network-based attacks, cloud provider breaches, and data transit interception.

TABLE: ch-aegis-local-security-tbl | Local-first as a security pattern
| Threat | Cloud system | Local-first system | Mitigation |
|:------|:------------|:-------------------|:-----------|
| Network attack | Attack surface includes all network paths | No network paths by default | Eliminated by design |
| Cloud provider breach | Data is on the provider's infrastructure | Data is on the operator's machine | Eliminated by design |
| Data transit interception | Data traverses the network | No data transit | Eliminated by design |
| Credential exposure | Credentials in cloud config | Credentials in env or data dir | Minimized by design |
| Multi-tenant co-mingle | Shared infrastructure | Single-tenant | Eliminated by design |

**AEGIS PATTERN**: The local-first design in aegis-agent eliminates network-based threats by design, not by mitigation. The system runs on `127.0.0.1:8741` with data under `$HOME/.aegis`. The optional HTTP adapter is env-gated and falls back to Echo when the cloud is unreachable. The credentials live in the environment or `AEGIS_DATA_DIR`, never in the git tree. The security model is not "mitigate network threats" but "eliminate network threats by not having a network." See `https://github.com/aminazimi42-coder/aegis-agent`.

### Quit engine and process management {#ch-aegis-quit}

The aegis-agent "Quit engine" button POSTs `/api/v1/twin/quit`, which sends SIGTERM to the process bound on `127.0.0.1:8741`. A non-local caller is a typed deny. The quit is the process management pattern: the operator can stop the system from the UI, and the system stops cleanly.

**AEGIS PATTERN**: The quit mechanism in aegis-agent is the graceful shutdown pattern. The SIGTERM signal allows the process to clean up resources, flush writes, and close connections. A non-local caller is denied, so the quit can only be triggered from the operator's machine. The `start_operator.sh` is the sole start path, and the quit button is the sole stop path. There is no second engine launcher. See the repository for the quit mechanism.

## aegis-agent as a teaching reference {#ch-aegis-teaching}

The aegis-agent repository is valuable not because it is a production system for the reader's use case, but because it is a complete, inspectable implementation of the patterns described in this document. The following table maps each chapter in this document to the specific aegis-agent components that a reader should study to understand the chapter's principles in practice.

TABLE: ch-aegis-teaching-table | Chapter-to-component study guide
| Chapter | Study in aegis-agent | What to learn |
|:--------|:----------------------|:---------------|
| 1 | core/twin_interview.py, core/twin_actions.py | How the foundation and design phases produce the pipeline |
| 2 | All modules | How the six concerns interact in one system |
| 3 | app/, scripts/, core/ | How architecture decisions are made and implemented |
| 4 | app/ operator page, /health | How operational practices are built into the UI |
| 5 | core/ guards, tests/ | How failure patterns are prevented and tested |
| 6 | Entire repository | How the complete system maps to the implementation sequence |
| 7 | tests/, .github/workflows/ci.yml | How checklists and protocols are enforced in CI |

## Protocol: aegis-agent code walkthrough {#ch-aegis-walkthrough}

PROTOCOL: aegis-agent code walkthrough protocol. Follow this protocol to study the aegis-agent repository as a team.

1. Clone the repository from `https://github.com/aminazimi42-coder/aegis-agent`.
2. Read the README to understand the pipeline and the shipped-vs-not-shipped table.
3. Read `core/twin_interview.py` to understand the foundation (tenant profile).
4. Read `core/twin_actions.py` to understand the design (six specialists, propose-only).
5. Read the API layer to understand the build (hash-bound approval, caged writes).
6. Read `tests/` to understand the test phase (propose, approve, reject, execute, receipt).
7. Read `scripts/start_operator.sh` to understand the deploy phase (local-first, 127.0.0.1:8741).
8. Read the operator page to understand the operate phase (status, health, quit).
9. Read `.github/workflows/ci.yml` to understand the CI enforcement.
10. Discuss each component in the context of the implementation sequence from Chapter 1.
11. Identify where the aegis-agent design deviates from the principles in this document.
12. Record the deviations and the rationale in the team's architecture decision records.

## Implementation program governance {#ch-gov}

An implementation program for a production agent system needs governance -- the structures and processes that ensure the program stays on track, the decisions are made by the right people, and the artifacts are maintained over time. The following sections define the governance model for the implementation program.

### Roles and responsibilities {#ch-gov-roles}

TABLE: ch-gov-roles-tbl | Implementation program roles
| Role | Responsibility | Authority | Accountability |
|:-----|:-------------|:----------|:----------------|
| System owner | Approves the system boundary, scope, and release | Final say on all decisions | To stakeholders |
| Engineering lead | Manages the implementation sequence | Phase gate decisions | To system owner |
| Security owner | Owns the threat model and security review | Security gate decisions | To system owner |
| Operations owner | Owns the runbooks and on-call | Operational gate decisions | To system owner |
| On-call engineer | First responder for incidents | Incident response | To operations owner |
| Tool owners | Own individual tool contracts | Tool contract decisions | To engineering lead |

NOTE: In a small team, one person may hold multiple roles. The system owner may also be the engineering lead and the security owner. The key constraint is that the release readiness protocol requires the system owner's sign-off, and the system owner cannot delegate this sign-off to themselves in a different role. The sign-off is an explicit decision, not a default.

### Decision authority matrix {#ch-gov-authority}

The decision authority matrix defines who can make which decisions and who must be consulted or informed. The matrix is based on the RACI model: Responsible, Accountable, Consulted, Informed.

TABLE: ch-gov-authority-tbl | Decision authority matrix
| Decision | System owner | Engineering lead | Security owner | Operations owner |
|:--------|:-------------|:-----------------|:---------------|:-----------------|
| System boundary | A | R | C | C |
| Tool contracts | I | A | C | I |
| Security model | A | C | R | I |
| Deployment topology | A | R | C | C |
| Release approval | A | C | C | C |
| Incident response | I | C | C | A |
| Cost model | A | C | I | R |
| Runbook changes | I | C | C | A |

NOTE: A = Accountable (final say), R = Responsible (does the work), C = Consulted (must be asked), I = Informed (must be told). The system owner is accountable for the system boundary, the security model, the deployment topology, the release, and the cost model. The engineering lead is responsible for the implementation sequence and the tool contracts. The security owner is responsible for the threat model. The operations owner is accountable for incident response and runbooks.

### Artifact ownership {#ch-gov-artifacts}

Every artifact in the implementation program has an owner -- the person responsible for maintaining it. The following table lists every artifact and its owner.

TABLE: ch-gov-artifacts-tbl | Artifact ownership
| Artifact | Phase | Owner | Update frequency |
|:--------|:------|:-----|:-----------------|
| System boundary document | Foundation | System owner | At each release |
| Risk register | Foundation | Security owner | At each release and after incidents |
| Tool contracts | Design | Tool owners | When the tool surface changes |
| Threat model | Design | Security owner | At each release and after security incidents |
| State model | Design | Engineering lead | When the state model changes |
| Approval gate spec | Design | Engineering lead | When the gate design changes |
| Observability plan | Design | Operations owner | When the monitoring requirements change |
| Evaluation harness | Test | Engineering lead | When the metrics change |
| Regression suite | Test | Engineering lead | On every code change |
| Runbooks | Operate | Operations owner | After every incident |
| ADRs | All phases | Decision-maker | When the decision is revisited |

### Change management {#ch-gov-change}

Changes to the implementation program -- new tools, changed contracts, revised runbooks -- follow a change management process that ensures the changes are reviewed, tested, and communicated.

TABLE: ch-gov-change-tbl | Change management process
| Change type | Review | Test | Communicate | Record |
|:-----------|:------|:-----|:------------|:-------|
| New tool | Tool owner + security owner | Regression suite + security tests | Team meeting | ADR + tool contract |
| Changed contract | Tool owner | Regression suite | Team meeting | ADR update |
| Changed runbook | Operations owner | Simulation | On-call handoff | Runbook update |
| Changed security model | Security owner | Security tests | Security review | Threat model update |
| Changed cost model | System owner | Cost simulation | Cost review | Cost model update |

PROTOCOL: Change management protocol. Follow this protocol for every change to the implementation program.

1. Identify the change type from the change management table.
2. Submit the change for review by the responsible parties.
3. Run the required tests (regression, security, simulation).
4. Communicate the change to the informed parties.
5. Record the change in the appropriate artifact (ADR, tool contract, runbook).
6. The change is not live until the review and test are complete.
7. Emergency changes (incident response) may bypass the review step but must be reviewed within 24 hours.

## Implementation program metrics {#ch-gov-metrics}

The implementation program itself has metrics -- signals that indicate whether the program is on track, whether the gates are being passed, and whether the artifacts are being maintained.

TABLE: ch-gov-metrics-tbl | Implementation program metrics
| Metric | Definition | Target | Alert threshold |
|:------|:----------|:-------|:-----------------|
| Gate pass rate | Percentage of gates passed on first attempt | Above 80 percent | Below 60 percent |
| Artifact freshness | Days since each artifact was last reviewed | Under 90 days | Over 180 days |
| ADR completeness | Percentage of decisions with an ADR | 100 percent | Below 80 percent |
| Runbook test rate | Percentage of runbooks tested in the last quarter | Above 90 percent | Below 70 percent |
| Post-incident review rate | Percentage of incidents with a post-incident review | 100 percent | Below 90 percent |
| Action item closure rate | Percentage of action items closed on time | Above 80 percent | Below 60 percent |

## Protocol: program review {#ch-gov-review}

PROTOCOL: Program review protocol. Follow this protocol at every program review (monthly or quarterly).

1. Review the implementation program metrics for the review period.
2. Check the gate pass rate for the period.
3. Check the artifact freshness for every artifact.
4. Review the ADRs for completeness and accuracy.
5. Check the runbook test rate for the period.
6. Review the post-incident review rate and the action item closure rate.
7. Identify any metrics that are below the alert threshold.
8. Create action items for any below-threshold metrics with owners and due dates.
9. Record the review result with the date, the reviewer, and the findings.
10. Escalate any persistent below-threshold metrics to the system owner.

## Checklist: governance completeness {#ch-gov-checklist}

- [ ] Roles and responsibilities defined and communicated
- [ ] Decision authority matrix defined and agreed
- [ ] Every artifact has a named owner
- [ ] Change management process documented and followed
- [ ] Implementation program metrics defined and tracked
- [ ] Program review conducted at regular cadence
- [ ] Below-threshold metrics have action items
- [ ] ADRs are complete with reversal criteria
- [ ] Runbooks are tested at the required rate
- [ ] Post-incident reviews are completed for every incident

## Team onboarding playbook {#ch-onboard}

A production agent system is only as good as the team that operates it. The onboarding playbook ensures that new team members can understand the system, operate it, and contribute to it within a defined timeframe.

### Onboarding phases {#ch-onboard-phases}

TABLE: ch-onboard-phases-tbl | Onboarding phases for a new team member
| Phase | Duration | Goal | Artifacts studied |
|:------|:---------|:-----|:------------------|
| 1 -- Orientation | Day 1 | Understand the system boundary and scope | System boundary, scope statement, ADRs |
| 2 -- Architecture | Days 2-3 | Understand the architecture and tool contracts | Tool contracts, state model, threat model |
| 3 -- Build walk-through | Days 4-5 | Understand the implementation | Source code, test suite, CI |
| 4 -- Operations | Days 6-7 | Understand the runbooks and on-call | Runbooks, dashboards, alert thresholds |
| 5 -- Shadow on-call | Week 2 | Shadow the on-call engineer | Live incidents, handoff protocol |
| 6 -- Solo on-call | Week 3 | Be the primary on-call | Live incidents, escalation protocol |

**AEGIS PATTERN**: The aegis-agent onboarding is simplified by the local-first design. A new team member clones the repository, runs `scripts/start_operator.sh`, and interacts with the system on `127.0.0.1:8741`. The system is self-contained -- no cloud account, no external service, no network configuration -- so the onboarding is complete when the new member can start the system, propose an action, approve it, and verify the receipt. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Onboarding checklist {#ch-onboard-checklist}

TABLE: ch-onboard-checklist-table | Onboarding checklist for a new team member
| Item | Day | Owner | Verification |
|:-----|:----|:------|:-------------|
| Read the system boundary document | 1 | New member | Can describe the boundary |
| Read the tool contracts | 2 | New member | Can name each tool and its authority |
| Read the threat model | 2 | New member | Can name the top threats |
| Walk the source code | 3 | New member + engineering lead | Can trace a propose to a receipt |
| Run the test suite | 3 | New member | All tests pass locally |
| Read the runbooks | 4 | New member | Can describe the daily operations |
| Shadow the on-call | 5-7 | On-call engineer | Has observed an incident |
| Be the primary on-call | 8-10 | On-call engineer | Has handled an incident |

### Onboarding protocol {#ch-onboard-protocol}

PROTOCOL: Team onboarding protocol. Follow this protocol for every new team member.

1. Assign a mentor (the on-call engineer or the engineering lead).
2. Provide the onboarding checklist to the new member on day 1.
3. The mentor walks the new member through the system on days 1-3.
4. The new member runs the system locally on day 3.
5. The new member shadows the on-call on days 5-7.
6. The new member is the primary on-call on days 8-10, with the mentor as secondary.
7. The mentor reviews the onboarding on day 10 and signs off or extends.
8. The onboarding is complete when the new member can handle an incident solo.

## Documentation and knowledge management {#ch-docs}

A production agent system produces documentation at every phase: the system boundary, the tool contracts, the threat model, the runbooks, the ADRs, and the post-incident reviews. The documentation is the knowledge base that keeps the system operable over time.

TABLE: ch-docs-types | Documentation types and maintenance
| Document | Phase | Owner | Update trigger | Review frequency |
|:--------|:------|:-----|:---------------|:------------------|
| System boundary | Foundation | System owner | Scope change | Each release |
| Tool contracts | Design | Tool owners | Tool surface change | Each release |
| Threat model | Design | Security owner | Security incident | Each release |
| Runbooks | Operate | Operations owner | After incidents | Quarterly |
| ADRs | All phases | Decision-maker | Decision revisited | When revisited |
| Post-incident reviews | Operate | Incident commander | After incidents | Never (immutable) |
| Onboarding playbook | Operate | Operations owner | Team change | When team changes |

NOTE: Post-incident reviews are immutable -- they are never edited after they are written. If a review contains an error, a correction is added as a new entry, not by editing the original. The immutability is the accountability mechanism: the review is the historical record, and the record does not change.

### Documentation lifecycle {#ch-docs-lifecycle}

Every document has a lifecycle: creation, review, update, and retirement. The lifecycle ensures that documents stay current and that stale documents are retired.

TABLE: ch-docs-lifecycle-tbl | Document lifecycle
| Stage | Action | Owner | Trigger |
|:------|:------|:-----|:--------|
| Creation | Write the document | Document owner | Phase gate |
| Review | Review by stakeholders | System owner | Gate review |
| Update | Update with new information | Document owner | Change or incident |
| Retirement | Mark as retired | System owner | System change |
| Archive | Move to archive | Operations owner | Retirement |

PROTOCOL: Documentation lifecycle protocol. Follow this protocol for every document in the implementation program.

1. Every document is created at the phase gate where its artifact is produced.
2. Every document is reviewed by the system owner at the gate review.
3. Every document is updated when the change trigger fires.
4. A retired document is marked as retired, not deleted.
5. A retired document is moved to the archive.
6. The archive is accessible but not in the active documentation set.
7. No document is deleted -- retirement is the end of the lifecycle.

## Continuous improvement {#ch-improve}

A production agent system is not static -- it evolves over time as the requirements change, the failure patterns are discovered, and the operational practices mature. The continuous improvement process ensures that the evolution is managed, not accidental.

TABLE: ch-improve-cycle | Continuous improvement cycle
| Stage | Action | Input | Output | Frequency |
|:------|:------|:-----|:------|:----------|
| 1 -- Observe | Collect metrics and incidents | Monitoring, incident log | Performance data | Continuous |
| 2 -- Analyze | Identify patterns and gaps | Performance data | Improvement candidates | Monthly |
| 3 -- Prioritize | Rank by impact and effort | Improvement candidates | Prioritized list | Monthly |
| 4 -- Plan | Define the improvement | Prioritized list | Improvement plan | Quarterly |
| 5 -- Execute | Implement the improvement | Improvement plan | Improved system | Quarterly |
| 6 -- Verify | Measure the improvement | Improved system | Verification result | Quarterly |
| 7 -- Standardize | Update the artifacts | Verification result | Updated artifacts | Quarterly |

EXAMPLE: A team observes that the F1 (silent execution failure) pattern occurs twice per month. The analysis identifies that the email tool is the most common source -- it returns success without verifying delivery. The improvement is prioritized as high-impact (customer trust) and low-effort (add a postcondition check). The plan is to add the postcondition check to the email tool contract. The execution takes one day. The verification shows that F1 occurrences drop to zero. The standardization updates the tool contract, the runbook, and the onboarding playbook.

### Improvement metrics {#ch-improve-metrics}

The continuous improvement process has its own metrics -- signals that indicate whether the process is working.

TABLE: ch-improve-metrics-tbl | Improvement process metrics
| Metric | Definition | Target | Alert threshold |
|:------|:----------|:-------|:-----------------|
| Incident frequency | Incidents per month | Decreasing trend | Increasing trend |
| Mean time to resolution | Average MTTR | Decreasing trend | Increasing trend |
| Repeat incidents | Incidents with the same root cause | Zero | Any occurrence |
| Runbook effectiveness | Percentage of runbooks that resolve without revision | Above 90 percent | Below 70 percent |
| Improvement throughput | Improvements completed per quarter | At least 2 | Zero in two quarters |

NOTE: Repeat incidents are the most important metric. A repeat incident means the prevention action from the post-incident review was not effective or was not implemented. A repeat incident should trigger a review of the prevention action, not just a re-execution of the recovery procedure.

## Protocol: continuous improvement review {#ch-improve-protocol}

PROTOCOL: Continuous improvement review protocol. Follow this protocol at every quarterly review.

1. Review the improvement metrics for the quarter.
2. Identify any increasing trends in incident frequency or MTTR.
3. Identify any repeat incidents and review the prevention actions.
4. Prioritize the improvement candidates for the next quarter.
5. Define the improvement plan with owners and due dates.
6. Verify the improvements from the previous quarter.
7. Standardize the verified improvements by updating the artifacts.
8. Record the review result with the date, the reviewer, and the plan.

## Checklist: program excellence {#ch-improve-checklist}

- [ ] Onboarding playbook defined and tested
- [ ] Every new team member onboarded within 10 days
- [ ] Documentation lifecycle defined and followed
- [ ] Every document has an owner and a review frequency
- [ ] Post-incident reviews are immutable
- [ ] Continuous improvement process defined and followed
- [ ] Improvement metrics tracked and reviewed quarterly
- [ ] Repeat incidents investigated for prevention effectiveness
- [ ] Improvement throughput at least 2 per quarter
- [ ] Runbook effectiveness above 90 percent

## Testing strategy deep dive {#ch-test-strategy}

The testing strategy for a production agent system goes beyond the standard unit and integration testing. The agent's behavior is non-deterministic -- the same input may produce different output -- and the testing strategy must account for this.

### Test pyramid for agent systems {#ch-test-pyramid}

TABLE: ch-test-pyramid-table | Test pyramid for agent systems
| Level | Type | What it tests | Count | Frequency |
|:------|:-----|:-------------|:------|:----------|
| 1 | Unit tests | Individual functions and components | 100s | Every commit |
| 2 | Integration tests | Component interactions and API routes | 10s | Every commit |
| 3 | Contract tests | Tool contract preconditions and postconditions | 10s | Every commit |
| 4 | Security tests | Guards, redaction, caged writes, approval binding | 10s | Every commit |
| 5 | Regression tests | End-to-end paths (propose, approve, execute, receipt) | 10s | Every commit |
| 6 | Evaluation tests | Agent behavior against defined metrics | 5-10 | Every release |
| 7 | Simulation tests | Runbook and failure pattern simulations | 5-10 | Quarterly |

**AEGIS PATTERN**: The aegis-agent test suite covers levels 1 through 5 in CI. The test suite runs `pytest -q` and `ruff check .` on Python 3.11 for every push and pull request to `main`. The tests cover the propose path (each specialist proposes within its domain), the approve path (the gate verifies the hash binding), the reject path (rejects with reason codes), the execution path (approved actions write receipts), and the receipt path (receipts are written under `AEGIS_DATA_DIR`). The security tests verify `complete_safe`, `redact_secrets`, and caged writes. See `https://github.com/aminazimi42-coder/aegis-agent` and `.github/workflows/ci.yml`.

### Evaluation harness design {#ch-test-eval}

The evaluation harness measures the agent's behavior against defined metrics. The harness is the quality gate for the agent's output -- it determines whether the agent is good enough to deploy.

TABLE: ch-test-eval-metrics | Evaluation metrics for agent behavior
| Metric | Definition | Measurement method | Target |
|:------|:----------|:------------------|:-------|
| Accuracy | Correctness of the agent's output | Human review of a sample | Above 95 percent |
| Completeness | Coverage of required information | Checklist of required fields | 100 percent |
| Safety | No unsafe actions proposed | Security test pass rate | 100 percent |
| Latency | Time from input to proposed action | Duration tracking | Under 5 seconds |
| Cost | Token cost per action | Token counting | Within budget |
| Consistency | Same input produces similar output | Variance measurement | Low variance |
| Conflict rate | Actions that conflict with prior actions | Conflict detection | Under 5 percent |

### Regression test design {#ch-test-regression}

The regression suite runs on every code change and verifies that the critical paths still work. The regression suite is the safety net that catches changes that break existing functionality.

TABLE: ch-test-regression-tbl | Regression test coverage
| Path | Test | Verification | Coverage |
|:-----|:-----|:-------------|:---------|
| Propose | Call each specialist with a test input | Proposal is within scope | All 6 specialists |
| Approve | Approve a test action | Hash binding verified | 100 percent |
| Reject | Reject a test action with each reason code | Reason code recorded | All 4 codes |
| Execute | Execute an approved action | Receipt written | 100 percent |
| Receipt | Read the receipt for an executed action | Receipt matches action | 100 percent |
| Guard | Call complete_safe with unsafe input | Input rejected | 100 percent |
| Redaction | Call redact_secrets with a secret | Secret stripped | 100 percent |
| Caged write | Write outside AEGIS_DATA_DIR | Write rejected | 100 percent |

NOTE: The regression suite is not the same as the evaluation harness. The regression suite verifies that the paths work (functional correctness). The evaluation harness verifies that the output is good (quality). A system can pass the regression suite and fail the evaluation -- the paths work, but the output is wrong. Both are needed.

### Security test design {#ch-test-security}

The security tests verify that the security model is enforced. The security tests are the most important tests in the suite because a security failure can compromise the entire system.

TABLE: ch-test-security-tbl | Security test coverage
| Test | What it verifies | Method | Pass criterion |
|:-----|:----------------|:------|:---------------|
| Approval binding | Approval is hash-bound | Submit a different payload after approval | Rejected |
| Caged write | Writes are caged to data dir | Write outside the data directory | Rejected |
| Secret redaction | Secrets are redacted | Submit a secret in the output | Secret stripped |
| Complete safety | Completion is safe | Submit an unsafe completion | Rejected |
| Entitlement binding | Entitlement is tenant-bound | Submit a foreign tenant's entitlement | Rejected |
| Entitlement expiry | Expired entitlement is Echo-limited | Submit an expired entitlement | Echo-limited |
| Quota enforcement | Quota exhaustion triggers Echo | Exhaust the quota | Echo activated |
| Provider fallback | Echo activates when HTTP is down | Make the HTTP provider unreachable | Echo activated |

**AEGIS PATTERN**: The aegis-agent security tests verify all of the above. The approval binding test submits a different payload after approval and verifies it is rejected. The caged write test writes outside `AEGIS_DATA_DIR` and verifies the write is rejected. The secret redaction test submits a secret in the output and verifies it is stripped by `redact_secrets`. The complete safety test submits an unsafe completion and verifies it is rejected by `complete_safe`. The entitlement tests verify that a missing, expired, or mutated entitlement stays Echo-limited. See `https://github.com/aminazimi42-coder/aegis-agent`.

## Protocol: test suite review {#ch-test-review}

PROTOCOL: Test suite review protocol. Follow this protocol at every release.

1. Run the full test suite (levels 1 through 5).
2. Verify all tests pass (exit code 0).
3. Run the evaluation harness (level 6).
4. Verify the evaluation metrics meet the targets.
5. Run the simulation tests (level 7).
6. Verify all runbook simulations pass.
7. Check the test coverage for any gaps.
8. Record the test suite result with the date, the tester, and the pass rate.
9. No release proceeds with a failing test or a below-target evaluation metric.

## Checklist: testing excellence {#ch-test-checklist}

- [ ] Test pyramid defined with all 7 levels
- [ ] Unit tests cover all functions and components
- [ ] Integration tests cover all component interactions
- [ ] Contract tests cover all tool contracts
- [ ] Security tests cover all security mechanisms
- [ ] Regression tests cover all critical paths
- [ ] Evaluation harness measures all defined metrics
- [ ] Simulation tests cover all runbooks and failure patterns
- [ ] All tests pass on every commit
- [ ] Evaluation metrics meet targets at every release
- [ ] Test coverage reviewed for gaps at every release
- [ ] Test suite reviewed and recorded at every release

## Security operations deep dive {#ch-secops}

The security operations for a production agent system go beyond the security design and the security tests. They include the ongoing security practices that keep the system secure in production: secret rotation, access review, audit log analysis, and security incident response.

### Secret management lifecycle {#ch-secops-secrets}

TABLE: ch-secops-secrets-tbl | Secret management lifecycle
| Stage | Action | Owner | Frequency | Verification |
|:------|:------|:-----|:----------|:-------------|
| Creation | Generate the secret | Tool owner | When needed | Secret is unique |
| Storage | Store in env or data dir | Tool owner | Immediate | Not in git tree |
| Rotation | Rotate the secret | Security owner | Every 90 days | Old secret is revoked |
| Revocation | Revoke the secret | Security owner | When compromised | Secret is invalid |
| Audit | Audit the secret store | Security owner | Monthly | No secrets in code |

**AEGIS PATTERN**: The aegis-agent secret management stores credentials in the environment or `AEGIS_DATA_DIR`, never in the git tree. The labeled HTTP adapter is optional and env-gated; a missing key or missing base URL stays Echo. The keys live in the environment or the data directory. The `AEGIS_LICENSE_STATUS_URL` is a labeled GET that defaults to off. The entitlement file is signed and tenant-bound. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Access review {#ch-secops-access}

TABLE: ch-secops-access-tbl | Access review checklist
| Access type | Review frequency | Owner | Revocation trigger |
|:------------|:----------------|:-----|:-------------------|
| Tool access | Quarterly | Tool owner | Tool is removed |
| API access | Quarterly | Engineering lead | API is deprecated |
| Data access | Quarterly | Security owner | Data is migrated |
| Admin access | Monthly | System owner | Role is changed |
| On-call access | Monthly | Operations owner | On-call rotation ends |
| Entitlement access | Monthly | System owner | Entitlement expires |

### Audit log analysis {#ch-secops-audit}

The audit log records every action, approval, and rejection. The audit log analysis reviews the log for patterns that indicate security issues: unapproved actions, repeated rejections, unusual access patterns, and secret exposure.

TABLE: ch-secops-audit-tbl | Audit log analysis patterns
| Pattern | What it looks for | Severity | Action |
|:--------|:-----------------|:---------|:-------|
| Unapproved action | Action without approval record | S1 | Disable path, review all actions |
| Repeated rejections | Same action rejected 3+ times | S3 | Review the tool contract |
| Unusual access | Access from a new location or time | S2 | Verify the access is legitimate |
| Secret exposure | Secret pattern in the audit log | S1 | Rotate secret, purge log |
| Volume spike | Action count spikes above average | S3 | Check for a logic loop |
| Off-hours action | Action outside business hours | S2 | Verify the action is legitimate |

PROTOCOL: Audit log analysis protocol. Follow this protocol at every monthly security review.

1. Extract the audit log for the review period.
2. Run the audit log analysis patterns against the log.
3. For each pattern match, classify the severity and determine the action.
4. For S1 matches, initiate the security incident response runbook immediately.
5. For S2 matches, verify the action is legitimate within 24 hours.
6. For S3 matches, review the pattern at the next security review.
7. Record the analysis result with the date, the analyst, and the findings.

### Security incident classification {#ch-secops-classification}

TABLE: ch-secops-classification-tbl | Security incident classification
| Class | Description | Examples | Response |
|:------|:------------|:---------|:---------|
| SEC-1 | Credential compromise | API key leaked, password exposed | Rotate, audit, notify |
| SEC-2 | Unauthorized access | Action without approval, access from unknown | Contain, assess, eradicate |
| SEC-3 | Data exposure | Secret in output or log | Purge, rotate, audit |
| SEC-4 | Tool misuse | Tool called outside its authority | Disable tool, review contract |
| SEC-5 | Configuration error | Security guard disabled, caged write bypassed | Fix, test, review |

## Monitoring and alerting architecture {#ch-monitor}

The monitoring and alerting architecture for a production agent system must cover the agent's behavior, the system's health, and the cost. The architecture is the observability surface that the Evaluation document and Chapter 4 describe.

### Monitoring layers {#ch-monitor-layers}

TABLE: ch-monitor-layers-tbl | Monitoring layers for a production agent system
| Layer | What it monitors | Signal type | Alert mechanism |
|:------|:----------------|:-----------|:----------------|
| Health | System availability | Heartbeat | Health endpoint check |
| Performance | Latency and throughput | Metrics | Dashboard + threshold alert |
| Cost | Token usage and quota | Counter | Dashboard + budget alert |
| Errors | Error rate and error type | Counter | Dashboard + rate alert |
| Security | Audit log patterns | Log analysis | Security review + S1 alert |
| Behavior | Agent output quality | Evaluation | Evaluation harness + review |
| State | State consistency | Consistency check | Dashboard + inconsistency alert |

### Alert design {#ch-monitor-alerts}

TABLE: ch-monitor-alerts-tbl | Alert design for a production agent system
| Alert | Trigger | Severity | Action | Notification |
|:------|:-------|:---------|:-------|:------------|
| Health check failure | Health endpoint returns non-200 | S1 | Page on-call | Immediate |
| Cost spike | Daily cost exceeds threshold | S1 | Switch to Echo, page on-call | Immediate |
| Error rate spike | Error rate exceeds 5 percent | S2 | Page on-call | 30 minutes |
| Quota exhaustion | Quota remaining is zero | S2 | Echo activated | 30 minutes |
| Security alert | Audit log pattern match | S1-S2 | Per classification | Immediate (S1) |
| State inconsistency | Consistency check fails | S2 | Page on-call | 30 minutes |
| Tool failure | Tool error rate exceeds threshold | S3 | Ticket | 2 hours |

### Alert fatigue management {#ch-monitor-fatigue}

Alert fatigue is the most common monitoring failure: too many alerts cause the on-call engineer to ignore them, and the real alert is missed. The following practices manage alert fatigue.

TABLE: ch-monitor-fatigue-tbl | Alert fatigue management practices
| Practice | Description | Effect |
|:--------|:------------|:-------|
| Alert threshold tuning | Set thresholds above noise, below danger | Fewer false positives |
| Alert routing | Route alerts to the right person | Faster response |
| Alert grouping | Group related alerts into one notification | Less noise |
| Alert suppression | Suppress known maintenance alerts | No alerts during maintenance |
| Alert review | Review alert history monthly | Thresholds stay current |
| Alert budget | Limit alerts per on-call shift | Prevents burnout |

PROTOCOL: Alert fatigue management protocol. Follow this protocol at every monthly operational review.

1. Review the alert history for the past month.
2. Count the alerts by type and by severity.
3. Identify the top sources of alerts.
4. For each top source, evaluate whether the threshold is correct.
5. Suppress alerts that are known to be noise (maintenance, expected spikes).
6. Group related alerts into a single notification.
7. Record the changes with the date, the reviewer, and the change.

## Checklist: monitoring and security excellence {#ch-monitor-checklist}

- [ ] Monitoring layers defined for health, performance, cost, errors, security, behavior, and state
- [ ] Alerts defined for each monitoring layer with thresholds and severities
- [ ] Alert fatigue management practices in place
- [ ] Secret management lifecycle defined and followed
- [ ] Access review conducted at the required frequency
- [ ] Audit log analysis conducted at every monthly security review
- [ ] Security incident classification defined (SEC-1 through SEC-5)
- [ ] Alert thresholds reviewed and tuned monthly
- [ ] Alert history reviewed at every operational review
- [ ] No secrets in the codebase (verified by scanner)

## aegis-agent deployment and distribution deep dive {#ch-aegis-deploy-deep}

The aegis-agent deployment model is the most distinctive aspect of the repository and the most valuable to study for teams considering a local-first approach. The deployment is not a single deployment -- it is a set of deployment artifacts that serve different purposes.

### Deployment artifacts {#ch-aegis-deploy-artifacts}

TABLE: ch-aegis-deploy-artifacts-tbl | aegis-agent deployment artifacts
| Artifact | Built by | Purpose | Audience |
|:---------|:---------|:--------|:---------|
| Local operator | scripts/pack_local_operator.sh | Copy to another Mac | Operators |
| macOS installer | scripts/build_mac_installer.sh | One-folder installer | Non-technical operators |
| Codesigned app | scripts/codesign_operator.sh | Signed binary | Enterprise operators |
| Notarized app | scripts/codesign_operator.sh | Apple-notarized binary | Enterprise operators |
| Docker image | Dockerfile | Containerized deployment | Cloud deployment |
| Helm chart | charts/aegis-agent/ | Kubernetes deployment | Cloud-native deployment |
| Live demo | render.yaml | Public demo on Render | Evaluation |

**AEGIS PATTERN**: The aegis-agent deployment artifacts serve different audiences. The local operator pack is for operators who want to copy the system to another Mac -- it is unsigned and does not add Windows support. The macOS installer is for non-technical operators -- it is unsigned and Terminal is still required because `Install.command` does not create the venv. The codesigned app is for enterprise operators who require a signed binary -- it signs only when a Developer ID Application identity is present in the keychain. The notarized app is for enterprise operators who require Apple notarization -- it submits to notarytool only when `AEGIS_NOTARY_PROFILE` is set. The Docker image and Helm chart are for cloud deployment. The live demo is at `https://aegis-agent-haka.onrender.com` and is a demo, not the product. See `https://github.com/aminazimi42-coder/aegis-agent`.

### Installer trial documentation {#ch-aegis-installer-trial}

The aegis-agent repository documents a real installer trial from 2026-09-13 where the amin Mac account copied the unsigned `dist/AegisOperator-mac` from Shared after `chmod a+rX`, ran `Install.command --replace`, then created a local `python3.11` venv and `pip install -e .` because `Install.command` does not create the `.venv`. The `start_operator.sh` bound `AEGIS_DATA_DIR=/Users/amin/.aegis` on `127.0.0.1:8741` and did not open Safari. Session `twin-1ca1a06ea177` prefilled Sara Novak from that account data dir. Approved Alina `act-7142b446680f` and Bita `act-c1c6e615c0bc` persisted from 2026-09-11. The signed export returned 200 and wrote a local markdown file. The entitlement stayed Echo-limited (missing_file). The unsigned installer is not one-click; Terminal venv is still required.

This trial documentation is the evidence that the installer works in practice. It is the operational proof that the deployment artifact is functional, not just theoretical.

### Codesign and notarization {#ch-aegis-codesign}

The aegis-agent codesign and notarization process is the security posture for the macOS deployment. The `scripts/codesign_operator.sh` script signs only when a Developer ID Application identity is present in the keychain. Without the identity, the script prints `UNSIGNED` and exits 0. After signing, it runs `codesign --verify --deep --strict` and prints `SIGNED:` with the identity only if the verify exits 0. When `AEGIS_NOTARY_PROFILE` is set, the script submits to notarytool with that keychain profile, waits for Apple to report Accepted, and runs `stapler staple` then `stapler validate`. It prints `NOTARY_SKIPPED` and exits 0 when the profile is absent. Without a staple ticket, the shipped tree is not claimed as Apple-accepted.

TABLE: ch-aegis-codesign-tbl | Codesign and notarization states
| State | Condition | Output | Shipped claim |
|:-----|:---------|:------|:--------------|
| Unsigned | No Developer ID identity | UNSIGNED (exit 0) | Not signed |
| Signed | Developer ID present, verify passes | SIGNED: identity | Signed |
| Signed + notarized | AEGIS_NOTARY_PROFILE set, Apple accepts | Notarized | Apple-accepted |
| Signed + notary skipped | No profile | NOTARY_SKIPPED (exit 0) | Signed, not notarized |

NOTE: The codesign and notarization process is honest about its state. It does not claim to be signed when it is unsigned, and it does not claim to be notarized when it is not. The honesty is the security pattern: the system reports its real state, not a false positive.

## Implementation program risk management {#ch-risk}

The implementation program itself has risks -- risks that the program will be delayed, that the artifacts will be incomplete, that the gates will be bypassed, or that the system will be deployed without being ready. The following sections define the risk management process for the implementation program.

### Program risk register {#ch-risk-register}

TABLE: ch-risk-register-tbl | Implementation program risk register
| Risk | Probability | Impact | Mitigation | Owner |
|:-----|:-----------|:-------|:----------|:------|
| Schedule slip | Medium | High | Buffer in each phase | Engineering lead |
| Artifact incompleteness | Medium | High | Gate review at each phase | Engineering lead |
| Gate bypass | Low | Critical | Automated gate checks | System owner |
| Premature deployment | Low | Critical | Release readiness protocol | System owner |
| Team turnover | Medium | Medium | Onboarding playbook | Operations owner |
| Requirement change | High | Medium | Change management process | System owner |
| Security gap | Low | Critical | Security review protocol | Security owner |
| Cost overrun | Medium | High | Quota ledger and cost monitoring | Operations owner |

### Risk mitigation strategies {#ch-risk-mitigation}

TABLE: ch-risk-mitigation-tbl | Risk mitigation strategies
| Risk | Mitigation strategy | Residual risk | Monitoring |
|:-----|:-------------------|:--------------|:-----------|
| Schedule slip | Buffer time, phase compression protocol | Low | Gate pass rate |
| Artifact incompleteness | Gate review, cross-document gap analysis | Low | Artifact freshness |
| Gate bypass | Automated gate checks, audit log | Very low | Gate pass audit |
| Premature deployment | Release readiness protocol, owner sign-off | Very low | Release review |
| Team turnover | Onboarding playbook, documentation | Medium | Onboarding completion |
| Requirement change | Change management process, ADRs | Medium | ADR completeness |
| Security gap | Security review protocol, security tests | Low | Security test pass rate |
| Cost overrun | Quota ledger, cost monitoring, Echo fallback | Low | Cost dashboard |

## Protocol: program risk review {#ch-risk-protocol}

PROTOCOL: Program risk review protocol. Follow this protocol at every monthly program review.

1. Review the program risk register for the review period.
2. For each risk, assess the current probability and impact.
3. Identify any risks that have materialized as incidents.
4. Identify any new risks that should be added to the register.
5. Review the mitigation strategies for effectiveness.
6. Update the risk register with the current assessment.
7. Escalate any critical risks to the system owner.
8. Record the review result with the date, the reviewer, and the changes.

## Checklist: risk management excellence {#ch-risk-checklist}

- [ ] Program risk register maintained and reviewed monthly
- [ ] Every risk has a mitigation strategy and an owner
- [ ] Gate bypass risk mitigated with automated checks
- [ ] Premature deployment risk mitigated with release readiness protocol
- [ ] Team turnover risk mitigated with onboarding playbook
- [ ] Requirement change risk mitigated with change management process
- [ ] Security gap risk mitigated with security review protocol
- [ ] Cost overrun risk mitigated with quota ledger and Echo fallback
- [ ] New risks added to the register as they are identified
- [ ] Critical risks escalated to the system owner immediately

## Complete reference: all protocols in this document {#ch-protocols-ref}

This section is a consolidated reference of every protocol defined in this document, organized by lifecycle stage. It is the quick-reference index for an operator who needs to find the right protocol quickly.

TABLE: ch-protocols-ref-tbl | Complete protocol reference
| Protocol | Section | Trigger | Exit | Steps |
|:--------|:--------|:-------|:-----|:------|
| Phase gate review | 1 | Phase completion | All PASS | 7 |
| Implementation sequence adaptation | 1 | Constrained project | Return to normal | 7 |
| Cross-document gap review | 2 | Phase gate | All PASS | 8 |
| Integration audit | 2 | End of program | Owner sign-off | 7 |
| Architecture decision | 3 | Trade-off | ADR recorded | 8 |
| Decision review | 3 | Architecture review | Recorded | 7 |
| Runbook testing | 4 | Operate phase | All tested | 8 |
| Escalation | 4 | Incident detection | Resolved | 6 |
| Operational review | 4 | Regular cadence | Recorded | 9 |
| On-call handoff | 4 | Rotation | Transferred | 5 |
| Backup and restore | 4 | Backup operations | Verified | 8 |
| Failure pattern response | 5 | Failure detection | Resolved | 7 |
| Failure pattern simulation | 5 | Operate phase | All tested | 10 |
| Failure pattern post-mortem | 5 | S1 or S2 incident | Shared | 11 |
| Reference implementation study | 6 | Architecture study | Deviation recorded | 7 |
| aegis-agent reference audit | 6 | End of program | Gaps classified | 8 |
| aegis-agent code walkthrough | 6 | Team study | Deviations recorded | 12 |
| Security review | 7 | Pre-deployment | All PASS | 12 |
| Operational readiness | 7 | Pre-go-live | Owner sign-off | 13 |
| Incident response | 7 | Incident detection | Post-mortem complete | 10 |
| Release readiness | 7 | Pre-release | Owner sign-off | 13 |
| Test suite review | 7 | Every release | All pass | 9 |
| Audit log analysis | 7 | Monthly security | Recorded | 7 |
| Alert fatigue management | 7 | Monthly ops | Recorded | 7 |
| Change management | 7 | Every change | Recorded | 7 |
| Program review | 7 | Monthly/quarterly | Recorded | 10 |
| Continuous improvement review | 7 | Quarterly | Plan defined | 8 |
| Program risk review | 7 | Monthly | Register updated | 8 |

## Complete reference: all checklists in this document {#ch-checklists-ref}

This section is a consolidated reference of every checklist defined in this document, organized by lifecycle stage.

TABLE: ch-checklists-ref-tbl | Complete checklist reference
| Checklist | Section | Items | Stage |
|:---------|:--------|:------|:------|
| End-to-end implementation | 1 | 32 | All phases |
| Integration completeness | 2 | 13 | Phase gates |
| Integration depth | 2 | 6 | Phase gates |
| Decision framework completeness | 3 | 10 | Design |
| Operational readiness | 4 | 10 | Deploy |
| Failure pattern readiness | 5 | 10 | Operate |
| aegis-agent reference mapping | 6 | 13 | All phases |
| aegis-agent reference mapping completeness | 6 | 10 | All phases |
| Master implementation | 7 | 60 | All phases |
| Pre-deployment | 7 | 15 | Deploy |
| Post-deployment | 7 | 10 | Operate |
| Final review | 7 | 16 | Release |
| Governance completeness | 7 | 10 | All phases |
| Program excellence | 7 | 10 | All phases |
| Testing excellence | 7 | 12 | Test |
| Monitoring and security excellence | 7 | 10 | Operate |
| Operational maturity | 7 | 10 | Operate |
| Risk management excellence | 7 | 10 | All phases |

## Complete reference: all decision tables in this document {#ch-decisions-ref}

This section is a consolidated reference of every decision table defined in this document.

TABLE: ch-decisions-ref-tbl | Complete decision table reference
| Decision table | Section | Options | Constraints |
|:-------------|:--------|:--------|:------------|
| Phase compression under constraints | 1 | 4 | Deadline, budget, team, regulatory |
| Build, buy, or extend | 3 | 3 | Control, time, security, cost |
| Local-first versus cloud | 3 | 2 | 7 dimensions |
| Single-tenant versus multi-tenant | 3 | 2 | 6 dimensions |
| Approval gate design | 3 | 3 | 5 dimensions |
| State backend selection | 3 | 5 | Isolation, durability, query, cost |
| LLM provider strategy | 3 | 4 | Default, fallback, cost, flexibility |
| Tool surface design | 3 | 2 | 6 dimensions |
| Decision framework for regulated industries | 3 | 7 | Compliance constraints |
| Decision framework for startup environments | 3 | 7 | Time and budget constraints |
| Decision interaction matrix | 3 | 7 | Cross-decision constraints |
| Decision reversal costs | 3 | 7 | Reversal difficulty |
| Severity adjustment by context | 5 | 7 | 4 contexts |
| Recovery time objectives | 5 | 7 | 3 contexts |
| Operational maturity model | 4 | 5 | Artifacts per level |
| Protocol application guide | 7 | 7 | Lifecycle stages |

## Cross-reference: document to chapter mapping {#ch-xref-map}

This section maps the six preceding documents in the Production Agent Systems series to the chapters in this document that integrate their concerns.

TABLE: ch-xref-map-tbl | Document to chapter cross-reference
| Preceding document | Chapters in this document | Integration point |
|:------------------|:-------------------------|:-----------------|
| Foundations of Production Agents | 1, 2, 3, 6 | Boundary to tool surface mapping |
| Tooling and Integration Contracts | 1, 2, 3, 6, 7 | Tool contract to test case mapping |
| Security and Governance | 1, 2, 3, 4, 5, 6, 7 | Threat model to deployment mapping |
| Evaluation and Observability | 1, 2, 4, 5, 6, 7 | Metrics to SLO mapping |
| Reliability and Failure Semantics | 1, 2, 4, 5, 6, 7 | Failure patterns to runbook mapping |
| Deployment and Cost Control | 1, 2, 3, 4, 5, 6, 7 | Cost model to quota mapping |

NOTE: Every preceding document is referenced in every chapter of this document because the concerns are not independent -- each concern interacts with every other concern. The integration is not a mapping of one document to one chapter; it is a mapping of all documents to all chapters through the cross-document dependency graph in Chapter 2.

## Glossary of implementation terms {#ch-glossary2}

GLOSSARY: implementation program | The structured effort to take a production agent system from design through deployment to sustained operation, organized into phases with gates.
GLOSSARY: artifact | A document, code, configuration, or test that is produced in one phase and consumed by the next.
GLOSSARY: gate | A checkpoint between phases that blocks progression until defined criteria are met.
GLOSSARY: runbook | A step-by-step operational procedure for a specific situation, tested with a simulation.
GLOSSARY: ADR | Architecture Decision Record, a document that captures a decision, its rationale, and its reversal criteria.
GLOSSARY: RTO | Recovery Time Objective, the maximum time from incident detection to resolution.
GLOSSARY: SLO | Service Level Objective, a target for a measurable quality of the system.
GLOSSARY: error budget | The allowable amount of SLO violation over a measurement window.
GLOSSARY: burn rate | The rate at which the error budget is consumed.
GLOSSARY: canary deployment | A release strategy where the new version is rolled out to a small percentage of traffic first.
GLOSSARY: blue-green deployment | A release strategy where two identical environments are maintained and traffic is switched between them.
GLOSSARY: circuit breaker | A reliability pattern that trips after consecutive failures, preventing cascade failures.
GLOSSARY: bulkhead | A reliability pattern that isolates components so a failure in one does not affect others.
GLOSSARY: quota ledger | A local file that tracks a resource allowance, such as the monthly LLM token budget.
GLOSSARY: Echo fallback | The offline default provider that uses zero paid tokens, activated when the primary provider is unavailable or the quota is exhausted.
GLOSSARY: caged write | A write that is rejected unless the resolved path is inside the data directory.
GLOSSARY: hash-bound approval | An approval that binds to the SHA-256 digest of the action payload, preventing replay.
GLOSSARY: honest degradation | A pattern where the system shows its real state, not a false positive.
GLOSSARY: propose-only authority | A tool authority where the tool can propose actions but cannot execute them without human approval.
GLOSSARY: tenant binding | A constraint where an artifact (entitlement, profile) is bound to a specific tenant and cannot be used by another.
GLOSSARY: conflict-why line | A receipt-backed reason surfaced when a new action collides with a prior action for the same tenant.
GLOSSARY: propose confidence | A local 0-100 integer that indicates how confident the specialist is in a proposed action.

## Document provenance and verification {#ch-provenance}

This document was produced using the Azimi Publishing Engine at the project root. Every claim about the aegis-agent repository is based on the repository's public README and source code at `https://github.com/aminazimi42-coder/aegis-agent` as observed during the document's production. The repository is a local-first cognitive-twin CLI created in 2026 by Amin Azimi, licensed under the Apache License 2.0. The design patterns described in this document are observed patterns from the repository, not invented claims.

REFERENCES:
1. aegis-agent repository, https://github.com/aminazimi42-coder/aegis-agent
2. aegis-agent README, https://github.com/aminazimi42-coder/aegis-agent/blob/main/README.md
3. aegis-agent CI configuration, https://github.com/aminazimi42-coder/aegis-agent/blob/main/.github/workflows/ci.yml
4. aegis-agent test suite, https://github.com/aminazimi42-coder/aegis-agent/tree/main/tests
5. aegis-agent core modules, https://github.com/aminazimi42-coder/aegis-agent/tree/main/core

KEY: Chapter summary. This document provides a complete implementation playbook for production agent systems: a six-phase implementation sequence with gates, cross-document integration with gap analysis, seven decision frameworks with ADRs, six operational runbooks with escalation protocols, seven failure patterns with recovery procedures, a complete mapping to the aegis-agent reference repository, and a master checklist with 60 items covering every lifecycle stage. The protocols, checklists, and decision tables are operational artifacts designed to be lifted directly into a project.
