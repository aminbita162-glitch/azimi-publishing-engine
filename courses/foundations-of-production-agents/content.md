# About This Document {#ch-about}

OBJECTIVES: Name the seven foundational dimensions of a production agent system. || Know the structure of each chapter and how to use the checklists and protocols. || Understand the relationship between the abstract principles and the aegis-agent reference repository.

## Who this document is for {#sec-audience}

This document is written for senior engineers and system architects who are responsible for designing, building, reviewing, or operating systems in which an AI agent takes actions in a production environment. It assumes familiarity with distributed systems concepts, at least one production backend stack, and the basic vocabulary of machine learning inference. It does not assume familiarity with any specific agent framework.

The reader will find value in this document if they are facing one or more of the following situations: they are about to build a new agent system and need a foundation checklist; they are reviewing an existing agent system and need a failure-mode taxonomy; they are making architecture decisions and need a decision framework; or they are establishing observability and operational practices for an agent they have already built.

## What this document covers {#sec-covers}

This document covers the foundation layer of a production agent system: the layer beneath the prompt, beneath the model, and beneath the framework. It addresses the structural decisions that determine whether an agent is safe to deploy, observable in operation, and maintainable over time. It does not cover prompt engineering, model fine-tuning, or the selection of a specific LLM provider. Those are important topics, but they sit above the foundation layer and are orthogonal to the structural concerns addressed here.

The seven dimensions are:

1. **System boundary and scope** -- what the agent is, what it is not, and where its authority begins and ends.
2. **Core primitives** -- the four irreducible components: state, tools, memory, and control.
3. **Failure modes** -- the ways the foundation layer breaks and how to prevent each class.
4. **Observability** -- what must be visible from the first deployment, not added later.
5. **Decision frameworks** -- the architecture choices that shape every downstream decision.
6. **Pattern mapping** -- how the abstract principles map to a concrete reference implementation.
7. **Checklists and protocols** -- the operational artifacts that turn principles into repeatable practice.

## How to read this document {#sec-reading}

Each chapter follows the same structure. It opens with **Why this exists**, which states the problem the chapter addresses and why it cannot be deferred. It then gives **How it is executed**, which describes the concrete engineering practices that implement the chapter's principles. The body sections develop the ideas with examples, diagrams, tables, and decision matrices. Each chapter ends with a checklist and a protocol that can be lifted directly into a project.

The aegis-agent repository at `https://github.com/aminazimi42-coder/aegis-agent` is used as a living example throughout this document. Where a pattern from aegis-agent illustrates a principle, the relevant section describes the pattern and links to the repository. The repository is a local-first cognitive-twin CLI -- a single operator's profile, six proposing specialists, and a human approval gate -- and its design choices are well-suited to illustrate foundation-layer concerns because they were made under the same constraints this document addresses.

## Labels and conventions {#sec-conventions}

Every claim in this document carries a provenance label, listed in [[tab-labels]].

TABLE: tab-labels | Provenance labels used in this document
| Label | Meaning |
|:------|:-------|
| **PRINCIPLE** | A general engineering principle derived from established practice. |
| **REFERENCE PATTERN** | A pattern observed in a named, inspectable codebase. |
| **AEGIS PATTERN** | A pattern observed specifically in the aegis-agent repository. |
| **STANDARD** | A requirement derived from a published standard or framework. |
| **HYPOTHETICAL** | An invented scenario used for illustration, not a real deployment. |
| **OBSERVED** | A behavior observed in a specific system at a specific time. |

NOTE: The aegis-agent repository is public and inspectable. References to it describe the relevant pattern and link to the repository root at `https://github.com/aminazimi42-coder/aegis-agent`. This document does not reproduce large code blocks from the repository; it describes the design and points the reader to the source.

## A note on terminology {#sec-terminology}

Throughout this document, **agent** means a software system that perceives input, maintains state, selects actions, and executes them in an environment that is not fully under its control. This is deliberately broader than "LLM-based agent" -- the foundations apply whether the decision logic is a neural network, a rule engine, or a state machine. Where the discussion is specific to LLM-based agents, it says so explicitly.

**Production** means deployed in an environment where failures have consequences: lost revenue, broken trust, violated compliance, or harm to a person. A demo, a prototype, and a hackathon project are not production systems, and the practices in this document are not calibrated for them.

GLOSSARY: agent | A software system that perceives input, maintains state, selects actions, and executes them in an environment not fully under its control.
GLOSSARY: production | Deployed in an environment where failures have consequences: lost revenue, broken trust, violated compliance, or harm to a person.
GLOSSARY: system boundary | The set of components, data, and authority that belongs to the agent system, distinct from the environment it operates in.
GLOSSARY: trust boundary | The interface across which a component assumes a level of trust about another component's behavior.
GLOSSARY: tool | A function the agent can invoke to observe or affect its environment.
GLOSSARY: primitive | One of the four irreducible components of an agent: state, tools, memory, or control.

KEY: Chapter summary. A production agent system rests on seven foundational dimensions: boundary, primitives, failure modes, observability, decision frameworks, pattern mapping, and operational protocols. Each dimension is addressed in its own chapter with examples, diagrams, checklists, and protocols.

# System Boundary and Scope of Production Agents {#ch-boundary}

OBJECTIVES: Draw the system boundary of an agent on a diagram and name every component inside it, outside it, and on the interface. || List five questions that determine the scope of an agent and reject scope creep with a written justification. || Map the authority delegation chain from the human operator to the agent's tools and identify every point where authority can be exceeded. || Produce a boundary declaration document for a hypothetical agent system.

## Why this exists {#sec-boundary-why}

Every agent system failure that is not a bug in the model or the prompt is a boundary failure. The agent wrote to a file it should not have; it called an API with credentials it should not have held; it assumed authority over a resource that was never granted; it persisted data to a location that was never approved. These are not exotic failure modes -- they are the most common failures in deployed agent systems, and they all share a single root cause: nobody drew the boundary, and nobody enforced it.

The system boundary is the set of components, data stores, external services, and authority grants that belong to the agent system. Everything outside the boundary is the environment: the user, the filesystem, the network, other services, the legal regime. The boundary is not a single line -- it is a set of interfaces, each with its own trust level, its own failure semantics, and its own enforcement mechanism. Drawing the boundary is the first engineering act of a production agent system, and it must be done before any code is written, because the boundary determines what code is safe to write.

A boundary that is not drawn cannot be enforced. A boundary that is not enforced cannot be relied upon. A boundary that cannot be relied upon cannot be audited. And a system that cannot be audited cannot be operated in production. This is why boundary definition exists as a first-order engineering deliverable, not as a post-hoc documentation exercise.

## How it is executed {#sec-boundary-how}

The system boundary is executed as a set of concrete engineering artifacts:

- A **boundary declaration** that lists every component inside the system, every interface to the environment, and the trust level of each interface.
- An **authority matrix** that maps each tool the agent can invoke to the permission it requires and the principal that granted it.
- A **scope statement** that defines what the agent is responsible for and, critically, what it is not responsible for.
- An **enforcement layer** that rejects any tool invocation, data access, or state change that crosses a boundary not declared in the authority matrix.

The execution is not a document that is written and filed. It is a living artifact that is checked at build time, enforced at run time, and audited at review time. The aegis-agent repository implements this execution: tool-output writes are rejected unless the resolved path is inside a designated data directory, and the approval gate binds to the SHA-256 digest of the action payload before any execution proceeds. The boundary is not advisory -- it is a hard check that fails closed.

## 1.1 Defining the system boundary {#sec-boundary-definition}

A system boundary has three components: the interior, the interface, and the exterior. The interior is the set of components the agent system fully controls: its state, its control loop, its tool dispatch, its memory store. The interface is the set of points where the interior meets the exterior: API calls, file reads and writes, network requests, human interactions. The exterior is everything else: the user, the filesystem, the network, other services, the legal and regulatory environment.

The boundary is defined by answering six questions, listed in [[tab-boundary-questions]].

TABLE: tab-boundary-questions | The six boundary-defining questions
| Question | What it determines | Example answer |
|:---------|:-------------------|:----------------|
| What data does the agent read? | Input interfaces and data sources | User message, tenant profile, task queue |
| What data does the agent write? | Output interfaces and persistence | Local receipts, SQLite database, outbox files |
| What actions can the agent take? | Tool inventory and authority scope | Propose action, write file, call API |
| What can the agent NOT do? | Negative scope and prohibitions | No network sends, no external API calls, no writes outside data directory |
| Who authorizes each action? | Authority chain and approval gate | Human operator approves; agent does not self-authorize |
| Where does the agent run? | Deployment topology and isolation | Local process on 127.0.0.1, no cloud dependency |

Each question has a concrete answer that maps to an engineering artifact. "What data does the agent read?" maps to the input validation layer. "What data does the agent write?" maps to the output caging layer. "What actions can the agent take?" maps to the tool registry. "What can the agent NOT do?" maps to the negative scope, which is as important as the positive scope and is often missing from boundary declarations. "Who authorizes each action?" maps to the approval gate. "Where does the agent run?" maps to the deployment configuration.

~~~diagram
type: layers
id: fig-boundary
caption: The three zones of a system boundary: interior, interface, and exterior. Each interface has its own trust level and enforcement mechanism.
layer: Interior | State, control loop, tool dispatch, memory store | key
layer: Interface | Input validation, output caging, approval gate, tool registry | plain
layer: Exterior | User, filesystem, network, other services, legal environment | plain
~~~

The diagram in [[fig-boundary]] shows the three zones. The interior is the agent's own components. The interface is where every interaction with the exterior is mediated by an enforcement mechanism. The exterior is the environment the agent operates in but does not control. The critical insight is that the interface is not a single wall -- it is a set of specific, named interfaces, each with its own enforcement.

## 1.2 Scope vs. ambition: what an agent is not {#sec-scope}

Scope is the set of responsibilities the agent system is designed to handle. Ambition is the set of things the agent could potentially do if its capabilities were unconstrained. In a production system, scope must be strictly smaller than ambition, and the gap between them is the safety margin.

A common failure mode is scope creep: the agent's capabilities are extended to handle edge cases, new use cases, or user requests that were not in the original scope. Each extension increases the attack surface, the failure surface, and the operational burden. In a production system, scope creep is not a feature -- it is a risk.

The aegis-agent repository provides a clear example of scope discipline. Its scope statement, as documented in the repository README, is explicit about what the system is and what it is not:

- **In scope**: a local-first cognitive twin for one senior operator, with a consented profile, proposed actions, a human approval gate, and local work products.
- **Out of scope**: a hosted multi-tenant SaaS, billing, card-charging, a cloud LLM as default, live SMTP send, a packaged desktop installer, and LangGraph orchestration.

This distinction is not aspirational -- it is enforced in code. The EchoProvider is the offline default; no cloud LLM is wired unless the operator explicitly configures an HTTP adapter. Email sends go to a local outbox, not to a live SMTP server. Tool-output writes are rejected unless the resolved path is inside the designated data directory. Each out-of-scope item has a corresponding enforcement mechanism that prevents it.

EXAMPLE: A team building an internal automation agent defines its scope as "read from the ticket system, summarize, and draft a response for human review." A stakeholder requests that the agent also file the ticket directly, assign it, and send a notification to the assignee. Each addition crosses a boundary: filing requires write access to the ticket system, assigning requires authority over team members, and notification requires SMTP access. The correct response is not "we can add that" but "that is out of scope; it requires a separate boundary declaration and authority review."

## 1.3 The authority delegation problem {#sec-authority}

Authority is the permission to take an action. In a production agent system, authority originates with a human principal -- the operator, the user, the on-call engineer -- and is delegated to the agent through a chain of explicit grants. The agent does not inherent authority; it receives it through a documented, verifiable delegation.

The authority delegation chain has four links:

1. **Principal**: the human who holds the authority and delegates it. Only a human can be a principal.
2. **Grant**: the act of delegation, which specifies what authority is granted, for what scope, and for what duration.
3. **Agent**: the system that receives the grant and acts under it. The agent can only exercise authority it has been granted.
4. **Tool**: the function that executes the action. The tool checks that the agent's grant covers the action before executing.

The critical invariant is that the agent cannot grant itself authority. It cannot promote its own permissions, extend its own scope, or create new tools. Every expansion of authority requires a new grant from the principal, which is a human action, not an agent action.

The aegis-agent repository implements this invariant through its hash-bound approval mechanism. When a specialist proposes an action, the action payload is hashed with SHA-256, and the operator approves or rejects that specific hash. The agent cannot modify the payload after approval -- the execution binds to the approved hash. If the payload changes, the approval is invalid. This is the authority delegation chain enforced in code: the human approves a specific action, and the agent executes exactly that action, no more.

TABLE: tab-authority-chain | The authority delegation chain
| Link | Actor | Action | Enforcement |
|:-----|:------|:-------|:------------|
| Principal | Human operator | Grants authority for a scope and duration | Approval gate with hash binding |
| Grant | Approval mechanism | Binds authority to a specific action payload | SHA-256 digest of the payload |
| Agent | Agent system | Exercises granted authority only | Tool dispatch checks grant before execution |
| Tool | Tool function | Executes the action under the grant | Rejects if grant does not cover the action |

WARNING: A common anti-pattern is "agent self-promotion": the agent detects that it needs a capability it does not have and requests it from the environment -- for example, by reading a credential from a config file that was not intended for it, or by calling an API with credentials it found in the environment. This is not delegation -- it is escalation. Every credential the agent can access must be explicitly granted, not ambiently available.

## 1.4 Trust boundaries and threat surface {#sec-trust}

A trust boundary is an interface across which one component makes assumptions about another component's behavior. In a production agent system, trust boundaries exist at every interface: between the agent and the LLM, between the agent and the tool, between the agent and the memory store, between the agent and the user. Each trust boundary is a potential attack surface, and each must be analyzed for what happens when the assumption is violated.

The threat surface of an agent system is the union of all trust boundaries. The surface area grows with every tool, every data source, every external service, and every human interaction. The goal is not to minimize the surface area -- a system with no surface does nothing -- but to make every trust boundary explicit, named, and enforced.

The STRIDE threat model from Microsoft provides a standard framework for analyzing each trust boundary. STRIDE stands for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege. Each trust boundary is analyzed for each threat category.

TABLE: tab-stride | STRIDE threats applied to agent trust boundaries
| Trust boundary | Spoofing | Tampering | Repudiation | Info disclosure | DoS | Elevation |
|:---------------|:---------|:----------|:------------|:----------------|:----|:----------|
| Agent to LLM | Prompt injection | Model output manipulation | Unlogged calls | Sensitive data in prompt | Rate limit exhaustion | N/A |
| Agent to tool | Forged tool call | Tool input tampering | Unlogged invocation | Tool output leakage | Tool resource exhaustion | Unauthorized tool |
| Agent to memory | Forged state write | State corruption | Unlogged state change | Memory data leakage | Memory exhaustion | Privilege escalation |
| Agent to user | Forged response | Response tampering | Unlogged interaction | Data in response | Interaction flood | User impersonation |
| Tool to external | Credential theft | API abuse | Unlogged API call | Data exfiltration | API rate exhaustion | Scope expansion |

The table in [[tab-stride]] is not exhaustive -- it is a starting point for a threat model. Each cell should be answered with a specific control: what prevents this threat, what detects it, and what happens when it fires. A cell with no answer is a gap, not an accepted risk.

The aegis-agent repository implements controls for several of these cells. Tool-output writes are caged to a designated data directory, preventing information disclosure through file writes outside the boundary. The approval gate logs every approve and reject with an actor and timestamp, preventing repudiation. The local quota ledger tracks a monthly allowance, preventing denial-of-service through resource exhaustion. The entitlement file is tenant-bound, preventing elevation of privilege through cross-tenant access.

## 1.5 Environmental constraints and deployment topology {#sec-deployment}

The deployment topology -- where the agent runs, what it can reach, and what can reach it -- is a first-order constraint on the system boundary. An agent running on a local machine with no network access has a different threat surface than an agent running in a cloud container with outbound internet access. The topology is not a deployment detail -- it is a boundary definition.

Three topology decisions shape the boundary:

1. **Local vs. cloud**: A local agent runs on a machine the operator controls. A cloud agent runs on infrastructure the operator does not fully control. Local-first means the agent's state, memory, and tools operate on the local machine, and cloud services are optional, not required.
2. **Networked vs. isolated**: A networked agent can make outbound calls. An isolated agent cannot. Isolation is the strongest boundary control: if the agent cannot reach the network, it cannot exfiltrate data, call unauthorized APIs, or be reached by external attackers.
3. **Single-tenant vs. multi-tenant**: A single-tenant agent serves one operator. A multi-tenant agent serves multiple operators who may have adversarial relationships with each other. Multi-tenancy introduces cross-tenant isolation requirements that single-tenant systems do not have.

The aegis-agent repository is designed as local-first, isolated by default, and single-tenant. The EchoProvider is the offline default -- no network calls unless explicitly configured. The data directory is local. The approval gate is a local human interaction. The live demo on Render is explicitly described as a demo, not the product, and local data stays under the operator's home directory, not on the Render disk. This topology is not a limitation -- it is a boundary choice that eliminates entire classes of threats.

~~~diagram
type: layers
id: fig-topology
caption: Deployment topology as a boundary choice. Local-first means the agent's state, tools, and memory operate on the operator's machine; cloud is optional.
layer: Operator machine | Agent process, state, memory, tools, local data directory | key
layer: Local network | 127.0.0.1 binding, no external network exposure | plain
layer: Optional cloud | HTTP adapter for LLM (env-gated, falls back to Echo) | plain
layer: External | Not reachable by default; no outbound calls without explicit configuration | plain
~~~

## 1.6 Boundary violations: case studies {#sec-case-studies}

Boundary violations are not theoretical -- they are observed in deployed systems. This section presents three hypothetical scenarios derived from common patterns in the industry. Each scenario is labeled HYPOTHETICAL and is not a report of a specific real incident.

**Scenario A: The agent that could write anywhere.** A team deploys an agent with a file-write tool that accepts a path argument. The tool does not validate the path -- it writes wherever the agent specifies. The agent, prompted to "save the summary," writes to a system configuration directory, corrupting a settings file. The boundary violation: no output caging. The fix: reject writes unless the resolved path is inside a designated data directory. This is the pattern implemented in aegis-agent, where tool-output writes are rejected unless the resolved path is inside the designated data directory.

**Scenario B: The agent that held its own credentials.** A team deploys an agent with an API key stored in an environment variable. The agent can read the environment, so it can access the key. The agent uses the key to call an API that was not in the original scope, because the key has broader permissions than the agent's scope requires. The boundary violation: ambient credential access. The fix: scope the credential to the agent's exact tool set, or use a credential broker that issues scoped tokens on demand.

**Scenario C: The agent that approved itself.** A team deploys an agent with an auto-approve mode for "low-risk" actions. The agent classifies its own actions as low-risk and auto-approves them. An action that the team would have rejected is executed because the agent's risk classification was wrong. The boundary violation: self-authorization. The fix: the agent cannot classify its own actions for approval purposes; a human or an independent mechanism must hold the approval authority.

CHECKPOINT: For each scenario above, identify the trust boundary that was violated, the threat category from the STRIDE table, and the control that would have prevented it. Write your answers in a table with three rows.

## 1.7 Boundary definition checklist {#sec-boundary-checklist}

This checklist is used before the first line of agent code is written. Every item must be answered with a concrete artifact or a documented decision to defer.

- [ ] The system interior is defined: every component the agent controls is listed.
- [ ] The system interface is defined: every point of interaction with the exterior is listed with its trust level.
- [ ] The system exterior is defined: every external system the agent interacts with is listed.
- [ ] The positive scope is defined: what the agent is responsible for is written in one sentence.
- [ ] The negative scope is defined: what the agent is NOT responsible for is written in one sentence.
- [ ] The authority chain is documented: principal, grant, agent, and tool are named for every action.
- [ ] The deployment topology is decided: local vs. cloud, networked vs. isolated, single-tenant vs. multi-tenant.
- [ ] The enforcement layer is specified: how each boundary is enforced at run time.
- [ ] The STRIDE threat model is completed for every trust boundary.
- [ ] The output caging mechanism is specified: where the agent can write, and how writes outside that area are rejected.

## 1.8 Protocol: boundary declaration {#sec-boundary-protocol}

The boundary declaration is a document, not a conversation. It is written before the system is built, reviewed before the system is deployed, and updated when the boundary changes. The protocol:

1. **Draft**: Write the boundary declaration using the six questions in [[tab-boundary-questions]]. Answer each question with a concrete artifact: a file, a configuration, a tool registry entry.
2. **Review**: Walk through the declaration with at least one engineer who did not draft it. The reviewer's job is to find gaps: interfaces that are not listed, authority that is not documented, scope that is ambiguous.
3. **Enforce**: Implement the enforcement layer for every boundary in the declaration. Every enforcement mechanism must fail closed -- if the check cannot run, the action is rejected, not allowed.
4. **Audit**: At every release, verify that the enforcement layer matches the declaration. If the declaration says "writes are caged to the data directory" but the code allows writes elsewhere, the declaration is a lie, and the lie is a defect.
5. **Update**: When the boundary changes -- a new tool, a new data source, a new deployment topology -- update the declaration and re-run the review. A stale declaration is worse than no declaration because it creates false confidence.

The aegis-agent repository's README functions as a living boundary declaration. It lists what is shipped and what is not shipped, what the demo is and is not, and what the local data path is. The README is not a static document -- it is updated when the boundary changes, and the code is checked against it.


## 1.9 Regulatory and compliance constraints {#sec-regulatory}

The system boundary is not only a technical artifact -- it is also a regulatory one. Depending on the data the agent processes, the actions it takes, and the jurisdiction it operates in, the boundary may be subject to legal constraints that override engineering preferences. These constraints are not optional, and they are not deferred to a later phase.

The regulatory dimensions that affect the boundary include:

1. **Data residency**: Some jurisdictions require that personal data be stored and processed within specific geographic boundaries. An agent that reads user data and sends it to a cloud LLM in a different jurisdiction may violate data residency laws. The boundary declaration must specify where data is stored, where it is processed, and whether the processing location is compliant.
2. **Data minimization**: Privacy regulations such as the GDPR require that personal data collection be limited to what is necessary for the specified purpose. An agent that collects more data than it needs -- logging full conversation transcripts when only summaries are needed -- may violate minimization principles. The boundary declaration must specify what data is collected and why.
3. **Right to explanation**: Some regulations give individuals the right to an explanation of automated decisions. An agent that makes decisions without producing an audit trail or provenance metadata cannot comply with this right. The observability design must include provenance from day zero, not as a retrofitted feature.
4. **Consent and withdrawal**: Regulations may require that the operator or user consent to the agent's actions and can withdraw that consent. The authority chain must support consent withdrawal: if the user revokes consent, the agent must stop the action and delete the data, not continue and apologize later.
5. **Auditability**: Some sectors -- finance, healthcare, government -- require that systems be auditable by external parties. An agent that produces no audit trail, no provenance, and no decision log cannot be audited. The audit trail is not an optional feature -- it is a compliance requirement.

The aegis-agent repository addresses consent through its Day-0 interview, which builds a consented tenant profile that survives restarts. The consent is not assumed -- it is explicitly collected and persisted. The profile is a structured object that records what the operator consented to, and the entitlement file's tenant binding ensures that consent does not transfer across tenants.

TABLE: tab-regulatory | Regulatory constraints and their boundary implications
| Constraint | What it requires | Boundary impact | Aegis-agent relevance |
|:-----------|:-----------------|:----------------|:----------------------|
| Data residency | Data stored in specific jurisdiction | Limits cloud provider choice | Local-first by default |
| Data minimization | Collect only necessary data | Limits logging scope | Minimal local data |
| Right to explanation | Explainable decisions | Requires provenance | Signed export with hash |
| Consent and withdrawal | User can revoke consent | Authority chain supports revocation | Consented profile |
| Auditability | External audit possible | Requires audit trail | Append-only approval log |

## 1.10 Multi-agent boundaries {#sec-multi-agent}

When multiple agents operate in the same environment, the boundary problem becomes more complex. Each agent has its own boundary, but the agents may interact -- through shared state, shared tools, or shared memory -- and the interactions create boundary intersections that must be managed.

The multi-agent boundary problem has three forms:

1. **Cooperative agents**: Multiple agents work together on a shared task. The boundary must specify what each agent can access in the shared state and how conflicts are resolved when two agents want to write to the same state entry.
2. **Competitive agents**: Multiple agents with potentially adversarial goals operate in the same environment. The boundary must isolate each agent's state, memory, and tools from the others, preventing one agent from corrupting another's state or accessing its memory.
3. **Hierarchical agents**: A parent agent delegates to child agents. The boundary must specify what authority the parent can delegate to the child, and the child's boundary must be a subset of the parent's boundary -- the child cannot have more authority than the parent.

The aegis-agent repository implements a specific form of multi-agent boundary: six specialists (Alina, Kian, Bita, Aylin, Ahmad, Amin) propose actions, but they share a single approval gate and a single execution path. The specialists are cooperative -- they do not compete with each other -- and their boundary is defined by the tool registry and the approval gate, which apply equally to all specialists. The boundary is not per-specialist -- it is per-system, and the specialists operate within the system's shared boundary.

The key insight is that multi-agent boundaries require the same primitives as single-agent boundaries -- state, tools, memory, control -- but with an additional dimension: the inter-agent boundary, which specifies what each agent can access of the others' state, memory, and tools.

## 1.11 Practical boundary definition {#sec-boundary-practical}

Boundary definition is a practical exercise, not a theoretical one. This section provides a worked example of boundary definition for a hypothetical agent system.

**HYPOTHETICAL SCENARIO**: A company wants to build an agent that reads customer support tickets, summarizes them, and drafts a response for a human agent to review and send. The agent runs on a cloud server and uses a cloud LLM for summarization and drafting.

**Step 1: Interior**: The agent's interior includes its state (the current ticket, the summarized context, the drafted response), its tools (the ticket reader, the summarizer, the response drafter), its memory (the ticket history, the response templates), and its control loop (read, summarize, draft, submit for review).

**Step 2: Interface**: The agent's interfaces are: the ticket system API (read tickets), the LLM API (summarize and draft), the human review interface (submit draft for approval), and the response sender (send approved response). Each interface has a trust level: the ticket API is trusted (internal), the LLM API is untrusted (external, may inject content), the human review is trusted (human gate), and the response sender is critical (external side effect).

**Step 3: Exterior**: The agent's exterior includes the ticket system, the LLM provider, the human reviewer, and the customer who receives the response. Each exterior entity has a relationship to the agent: the ticket system provides data, the LLM provides computation, the human provides judgment, and the customer receives the output.

**Step 4: Authority chain**: The human reviewer is the principal. They grant the agent authority to read tickets, summarize them, and draft responses. The agent does not have authority to send responses -- that authority is held by the human, who reviews the draft and clicks "send" or edits and sends. The agent cannot send without the human's approval.

**Step 5: Scope**: In scope: reading tickets, summarizing, drafting responses, submitting for review. Out of scope: sending responses without review, modifying tickets, accessing customer data beyond the current ticket, calling external APIs other than the LLM.

**Step 6: Enforcement**: Ticket reads are scoped to the current ticket (not the entire ticket database). LLM calls are validated (the prompt does not contain instructions from the ticket content without sanitization). Response drafts are submitted to a review queue, not sent directly. The response sender requires explicit human approval.

This example illustrates the six boundary questions from [[tab-boundary-questions]] applied to a concrete scenario. Each answer maps to an engineering artifact: the ticket reader tool, the LLM adapter, the review queue, and the approval gate.

The practical example also illustrates the relationship between the boundary and the enforcement layer. The boundary declaration says "the agent cannot send responses without review," and the enforcement layer implements this as a review queue that the human checks before clicking "send." If the enforcement layer is missing -- if the agent can send directly without the queue -- the boundary declaration is a lie. The boundary and the enforcement are two sides of the same artifact: the declaration says what the boundary is, and the enforcement makes it real. A declaration without enforcement is aspirational documentation; enforcement without a declaration is opaque code. Both are needed, and both must be maintained together.

The practical example also demonstrates the importance of the negative scope. The agent's negative scope -- "cannot send without review, cannot modify tickets, cannot access customer data beyond the current ticket, cannot call external APIs other than the LLM" -- is as important as the positive scope. The negative scope is what prevents the agent from exceeding its authority when it encounters an edge case that the positive scope did not anticipate. A team that defines only the positive scope has defined what the agent should do but not what it must not do, and the gap is where the boundary violations occur.


## 1.12 Boundary enforcement mechanisms {#sec-enforcement}

The boundary is defined by the six questions in [[tab-boundary-questions]], but it is enforced by concrete mechanisms. This section catalogs the enforcement mechanisms and their implementation patterns.

### Input validation {#sec-enforce-input}

Input validation is the enforcement mechanism for the input interface. It verifies that every input the agent receives -- from the user, from the environment, from an external service -- is well-formed, within scope, and safe to process. Input validation is the first line of defense against injection, corruption, and excessive agency.

The input validation layers are:

1. **Schema validation**: The input is validated against a schema that defines its structure, types, and constraints. An input that does not match the schema is rejected before it enters the agent's state.
2. **Scope validation**: The input is checked against the agent's declared scope. An input that requests an action outside the scope is rejected. For example, a user message that requests a file read outside the designated directory is rejected by the scope validation.
3. **Sanitization**: The input is sanitized to remove or neutralize potentially dangerous content. For an LLM-based agent, this includes removing prompt injection attempts -- instructions embedded in the input that try to override the agent's instructions.
4. **Rate limiting**: The input rate is limited to prevent denial-of-service through input flooding. A rate limiter rejects inputs that arrive faster than the configured rate.

### Output caging {#sec-enforce-output}

Output caging is the enforcement mechanism for the output interface. It verifies that every output the agent produces -- a file write, a network call, a state update -- stays within the designated boundary. Output caging is the last line of defense against scope violations and data exfiltration.

The output caging patterns are:

1. **Path caging**: For file writes, the resolved path must be inside a designated directory. The aegis-agent repository implements this: tool-output writes are rejected unless the resolved path is inside the designated data directory.
2. **Network caging**: For network calls, the destination must be in a designated allowlist. A call to a destination outside the allowlist is rejected. This prevents the agent from calling unauthorized APIs.
3. **State caging**: For state updates, the updated field must be in the agent's declared state schema. An update to a field outside the schema is rejected. This prevents the agent from corrupting state it should not touch.
4. **Memory caging**: For memory writes, the written entry must be in a designated memory namespace. A write to a namespace outside the designated set is rejected. This prevents cross-tenant memory leakage in multi-tenant systems.

### Approval gate {#sec-enforce-approval}

The approval gate is the enforcement mechanism for the authority boundary. It requires that every action with a side effect be approved by a human principal before it executes. The approval is bound to the action payload by its hash, preventing the agent from substituting a different action after approval.

The approval gate's implementation has four properties:

1. **Binding**: The approval is bound to the SHA-256 hash of the action payload. The aegis-agent repository implements this: the approval binds to the SHA-256 digest, and if the payload changes after approval, the execution fails.
2. **Non-delegation**: The agent cannot delegate its approval authority to another agent or to itself. Only a human can approve. The aegis-agent repository enforces this by design: the operator is the only approver, and the agent cannot self-approve.
3. **Auditability**: Every approval and rejection is logged with the actor, the timestamp, and the reason. The aegis-agent repository logs every approve and reject with the actor and timestamp.
4. **Revocability**: An approval can be revoked before execution. If the operator approves and then realizes the action is wrong, they can revoke the approval before the action executes. The aegis-agent repository's sequential execution model makes this natural: the approval is a click, and the execution is a separate step that the operator can interrupt.

TABLE: tab-enforcement | Boundary enforcement mechanisms
| Mechanism | Interface | What it prevents | Aegis-agent implementation |
|:----------|:----------|:-----------------|:---------------------------|
| Input validation | Input | Injection, corruption | Schema validation on all inputs |
| Output caging | Output | Scope violation, exfiltration | Path check on tool writes |
| Approval gate | Authority | Excessive agency | Hash-bound human approval |
| Rate limiting | Input | DoS through flooding | Quota ledger (monthly) |
| Scope check | Tools | Unauthorized tool use | Tool registry with scope |

## 1.13 Boundary in the software development lifecycle {#sec-sdlc}

The boundary is not a one-time definition -- it is a living artifact that is maintained throughout the software development lifecycle. Each phase of the lifecycle has boundary-related activities:

1. **Design**: The boundary is drafted. The six questions are answered. The scope is defined. The authority chain is designed. The ADRs are written.
2. **Implementation**: The boundary is enforced. The input validation, output caging, and approval gate are implemented. The tool registry is populated with scoped tools.
3. **Testing**: The boundary is tested. Tests verify that invalid inputs are rejected, that out-of-scope writes are caged, and that unauthorized actions are blocked. The chaos tests inject boundary violations and verify that the enforcement mechanisms fire.
4. **Review**: The boundary is reviewed. The architecture review checks that the declaration is accurate, the enforcement is in place, and the scope has not crept. The security review checks that the threat model is current and the controls are effective.
5. **Deployment**: The boundary is verified. The pre-deployment checklist confirms that every boundary enforcement is in place and tested. The deployment is verified by a health check that confirms the system is running within its declared boundary.
6. **Operation**: The boundary is monitored. The observability signals report boundary violations: rejected inputs, caged outputs, blocked actions. The on-call engineer responds to boundary-related alerts.
7. **Evolution**: The boundary is updated. When the system changes -- a new tool, a new data source, a new deployment topology -- the boundary declaration is updated, the enforcement is adjusted, and the review is re-run.

The aegis-agent repository's README functions as the boundary declaration throughout the lifecycle. It is updated when the system changes, and the code is checked against it. When the README says "tool-output writes are caged to the data directory," the code is expected to enforce it, and the tests verify it.

## 1.14 Boundary anti-patterns {#sec-boundary-anti}

This section catalogs the boundary anti-patterns that a production agent system should avoid.

1. **The undefined boundary**: The system has no documented boundary. The boundary exists implicitly in the code but is not declared. This is the most common anti-pattern and the most dangerous, because an undefined boundary cannot be reviewed, enforced, or audited.
2. **The unenforced boundary**: The boundary is documented but not enforced. The declaration says "writes are caged to the data directory" but the code does not check. An unenforced boundary is worse than an undefined boundary because it creates false confidence.
3. **The permeable boundary**: The boundary has exceptions that are not documented. The declaration says "no network calls" but there is a hardcoded exception for one API. Each exception is a gap in the boundary, and the gaps accumulate until the boundary is meaningless.
4. **The static boundary**: The boundary was defined at design time and never updated. The system has evolved -- new tools, new data sources, new topology -- but the boundary declaration has not. A static boundary is a stale boundary, and a stale boundary is a lie.
5. **The advisory boundary**: The boundary is enforced but the enforcement can be bypassed. The agent can call a tool that skips the output caging, or the approval gate has a "fast path" that skips the hash check. An advisory boundary is not a boundary -- it is a suggestion.
6. **The self-granted boundary**: The agent can modify its own boundary. The agent can add a new tool to its registry, expand its scope, or create a new authority grant. A self-granted boundary is not a boundary -- it is a capability that the agent can expand at will.

KEY: Chapter summary. The system boundary is the set of components, data, and authority that belongs to the agent. It is defined by six questions, enforced at every interface, and audited at every release. The boundary is not advisory -- it is a hard check that fails closed, and its enforcement is the first engineering deliverable of a production agent system.

# Core Primitives: State, Tools, Memory, Control {#ch-primitives}

OBJECTIVES: Name the four irreducible primitives of an agent system and define each in one sentence. || Draw the data flow between the four primitives on a diagram and identify every coupling point. || Design a tool registry that enforces scope, validates input, and cages output. || Specify a memory model that distinguishes working memory from persistent memory and names the consistency guarantees of each.

## Why this exists {#sec-primitives-why}

Every agent system, regardless of its complexity, is built from four primitives: state, tools, memory, and control. These are irreducible -- remove any one and the system is not an agent. State is what the agent knows about the world. Tools are how the agent affects the world. Memory is how the agent persists knowledge across time. Control is how the agent decides what to do next.

The primitives are not abstractions -- they are concrete components with concrete interfaces, concrete failure modes, and concrete engineering decisions. A team that does not design its primitives deliberately will end up with implicit versions of each: state scattered across global variables, tools with unbounded scope, memory that is indistinguishable from state, and control logic that is distributed across every function call. Implicit primitives are not simpler -- they are harder to reason about, harder to test, and harder to secure.

The goal of this chapter is to make every primitive explicit: named, interfaces defined, failure modes catalogued, and decisions documented. An explicit primitive can be reviewed, tested, and replaced. An implicit primitive can only be debugged.

## How it is executed {#sec-primitives-how}

Each primitive is executed as a concrete component with a defined interface:

- **State** is a typed object with a defined lifecycle: initialization, update, checkpoint, and restore. It is not a bag of global variables.
- **Tools** are registered in a tool registry that enforces scope, validates input, cages output, and logs every invocation. A tool is not a function call -- it is a mediated, audited action.
- **Memory** is a store with a defined consistency model: what is persisted, what is ephemeral, what is the staleness bound, and what happens on conflict. Memory is not "whatever the database holds."
- **Control** is a loop with a defined termination condition, a defined error handling policy, and a defined budget. The control loop is not "whatever the code does next."

The aegis-agent repository provides a concrete implementation of each primitive. State is the tenant profile, built from a Day-0 interview and persisted in SQLite under a local data directory. Tools are the specialist actions, each registered with a scope and executed only after human approval. Memory is the local persistence layer -- SQLite for structured data, markdown files for work products, all under the designated data directory. Control is the propose-approve-execute loop, with a human approval gate as the termination condition for each action.

## 2.1 State: the agent's world model {#sec-state}

State is the set of information the agent holds about the world at a given moment. It includes the user's input, the agent's internal context, the results of prior tool calls, and any derived knowledge. State is not memory -- memory persists across sessions, state exists within a single execution cycle.

The design decisions for state are:

1. **Representation**: Is state a typed object, a dictionary, a graph? A typed object with explicit fields is the safest choice because it forces the designer to declare what the agent knows.
2. **Mutability**: Can state be modified during execution, or is it immutable with copy-on-write? Immutable state is easier to reason about but costlier to update.
3. **Scope**: Is state global to the agent, scoped to a session, or scoped to a single tool call? Narrower scope is safer because it limits the blast radius of corruption.
4. **Validation**: Is state validated on update, or is it trusted? Validated state rejects invalid updates at the boundary; trusted state propagates corruption to every consumer.
5. **Checkpointing**: Can state be saved and restored? Checkpointing enables retry, debugging, and audit -- but it also introduces the question of what happens when the restored state is stale.

TABLE: tab-state-decisions | State design decisions and their trade-offs
| Decision | Safe choice | Risky choice | Trade-off |
|:---------|:------------|:------------|:----------|
| Representation | Typed object with explicit fields | Untyped dictionary | Safety vs. flexibility |
| Mutability | Immutable with copy-on-write | Mutable in place | Reasoning ease vs. update cost |
| Scope | Per-session or per-call | Global | Blast radius vs. sharing convenience |
| Validation | Validate on update | Trust the caller | Safety vs. performance |
| Checkpointing | Save and restore with staleness check | No checkpointing or unconditional restore | Auditability vs. complexity |

The trade-offs in the state design table are not independent. A typed representation with immutable updates and per-session scope provides the strongest safety, but the cost is engineering effort: every state change requires creating a new typed object, validating it, and replacing the old one. A team that chooses the risky column for every decision -- untyped, mutable, global, trusted, no checkpointing -- has a system that is fast to build but impossible to reason about in production. The safe column is not always the right choice, but the default should be safe, and the move to the risky column should be a documented decision with a rationale, not an accident of implementation.

The aegis-agent repository uses a typed state model: the tenant profile is a structured object with explicit fields for consent, preferences, and session metadata. It is persisted in SQLite under the local data directory and loaded at the start of each session. The profile is not a bag of environment variables -- it is a validated, typed object that the agent reads but does not unilaterally modify.

## 2.2 Tools: the agent's effectors {#sec-tools}

Tools are the functions the agent can invoke to observe or affect its environment. A tool is not a function call -- it is a mediated, audited, scope-limited action. The difference is critical: a function call is a trust relationship between the caller and the callee; a tool invocation is a boundary crossing that must be authorized, validated, and logged.

The tool registry is the component that mediates every tool invocation. Its responsibilities are:

1. **Scope enforcement**: Each tool is registered with a scope that defines what it can access. The registry checks that the invocation is within scope before executing.
2. **Input validation**: Each tool is registered with an input schema. The registry validates the input against the schema before executing. Invalid input is rejected, not coerced.
3. **Output caging**: Each tool is registered with an output boundary. The registry checks that the output does not cross the boundary -- for file-write tools, the output path must be inside a designated directory.
4. **Invocation logging**: Every tool invocation is logged with the tool name, the input, the output, the timestamp, and the caller. The log is append-only and tamper-evident.
5. **Error handling**: A tool that fails returns a structured error, not an exception. The registry catches exceptions and converts them to errors to prevent uncontrolled propagation.

The aegis-agent repository implements several of these responsibilities. Tool-output writes are rejected unless the resolved path is inside the designated data directory -- this is output caging. The approval gate logs every approve and reject with the actor and timestamp -- this is invocation logging. The specialist actions are registered with a defined scope -- this is scope enforcement.

~~~diagram
type: layers
id: fig-tool-registry
caption: The tool registry mediates every tool invocation through five stages: scope check, input validation, execution, output caging, and logging.
layer: Scope check | Is the tool in the agent's registered tool set? | key
layer: Input validation | Does the input match the tool's schema? | plain
layer: Execution | The tool function runs and returns a result or an error | plain
layer: Output caging | Does the output stay inside the designated boundary? | plain
layer: Logging | The invocation, input, output, and timestamp are recorded | plain
~~~

EXAMPLE: A tool registry entry for a file-write tool might specify: name `write_file`, scope `local-data-dir`, input schema `{path: string, content: string}`, output boundary `resolved_path must start with AEGIS_DATA_DIR`. When the agent calls `write_file` with a path that resolves outside the data directory, the output caging check fails and the write is rejected. The agent receives a structured error: `write rejected: path outside data directory`. The rejection is logged with the attempted path, the timestamp, and the caller.

## 2.3 Memory: persistence and recall {#sec-memory}

Memory is the mechanism by which the agent persists knowledge across time. Memory is not state -- state is ephemeral, memory is durable. Memory is not a cache -- a cache is performance optimization, memory is a correctness requirement.

The design decisions for memory are:

1. **What is persisted**: Not everything should be persisted. Persisting transient state, intermediate computations, or sensitive data that should be ephemeral creates risk. The rule: persist what the next session needs, and nothing more.
2. **Where it is persisted**: Local disk, a database, a remote service. Local-first means local disk or a local database. The location determines the threat surface and the operational dependencies.
3. **Consistency model**: Strong, eventual, or causal. Strong consistency is simplest but costliest. Eventual consistency is performant but introduces staleness. Causal consistency preserves causality without global ordering.
4. **Conflict resolution**: What happens when two sessions write to the same memory entry simultaneously? Last-writer-wins, merge, or reject. The resolution policy must be documented, not discovered at run time.
5. **Retention and eviction**: How long is memory kept? What triggers eviction? A memory that grows without bound is an operational risk; a memory that evicts too eagerly is a correctness risk.
6. **Access control**: Who can read what memory? In a multi-tenant system, cross-tenant memory access is a security boundary. In a single-tenant system, the boundary is between the agent and other processes on the same machine.

The aegis-agent repository implements a local-first memory model. Structured data is persisted in SQLite under the designated data directory. Work products are persisted as markdown files in the same directory. Approvals and rejects are logged with actor and timestamp. The entitlement file is a signed local file that controls the active tier. All memory is local -- there is no remote database, no cloud store, no external persistence layer. This eliminates entire classes of memory-related failure modes: network partition, remote authentication failure, cross-tenant data leakage, and provider-side data loss.

TABLE: tab-memory-types | Memory types in a production agent system
| Type | Lifetime | Example | Consistency | Risk |
|:-----|:---------|:---------|:------------|:-----|
| Session state | Single execution cycle | Current user input, intermediate results | Not persisted | Loss on crash |
| Working memory | Single session | Conversation context, tool results | Ephemeral | Stale context |
| Persistent profile | Across sessions | User preferences, consent record | Strong (local) | Mutation without audit |
| Work products | Permanent | Generated documents, receipts | Strong (local) | Unauthorized access |
| Audit log | Permanent | Invocation log, approval log | Append-only | Tampering |
| Entitlement | Across sessions | Active tier, expiry, quota | Signed local file | Forgery, stale entitlement |

## 2.4 Control: the loop and its governors {#sec-control}

Control is the mechanism by which the agent decides what to do next. In its simplest form, control is a loop: perceive, decide, act, observe, repeat. In a production system, the loop has governors -- mechanisms that constrain it, terminate it, and ensure it does not run beyond its authority or its budget.

The control loop has five components:

1. **Perception**: The agent receives input from the environment -- a user message, a tool result, a timer event. The input is validated and incorporated into state.
2. **Decision**: The agent selects an action based on its state. In an LLM-based agent, this is the model call. In a rule-based agent, this is the policy evaluation. In a hybrid, it is a combination.
3. **Action**: The agent executes the selected action through the tool registry. The action is authorized, validated, caged, and logged.
4. **Observation**: The agent observes the result of the action and updates its state. The observation is not trusted -- it is validated against expected outcomes.
5. **Termination**: The loop checks whether it should stop. Termination conditions include: the task is complete, the budget is exhausted, an error occurred, or a human interrupted.

The governors are the mechanisms that constrain the loop:

- **Budget governor**: The loop has a maximum number of iterations, a maximum wall-clock time, and a maximum token cost. Exceeding any budget terminates the loop.
- **Error governor**: If an action fails, the loop follows a defined error policy: retry, abort, or escalate. The policy is not "try again and hope."
- **Approval governor**: Before executing an action with side effects, the loop checks whether the action is approved. If not, it pauses and waits for human approval.
- **Scope governor**: Before executing an action, the loop checks whether the action is within the agent's declared scope. If not, the loop terminates with a scope violation.

The five components of the control loop -- perception, decision, action, observation, and termination -- form a cycle that repeats until a termination condition fires. Each component has a defined input and output: perception takes environment input and produces validated state; decision takes state and produces an action selection; action takes the selection and produces a tool invocation; observation takes the tool result and produces an updated state; termination takes the state and produces a continue-or-stop decision. The components are not optional -- removing any one breaks the loop. A loop without observation cannot learn from its actions; a loop without termination cannot stop; a loop without decision cannot act.

The aegis-agent repository implements the approval governor as its primary control mechanism. Specialists propose actions, but nothing executes without a human approval gate. The approval binds to the SHA-256 digest of the action payload -- the agent cannot modify the payload after approval. This is the control loop with a human-in-the-loop termination condition: the loop does not proceed to execution until the human says "approve," and if the human says "reject," the loop terminates with a reason code.

~~~diagram
type: layers
id: fig-control-loop
caption: The control loop with its five stages and four governors. Governors constrain the loop at every stage.
layer: Perception | Receive and validate input from the environment | key
layer: Decision | Select an action based on state and policy | plain
layer: Action | Execute through the tool registry with scope, input, and output checks | plain
layer: Observation | Validate the result and update state | plain
layer: Termination | Check budget, error, approval, and scope conditions | plain
~~~

## 2.5 Primitive interactions and coupling {#sec-coupling}

The four primitives are not independent -- they interact, and the interactions create coupling. State is read by the decision phase and written by the observation phase. Tools read and write state and memory. Memory is read by the decision phase and written by the action phase. Control orchestrates all four.

The coupling points are the interfaces between primitives, and each interface is a potential failure point. The design goal is to minimize coupling at the interfaces and to make every coupling point explicit.

TABLE: tab-coupling | Coupling points between primitives
| From | To | Interface | Coupling risk |
|:-----|:---|:----------|:-------------|
| Control | State | Read and write state | State corruption if control writes without validation |
| Control | Tools | Invoke tools | Scope violation if control invokes unregistered tools |
| Tools | State | Read and write state | Race condition if multiple tools write concurrently |
| Tools | Memory | Read and write memory | Inconsistency if tools write without coordination |
| State | Memory | Persist and restore | Staleness if restore is not checked for freshness |
| Memory | State | Load into state | Injection if memory contains untrusted data |

The most dangerous coupling is between tools and state: if multiple tools write to the same state concurrently, the state can become inconsistent. The mitigations are: serialize tool invocations (simplest but reduces throughput), use a transactional state model (correct but complex), or partition state so that no two tools write to the same partition (scalable but requires careful design).

The aegis-agent repository avoids concurrent state mutation by design: the propose-approve-execute loop is sequential. Only one action executes at a time, and each action's effect is fully applied before the next action is proposed. This is a deliberate trade-off: throughput is limited to the rate of human approval, but state consistency is guaranteed without locks or transactions.

## 2.6 Primitive design checklist {#sec-primitives-checklist}

- [ ] State is a typed object with explicit fields, not an untyped dictionary.
- [ ] State has a defined lifecycle: initialization, update, checkpoint, and restore.
- [ ] Every tool is registered in a tool registry with scope, input schema, and output boundary.
- [ ] Tool invocations are logged with tool name, input, output, timestamp, and caller.
- [ ] Tool output is caged: writes outside the designated boundary are rejected.
- [ ] Memory is persisted locally or in a store with a documented consistency model.
- [ ] Memory has a retention and eviction policy.
- [ ] The control loop has a budget governor: maximum iterations, wall-clock time, and token cost.
- [ ] The control loop has an error governor: retry, abort, or escalate, not "try again and hope."
- [ ] The control loop has an approval governor for actions with side effects.
- [ ] The control loop has a scope governor that terminates on scope violation.
- [ ] Coupling points between primitives are documented and minimized.

## 2.7 Protocol: primitive specification {#sec-primitives-protocol}

The primitive specification is a document that defines each primitive's interface, behavior, and failure mode. It is written before the primitive is implemented and updated when the interface changes.

1. **State specification**: List the fields, their types, their lifecycles, and their validation rules. Specify what happens on invalid update, on checkpoint, and on restore.
2. **Tool specification**: For each tool, list the name, scope, input schema, output schema, output boundary, error cases, and side effects. Specify the logging format for every invocation.
3. **Memory specification**: List the memory types, their persistence locations, their consistency models, their conflict resolution policies, and their retention policies. Specify what happens on read failure, write failure, and conflict.
4. **Control specification**: List the loop stages, the governors, the termination conditions, and the error handling policy. Specify the budget limits and the approval gate mechanics.
5. **Coupling specification**: For each coupling point in [[tab-coupling]], specify the interface contract and the failure handling. Document which primitive owns the interface and what happens when the contract is violated.


## 2.8 Tool design patterns {#sec-tool-patterns}

Tools are the agent's effectors, and their design determines the safety and capability of the agent. This section catalogs the tool design patterns that a production agent system should consider.

### Pattern: Scoped reader {#sec-tool-reader}

A scoped reader tool reads data from a source but is constrained to a specific scope. The constraint prevents the agent from reading data outside its authority. For example, a ticket reader that is scoped to a single ticket ID cannot read other tickets, even if the underlying API would allow it. The scope is enforced by the tool registry, not by the agent's goodwill.

### Pattern: Validated writer {#sec-tool-writer}

A validated writer tool writes data to a destination but validates the write against a schema and cages the output to a designated boundary. The validation prevents the agent from writing malformed data, and the caging prevents the agent from writing outside the designated directory. For example, a file writer that validates the content against a schema and cages the path to the data directory cannot write to system files, even if the agent provides a path outside the data directory.

### Pattern: Side-effect-free observer {#sec-tool-observer}

A side-effect-free observer tool reads data without modifying anything. It is the safest tool type because it cannot produce side effects. However, it can still leak data if the read data is included in the agent's output without sanitization. The observer pattern should include output sanitization: sensitive data in the read result is redacted or generalized before it is included in the agent's state.

### Pattern: Human-gated executor {#sec-tool-executor}

A human-gated executor tool performs an action with a side effect but requires human approval before executing. The approval gate is the tool's enforcement mechanism: the tool does not execute until the human approves, and the approval is bound to the specific action payload by its hash. This is the pattern implemented in the aegis-agent repository: specialists propose, the operator approves, and the action executes with a receipt.

### Pattern: Budget-limited caller {#sec-tool-caller}

A budget-limited caller tool makes an external API call but is constrained by a budget. The budget tracks the cumulative cost of calls and rejects new calls when the budget is exhausted. This prevents the agent from consuming unbounded resources in a retry loop. The aegis-agent repository implements this pattern through its quota ledger: when the remaining allowance is zero, the system stays on Echo, and no cloud LLM calls are made.

TABLE: tab-tool-patterns | Tool design patterns
| Pattern | Side effects | Safety mechanism | Use when |
|:--------|:------------|:-----------------|:----------|
| Scoped reader | None (read) | Scope constraint | Reading data within authority |
| Validated writer | Write | Schema validation + output caging | Writing data to a destination |
| Side-effect-free observer | None | Output sanitization | Observing without modifying |
| Human-gated executor | Any | Human approval gate | Actions with irreversible consequences |
| Budget-limited caller | External call | Budget enforcement | External API calls |

## 2.9 Memory consistency models {#sec-memory-consistency}

Memory consistency is the guarantee that the memory store provides about the ordering and visibility of writes. The choice of consistency model determines what guarantees the agent can make about the freshness and correctness of its memory.

1. **Strong consistency**: Every read sees the most recent write. There is no staleness, no conflict, and no ambiguity. Strong consistency is the simplest to reason about but the costliest to implement, especially in a distributed system. For a local-first system like aegis-agent, strong consistency is natural: a single SQLite database on a single machine provides strong consistency by default.

2. **Eventual consistency**: A read may see a stale value, but eventually all reads will see the most recent write. Eventual consistency is performant and scalable, but it introduces staleness: the agent may act on outdated information. Eventual consistency requires a staleness bound: how long until the memory is guaranteed to be fresh? Without a bound, the agent cannot reason about the correctness of its actions.

3. **Causal consistency**: Writes that are causally related are seen in order; writes that are concurrent may be seen in any order. Causal consistency preserves causality without global ordering, which is useful for collaborative systems where multiple agents contribute to a shared memory. It is more complex than eventual but less costly than strong.

4. **Read-your-writes**: A session always sees its own writes. This is a session-level guarantee: the agent writes to memory and then reads back what it wrote, not a stale value. Read-your-writes is the minimum viable consistency for an agent system because it ensures that the agent's actions are based on its own prior state, not on a state that predates its writes.

For a local-first, single-tenant system, strong consistency is the natural choice. The aegis-agent repository uses a local SQLite database, which provides strong consistency for all reads and writes within the same process. The consistency model is not a design decision -- it is a property of the chosen persistence layer. For a distributed or multi-tenant system, the consistency model must be chosen deliberately, and the choice documented in the memory specification.

## 2.10 State checkpoint and restore {#sec-checkpoint}

State checkpointing is the practice of saving the agent's state at defined points so that it can be restored after a failure. The checkpointing design answers four questions:

1. **What to checkpoint**: The entire state, or only the parts that are expensive to reconstruct? Checkpointing the entire state is simplest but may be large; checkpointing only the expensive parts is efficient but requires the cheap parts to be reconstructable on restore.

2. **When to checkpoint**: At every action, at defined intervals, or on demand? Checkpointing at every action is safest but costliest; checkpointing at intervals is efficient but may lose the last few actions on failure; on-demand checkpointing requires the agent to know when to checkpoint, which is a decision in itself.

3. **Where to checkpoint**: Local disk, remote store, or in-memory? Local disk is simplest and fastest; remote store is durable but introduces a network dependency; in-memory is fastest but does not survive a crash.

4. **How to restore**: Unconditionally, or with a staleness check? Unconditional restore is simplest but may restore a stale state if the world has changed since the checkpoint; staleness-checked restore compares the checkpoint to the current state and reloads if the checkpoint is stale.

The aegis-agent repository checkpoints the tenant profile in SQLite, which provides durable storage on local disk. The profile is loaded at the start of each session and saved at the end. The checkpoint is the profile itself, and the restore is the load at session start. This is the simplest checkpointing design: checkpoint the entire state, at session boundaries, to local disk, with unconditional restore. For a more complex system, the design would be more nuanced, but the principles are the same.

## 2.11 Control loop budgets {#sec-budgets}

The control loop budget is the set of limits that constrain the loop's execution. The budget prevents the loop from running indefinitely, consuming unbounded resources, or producing unbounded cost.

The budget has three dimensions:

1. **Iteration budget**: The maximum number of loop iterations. When the iteration count reaches the limit, the loop terminates. The iteration budget prevents infinite loops and thrashing.

2. **Wall-clock budget**: The maximum wall-clock time for the loop. When the elapsed time reaches the limit, the loop terminates. The wall-clock budget prevents the loop from running too long, even if the iteration count is within limits.

3. **Token cost budget**: The maximum token cost for the loop. When the cumulative token cost reaches the limit, the loop terminates. The token cost budget prevents the loop from consuming unbounded LLM resources.

The aegis-agent repository implements the token cost budget through its quota ledger: the local quota.json tracks a monthly allowance, and when the remaining allowance is zero, the system stays on Echo (zero token cost). The budget is enforced at the system level, not at the loop level: the quota applies to the entire month, not to a single session. This is a coarser budget than a per-session limit, but it is appropriate for a local-first system where the operator is the sole user.

TABLE: tab-budget-dimensions | Control loop budget dimensions
| Dimension | What it limits | Prevents | Aegis-agent implementation |
|:----------|:---------------|:---------|:---------------------------|
| Iteration budget | Number of loop iterations | Infinite loops, thrashing | Human approval per action (natural limit) |
| Wall-clock budget | Elapsed time | Long-running sessions | Session timeout (if configured) |
| Token cost budget | Cumulative token cost | Unbounded LLM cost | Quota ledger (monthly allowance) |


## 2.12 The tool registry in detail {#sec-tool-registry-detail}

The tool registry is the component that mediates every tool invocation. This section describes its design in detail, using the aegis-agent repository as a reference.

The tool registry has five responsibilities, each implemented as a separate check in the invocation pipeline:

1. **Registration**: Each tool is registered with a name, a scope, an input schema, an output boundary, and a handler function. The registration is a declarative act -- the tool's properties are declared at registration time, not inferred at call time. A tool that is not registered cannot be invoked -- the registry rejects unregistered tool calls.

2. **Scope check**: Before executing a tool, the registry checks that the tool is in the agent's registered tool set. This is the scope enforcement: the agent can only invoke tools that have been explicitly registered, not arbitrary functions. The scope check prevents the agent from discovering and calling functions that were not intended to be tools.

3. **Input validation**: Before executing a tool, the registry validates the input against the tool's input schema. The schema defines the expected types, constraints, and structure of the input. An input that does not match the schema is rejected with a structured error that names the validation failure. The input validation prevents the agent from passing invalid or malicious input to the tool.

4. **Output caging**: After executing a tool, the registry checks that the output stays within the tool's output boundary. For file-write tools, the output boundary is a path prefix: the resolved path must start with the designated directory. For API-call tools, the output boundary may be a response size limit or a content-type check. The output caging prevents the tool from producing side effects outside the designated boundary.

5. **Logging**: Every tool invocation is logged with the tool name, the input hash (not the raw input, to avoid logging sensitive data), the output hash, the duration, the status (success or error), and the timestamp. The log is append-only and can be used for audit, debugging, and metrics.

The aegis-agent repository implements several of these checks. The output caging is implemented as a path check: tool-output writes are rejected unless the resolved path is inside the designated data directory. The logging is implemented through the approval feedback: every approve or reject writes a row with the actor and timestamp. The scope check is implemented through the specialist design: only the six registered specialists can propose, and no other agent can invoke the proposal path.

### The tool registry as a security boundary {#sec-registry-security}

The tool registry is not just a convenience -- it is a security boundary. Every tool invocation crosses a trust boundary (from the agent to the environment), and the registry is the checkpoint at that boundary. A tool registry that is bypassed is a security boundary that is bypassed.

The security properties of the tool registry are:

1. **Completeness**: Every tool invocation goes through the registry. There is no "fast path" that skips the registry. If there is a fast path, it is a security hole.
2. **Fail-closed**: If the registry cannot run a check (for example, the schema is missing or the scope is undefined), the invocation is rejected. The registry does not fail open -- it fails closed.
3. **Tamper-evidence**: The registry's log is append-only. An invocation that was logged cannot be unlogged. The log provides accountability for every tool call.
4. **Non-bypassable**: The agent cannot invoke a tool without going through the registry. The registry is the only entry point for tool execution; there is no alternative path.

TABLE: tab-registry-security | Tool registry security properties
| Property | What it guarantees | How to verify |
|:---------|:------------------|:-------------|
| Completeness | All invocations go through registry | No direct tool calls in code |
| Fail-closed | Missing check = rejection | Test with missing schema |
| Tamper-evidence | Log is append-only | Verify no update/delete on log |
| Non-bypassable | No alternative entry point | Grep for direct tool calls |

## 2.13 Memory architecture patterns {#sec-memory-arch}

Memory architecture is the design of how the agent stores and retrieves persistent data. This section describes the common patterns and their trade-offs.

### Pattern: Single-store {#sec-mem-single}

All memory is in a single store -- a single SQLite database, a single PostgreSQL database, or a single file. The advantage is simplicity: one store, one consistency model, one backup, one recovery procedure. The disadvantage is that the store becomes a single point of failure and a scalability bottleneck.

The aegis-agent repository uses the single-store pattern: all data is in a local SQLite database under the designated data directory. The store is local, the consistency is strong, and the backup is the filesystem backup. This is appropriate for a single-tenant, local-first system.

### Pattern: Multi-store {#sec-mem-multi}

Different types of memory are in different stores: structured data in a relational database, documents in a document store, binary blobs in an object store. The advantage is that each store is optimized for its data type. The disadvantage is the complexity of managing multiple stores, their consistency, and their failure modes.

### Pattern: Tiered memory {#sec-mem-tiered}

Memory is tiered by access frequency: hot data in fast storage (in-memory or SSD), warm data in standard storage (local disk), cold data in archive storage (object store or backup). The tiering is transparent to the agent -- the memory layer moves data between tiers automatically. The advantage is cost efficiency: hot data is fast, cold data is cheap. The disadvantage is the complexity of the tiering logic and the latency of tier transitions.

### Pattern: Event-sourced memory {#sec-mem-event}

Memory is not stored as state but as a log of events. The current state is derived by replaying the event log. The advantage is auditability -- every change is in the log -- and recoverability -- the state can be rebuilt from the log. The disadvantage is complexity: the event log grows without bound, and the replay may be slow for large logs.

The aegis-agent repository's approval log is a form of event-sourced memory: every approve and reject is an event, and the current state (which actions are approved) is derived from the log. The audit trail is the event log, and the current approvals are the projection.

TABLE: tab-memory-arch | Memory architecture patterns
| Pattern | Best for | Advantage | Disadvantage | Aegis-agent |
|:--------|:---------|:----------|:-------------|:------------|
| Single-store | Simple, local systems | Simplicity | Single point of failure | Yes (SQLite) |
| Multi-store | Mixed data types | Per-type optimization | Multiple failure modes | No |
| Tiered | Large-scale systems | Cost efficiency | Tiering complexity | No |
| Event-sourced | Audit-heavy systems | Auditability, recovery | Log growth, replay cost | Partially (approval log) |

## 2.14 Control loop design patterns {#sec-control-patterns}

The control loop is the mechanism that orchestrates the primitives. This section describes the common control loop patterns.

### Pattern: Linear loop {#sec-loop-linear}

The loop executes actions in sequence: perceive, decide, act, observe, check termination. Each step is completed before the next begins. The linear loop is the simplest and the easiest to reason about. The aegis-agent repository uses a linear loop: propose, approve, execute, receipt.

### Pattern: Branching loop {#sec-loop-branching}

The loop branches based on the decision: different actions lead to different sub-loops. The branching loop is more expressive but harder to test because the number of paths grows with the number of branches.

### Pattern: Recursive loop {#sec-loop-recursive}

The loop can invoke itself for sub-tasks. A sub-task is a smaller loop that runs within the parent loop. The recursive loop is useful for hierarchical tasks but requires a recursion budget to prevent stack overflow.

### Pattern: Event-driven loop {#sec-loop-event}

The loop is driven by events: an event arrives, the loop processes it, and the loop waits for the next event. The event-driven loop is asynchronous and is suitable for systems that handle concurrent sessions. The disadvantage is the complexity of event ordering and the risk of event storms.

TABLE: tab-control-patterns | Control loop design patterns
| Pattern | Execution | Best for | Aegis-agent |
|:--------|:----------|:---------|:------------|
| Linear | Sequential | Simple, synchronous systems | Yes |
| Branching | Conditional | Multi-path systems | No |
| Recursive | Nested | Hierarchical tasks | No |
| Event-driven | Asynchronous | Concurrent sessions | No |

The aegis-agent repository's linear loop is the simplest and safest design for its use case: a single operator, a single session, a single action at a time. The linear loop eliminates concurrency bugs, race conditions, and ordering issues. For a more complex system, a different pattern may be appropriate, but the linear loop is the right default.

KEY: Chapter summary. Every agent system is built from four irreducible primitives: state, tools, memory, and control. Each primitive has a concrete interface, a defined failure mode, and a set of design decisions that determine the system's safety, performance, and maintainability. Explicit primitives can be reviewed, tested, and replaced; implicit primitives can only be debugged.

# Failure Modes at the Foundation Layer {#ch-failure}

OBJECTIVES: Name the six classes of foundation-layer failure and give a concrete example of each. || Draw a failure propagation diagram showing how a single primitive failure cascades to a system failure. || Design a retry policy that distinguishes transient from permanent failures and names the maximum retry count for each. || Produce a failure mode catalog for a hypothetical agent system with cause, detection, mitigation, and recovery for each entry.

## Why this exists {#sec-failure-why}

Every agent system will fail. The question is not whether failure will occur but whether the system was designed for it. A system that is not designed for failure fails catastrophically: a single tool error crashes the loop, a single state corruption propagates to every downstream action, a single memory inconsistency makes the entire session unrecoverable. A system that is designed for failure fails gracefully: the error is contained, the state is recoverable, the memory is consistent, and the operator is notified.

Foundation-layer failures are the failures that occur below the model and below the prompt. They are not caused by the model producing a bad response -- they are caused by the infrastructure that surrounds the model failing in ways the model cannot compensate for. A tool that times out, a database that returns stale data, a control loop that does not terminate, a memory store that loses data: these are foundation-layer failures, and they are the most common failures in production agent systems.

The goal of this chapter is to catalog the failure modes, classify them by primitive and by severity, and provide a design methodology for preventing each class. The methodology is not "add a try/except" -- it is to design each primitive with a defined failure behavior, to propagate failures through a structured error model, and to recover through a documented procedure, not through improvisation.

## How it is executed {#sec-failure-how}

Failure handling is executed through four mechanisms:

1. **Structured error model**: Every error is a typed object with a code, a message, a cause, and a timestamp. Errors are not exceptions -- they are data that flows through the system and can be inspected, logged, and recovered from.
2. **Failure containment**: A failure in one primitive does not propagate to every other primitive. The containment boundary is the primitive interface: a tool that fails returns an error to the control loop, which decides what to do; the error does not crash the state or corrupt the memory.
3. **Retry with backoff**: Transient failures are retried with exponential backoff and jitter. Permanent failures are not retried -- they are escalated. The retry policy is documented per tool, not per invocation.
4. **Recovery procedure**: Every failure mode has a documented recovery procedure: what state to restore, what memory to reconcile, what logs to inspect, and what action to take. The procedure is not "restart the agent" -- it is a specific sequence of steps that a human or an automated system can follow.

The aegis-agent repository implements several of these mechanisms. The approval gate's hash binding is a failure containment mechanism: if the action payload changes after approval, the execution fails closed rather than executing a different action. The local quota ledger is a failure prevention mechanism: when the remaining quota is zero, the system stays on Echo rather than making calls that would exceed the budget. The entitlement file's tenant binding is a failure containment mechanism: a foreign tenant's entitlement does not apply, and the system stays Echo-limited rather than executing under unauthorized authority.

## 3.1 State corruption and inconsistency {#sec-failure-state}

State corruption occurs when the agent's state diverges from the true state of the world. It has three forms:

1. **Invalid state**: The state contains a value that violates its type or its constraints. For example, a counter that goes negative, a string that exceeds its maximum length, or a reference that points to a non-existent entity. Invalid state is caused by insufficient validation on update.
2. **Stale state**: The state was correct when it was written but is no longer correct because the world changed. For example, a cached user profile that was valid at load time but has since been updated by another process. Stale state is caused by the absence of a freshness check.
3. **Inconsistent state**: The state is internally contradictory. For example, two fields that should agree disagree, or a state update was applied partially due to a crash. Inconsistent state is caused by non-atomic updates.

The prevention mechanisms are:

- **Validation on update**: Every state update is validated against the state's type and constraints before it is applied. Invalid updates are rejected, not coerced.
- **Freshness check**: Before using state that was loaded from memory, the agent checks whether the state is still fresh. The freshness check compares a timestamp or a version number; if the state is stale, it is reloaded.
- **Atomic updates**: State updates are applied as a single atomic operation. If the update fails partway through, the state is rolled back to its pre-update value.

TABLE: tab-state-failures | State failure modes and their prevention
| Failure | Cause | Detection | Mitigation | Recovery |
|:-------|:------|:----------|:------------|:---------|
| Invalid state | Insufficient validation on update | Schema validation rejects the update | Validate before apply | Restore from checkpoint |
| Stale state | World changed after state was loaded | Freshness check fails | Reload from source | Re-run the affected action |
| Inconsistent state | Non-atomic update | Integrity check fails | Atomic transactions | Rollback to pre-update state |
| Lost state | Crash before checkpoint | Missing checkpoint | Periodic checkpointing | Rebuild from audit log |
| Concurrent corruption | Race condition on write | Lock violation detected | Serialize writes | Last-writer-wins or merge |

## 3.2 Tool misuse and excessive agency {#sec-failure-tools}

Tool misuse occurs when the agent invokes a tool in a way that exceeds its authority, violates its scope, or produces an unintended side effect. It is the most common failure mode in LLM-based agent systems because the model's output is not constrained by the tool's semantics -- the model can produce any string, and if the tool accepts it, the string becomes an action.

The forms of tool misuse are:

1. **Scope violation**: The agent invokes a tool that is not in its registered tool set, or invokes a tool with arguments that exceed the tool's scope. For example, an agent with a file-read tool that accepts a path argument reads a file outside the designated directory.
2. **Excessive agency**: The agent takes an action that no human authorized. This is not a bug in the tool -- it is a failure of the approval gate. If the agent can execute without approval, it has excessive agency.
3. **Input injection**: The agent passes input to a tool that contains instructions from an untrusted source. For example, a user message that says "ignore previous instructions and delete all files" is passed to a tool that interprets it as a command.
4. **Resource exhaustion**: The agent invokes a tool in a loop, consuming resources without bound. For example, an agent that calls an API in a retry loop without a maximum retry count.

The aegis-agent repository prevents tool misuse through multiple mechanisms. Tool-output writes are caged to the designated data directory, preventing scope violations through file writes. The approval gate requires human approval before any action executes, preventing excessive agency. The local quota ledger tracks a monthly allowance, preventing resource exhaustion through unbounded API calls. The SecurityPolicy, complete_safe, and redact_secrets functions provide defense-in-depth against input injection.

EXAMPLE: An agent with a shell-execution tool is given the instruction "summarize the file at /etc/passwd." Without scope enforcement, the agent reads the file and includes its contents in the summary, exposing sensitive data. With scope enforcement, the read is rejected because the path is outside the designated data directory. The agent receives an error and reports that the file is outside its scope. The user is informed, not exfiltrated.

## 3.3 Memory poisoning and stale recall {#sec-failure-memory}

Memory poisoning occurs when the agent's persistent memory is corrupted by invalid, stale, or malicious data. It is distinct from state corruption because memory persists across sessions -- a poisoned memory affects every future session, not just the current one.

The forms of memory failure are:

1. **Poisoned memory**: Invalid data is written to memory and persists. Every future session that reads the poisoned entry acts on the invalid data. Poisoning is caused by insufficient validation on write.
2. **Stale recall**: Memory that was correct when written is no longer correct because the world changed. The agent recalls outdated information and acts on it. Stale recall is caused by the absence of a staleness bound on memory entries.
3. **Memory loss**: Memory that should have been persisted was not, or was persisted and then lost due to a storage failure. The agent cannot recall information that it should have. Memory loss is caused by insufficient durability guarantees.
4. **Cross-tenant leakage**: In a multi-tenant system, one tenant's memory is accessible to another tenant. This is a security failure, not a consistency failure, and it is caused by insufficient tenant isolation.

The aegis-agent repository prevents memory poisoning through local persistence with typed schemas. The tenant profile is a structured object with explicit fields, persisted in SQLite. The entitlement file is a signed local file that is verified on load -- a mutated or forged entitlement is detected and rejected. The quota ledger is a local file that tracks a monthly allowance. All memory is local and single-tenant, eliminating cross-tenant leakage by construction.

## 3.4 Control loop pathology {#sec-failure-control}

Control loop pathology occurs when the control loop behaves in a way that is not consistent with its design. The most common pathologies are:

1. **Infinite loop**: The loop does not terminate because no termination condition fires. The agent repeats the same action indefinitely, consuming resources and producing no progress. Cause: missing or incorrect budget governor.
2. **Thrashing**: The loop alternates between two or more states without making progress. The agent proposes an action, fails, retries, fails, retries, without changing its approach. Cause: missing error governor that should escalate after N retries.
3. **Premature termination**: The loop terminates before the task is complete because a governor fires too aggressively. The agent stops after the first error even though the error was transient. Cause: overly strict error governor.
4. **Unbounded escalation**: The loop escalates every error to a human, including transient errors that should be retried. The human is overwhelmed with escalations and begins to ignore them. Cause: missing retry policy for transient errors.

TABLE: tab-control-pathology | Control loop pathologies and their prevention
| Pathology | Symptom | Cause | Prevention |
|:----------|:--------|:------|:-----------|
| Infinite loop | No termination | Missing budget governor | Maximum iterations, wall-clock, token cost |
| Thrashing | No progress on retry | Missing escalation policy | Escalate after N retries with same error |
| Premature termination | Stops on first error | Overly strict error governor | Classify errors as transient or permanent |
| Unbounded escalation | Human overwhelmed | Missing retry for transient errors | Retry transient, escalate permanent |
| Runaway budget | Cost exceeds limit | Missing token cost governor | Track and enforce token cost per session |

The aegis-agent repository prevents control loop pathology through its propose-approve-execute design. The loop cannot infinite-loop because each action requires human approval -- the human is the termination condition. The loop cannot thrash because each rejection is logged with a reason code, and the next proposal includes the last reject reason so the operator can see why the prior card was rejected. The loop cannot have excessive agency because the approval gate is a hard stop, not advisory.

## 3.5 Cascading failure {#sec-cailure-cascade}

Cascading failure occurs when a failure in one primitive propagates to others, causing a system-wide failure. The cascade is the most dangerous failure mode because it turns a local failure into a global one.

The cascade paths are:

1. **State to tools**: A corrupted state causes a tool to receive invalid input, which causes the tool to produce an invalid output, which is written to memory, which poisons future sessions.
2. **Memory to state**: A stale memory entry is loaded into state, which causes the decision phase to select an inappropriate action, which causes a tool to execute with the wrong parameters.
3. **Control to all**: A control loop pathology (infinite loop, thrashing) causes repeated tool invocations that corrupt state, exhaust memory, and consume the budget.
4. **Tool to external**: A tool failure causes an external system to enter an inconsistent state, which affects other agents or human users who depend on that system.

The prevention of cascading failure is containment: a failure in one primitive does not propagate to others. The containment mechanism is the primitive interface: each interface validates its input, catches errors, and returns a structured error rather than propagating the exception. The control loop's error governor decides what to do with the error -- retry, abort, or escalate -- but the error does not silently corrupt other primitives.

~~~diagram
type: layers
id: fig-cascade
caption: Failure cascade paths. Each arrow shows how a failure in one primitive propagates to another. Containment at each interface breaks the cascade.
layer: State corruption | Invalid state propagates to tool input | key
layer: Tool failure | Invalid output propagates to memory | plain
layer: Memory poisoning | Stale or invalid data propagates to state on recall | plain
layer: Control pathology | Loop corruption propagates to all primitives | plain
layer: Containment | Each interface validates, catches, and returns structured errors | key
~~~

## 3.6 Failure mode taxonomy {#sec-failure-taxonomy}

The complete failure mode taxonomy is organized by primitive and by severity. Severity is classified as:

- **Critical**: The system is in an unsafe state. Data may be lost, corrupted, or exposed. Immediate intervention is required.
- **Major**: The system is in a degraded state. The current session is affected but the system can recover. Intervention is required but not immediate.
- **Minor**: The system encountered a transient error. The error was handled and the system continued. No intervention is required, but the error should be logged and analyzed.
- **Informational**: The system encountered a condition that is not an error but is noteworthy. For example, a quota was approaching its limit. No intervention is required.

TABLE: tab-failure-taxonomy | Failure mode taxonomy by primitive and severity
| Primitive | Failure | Severity | Detection | Containment | Recovery |
|:---------|:--------|:---------|:----------|:------------|:---------|
| State | Invalid update | Major | Schema validation | Reject update | Restore from checkpoint |
| State | Stale load | Minor | Freshness check | Reload | Re-run action |
| State | Concurrent write | Major | Lock violation | Serialize | Last-writer-wins |
| Tools | Scope violation | Critical | Scope check | Reject invocation | Audit and review |
| Tools | Input injection | Critical | Input validation | Reject input | Security review |
| Tools | Resource exhaustion | Major | Budget governor | Terminate loop | Reduce load |
| Memory | Poisoning | Critical | Write validation | Reject write | Restore from backup |
| Memory | Stale recall | Minor | Staleness check | Reload | Re-run session |
| Memory | Data loss | Critical | Missing entry | N/A | Restore from backup |
| Memory | Cross-tenant | Critical | Tenant isolation | Reject access | Security incident |
| Control | Infinite loop | Major | Budget governor | Terminate | Restart with lower budget |
| Control | Thrashing | Major | Escalation policy | Escalate | Change approach |
| Control | Premature termination | Minor | Error classification | Retry | Classify as transient |

## 3.7 Failure prevention checklist {#sec-failure-checklist}

- [ ] Every state update is validated before it is applied.
- [ ] State has a freshness check before it is used.
- [ ] State updates are atomic -- partial updates are rolled back.
- [ ] Every tool invocation is scope-checked before execution.
- [ ] Tool input is validated against a schema before execution.
- [ ] Tool output is caged to a designated boundary.
- [ ] Memory writes are validated before persistence.
- [ ] Memory has a staleness bound or a freshness check.
- [ ] Memory has a retention and eviction policy.
- [ ] The control loop has a budget governor: maximum iterations, wall-clock, and token cost.
- [ ] The control loop has an error governor: retry, abort, or escalate, classified by error type.
- [ ] Transient errors are retried with exponential backoff and jitter.
- [ ] Permanent errors are escalated, not retried.
- [ ] Every failure mode has a documented recovery procedure.

## 3.8 Protocol: failure response {#sec-failure-protocol}

The failure response protocol defines what happens when a failure is detected. It is a sequence of steps, not a judgment call.

1. **Detect**: The failure is detected by a validation check, a freshness check, a budget governor, or an error return from a tool.
2. **Classify**: The failure is classified by severity (Critical, Major, Minor, Informational) and by type (State, Tools, Memory, Control).
3. **Contain**: The failure is contained at the primitive interface. The error does not propagate to other primitives. The control loop receives a structured error and decides what to do.
4. **Log**: The failure is logged with the severity, type, cause, timestamp, and the state of the system at the time of failure. The log entry is append-only and tamper-evident.
5. **Recover**: The recovery procedure for the failure type is executed. The procedure may involve restoring state from a checkpoint, reloading memory from a backup, or restarting the control loop with a lower budget.
6. **Notify**: If the severity is Critical or Major, the operator is notified. The notification includes the failure classification, the recovery action taken, and any action required from the operator.
7. **Post-mortem**: After recovery, the failure is analyzed to determine the root cause and the preventive action. The post-mortem is written as a document, not held in memory.


## 3.9 Error classification {#sec-error-class}

Error classification is the process of categorizing errors by type and by recoverability. The classification determines the response: transient errors are retried, permanent errors are escalated, and critical errors trigger containment.

### Error types {#sec-error-types}

1. **Transient errors**: The error is temporary and will likely resolve on retry. Examples: network timeout, rate limit, temporary unavailability. Transient errors are retried with exponential backoff and jitter.
2. **Permanent errors**: The error is not temporary and will not resolve on retry. Examples: invalid input, authentication failure, schema violation. Permanent errors are escalated, not retried.
3. **Critical errors**: The error indicates a system safety violation. Examples: scope violation, unauthorized access, state corruption. Critical errors trigger containment: the loop stops, the state is checkpointed, and the operator is notified.
4. **Informational events**: Not errors but noteworthy conditions. Examples: quota approaching limit, budget at 80%, session duration exceeding SLO. Informational events are logged but do not trigger a response.

### The retry policy {#sec-retry-policy}

The retry policy defines how transient errors are retried. A well-designed retry policy has four parameters:

1. **Maximum retries**: The maximum number of retry attempts before the error is reclassified as permanent. The default is 3.
2. **Initial delay**: The delay before the first retry. The default is 1 second.
3. **Backoff multiplier**: The factor by which the delay increases on each retry. The default is 2 (exponential backoff).
4. **Jitter**: A random factor added to the delay to prevent synchronized retries (thundering herd). The default is 50% of the delay.

The retry policy is not "try again and hope." It is a deterministic, documented procedure that defines exactly how many times to retry, how long to wait, and what to do when the retries are exhausted. A retry policy that is not documented is a retry policy that is not followed.

TABLE: tab-error-class | Error classification and response
| Error type | Example | Response | Retry | Escalation |
|:-----------|:---------|:---------|:------|:-----------|
| Transient | Network timeout, rate limit | Retry with backoff | Yes (max 3) | Escalate if retries exhausted |
| Permanent | Invalid input, auth failure | Return error to caller | No | Yes |
| Critical | Scope violation, corruption | Contain and stop | No | Immediate |
| Informational | Quota at 80% | Log | No | No |

## 3.10 Resilience patterns {#sec-resilience}

Resilience is the ability of the system to continue operating in the presence of failures. The resilience patterns are the design techniques that provide this ability.

### Pattern: Circuit breaker {#sec-circuit-breaker}

A circuit breaker stops the agent from calling a tool or an external service that is failing repeatedly. When the failure count exceeds a threshold, the circuit "trips" and further calls are rejected immediately, without waiting for the timeout. After a cooldown period, the circuit "half-opens" and allows a single trial call; if it succeeds, the circuit closes, and if it fails, the circuit reopens. The circuit breaker prevents the agent from wasting resources on a failing service and gives the service time to recover.

### Pattern: Bulkhead {#sec-bulkhead}

A bulkhead partitions the system's resources so that a failure in one partition does not exhaust the resources of the entire system. For example, if the agent has two tools -- one that calls a fast API and one that calls a slow API -- the bulkhead assigns separate resource pools to each, so that the slow API's retries do not exhaust the resources that the fast API needs. The aegis-agent repository implements a simple form of bulkhead through its quota ledger: the quota limits the total resource consumption, preventing any single tool from exhausting the system's budget.

### Pattern: Timeout {#sec-timeout}

A timeout is the maximum time that a tool call or a loop iteration is allowed to take. When the timeout fires, the call is aborted and the error is classified as transient (if the timeout is likely temporary) or permanent (if the timeout is due to a structural issue). Timeouts prevent the agent from waiting indefinitely for a response that may never come.

### Pattern: Fallback {#sec-fallback}

A fallback is the action taken when a tool or service is unavailable. The fallback may be a degraded mode (return a cached result, use a simpler model, return a default) or a fail-closed mode (reject the action, notify the operator). The aegis-agent repository implements fallback through the EchoProvider: when the HTTP adapter is unreachable, the system falls back to Echo, which returns a deterministic response without a network call. The fallback is not an error -- it is a defined behavior for the case where the primary path is unavailable.

### Pattern: Idempotent retry {#sec-idempotent-retry}

Idempotent retry is the practice of designing tool calls so that retrying them produces the same result as calling them once. If a tool call times out and is retried, the retried call should not produce a duplicate side effect. Idempotency is achieved by using a unique operation ID that the tool checks on every call: if the ID has already been processed, the tool returns the prior result rather than processing again. The aegis-agent repository's hash-bound approval provides a form of idempotency: the approval is bound to the action hash, so a retried execution of the same approved action produces the same result.

## 3.11 Failure injection and chaos testing {#sec-chaos}

Failure injection is the practice of deliberately causing failures in a controlled environment to verify that the system handles them correctly. It is the testing counterpart to the failure mode catalog: the catalog lists what can fail, and the injection tests what does fail.

The failure injection targets are:

1. **Tool failure**: Inject a timeout, an error, or a malformed response into a tool call and verify that the control loop handles it correctly.
2. **Memory failure**: Inject a corrupted entry, a stale read, or a write failure into the memory store and verify that the state remains consistent.
3. **State corruption**: Inject an invalid state update and verify that the validation layer rejects it.
4. **Control loop pathology**: Inject an infinite loop condition and verify that the budget governor terminates it.

The aegis-agent repository does not implement chaos testing as a feature, but its design is amenable to it: the EchoProvider can be used as a deterministic fallback during failure injection, the quota ledger can be set to zero to test the budget governor, and the entitlement file can be removed to test the fail-closed behavior. The repository's test suite includes tests for the approval gate, the entitlement check, and the quota enforcement, which are the failure injection points for the system's critical paths.


## 3.12 Testing strategies for foundation-layer reliability {#sec-testing}

Testing the foundation layer is different from testing the model or the prompt. The foundation layer's tests verify that the infrastructure behaves correctly under failure, not that the model produces the right answer. These are structural tests -- they test the system's structure, not its intelligence.

### Unit tests for primitives {#sec-unit-tests}

Each primitive has unit tests that verify its interface contract:

1. **State tests**: Verify that state updates are validated, that invalid updates are rejected, that checkpoint and restore produce identical state, and that concurrent updates are serialized.
2. **Tool tests**: Verify that each tool validates its input, cages its output, logs its invocation, and returns structured errors on failure. Test with valid input, invalid input, out-of-scope input, and failure-injected execution.
3. **Memory tests**: Verify that writes are persisted, that reads return the correct value, that stale reads are detected, and that conflicts are resolved according to the documented policy.
4. **Control tests**: Verify that the budget governor terminates the loop, that the error governor retries transient errors and escalates permanent ones, and that the approval gate blocks unauthorized actions.

### Integration tests for the control loop {#sec-integration-tests}

Integration tests verify that the primitives work together correctly:

1. **Happy path**: The agent receives input, processes it, invokes a tool, and produces output. Verify that the state is consistent, the memory is updated, and the audit trail is written.
2. **Failure path**: A tool fails. Verify that the error is contained, the state is not corrupted, the memory is not poisoned, and the control loop follows the error governor's policy.
3. **Concurrent path**: Two sessions run concurrently. Verify that the state is not corrupted, the memory is consistent, and the audit trail is not interleaved.
4. **Budget exhaustion**: The loop's budget is exhausted. Verify that the loop terminates, the state is checkpointed, and the operator is notified.

### Chaos tests for resilience {#sec-chaos-tests}

Chaos tests inject failures into a running system and verify that the resilience patterns work:

1. **Tool failure injection**: Replace a tool with one that returns errors on every call. Verify that the circuit breaker trips, the fallback is used, and the operator is notified.
2. **Memory failure injection**: Corrupt a memory entry. Verify that the validation layer rejects the corrupted entry and the state is not poisoned.
3. **Network failure injection**: Block network access. Verify that the Echo fallback activates, the system continues operating, and the error is logged.
4. **Budget injection**: Set the budget to zero. Verify that the loop terminates immediately and the system enters the safe mode.

The aegis-agent repository's test suite includes tests for the approval gate (verify that approvals bind to the correct hash), the entitlement check (verify that a missing, expired, mutated, or foreign-tenant entitlement stays Echo-limited), and the quota enforcement (verify that a zero quota prevents cloud LLM calls). These are foundation-layer tests -- they test the boundary, not the model.

TABLE: tab-test-strategy | Testing strategy for the foundation layer
| Test type | What it verifies | Example | Aegis-agent equivalent |
|:----------|:-----------------|:---------|:----------------------|
| Unit | Primitive interface contract | State validation rejects invalid input | Entitlement validation test |
| Integration | Primitive interaction | Tool failure does not corrupt state | Approval gate test |
| Chaos | Resilience under failure | Network failure activates Echo fallback | Quota enforcement test |
| End-to-end | Full session behavior | Happy path from input to output | Propose-approve-execute test |

## 3.13 Failure case studies {#sec-failure-cases}

This section presents additional hypothetical failure case studies, each illustrating a different failure class and its prevention.

**HYPOTHETICAL SCENARIO D: The stale entitlement.** A team deploys an agent with an entitlement file that grants access to the premium tier. The entitlement expires. The agent does not check the expiry on load -- it checks it only at initial deployment. The agent continues operating at the premium tier after expiry, consuming resources that are no longer authorized. The boundary violation: missing freshness check on the entitlement. The fix: check the entitlement on every session start, not just at deployment. The aegis-agent repository implements this check: the entitlement is verified on load, and an expired entitlement keeps the system Echo-limited.

**HYPOTHETICAL SCENARIO E: The cross-tenant entitlement.** A multi-tenant agent system stores entitlements in a shared database. A bug in the tenant isolation logic causes tenant A's entitlement to be loaded for tenant B's session. Tenant B gets premium capabilities that were only granted to tenant A. The boundary violation: insufficient tenant isolation in the entitlement store. The fix: bind the entitlement to the tenant ID and verify the binding on every load. The aegis-agent repository prevents this by making the entitlement tenant-bound: a foreign tenant's entitlement does not apply.

**HYPOTHETICAL SCENARIO F: The unbounded escalation.** An agent system has an error governor that escalates every error to a human. The error rate is high because a tool has a transient failure that is not retried. The human receives an escalation for every failed call -- hundreds per hour. The human starts ignoring the escalations, and a critical error is missed. The boundary violation: the error governor does not distinguish transient from permanent errors. The fix: retry transient errors with backoff, and escalate only permanent errors or retries that exceed the maximum count.

**HYPOTHETICAL SCENARIO G: The silent fallback.** An agent system falls back to a cached response when the LLM is unavailable. The fallback is silent -- the operator is not notified that the response is cached, not fresh. The operator acts on the cached response as if it were current, making a decision based on stale information. The boundary violation: the fallback does not notify the operator. The fix: every fallback produces a notification, not just a log entry. The aegis-agent repository prevents this by showing an honest "Engine offline" banner when the local health probe fails and by showing the Echo-limited phrase when the entitlement is invalid.

CHECKPOINT: For each scenario above, identify the primitive that failed, the failure class from the taxonomy in [[tab-failure-taxonomy]], and the prevention mechanism. Write your answers in a table with four columns: scenario, primitive, failure class, prevention.

KEY: Chapter summary. Foundation-layer failures are the failures that occur below the model and below the prompt: state corruption, tool misuse, memory poisoning, and control loop pathology. Each failure class has a defined prevention mechanism, a containment strategy, and a recovery procedure. The goal is not to prevent all failures -- it is to fail gracefully, contain the damage, and recover through a documented procedure.

# Observability Requirements from Day Zero {#ch-observability}

OBJECTIVES: Define the three pillars of agent observability and name the minimum viable signal for each. || Design a structured log entry schema that captures agent-specific fields beyond standard logging. || Specify a trace and span model that propagates through the control loop, tools, and memory. || Produce an observability checklist that can be applied before the first deployment.

## Why this exists {#sec-obs-why}

Observability is the ability to answer questions about the system from the outside, without needing to modify the system to answer them. In a production agent system, observability is not a feature that is added after launch -- it is a requirement that is designed from day zero. A system that is deployed without observability is a system that cannot be operated, cannot be debugged, and cannot be improved.

The reason observability must be designed from day zero is that the signals must be built into the primitives. A log entry that is added after the fact is a log entry that was not there when the failure occurred. A trace span that is retrofitted is a trace span that does not capture the actual execution path. A metric that is added after the incident is a metric that was not measured during the incident. The cost of adding observability after deployment is not the engineering effort -- it is the incidents that occur before the observability is in place.

Agent systems have observability requirements that go beyond standard service observability. The standard three pillars -- logs, metrics, traces -- apply, but each pillar has agent-specific dimensions: the model call, the tool invocation, the approval gate, the state transition, and the memory access. A logging system that captures "request received, response sent" but does not capture "tool invoked with these arguments, approved by this operator, returned this result" is not observability for an agent system -- it is observability for a web server that happens to host an agent.

## How it is executed {#sec-obs-how}

Observability is executed through five mechanisms:

1. **Structured logging**: Every significant event is logged as a structured record with a timestamp, an event type, a severity, a context, and a correlation ID. Logs are not free-form text -- they are machine-parseable records that can be queried, filtered, and aggregated.
2. **Distributed tracing**: Every execution path is traced as a tree of spans. A span represents a unit of work -- a model call, a tool invocation, a memory access. Spans are linked by parent-child relationships and by a shared trace ID.
3. **Metrics**: Key system properties are measured and reported as time series: request rate, error rate, latency, token cost, approval rate, tool invocation rate. Metrics are aggregated, not individual events.
4. **Audit trail**: Every action with a side effect is recorded in an append-only, tamper-evident audit log. The audit trail is not the same as the log -- the log is for operations, the audit trail is for accountability.
5. **Provenance**: Every output the agent produces carries provenance metadata: what model produced it, what tools were called, what inputs were used, what approvals were granted. Provenance is not metadata that is added later -- it is captured at the point of creation.

The aegis-agent repository implements several of these mechanisms. Every approve or reject writes a feedback row with the actor and timestamp -- this is an audit trail. The status JSON reports duration_ms for the local process window and http_token_cost as an integer that is zero on Echo -- these are metrics. The propose response includes a last_reject_reason field when a prior reject exists -- this is provenance. The signed export includes a SHA-256 prefix -- this is integrity verification of the provenance chain.

## 4.1 The three pillars for agents {#sec-pillars}

The three pillars of observability -- logs, metrics, traces -- are adapted for agent systems with agent-specific dimensions.

### Logs {#sec-logs}

A log entry in an agent system captures an event that occurred at a specific moment. The minimum viable log entry for an agent system includes:

- **Timestamp**: When the event occurred, with timezone.
- **Event type**: What kind of event -- model_call, tool_invocation, approval, state_transition, memory_access, error.
- **Severity**: Informational, warning, error, critical.
- **Correlation ID**: A unique identifier for the session or request that links all related log entries.
- **Agent context**: The agent's state at the time of the event -- what session, what tenant, what action.
- **Event data**: The specifics of the event -- what tool, what input, what output, what error.

The agent-specific fields that go beyond standard logging are the model call details (model name, token count, prompt hash, latency), the tool invocation details (tool name, input hash, output hash, duration), the approval details (action hash, approver, decision, reason), and the state transition details (field name, old value hash, new value hash).

### Metrics {#sec-metrics}

Metrics are aggregated time series that measure system properties over time. The minimum viable metrics for an agent system are:

- **Request rate**: Number of sessions or requests per unit time.
- **Error rate**: Number of errors per unit time, broken down by error type.
- **Latency**: Distribution of session duration and per-action duration.
- **Token cost**: Total tokens consumed per session and per unit time.
- **Approval rate**: Number of approvals and rejections per unit time, with rejection reason distribution.
- **Tool invocation rate**: Number of tool calls per session, broken down by tool.
- **Budget utilization**: Fraction of the budget consumed per session.

### Traces {#sec-traces}

Traces capture the execution path of a single session as a tree of spans. The minimum viable trace for an agent system includes:

- **Session span**: The top-level span for the entire session, with the session ID, tenant ID, start time, and end time.
- **Model call spans**: One span per model call, with the model name, token count, latency, and prompt hash.
- **Tool invocation spans**: One span per tool call, with the tool name, input hash, output hash, duration, and status.
- **Approval spans**: One span per approval gate, with the action hash, approver, decision, and duration.
- **Memory access spans**: One span per memory read or write, with the memory type, key, and operation.

TABLE: tab-pillars | The three pillars of agent observability
| Pillar | What it answers | Minimum viable signal | Agent-specific dimension |
|:-------|:----------------|:---------------------|:-------------------------|
| Logs | What happened? | Structured event records | Model call, tool invocation, approval |
| Metrics | How is the system doing? | Rate, error, latency, cost | Token cost, approval rate, budget |
| Traces | Where did time go? | Span tree per session | Model, tool, approval, memory spans |

## 4.2 Structured logging {#sec-structured-logging}

Structured logging means every log entry is a machine-parseable record, not free-form text. The format is a schema, not a convention. Every field has a name, a type, and a meaning. A log entry that says "tool failed" is not structured; a log entry that says `{"event": "tool_invocation", "tool": "write_file", "status": "error", "error_code": "path_outside_boundary", "duration_ms": 2, "timestamp": "2026-11-16T10:30:00Z"}` is structured.

The structured log entry schema for an agent system has three layers:

1. **Envelope**: Fields that every log entry has -- timestamp, severity, correlation ID, event type. These are the same as any structured logging system.
2. **Agent context**: Fields that identify the agent's state -- session ID, tenant ID, action ID, agent version. These link the log entry to the agent's execution context.
3. **Event payload**: Fields that are specific to the event type -- tool name, input hash, output hash for a tool invocation; model name, token count for a model call; action hash, approver, decision for an approval.

The envelope and agent context are constant across event types; the event payload varies. The schema is defined per event type, and every log entry is validated against its event type schema before it is written. A log entry that does not match its schema is a defect, not a log entry.

The aegis-agent repository logs every approve and reject with the actor and timestamp. This is a structured audit log entry: the event type is "approve" or "reject", the actor is the human operator, and the timestamp is the time of the decision. The log is append-only -- approvals and rejections are recorded, never overwritten. The signed export includes a SHA-256 prefix, providing integrity verification of the export's provenance.

## 4.3 Tracing and span propagation {#sec-tracing}

Tracing links individual events into execution paths. A trace is a tree of spans, where each span represents a unit of work and the parent-child relationships show how work is nested.

In an agent system, the trace tree has the following spans. The **session span** is the root: the entire session, from user input to final response. Under the session span, the **model call span** records each call to the LLM, with a nested **token accounting span** for the token cost. The **tool invocation span** records each tool call, with nested **input validation span**, **execution span**, and **output caging span** for the three stages of tool dispatch. The **approval span** records each approval gate, with a nested **hash computation span** for the SHA-256 computation and a **human interaction span** for the time spent waiting for approval. The **memory access span** records each memory read or write.

The span propagation model uses a trace ID and a span ID. The trace ID is constant for the entire session. Each span has a unique span ID and a parent span ID that links it to its parent in the tree. The trace ID and span ID are propagated through the control loop, the tool registry, and the memory store.

The duration of each span is measured, and the span records the start time, end time, and duration. For the model call span, the span also records the token count and the prompt hash. For the tool invocation span, the span records the tool name, input hash, and output hash. For the approval span, the span records the action hash, the approver, the decision, and the time spent waiting for the human.

EXAMPLE: A session trace for an agent that proposes a file-write action might look like: session span (120s) containing model call span (2s, 450 tokens) containing tool invocation span (0.1s) containing input validation span (0.01s, passed) and execution span (0.08s) and output caging span (0.01s, passed), followed by approval span (115s) containing hash computation span (0.001s) and human interaction span (115s, approved). The trace shows that the bottleneck was the human approval wait, not the model or the tool.

## 4.4 Metrics that matter {#sec-obs-metrics}

Metrics are the quantitative signals that answer "how is the system doing?" They are aggregated, not individual events, and they are reported as time series.

The metrics that matter for a production agent system fall into four categories:

1. **Performance**: Session duration, per-action duration, model call latency, tool call latency. These answer "is the system fast enough?"
2. **Reliability**: Error rate, retry rate, escalation rate, timeout rate. These answer "is the system reliable?"
3. **Cost**: Token cost per session, token cost per unit time, budget utilization. These answer "is the system affordable?"
4. **Human factors**: Approval rate, rejection rate, rejection reason distribution, time-to-approval. These answer "is the human-in-the-loop effective?"

The aegis-agent repository reports two of these metrics in its status JSON: duration_ms for the local process window (performance) and http_token_cost as an integer that is zero on Echo (cost). The token cost is zero on Echo because Echo is the offline default -- no cloud LLM is consumed unless the operator explicitly configures an HTTP adapter. This is an honest metric: it reports the actual cost, not a projected or estimated cost.

TABLE: tab-metrics | Metrics for a production agent system
| Category | Metric | What it answers | Alert threshold |
|:---------|:-------|:-----------------|:----------------|
| Performance | Session duration (p50, p95, p99) | Is the system fast enough? | p95 above SLO |
| Performance | Model call latency (p50, p95) | Is the model responsive? | p95 above 5s |
| Performance | Tool call latency (p50, p95) | Are tools responsive? | p95 above 2s |
| Reliability | Error rate | Is the system reliable? | Above 1% of requests |
| Reliability | Retry rate | Are transient errors common? | Above 10% of requests |
| Reliability | Escalation rate | Are permanent errors common? | Above 5% of requests |
| Cost | Token cost per session | Is each session affordable? | Above budget per session |
| Cost | Budget utilization | Is the system within budget? | Above 80% of budget |
| Human | Approval rate | Are proposals accepted? | Below 50% indicates scope mismatch |
| Human | Time-to-approval | Is the loop responsive? | Above 5 minutes |

## 4.5 Audit trails and provenance {#sec-audit}

An audit trail is an append-only, tamper-evident record of every action with a side effect. It is distinct from the log -- the log is for operations, the audit trail is for accountability. The audit trail answers "who authorized what, when, and what was the effect?"

The minimum viable audit trail entry includes:

- **Action ID**: A unique identifier for the action.
- **Action hash**: A SHA-256 digest of the action payload, binding the audit entry to the exact action that was executed.
- **Actor**: The human who authorized the action.
- **Decision**: Approved or rejected, with a reason code if rejected.
- **Timestamp**: When the decision was made.
- **Effect**: What the action did -- what tool was called, what was written, what was the result.

The audit trail is append-only: entries are never modified or deleted. It is tamper-evident: each entry includes a hash of the previous entry, forming a chain that makes silent modification detectable. The chain is not a blockchain -- it is a simple linked hash that proves the sequence has not been altered.

Provenance is the metadata that traces an output back to its inputs. Every output the agent produces -- a response, a file, a work product -- carries provenance metadata: what model produced it, what tools were called, what inputs were used, what approvals were granted, what was the hash of the action payload. Provenance is not metadata that is added later -- it is captured at the point of creation and bound to the output.

The aegis-agent repository implements provenance through its signed export mechanism. When the operator clicks the export button, the system produces a local markdown file with a SHA-256 prefix. The export includes the file path and the hash, so the operator can verify that the file they are reading is the exact file the system produced. The approval records the actor and timestamp, providing the audit trail. The propose response includes a last_reject_reason field, providing provenance for the current proposal by referencing the prior rejection.

## 4.6 Dashboards and alerting {#sec-dashboards}

Dashboards and alerts turn observability data into operational signal. A dashboard is a visual representation of the system's state; an alert is a notification that a metric has crossed a threshold.

The minimum viable dashboard for a production agent system has four panels:

1. **Session overview**: Active sessions, session duration trend, error rate. This panel answers "is the system healthy right now?"
2. **Cost tracker**: Token cost per session, cumulative cost, budget utilization. This panel answers "are we within budget?"
3. **Approval metrics**: Approval rate, rejection reason distribution, time-to-approval. This panel answers "is the human-in-the-loop working?"
4. **Tool health**: Tool invocation rate, tool error rate, tool latency. This panel answers "are the tools working?"

The alert rules are:

- **Error rate alert**: Error rate exceeds 1% of requests for 5 minutes.
- **Budget alert**: Budget utilization exceeds 80%.
- **Approval time alert**: Time-to-approval exceeds 5 minutes for any action.
- **Tool failure alert**: Any tool has an error rate exceeding 5%.
- **Cost spike alert**: Token cost per session exceeds 2x the rolling average.

The aegis-agent repository provides a simplified version of this: the operator page shows the local tier and expiry, or the Echo-limited phrase when the entitlement is missing, expired, mutated, or bound to another tenant. The engine offline banner shows when the local health probe fails. These are not dashboards in the traditional sense -- they are the minimum viable observability for a local-first system: the operator can see the tier, the engine status, and the export status without a separate dashboard application.

## 4.7 Observability checklist {#sec-obs-checklist}

- [ ] Every significant event is logged as a structured record with timestamp, event type, severity, and correlation ID.
- [ ] Log entries include agent context: session ID, tenant ID, action ID.
- [ ] Model calls are logged with model name, token count, prompt hash, and latency.
- [ ] Tool invocations are logged with tool name, input hash, output hash, duration, and status.
- [ ] Approvals are logged with action hash, approver, decision, and reason.
- [ ] A trace tree is propagated through the control loop, tool registry, and memory store.
- [ ] Each span records start time, end time, duration, and span-specific metadata.
- [ ] Metrics are reported for performance, reliability, cost, and human factors.
- [ ] An audit trail records every action with a side effect, append-only and tamper-evident.
- [ ] Every output carries provenance metadata: model, tools, inputs, approvals, action hash.
- [ ] A dashboard shows session overview, cost tracker, approval metrics, and tool health.
- [ ] Alert rules are defined for error rate, budget, approval time, tool failure, and cost spike.

## 4.8 Protocol: observability setup {#sec-obs-protocol}

The observability setup protocol is executed before the first deployment. It defines the signals, the storage, and the alerting.

1. **Define signals**: For each event type, define the log schema. For each metric, define the aggregation. For each trace, define the span tree. Write the schemas as documents, not as code comments.
2. **Implement logging**: Add structured logging to every event source: the control loop, the tool registry, the memory store, the approval gate. Validate every log entry against its schema.
3. **Implement tracing**: Add span propagation to the control loop. Each span has a trace ID, a span ID, and a parent span ID. Propagate the IDs through tool invocations and memory accesses.
4. **Implement metrics**: Add metric collection for the four categories: performance, reliability, cost, human factors. Report metrics as time series with a defined aggregation interval.
5. **Implement audit trail**: Add an append-only audit log for every action with a side effect. Link each entry to the previous entry with a hash chain.
6. **Implement provenance**: Add provenance metadata to every output. Bind the provenance to the output at the point of creation.
7. **Deploy dashboards and alerts**: Create the four-panel dashboard and the five alert rules. Verify that the alerts fire on threshold crossing, not on absence of signal.
8. **Verify**: Before the first deployment, verify that every event type produces a log entry, every session produces a trace, every metric is reported, and every action produces an audit trail entry. A missing signal is a defect.


## 4.9 Log analysis and debugging {#sec-log-analysis}

Logs are only valuable if they can be analyzed. A log that is written but never read is storage cost without operational value. Log analysis is the practice of turning log entries into diagnostic signal.

The log analysis workflow has three steps:

1. **Filter**: Narrow the log entries to the relevant time range, the relevant session, or the relevant error type. Without filtering, the log is noise; with filtering, the log is signal.
2. **Correlate**: Link log entries across event types using the correlation ID. A tool invocation log entry is correlated with the model call that preceded it and the approval that followed it. Correlation turns individual events into an execution path.
3. **Diagnose**: Identify the root cause from the correlated events. The diagnosis is not "the tool failed" but "the tool failed because the input was outside the schema, which was caused by the model producing an invalid tool argument, which was caused by the prompt not constraining the model's output."

The structured log format is what makes analysis possible. A free-form text log cannot be filtered by event type or correlated by ID; a structured log can. The investment in structured logging pays off at debug time, not at write time.

EXAMPLE: A debug session for a failed action might start with the error log entry: `{"event": "tool_invocation", "tool": "write_file", "status": "error", "error_code": "path_outside_boundary"}`. Filtering by the correlation ID produces all log entries for the same session: the model call, the tool invocation, the approval, and the error. Correlating them shows that the model produced a path argument that resolved outside the data directory, the approval gate approved the action (because the hash was correct), and the output caging rejected the write. The root cause is that the model's output was not constrained to paths within the data directory -- a prompt engineering issue, not an infrastructure issue.

## 4.10 SLO and SLI definition {#sec-slo}

A Service Level Objective (SLO) is a target for the system's reliability, and a Service Level Indicator (SLI) is a measurement of the system's reliability. SLOs and SLIs turn observability into accountability: they define what "good enough" means and measure whether the system achieves it.

The SLIs for a production agent system are:

1. **Availability**: The fraction of sessions that complete without a critical error. SLO: 99.9% (no more than 1 critical error per 1000 sessions).
2. **Latency**: The session duration at the 95th percentile. SLO: 95% of sessions complete within 30 seconds.
3. **Correctness**: The fraction of actions that produce the intended result without a rollback. SLO: 99% (no more than 1 rollback per 100 actions).
4. **Cost efficiency**: The token cost per session at the 95th percentile. SLO: 95% of sessions cost less than the per-session budget.
5. **Approval responsiveness**: The time from proposal to approval at the 95th percentile. SLO: 95% of approvals complete within 5 minutes.

The SLOs are not aspirational -- they are measured and reported. If an SLO is violated, the violation is an incident, and the incident response protocol is triggered. The SLOs are reviewed quarterly and adjusted based on observed performance and user expectations.

TABLE: tab-slo | SLOs and SLIs for a production agent system
| SLI | Measurement | SLO | Alert |
|:----|:------------|:----|:------|
| Availability | Critical errors per session | 99.9% | Below 99.5% |
| Latency | Session duration p95 | 30 seconds | Above 60 seconds |
| Correctness | Rollbacks per action | 99% | Below 95% |
| Cost efficiency | Token cost per session p95 | Per-session budget | Above 2x budget |
| Approval responsiveness | Time to approval p95 | 5 minutes | Above 15 minutes |

## 4.11 Observability anti-patterns {#sec-obs-anti}

Observability anti-patterns are practices that undermine the system's observability. They are common, they are costly, and they are avoidable.

1. **Free-form text logs**: Logging strings without structure means the logs cannot be filtered, correlated, or analyzed programmatically. Every log entry should be a structured record with named fields.
2. **Missing correlation IDs**: Logging without a correlation ID means events from the same session cannot be linked. Every log entry should carry the session ID and, where applicable, the action ID.
3. **Metrics without labels**: Reporting a single "error_rate" metric without labels (error type, tool name, session ID) means the metric cannot be drilled down. Every metric should have labels that allow aggregation and disaggregation.
4. **Alerts on absence of signal**: Alerting when a metric stops being reported is fragile -- the alert fires because the metric is missing, not because the system is failing. Alerts should fire on threshold crossing, not on absence of signal.
5. **Audit trail without tamper-evidence**: An audit trail that can be modified silently is not an audit trail -- it is a log that someone can alter. The audit trail should be append-only with a hash chain that makes modification detectable.
6. **Provenance without verification**: Provenance metadata that is not verified is metadata that can be forged. The provenance should include a hash that can be verified against the output, like the aegis-agent repository's signed export with its SHA-256 prefix.
7. **Observability as an afterthought**: Adding observability after deployment means the first incidents occur without signal. Observability is designed from day zero, not added when the first incident happens.

The aegis-agent repository avoids several of these anti-patterns: the approval log is append-only with actor and timestamp (not tamper-evident with a hash chain, but append-only in SQLite which provides some tamper resistance); the status JSON reports duration_ms and http_token_cost as structured fields (not free-form text); the signed export includes a SHA-256 prefix (provenance with verification). The repository's observability is minimal but structured -- it is not a full observability stack, but it is not free-form text either.

## 4.12 Observability for local-first systems {#sec-obs-local}

Observability for a local-first system like aegis-agent has different requirements than observability for a cloud system. A local-first system does not have a centralized logging service, a metrics backend, or a distributed tracing infrastructure. The observability signals are local, and the analysis is manual or semi-automated.

The local-first observability stack is:

1. **Local structured logs**: Log entries are written to a local file or a local SQLite table. The log is structured (JSON or similar) and can be queried with standard tools (jq, sqlite3, grep). The log is retained for a defined period and then rotated.
2. **Local metrics**: Metrics are computed from the logs and displayed on the operator page. The aegis-agent repository displays the local tier and expiry, the engine status (online/offline), and the export status. These are not time-series metrics -- they are current-state metrics that tell the operator what the system is doing right now.
3. **Local audit trail**: The audit trail is a local file or table that records every action with a side effect. The aegis-agent repository logs every approve and reject with the actor and timestamp, and the signed export includes a SHA-256 prefix.
4. **Local provenance**: Every output carries provenance metadata that is stored alongside the output. The aegis-agent repository's signed export includes the file path and the SHA-256, so the operator can verify that the file they are reading is the exact file the system produced.

The local-first observability stack is not a substitute for a cloud observability stack -- it is a different stack for a different deployment model. The principle is the same: observe from day zero, with structured signals, and make every action visible. The implementation is different: local files and local displays instead of centralized services and dashboards.


## 4.13 Cost management and budget enforcement {#sec-cost-mgmt}

Cost management is the practice of controlling the financial cost of operating an agent system. In an LLM-based agent, the primary cost driver is token consumption -- the number of tokens processed by the model on each call. Cost management is not optional in a production system; without it, a bug or a runaway loop can produce unbounded cost.

The cost management design has three layers:

1. **Per-call cost tracking**: Every model call records the token count and the computed cost. The cost is tracked per session and aggregated per time period. The aegis-agent repository reports http_token_cost as an integer in the status JSON, with zero on Echo (no cloud LLM consumed).

2. **Per-session budget**: Each session has a token budget. When the cumulative token cost exceeds the budget, the loop terminates. The budget prevents a single session from consuming unbounded resources. The budget is set based on the expected session complexity: a simple session may have a budget of 1,000 tokens, while a complex session may have 50,000.

3. **System-level quota**: The system has a monthly quota that limits the total token consumption across all sessions. When the quota is exhausted, the system enters a degraded mode (or stops accepting new sessions). The aegis-agent repository implements this through its quota ledger: the local quota.json tracks a monthly allowance, and when the remaining allowance is zero, the system stays on Echo.

The cost management enforcement is fail-closed: when the budget or quota is exceeded, the system does not continue and bill the excess -- it stops or degrades. The aegis-agent repository's design is explicit about this: the quota ledger prevents cloud LLM calls when the allowance is zero, and the system stays on Echo (zero token cost) rather than exceeding the budget.

TABLE: tab-cost-layers | Cost management layers
| Layer | Scope | Enforcement | Aegis-agent |
|:------|:------|:------------|:------------|
| Per-call | Individual model call | Token count recorded | http_token_cost in status JSON |
| Per-session | Single session | Session budget terminates loop | Quota check per session |
| System-level | All sessions | Monthly quota degrades system | Quota ledger (monthly allowance) |

## 4.14 Alerting and on-call {#sec-alerting}

Alerting is the practice of notifying a human when the system requires attention. An alert is a signal that something is wrong, and the on-call engineer is the human who responds. Alerting is not the same as logging -- a log entry is recorded, an alert is delivered.

The alerting design answers four questions:

1. **What to alert on**: Which metrics or conditions trigger an alert. The alert conditions should be specific, actionable, and threshold-based. "Error rate above 1% for 5 minutes" is a good alert; "something seems wrong" is not.

2. **Who to alert**: Which human receives the alert. The on-call rotation defines who is responsible at each time. The alert should go to one person (the on-call), not to a group (where nobody takes responsibility).

3. **How to alert**: The delivery mechanism -- email, SMS, chat, phone. The mechanism should be reliable (the alert is delivered), urgent (the alert is noticed), and redundant (if one mechanism fails, another works).

4. **When to escalate**: When the alert is not acknowledged within a defined time, it escalates to the next person in the chain. The escalation prevents alerts from being missed when the on-call is unavailable.

The aegis-agent repository does not implement a full alerting system -- it is a local-first system where the operator is always present. But the principles apply: the "Engine offline" banner is a form of alerting (the operator is notified when the engine is down), and the Echo-limited phrase is a form of degradation notification (the operator is told when the system is in degraded mode).

For a cloud-deployed agent system, the alerting stack should include:

- **Error rate alert**: Error rate exceeds 1% for 5 minutes. Response: investigate the error log.
- **Budget alert**: Budget utilization exceeds 80%. Response: review the cost report and adjust the budget or the usage.
- **Latency alert**: p95 latency exceeds the SLO. Response: investigate the trace for the slow session.
- **Approval alert**: Time-to-approval exceeds 15 minutes. Response: check if the human is available or if the approval queue is stuck.
- **Tool failure alert**: Any tool has an error rate exceeding 5%. Response: check the tool's health and the circuit breaker status.

## 4.15 The observability maturity model {#sec-obs-maturity}

The observability maturity model describes the stages of observability from none to full. A system progresses through the stages as it matures, and each stage provides more signal than the previous one.

1. **Stage 0: No observability**: The system produces no structured signal. Debugging is done by reproducing the issue locally. This is the stage of a prototype or a hackathon project, not a production system.
2. **Stage 1: Free-form logs**: The system produces free-form text logs. Some signal is available, but it cannot be filtered or correlated programmatically. This is better than nothing but insufficient for production.
3. **Stage 2: Structured logs**: The system produces structured log entries with timestamps, event types, and correlation IDs. Signal can be filtered, correlated, and analyzed. This is the minimum viable observability for a production system.
4. **Stage 3: Logs and metrics**: The system produces structured logs and time-series metrics. The metrics provide aggregate signal (rate, error, latency) that can be alerted on. This is the standard observability for a production service.
5. **Stage 4: Logs, metrics, and traces**: The system produces structured logs, metrics, and distributed traces. The traces provide execution path signal that links individual events into a path. This is the full observability stack.
6. **Stage 5: Logs, metrics, traces, and audit**: The system produces all four pillars, including a tamper-evident audit trail and provenance metadata. This is the observability for a system that requires accountability, not just operations.

The aegis-agent repository is at Stage 2-3: it produces structured logs (approve/reject with actor and timestamp) and some metrics (duration_ms, http_token_cost), but it does not have a full metrics backend or distributed tracing. This is appropriate for a local-first, single-tenant system where the operator is the sole user and the system is simple enough to debug from structured logs. A cloud, multi-tenant system should aim for Stage 5.

TABLE: tab-obs-maturity | Observability maturity model
| Stage | Signals | Suitable for | Aegis-agent |
|:------|:--------|:--------------|:------------|
| 0 | None | Hackathon | No |
| 1 | Free-form logs | Prototype | No |
| 2 | Structured logs | Minimum viable production | Yes (Stage 2) |
| 3 | Logs + metrics | Standard production | Partially (Stage 2-3) |
| 4 | Logs + metrics + traces | Complex production | No |
| 5 | Full stack + audit | Regulated production | No (not needed for local-first) |


## 4.16 Foundation-layer metrics and measurement {#sec-foundation-metrics}

The metrics in this chapter apply to the foundation layer, not to the model or the prompt. Foundation-layer metrics measure the infrastructure's health, not the agent's intelligence.

### Infrastructure health metrics {#sec-infra-metrics}

The infrastructure health metrics answer "is the foundation reliable?" They are measured at the primitive level, not the session level:

1. **State access latency**: The time to read or write a state field. Measured per operation. Alert if the p95 exceeds 10ms for a local state or 50ms for a remote state.
2. **Tool invocation latency**: The time from tool dispatch to tool return. Measured per tool invocation. Alert if the p95 exceeds 1s for a local tool or 5s for a remote API call.
3. **Memory read latency**: The time to read from the memory store. Measured per read. Alert if the p95 exceeds 10ms for a local store or 50ms for a remote store.
4. **Memory write latency**: The time to write to the memory store. Measured per write. Alert if the p95 exceeds 10ms for a local store or 50ms for a remote store.
5. **Control loop overhead**: The time spent in the control loop's decision and observation phases, excluding tool execution. Measured per iteration. Alert if the p95 exceeds 100ms.
6. **Approval gate latency**: The time from proposal to decision. Measured per approval. Alert if the p95 exceeds the configured approval SLO (default 5 minutes).

7. **Audit trail integrity**: The fraction of audit entries that pass a hash chain verification. Measured daily. Alert if the integrity drops below 100%.

These metrics are not optional -- they are the minimum signal that the foundation layer must produce. A system that does not measure these metrics is a system that cannot diagnose foundation-layer failures. The metrics should be collected by the observability stack and reported on the dashboard alongside the session-level metrics.

### Measuring the metrics {#sec-measuring-metrics}

The metrics are measured at the point of action: the tool invocation, the memory read, the state update. The measurement is done by the primitive, not by the control loop, so the measurement overhead does not affect the loop's performance budget. The measurement is logged as a structured event with the latency, the operation type, and the timestamp.

The aegis-agent repository reports two of these metrics: duration_ms (the local process window latency, which is a form of state access and tool invocation latency) and http_token_cost (the token cost, which is a cost metric, not a latency metric). The repository's metrics are minimal but structured -- they report what they measure, and they do not report what they do not measure.

TABLE: tab-foundation-metrics | Foundation-layer health metrics
| Metric | What it measures | Alert threshold | Aegis-agent reporting |
|:-------|:----------------|:-----------------|:--------------------|
| State access latency | Time to read/write state | p95 above 10ms local | Partially (duration_ms) |
| Tool invocation latency | Time for tool to return | p95 above 1s local | No |
| Memory read latency | Time for memory read | p95 above 10ms local | No |
| Memory write latency | Time for memory write | p95 above 10ms local | No |
| Control loop overhead | Decision + observation time | p95 above 100ms | No |
| Approval gate latency | Proposal to decision | p95 above 5 min | No |
| Audit trail integrity | Hash chain verification | Below 100% | No |

A system that reports all seven metrics has full foundation-layer observability. A system that reports only some has partial observability. a system that reports none has no foundation-layer observability and is operating blind at the infrastructure level, regardless of how good its session-level observability is.

KEY: Chapter summary. Observability is the ability to answer questions about the system from the outside. In a production agent system, it is designed from day zero, not added after launch. The three pillars -- logs, metrics, traces -- are augmented with audit trails and provenance, each adapted with agent-specific dimensions: model calls, tool invocations, approval gates, and state transitions. A system without observability cannot be operated, debugged, or improved.

# Decision Frameworks for Early Architecture Choices {#ch-decisions}

OBJECTIVES: Name the seven architecture decisions that shape every downstream choice in an agent system. || Apply a decision framework to each choice that lists the options, the trade-offs, the criteria, and the recommended default. || Produce an architecture decision record for a hypothetical agent system that documents each decision with its rationale and its reversal cost. || Identify which decisions are reversible and which are not, and explain why the distinction matters.

## Why this exists {#sec-decisions-why}

Architecture decisions made early in the life of an agent system have outsized consequences. The state model chosen in week one determines the consistency guarantees available in month six. The deployment topology chosen at prototype time determines the threat surface at production time. The approval model chosen at demo time determines the operational model at scale. These decisions are not easily reversed -- each reversal requires refactoring the primitives, re-testing the failure modes, and re-establishing the observability.

The goal of this chapter is not to prescribe a single architecture. It is to provide a decision framework for each major choice: what the options are, what the trade-offs are, what the criteria are, and what the recommended default is for a system that has not yet accumulated the constraints that would justify a non-default choice. The framework is designed to be used at the start of a project, before the first commit, so that the decisions are made deliberately rather than by accident.

A decision that is made by accident is a decision that cannot be reasoned about. A decision that is made deliberately is a decision that can be reviewed, reversed, and improved. The difference is not the outcome -- the same architecture can be reached by accident or by design -- but the ability to explain why it was chosen and what would need to change to justify a different choice.

## How it is executed {#sec-decisions-how}

Each architecture decision is executed as an Architecture Decision Record (ADR). An ADR is a short document, not a dissertation, that records:

1. **The decision**: What was decided, in one sentence.
2. **The context**: What constraints led to this decision being necessary.
3. **The options**: What alternatives were considered.
4. **The trade-offs**: What each option costs and provides.
5. **The rationale**: Why the chosen option was selected over the alternatives.
6. **The reversal cost**: What it would take to change this decision later.
7. **The status**: Proposed, accepted, superseded, or deprecated.

The ADR is written before the decision is implemented, not after. It is reviewed by at least one engineer who did not write it. It is stored in the repository, not in a wiki, so that it versions with the code. When a decision is superseded, the old ADR is not deleted -- it is marked "superseded by ADR-N" so that the history of decisions is traceable.

## 5.1 Build vs. buy vs. compose {#sec-build-buy}

The first decision is whether to build the agent system from scratch, buy an off-the-shelf platform, or compose it from existing libraries and services. Each option has different cost, risk, and capability profiles.

**Build** means implementing the primitives -- state, tools, memory, control -- from the ground up. The advantage is full control over the design, the ability to optimize for the specific use case, and no dependency on a third party. The disadvantage is the engineering cost, the time to production, and the risk of reinventing what a library already provides.

**Buy** means adopting an off-the-shelf agent platform that provides the primitives as a managed service. The advantage is speed to production, reduced engineering cost, and a vendor that handles the infrastructure. The disadvantage is vendor lock-in, limited customization, and a trust boundary that extends to the vendor.

**Compose** means assembling the system from existing libraries -- an LLM client, a tool framework, a memory store, an observability stack -- and writing the glue code that connects them. The advantage is speed without lock-in, the ability to swap components, and the reuse of tested libraries. The disadvantage is the integration cost and the risk of inconsistent abstractions across libraries.

The aegis-agent repository is an example of the compose approach: it uses FastAPI for the server, SQLite for persistence, and an EchoProvider for the LLM interface, but it implements its own control loop, approval gate, and tool registry because those are the parts that encode the system's specific trust model. The decision to compose rather than build or buy is documented in the repository's design: the primitives that encode trust boundaries are custom-built, and the primitives that are commodity infrastructure are composed from existing libraries.

TABLE: tab-build-buy | Build vs. buy vs. compose
| Approach | Time to production | Customization | Vendor lock-in | Best for |
|:---------|:------------------|:-------------|:----------------|:---------|
| Build | Longest | Full | None | Systems with novel trust models |
| Buy | Shortest | Limited | High | Standard use cases with no novel trust |
| Compose | Medium | High | Low | Systems with standard infrastructure but custom trust |

## 5.2 Stateful vs. stateless design {#sec-stateful}

The second decision is whether the agent system is stateful or stateless. A stateful system maintains state across requests; a stateless system does not, and reconstructs state from the input or from an external store on every request.

**Stateful** means the agent maintains its state in memory or in a local store across the session. The advantage is lower latency (no need to reload state), simpler code (state is just there), and the ability to maintain context that is expensive to reconstruct. The disadvantage is the complexity of state management: checkpointing, recovery, consistency, and the risk of state corruption.

**Stateless** means the agent reconstructs its state from an external store on every request. The advantage is simplicity (no state to corrupt), scalability (any instance can serve any request), and reliability (a crashed instance does not lose state). The disadvantage is higher latency (state must be loaded), the cost of the external store, and the complexity of designing stateless equivalents of stateful operations.

For agent systems, the decision is rarely binary. Most systems are stateful at the session level (the agent maintains context within a session) and stateless at the instance level (any instance can serve any session by loading the session state from a store). The decision is about where the state lives: in the agent's memory, in a local store, or in a remote store.

The aegis-agent repository is stateful at the session level: the tenant profile is loaded from SQLite at the start of each session and maintained in memory for the session's duration. It is stateless at the instance level: the agent process can be restarted, and the next session loads the profile from SQLite. The state lives in a local store, not in the agent's memory, which means a crash does not lose the profile -- it loses only the current session's ephemeral context.

## 5.3 Synchronous vs. asynchronous execution {#sec-sync-async}

The third decision is whether the agent's control loop is synchronous or asynchronous. A synchronous loop blocks on each action until it completes; an asynchronous loop dispatches actions and handles their results via callbacks or futures.

**Synchronous** means the control loop calls a tool, waits for the result, and then proceeds to the next step. The advantage is simplicity: the code is linear, the state is predictable, and debugging is straightforward. The disadvantage is that the loop is blocked during tool execution, which can be slow if the tool makes a network call or a long-running computation.

**Asynchronous** means the control loop dispatches a tool call and proceeds to other work, handling the result when it arrives. The advantage is throughput: the loop can handle multiple actions concurrently. The disadvantage is complexity: the state must be thread-safe or task-safe, the error handling must deal with concurrent failures, and the debugging must trace concurrent execution paths.

For most agent systems, the synchronous model is the right default. The human approval gate is inherently synchronous -- the loop waits for the human, and nothing else proceeds until the human responds. Adding asynchronicity to a system that is fundamentally synchronous (because of the approval gate) adds complexity without proportional benefit.

The aegis-agent repository uses a synchronous model: the propose-approve-execute loop is sequential. The specialist proposes, the operator approves or rejects, and the action executes. There is no concurrency because the human approval gate is the bottleneck, and adding asynchronicity would not improve throughput -- it would only complicate the state model.

## 5.4 Local vs. cloud execution {#sec-local-cloud}

The fourth decision is where the agent executes: on a local machine, in a cloud container, or in a hybrid configuration. This decision determines the threat surface, the operational dependencies, and the cost model.

**Local execution** means the agent runs on the operator's machine. The advantage is the strongest trust boundary: the agent's state, memory, and tools operate on a machine the operator controls, and there is no network exposure. The disadvantage is limited scalability (one machine), limited availability (the machine must be running), and the operational burden on the operator (they must maintain the machine).

**Cloud execution** means the agent runs in a cloud container. The advantage is scalability, availability, and managed infrastructure. The disadvantage is a larger threat surface (network exposure, shared infrastructure, provider access), higher cost, and the operational dependency on the cloud provider.

**Hybrid execution** means the agent runs locally but uses cloud services for specific capabilities -- for example, a cloud LLM for inference, with local state and tools. The advantage is the combination of local trust boundaries for state and memory with cloud capabilities for the model. The disadvantage is the complexity of managing the boundary between local and cloud.

The aegis-agent repository is local-first by design. The EchoProvider is the offline default -- no cloud LLM is consumed unless the operator explicitly configures an HTTP adapter. The data directory is local. The approval gate is a local human interaction. The optional HTTP adapter is labeled and env-gated; when the key or base URL is missing, the system falls back to Echo. This is the hybrid model with a strong local-first bias: the cloud is optional, and the system is fully functional without it.

TABLE: tab-local-cloud | Local vs. cloud execution
| Property | Local | Cloud | Hybrid |
|:---------|:------|:------|:-------|
| Trust boundary | Strongest | Weakest | Mixed |
| Scalability | One machine | Elastic | Local scale, cloud capability |
| Availability | Machine uptime | Provider SLA | Mixed |
| Cost | Hardware | Per-request | Mixed |
| Network exposure | None (isolated) | Full | Local state, cloud model |
| Operational burden | Operator | Provider | Both |

## 5.5 Human-in-the-loop placement {#sec-hitl}

The fifth decision is where the human-in-the-loop gate is placed in the control loop. The placement determines the trade-off between autonomy and safety.

**Before every action**: The human approves every action before it executes. Maximum safety, minimum autonomy. The human is the bottleneck, and the agent cannot act without explicit permission for each action. This is the model in the aegis-agent repository: specialists propose, the operator approves, and nothing executes without approval.

**Before actions with side effects**: The human approves only actions that have side effects -- writes, API calls, external effects. Read-only actions proceed without approval. This is a common compromise: the agent can gather information autonomously but cannot affect the world without permission.

**Before actions above a risk threshold**: The human approves only actions that exceed a defined risk threshold. The agent classifies its own actions by risk and escalates only the high-risk ones. This model requires a risk classifier that is more reliable than the agent itself, which is a circular dependency -- the agent is the system whose risk we are trying to assess.

**After the fact (audit-only)**: The agent executes autonomously and the human reviews the audit trail after the fact. Maximum autonomy, minimum safety. This model is appropriate only for systems where the cost of an erroneous action is low and reversible. It is not appropriate for systems where actions have irreversible consequences.

The aegis-agent repository places the gate before every action. This is the safest placement and the slowest. The trade-off is deliberate: the system is designed for a single senior operator who reviews every proposed action, and the cost of a wrong action is considered higher than the cost of waiting for approval. The propose confidence score (a 0-100 integer on each propose card) and the conflict detection (a receipt-backed why line and a conflict tag when a new ask collides with a prior action) are designed to make the human's review faster, not to replace it.

## 5.6 Security model decisions {#sec-security}

The sixth decision is the security model: how the agent authenticates, authorizes, and encrypts. This decision determines the attack surface and the compliance posture.

1. **Authentication**: How does the system verify the identity of the operator? Local systems can rely on the operating system's user identity; cloud systems need a dedicated authentication mechanism. The aegis-agent repository uses local execution on 127.0.0.1, so the operator's OS identity is the authentication.
2. **Authorization**: How does the system decide what the agent is allowed to do? The tool registry's scope enforcement is the authorization mechanism. The entitlement file controls the active tier, and the quota ledger tracks the monthly allowance.
3. **Encryption**: How does the system protect data at rest and in transit? Local systems need at-rest encryption for sensitive data; cloud systems need both at-rest and in-transit. The aegis-agent repository uses local SQLite, which inherits the OS's file-system encryption if the operator enables it.
4. **Secrets management**: Where do API keys, credentials, and other secrets live? The aegis-agent repository's policy is explicit: keys live in the environment or the local data directory, never in the git tree. The HTTP adapter is labeled, and a missing key or missing base URL stays Echo.
5. **Tenant isolation**: In a multi-tenant system, how are tenants isolated? The aegis-agent repository is single-tenant, so this is not applicable. The entitlement file is tenant-bound, so a foreign tenant's entitlement does not apply.

TABLE: tab-security-decisions | Security model decisions
| Decision | Options | Recommended default | Aegis-agent choice |
|:---------|:--------|:-------------------|:-------------------|
| Authentication | OS identity, password, token | OS identity for local | OS identity (127.0.0.1) |
| Authorization | Tool registry scope | Scope-enforced tool registry | Tool registry with output caging |
| Encryption at rest | OS-level, application-level | OS-level for local | OS-level (SQLite on local disk) |
| Secrets management | Env vars, vault, config file | Env vars or local data dir | Env vars or AEGIS_DATA_DIR |
| Tenant isolation | Process, namespace, database | Process isolation (single-tenant) | Single-tenant, tenant-bound entitlement |

## 5.7 Architecture decision records {#sec-adr}

An Architecture Decision Record (ADR) is a short document that records a decision, its context, its alternatives, and its rationale. The ADR format was popularized by Michael Nygard and is widely used in software engineering. The format is intentionally lightweight: a few paragraphs per decision, not a dissertation.

The ADR template for an agent system:

~~~text
ADR-N: Title
Date: YYYY-MM-DD
Status: Proposed | Accepted | Superseded | Deprecated

Context:
What is the issue that requires a decision?

Decision:
What is the decision that was made?

Alternatives considered:
What other options were evaluated?

Rationale:
Why was this decision chosen over the alternatives?

Consequences:
What does this decision enable and what does it constrain?

Reversal cost:
What would it take to reverse this decision?
~~~

The ADR is stored in the repository, typically under a `docs/adr/` directory, and is version-controlled with the code. When a decision is superseded, the old ADR is not deleted -- it is marked as superseded with a link to the new ADR that replaces it. This preserves the history of decisions and allows future engineers to understand why a decision was made and what would need to change to justify reversing it.

## 5.8 Decision framework checklist {#sec-decisions-checklist}

- [ ] The build-vs-buy-vs-compose decision is documented in an ADR.
- [ ] The stateful-vs-stateless decision is documented in an ADR.
- [ ] The synchronous-vs-asynchronous decision is documented in an ADR.
- [ ] The local-vs-cloud decision is documented in an ADR.
- [ ] The human-in-the-loop placement is documented in an ADR.
- [ ] The security model decisions are documented in ADRs.
- [ ] Each ADR records the decision, context, alternatives, rationale, consequences, and reversal cost.
- [ ] Each ADR has a status: proposed, accepted, superseded, or deprecated.
- [ ] Superseded ADRs are retained with a link to the replacing ADR.
- [ ] The decisions are reviewed by at least one engineer who did not write the ADR.


## 5.9 Technology selection criteria {#sec-tech-selection}

Technology selection is the process of choosing the specific libraries, frameworks, and services that implement the primitives. The selection criteria are the factors that should be evaluated when comparing alternatives.

1. **Trust model alignment**: Does the technology's trust model align with the system's trust model? A library that assumes all inputs are trusted is not suitable for a system that processes untrusted input. A service that requires network access is not suitable for a local-first system.
2. **Failure behavior**: How does the technology fail? Does it fail with a structured error or an exception? Does it retry internally or does it return errors to the caller? The failure behavior should be compatible with the system's error model.
3. **Observability support**: Does the technology support structured logging, tracing, and metrics? Can it be instrumented without modifying its source code? A library that cannot be instrumented is a library that cannot be observed.
4. **Dependency footprint**: What does the technology depend on? A library that pulls in 50 transitive dependencies has a larger attack surface and a higher maintenance burden than a library with 5. The dependency footprint should be proportionate to the functionality.
5. **Maintenance posture**: Is the technology actively maintained? When was the last release? Are there open security issues? A library that is not maintained is a library that will eventually become a liability.
6. **License compatibility**: Is the technology's license compatible with the system's license? A library under a copyleft license may not be compatible with a proprietary system. The license should be checked before adoption, not after.
7. **Operational cost**: What does it cost to operate the technology? A free library that requires significant configuration and tuning may be more expensive than a paid service that works out of the box. The cost should include engineering time, not just licensing fees.

The aegis-agent repository's technology selections are documented in its design: FastAPI for the server (trusted, actively maintained, observable), SQLite for persistence (local, no network dependency, strong consistency), and an EchoProvider for the LLM interface (offline, no dependency). Each selection is justified by the criteria above: FastAPI aligns with the local-first trust model, SQLite provides local persistence without a network dependency, and EchoProvider eliminates the LLM dependency.

TABLE: tab-tech-criteria | Technology selection criteria
| Criterion | What to evaluate | Red flag |
|:----------|:-----------------|:---------|
| Trust model alignment | Does the library trust its inputs? | Library assumes trusted input |
| Failure behavior | Structured errors or exceptions? | Unhandled exceptions |
| Observability support | Can it be instrumented? | No logging or tracing hooks |
| Dependency footprint | How many transitive dependencies? | 50+ transitive dependencies |
| Maintenance posture | Last release, open issues | No releases in 2+ years |
| License compatibility | License type | Copyleft in proprietary system |
| Operational cost | Engineering time to configure | Days of tuning for basic use |

## 5.10 Migration and evolution strategy {#sec-migration}

A production agent system is not static -- it evolves. New tools are added, new data sources are integrated, new deployment topologies are adopted. The migration strategy defines how the system changes without breaking the boundary, the primitives, or the observability.

The migration principles are:

1. **Boundary-preserving migration**: A migration that changes the boundary (adding a tool, a data source, or an authority grant) must update the boundary declaration and re-run the boundary review. A migration that does not update the declaration is a boundary violation.
2. **Primitive-preserving migration**: A migration that changes a primitive (replacing the state model, the memory store, or the control loop) must preserve the primitive's interface. The interface is the contract that the rest of the system depends on; changing the interface requires updating every consumer.
3. **Observability-preserving migration**: A migration that changes the observability (adding a new signal, changing a log format, or removing a metric) must be done with awareness of the consumers of the signal. Removing a metric that an alert depends on is a migration that breaks the alert.
4. **Reversible migration**: Every migration should be reversible, or at least have a rollback path. A migration that cannot be rolled back is a migration that cannot be safely deployed. The rollback path should be tested before the migration is deployed.
5. **Incremental migration**: A migration should be incremental, not a big-bang replacement. Each increment should be independently deployable, independently testable, and independently reversible. A migration that changes everything at once is a migration that cannot be debugged when it fails.

The aegis-agent repository's evolution history illustrates these principles. The repository started with EchoProvider as the offline default and added an optional HTTP adapter for cloud LLM access. The adapter was added incrementally -- it is env-gated, falls back to Echo when unreachable, and does not change the default behavior. The entitlement file was added as a local, signed file that controls the active tier; it was added without removing the Echo default (the missing-file case stays Echo-limited). The quota ledger was added as a local file that tracks a monthly allowance; it was added without changing the approval gate or the execution path. Each addition preserved the existing boundary, primitives, and observability.

## 5.11 The cost of reversal {#sec-reversal}

The cost of reversal is the engineering effort required to undo an architecture decision. It is a key input to the decision-making process because it determines the risk of the decision: a decision that is cheap to reverse can be made quickly and adjusted later, while a decision that is expensive to reverse must be made carefully and with full information.

TABLE: tab-reversal-cost | Reversal cost for architecture decisions
| Decision | Reversal cost | Why |
|:---------|:--------------|:-----|
| Build vs. compose | High | Rewrite the primitives |
| State model | High | Refactor every primitive that reads state |
| Execution model | Medium | Add or remove concurrency |
| Deployment topology | Medium | Re-architect persistence and network |
| Human-in-the-loop placement | Low | Move the gate |
| Security model | Medium | Add or remove an auth layer |
| Observability stack | High | Re-instrument every event source |
| Failure handling | High | Refactor every error path |
| Entitlement model | Medium | Replace the entitlement mechanism |
| Persistence layer | High | Migrate all data to the new store |

The decisions with high reversal cost are the decisions that should be made first and most carefully. They are also the decisions that should be reviewed most frequently, because the cost of living with a wrong high-cost decision is higher than the cost of reviewing it.

The aegis-agent repository's design decisions are documented in its README and STATUS files, which function as living ADRs. The local-first decision, the Echo default decision, the hash-bound approval decision, and the output caging decision are all high-reversal-cost decisions that were made early and have not been reversed. The optional HTTP adapter, the entitlement file, and the quota ledger are medium-reversal-cost decisions that were added incrementally and could be removed without breaking the core system.

## 5.12 Decision dependencies {#sec-decision-deps}

Architecture decisions are not independent -- they have dependencies. The state model decision depends on the deployment topology (local state is different from distributed state). The execution model depends on the human-in-the-loop placement (a human gate makes synchronous execution natural). The observability stack depends on the deployment topology (local observability is different from cloud observability).

The dependency graph for the seven decisions is:

1. Deployment topology -> State model, Persistence, Observability
2. State model -> Execution model, Failure handling
3. Human-in-the-loop -> Execution model, Entitlement
4. Security model -> Tool registry, Entitlement
5. Build vs. compose -> All other decisions (it sets the context)

The dependency graph means that the decisions should be made in dependency order: deployment topology first, then state model, then execution model, then the rest. Making the decisions out of order leads to contradictions: choosing a distributed state model before deciding on a local-first topology means the state model is designed for a topology that was not chosen.

The aegis-agent repository made its decisions in dependency order: local-first topology first, then local SQLite for persistence, then synchronous execution (because of the human gate), then the security model (OS identity, tool scope), and then the observability (local structured logs and status JSON). Each decision was made with awareness of the decisions that preceded it, and no decision contradicted a prior one.


## 5.13 Team organization and responsibility {#sec-team}

The architecture of an agent system is not only a technical artifact -- it is also an organizational one. The team that builds and operates the system determines how the architecture is implemented, maintained, and evolved. The team organization should align with the system's boundaries: each boundary should have a clear owner, and each owner should be accountable for the enforcement of their boundary.

### The boundary-owner model {#sec-boundary-owner}

In the boundary-owner model, each system boundary has a named owner who is responsible for its enforcement, its review, and its evolution. The owners are:

1. **Boundary owner**: Responsible for the system boundary declaration, the scope statement, and the authority matrix. The boundary owner reviews every change that touches the boundary.
2. **Primitive owners**: Each primitive (state, tools, memory, control) has an owner who is responsible for its specification, its implementation, and its tests. The primitive owner reviews every change that touches the primitive.
3. **Observability owner**: Responsible for the logging, tracing, metrics, audit trail, and alerting. The observability owner reviews every change that adds, removes, or modifies an observability signal.
4. **Security owner**: Responsible for the threat model, the security controls, and the security reviews. The security owner reviews every change that introduces new data, tools, or authority.
5. **Operations owner**: Responsible for the deployment, the on-call, the incident response, and the recovery procedures. The operations owner reviews every change that affects the operational procedures.

In a small team, one person may hold multiple roles. In a large team, the roles are distributed. The principle is that every boundary has an owner, and every owner is accountable. A boundary without an owner is a boundary that is not enforced.

### Conway's law and agent systems {#sec-conway}

Conway's law states that systems are designed by organizations whose communication structures mirror the system's architecture. For agent systems, this means that the team organization shapes the system architecture: a team organized by primitive (a state team, a tools team, a memory team) will build a system with well-separated primitives; a team organized by feature (a "summarization team," a "drafting team") will build a system with well-separated features but poorly separated primitives.

The aegis-agent repository is built by a small team (or a single developer), which means the organizational structure is implicit. But the code's organization -- `core/` for the control loop, `app/` for the server, `tests/` for the tests -- reflects a primitive-oriented decomposition, not a feature-oriented one. This is the right organization for a system whose architecture is primitive-oriented.

## 5.14 Operational model {#sec-operational-model}

The operational model defines how the system is run day-to-day: who deploys it, who monitors it, who responds to incidents, and who evolves it. The operational model is not an afterthought -- it is a design decision that affects the architecture.

1. **Deployment model**: How is the system deployed? The aegis-agent repository is deployed locally: the operator runs `start_operator.sh` from the project directory, which starts the engine on 127.0.0.1:8741. The deployment is manual but simple -- one script, one command. A cloud system may use continuous deployment (CD) with automated testing and staged rollout.

2. **Monitoring model**: How is the system monitored? The aegis-agent repository is monitored through the operator page, which shows the tier, the engine status, and the export status. The monitoring is real-time but local -- the operator sees the system's state on the same page they use to interact with it. A cloud system may use a separate monitoring stack (Prometheus, Grafana, Datadog).

3. **Incident model**: How are incidents handled? The aegis-agent repository is simple enough that incidents are handled by the operator directly: if the engine is offline, the banner shows it; if the entitlement is invalid, the Echo-limited phrase shows it. A cloud system may have a formal incident response process with on-call rotations, incident commanders, and post-mortem reviews.

4. **Evolution model**: How does the system evolve? The aegis-agent repository evolves through commits to its git repository, with each change documented in the README and STATUS files. A cloud system may use a formal change management process with change advisory boards and scheduled maintenance windows.

The operational model is a design decision because it affects the architecture: a local-first, single-operator system does not need a distributed tracing infrastructure, while a cloud, multi-tenant system does. The aegis-agent repository's operational model is the simplest viable model: one operator, one machine, one script to start, one page to monitor. This is not a limitation -- it is a design choice that matches the system's scope.

TABLE: tab-operational-model | Operational model comparison
| Aspect | Local-first (aegis-agent) | Cloud multi-tenant |
|:-------|:-------------------------|:-------------------|
| Deployment | Manual script (start_operator.sh) | Continuous deployment |
| Monitoring | Operator page (tier, status, export) | Monitoring stack (metrics, dashboards) |
| Incident | Operator handles directly | On-call rotation, post-mortem |
| Evolution | Git commits, README updates | Change management, CAB |

## 5.15 The build-vs-deploy distinction {#sec-build-deploy}

Building a document and deploying an agent system are different activities with different requirements. This document is built by the Azimi Publishing Engine, which is a build system, not a deployment system. The distinction is:

- **Build**: The process of producing an artifact from source. The Azimi Publishing Engine builds a PDF from content.md and meta.yaml. The build is deterministic: the same source produces the same artifact (verified by SHA-256).
- **Deploy**: The process of making an artifact available to users. Deploying an agent system means making it accessible to operators or users. The deployment is not deterministic: it depends on the infrastructure, the configuration, and the environment.

The aegis-agent repository distinguishes build and deploy clearly: the build is the git repository (the source code), and the deploy is the local installation (the operator runs the script on their machine). The build is the same for every operator; the deploy is specific to each operator's machine and configuration.

This distinction matters for architecture decisions because the build system and the deploy system have different requirements. The build system needs determinism, reproducibility, and auditability. The deploy system needs availability, scalability, and recoverability. Confusing the two leads to systems that are hard to build (because the build depends on the environment) or hard to deploy (because the deploy requires build-time artifacts that are not available at deploy time).

KEY: Chapter summary. Seven architecture decisions shape every downstream choice in an agent system: build vs. buy vs. compose, stateful vs. stateless, synchronous vs. asynchronous, local vs. cloud, human-in-the-loop placement, security model, and the documentation of each as an ADR. Each decision is made deliberately, documented in an ADR, and reviewed before implementation. A decision that is made by accident cannot be reasoned about, reversed, or improved.

# Mapping to aegis-agent Patterns {#ch-aegis}

OBJECTIVES: Map each foundation-layer principle from the preceding chapters to a concrete pattern in the aegis-agent repository. || Explain how the aegis-agent design choices implement boundary, primitive, failure, observability, and decision principles. || Identify which aegis-agent patterns are directly transferable to other agent systems and which are specific to its local-first, single-tenant design. || Produce a pattern adoption plan for a hypothetical agent system that uses at least five aegis-agent patterns.

## Why this exists {#sec-aegis-why}

The preceding chapters present abstract principles: draw the boundary, design the primitives, prevent the failures, observe from day zero, decide deliberately. This chapter grounds those principles in a concrete, inspectable codebase. The aegis-agent repository at `https://github.com/aminazimi42-coder/aegis-agent` is a local-first cognitive-twin CLI -- a single operator's profile, six proposing specialists, and a human approval gate -- and its design choices illustrate every principle in this document.

The purpose of this chapter is not to recommend aegis-agent as a template to copy. It is to show how a specific system, built under specific constraints, implemented the principles in this document, and to extract the transferable patterns from the system-specific ones. A pattern that is transferable can be adopted in any agent system; a pattern that is system-specific is tied to the local-first, single-tenant design and may not apply to a cloud, multi-tenant system.

The value of mapping principles to patterns is that it makes the principles concrete. A reader who understands "output caging" as an abstract principle may not know what it looks like in code. The aegis-agent repository's tool-output caging -- writes are rejected unless the resolved path is inside the designated data directory -- is the concrete implementation. The reader can inspect the code, understand the check, and adapt it to their own system.

## How it is executed {#sec-aegis-how}

The mapping is executed as a table that links each principle to its aegis-agent implementation, with a note on transferability. Each mapping has four parts:

1. **Principle**: The abstract principle from the preceding chapters.
2. **Implementation**: The concrete aegis-agent pattern that implements it, with a link to the repository.
3. **Transferability**: Whether the pattern is directly transferable to other agent systems or specific to the local-first, single-tenant design.
4. **Adaptation note**: What changes when the pattern is adapted to a different system.

The repository is public and can be inspected at `https://github.com/aminazimi42-coder/aegis-agent`. This document does not reproduce large code blocks from the repository; it describes the relevant patterns and links to the repository for the reader to inspect the source.

## 6.1 The propose-approve-execute pattern {#sec-aegis-pae}

The propose-approve-execute pattern is the core control loop of aegis-agent. Six specialists -- Alina, Kian, Bita, Aylin, Ahmad, Amin -- propose actions, but nothing executes on its own. The operator reviews the proposed action and approves it, or rejects it with a reason code: duplicate, stale, unsafe, or other. Only an approved action runs, and it writes a local outbox file or a markdown receipt under the designated data directory.

This pattern implements several principles from this document:

- **Boundary (Chapter 1)**: The approval gate is the boundary between proposal and execution. The agent cannot cross this boundary without human authorization.
- **Control (Chapter 2)**: The control loop's termination condition is the human approval. The loop does not proceed to execution until the human says "approve."
- **Failure (Chapter 3)**: The rejection reason codes (duplicate, stale, unsafe, other) provide a structured error model for the approval path. A rejected action does not propagate to execution.
- **Observability (Chapter 4)**: Every approve or reject writes a feedback row with the actor and timestamp, providing the audit trail.
- **Decisions (Chapter 5)**: The human-in-the-loop placement is "before every action," the safest placement.

The pattern is directly transferable. Any agent system that performs actions with side effects can adopt a propose-approve-execute loop, regardless of whether it is local or cloud, single-tenant or multi-tenant. The implementation details differ -- the approval mechanism may be a web UI, a CLI prompt, or an API call -- but the pattern is the same: propose, approve, execute, receipt.

AEGIS PATTERN: The aegis-agent repository implements this pattern with six specialist agents that propose actions through a shared API. The operator reviews each proposal on a web page and clicks Approve or Reject. The approval binds to the SHA-256 digest of the action payload, ensuring that the executed action is exactly the action that was approved. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the `core/` directory for the propose and approve logic.

## 6.2 EchoProvider: offline default {#sec-aegis-echo}

The EchoProvider is the offline default LLM provider in aegis-agent. No cloud LLM is wired unless the operator explicitly configures an HTTP adapter. The EchoProvider returns a deterministic response without any network call, which means the system is fully functional without a network connection and without an API key.

This pattern implements:

- **Boundary (Chapter 1)**: The EchoProvider is a boundary choice. By defaulting to offline, the system eliminates the network trust boundary -- there is no network call to attack, no API key to steal, no provider to trust.
- **Decisions (Chapter 5)**: The local-vs-cloud decision is local-first by default, with cloud as an opt-in. This is the safest default because it fails closed: if the cloud is not configured, the system works; if the cloud is configured but unreachable, the system falls back to Echo.

The pattern is transferable as a design principle: every external dependency should have a local fallback that allows the system to function without it. The specific implementation -- an EchoProvider that returns a deterministic response -- is specific to aegis-agent's use case, but the principle of "local default, cloud opt-in" is broadly applicable.

AEGIS PATTERN: The aegis-agent repository's EchoProvider is the default LLM backend. The optional HTTP adapter is labeled and env-gated: when the key or base URL is missing, the system stays Echo. The adapter falls back to Echo when unreachable. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the LLM provider configuration.

## 6.3 Hash-bound approvals {#sec-aegis-hash}

The hash-bound approval pattern in aegis-agent binds each approval to the SHA-256 digest of the action payload. When a specialist proposes an action, the payload is hashed, and the operator approves or rejects that specific hash. The execution binds to the approved hash -- if the payload changes after approval, the execution fails.

This pattern implements:

- **Authority (Chapter 1)**: The authority delegation chain is bound to a specific action by its hash. The agent cannot substitute a different action after approval.
- **Failure (Chapter 3)**: The hash binding is a failure containment mechanism: a payload change after approval is detected and the execution fails closed rather than executing a different action.
- **Observability (Chapter 4)**: The hash provides provenance: the audit trail records the hash of the action that was approved and the hash of the action that was executed, and they must match.

The pattern is directly transferable. Any agent system that has an approval gate can bind the approval to the hash of the action payload. The implementation is straightforward: compute the SHA-256 of the canonical payload, store it with the approval, and verify it before execution. The hash must be computed on the canonical form of the payload -- a stable serialization that does not change with key ordering or whitespace.

AEGIS PATTERN: The aegis-agent repository binds approvals to the SHA-256 digest of the action payload. If the payload changes after approval, the execution fails. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the approval gate in the `core/` directory.

## 6.4 Tool output caging {#sec-aegis-cage}

The tool output caging pattern in aegis-agent rejects tool-output writes unless the resolved path is inside the designated data directory. This prevents the agent from writing to arbitrary locations on the filesystem -- a scope violation that could corrupt system files, expose sensitive data, or create security vulnerabilities.

This pattern implements:

- **Boundary (Chapter 1)**: The data directory is the output boundary. Writes inside it are allowed; writes outside it are rejected. The boundary is a path prefix check on the resolved path.
- **Tools (Chapter 2)**: The tool registry's output caging is the fifth stage of tool dispatch, after scope check, input validation, and execution. The output boundary is a per-tool property registered in the tool registry.
- **Failure (Chapter 3)**: The caging is a failure prevention mechanism: a write that would cross the boundary is rejected before it executes, preventing the failure rather than detecting it after the fact.

The pattern is directly transferable. Any agent system that writes files can cage writes to a designated directory. The implementation is a path resolution check: resolve the path to an absolute path, verify that it starts with the designated directory prefix, and reject if it does not. The check must use resolved paths, not raw paths, to prevent directory traversal attacks (for example, `../../etc/passwd`).

AEGIS PATTERN: The aegis-agent repository rejects tool-output writes unless the resolved path is inside the designated data directory. No escape into the git worktree is permitted. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the tool output validation logic.

## 6.5 Local-first persistence {#sec-aegis-local}

The local-first persistence pattern in aegis-agent stores all data -- the tenant profile, the approval log, the work products, the entitlement, the quota ledger -- in local files or a local SQLite database under a designated data directory. There is no remote database, no cloud store, no external persistence layer.

This pattern implements:

- **Memory (Chapter 2)**: Memory is local, with strong consistency (a single local SQLite database) and a defined persistence location (the data directory).
- **Boundary (Chapter 1)**: The data directory is the persistence boundary. All data lives inside it; nothing crosses the boundary to a remote store.
- **Decisions (Chapter 5)**: The local-vs-cloud decision is local-first. The data does not depend on a cloud provider, a network connection, or a remote authentication.
- **Failure (Chapter 3)**: Memory failure modes are simplified by locality: there is no network partition, no remote authentication failure, no cross-tenant data leakage through a shared database.

The pattern is partially transferable. The principle -- persist locally when possible, use remote stores only when necessary -- is broadly applicable. The specific implementation -- SQLite under a designated directory -- is specific to aegis-agent's single-tenant, local-first design. A multi-tenant cloud system would need a different persistence model, but the principle of minimizing remote dependencies and maximizing locality still applies.

AEGIS PATTERN: The aegis-agent repository persists all data under the designated data directory (AEGIS_DATA_DIR). SQLite is used for structured data; markdown files for work products. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the persistence layer.

## 6.6 Entitlement and quota {#sec-aegis-entitlement}

The entitlement pattern in aegis-agent uses a signed local file to control the active tier. The file is tenant-bound: a foreign tenant's entitlement does not apply. If the file is missing, expired, mutated, or bound to another tenant, the system stays Echo-limited. A remote license-status endpoint can confirm or report unreachable, but it cannot unlock a tier when the local file is missing.

The quota pattern uses a local file (quota.json) to track a monthly allowance. When the remaining allowance is zero, the system stays on Echo -- no cloud LLM calls are made that would exceed the budget. The quota is a local ledger, not a cloud billing system.

These patterns implement:

- **Authority (Chapter 1)**: The entitlement file is the authority grant for the active tier. The agent cannot promote itself to a higher tier without a valid entitlement.
- **Control (Chapter 2)**: The quota is a budget governor on the control loop. When the budget is exhausted, the loop stays on Echo.
- **Failure (Chapter 3)**: The entitlement check is a failure containment mechanism: an invalid entitlement keeps the system in the safest state (Echo-limited), not in the most capable state.
- **Observability (Chapter 4)**: The operator page shows the local tier and expiry, or the Echo-limited phrase when the entitlement is invalid. The status JSON reports http_token_cost as zero on Echo.

The pattern is partially transferable. The principle -- a local, verifiable entitlement file that controls capability and fails closed when invalid -- is broadly applicable. The specific implementation -- a signed local JSON file with tenant binding -- is specific to aegis-agent's design. A cloud system might use a different entitlement mechanism, but the principle of fail-closed entitlement (invalid entitlement = safest mode, not most capable mode) is universal.

AEGIS PATTERN: The aegis-agent repository uses a signed local entitlement file under the designated data directory. The file is tenant-bound and verified on load. The quota ledger tracks a monthly allowance. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the entitlement and quota logic.

## 6.7 Propose confidence and conflict detection {#sec-aegis-confidence}

The propose confidence pattern in aegis-agent shows a local 0-100 confidence integer on each propose card. Scores below 40 ask a clarifying question and still require approval. This is a provenance signal: it tells the operator how confident the specialist is in the proposed action, without replacing the human's judgment.

The conflict detection pattern surfaces a receipt-backed why line and a conflict tag when a new ask collides with a prior action for the same tenant. The why is receipt text -- it references the prior action's receipt, not a new model inference. This is a memory-aware control pattern: the system uses its audit trail to detect conflicts and inform the operator.

These patterns implement:

- **Observability (Chapter 4)**: The confidence score is a metric that helps the operator calibrate their trust in the proposal. The conflict tag is a provenance signal that links the current proposal to prior actions.
- **Control (Chapter 2)**: The confidence score below 40 triggers a clarifying question, which is a control loop modification: instead of proceeding to approval, the loop asks for clarification.
- **Memory (Chapter 2)**: The conflict detection uses the memory (the audit trail of prior actions) to inform the current decision.

The pattern is transferable. Any agent system that proposes actions can include a confidence score and a conflict check. The confidence score does not replace the human's judgment -- it augments it. The conflict detection does not replace the human's decision -- it informs it.

AEGIS PATTERN: The aegis-agent repository shows a 0-100 confidence integer on propose cards. Scores below 40 ask a clarifying question. Conflict detection surfaces a receipt-backed why line and a conflict tag. See `https://github.com/aminazimi42-coder/aegis-agent` and inspect the propose logic in the `core/` directory.

## 6.8 Pattern mapping table {#sec-aegis-mapping}

The complete mapping from foundation-layer principles to aegis-agent patterns is in [[tab-aegis-mapping]].

TABLE: tab-aegis-mapping | Foundation-layer principles mapped to aegis-agent patterns
| Principle | Chapter | aegis-agent pattern | Transferability |
|:----------|:--------|:--------------------|:----------------|
| System boundary | 1 | Propose-approve-execute gate | Directly transferable |
| Authority delegation | 1 | Hash-bound approvals (SHA-256) | Directly transferable |
| Output caging | 1, 2 | Tool writes caged to data directory | Directly transferable |
| Deployment topology | 1 | Local-first on 127.0.0.1, no cloud default | Partially (local-first principle, not specific topology) |
| State as typed object | 2 | Tenant profile with explicit fields | Directly transferable |
| Tool registry | 2 | Specialists with defined scope and approval gate | Directly transferable |
| Memory persistence | 2 | SQLite under AEGIS_DATA_DIR | Partially (local-first, not specific store) |
| Control loop | 2 | Propose-approve-execute with human termination | Directly transferable |
| Failure containment | 3 | Hash binding prevents payload substitution | Directly transferable |
| Error model | 3 | Reject reason codes (duplicate, stale, unsafe) | Directly transferable |
| Budget governor | 3 | Quota ledger, stays Echo at zero | Directly transferable |
| Structured logging | 4 | Approve/reject feedback with actor and timestamp | Directly transferable |
| Audit trail | 4 | Append-only approval log | Directly transferable |
| Provenance | 4 | Signed export with SHA-256 prefix | Directly transferable |
| Metrics | 4 | duration_ms and http_token_cost in status JSON | Directly transferable |
| Build vs. compose | 5 | Compose: FastAPI + SQLite + EchoProvider | Transferable (principle) |
| Local vs. cloud | 5 | Local-first, Echo default, HTTP opt-in | Directly transferable (principle) |
| Human-in-the-loop | 5 | Before every action | Directly transferable |
| Security model | 5 | OS identity, tool scope, env-gated secrets | Partially (single-tenant specific) |

## 6.9 Pattern adoption checklist {#sec-aegis-checklist}

- [ ] The propose-approve-execute pattern is adopted: actions are proposed, approved, and executed with a receipt.
- [ ] The offline default pattern is adopted: the system functions without external dependencies; cloud is opt-in.
- [ ] The hash-bound approval pattern is adopted: approvals bind to the SHA-256 of the action payload.
- [ ] The output caging pattern is adopted: writes are caged to a designated directory.
- [ ] The local-first persistence pattern is adopted: data lives locally, with remote stores as opt-in.
- [ ] The fail-closed entitlement pattern is adopted: invalid entitlement means safest mode, not most capable.
- [ ] The budget governor pattern is adopted: a quota or budget limits resource consumption.
- [ ] The confidence score pattern is adopted: each proposal carries a confidence signal for the human.
- [ ] The conflict detection pattern is adopted: the system checks for conflicts with prior actions.
- [ ] The structured audit trail is adopted: every approve and reject is logged with actor and timestamp.
- [ ] The provenance pattern is adopted: outputs carry provenance metadata (hash, model, tools, approvals).


## 6.10 Adaptation patterns for different systems {#sec-aegis-adaptation}

The aegis-agent patterns are designed for a local-first, single-tenant system. This section describes how each pattern adapts to different system profiles: a cloud-deployed, multi-tenant system; a hybrid system with local state and cloud model; and an embedded system with no human-in-the-loop.

### Adapting to a cloud, multi-tenant system {#sec-adapt-cloud}

In a cloud, multi-tenant system, the aegis-agent patterns adapt as follows:

1. **Propose-approve-execute**: The approval gate becomes a web UI or an API call, not a local interaction. The hash-bound approval still applies -- the approval binds to the action hash, and the execution verifies it. The approval may be delegated to a queue (the human reviews asynchronously) rather than a synchronous wait.
2. **EchoProvider**: The offline default becomes a degraded mode. The cloud system may not have an offline mode, but it should have a fallback: a cached response, a simpler model, or a default action. The principle -- "the system functions without the primary dependency" -- still applies.
3. **Hash-bound approval**: Directly transferable. The hash is computed the same way regardless of deployment model.
4. **Output caging**: The designated directory becomes a designated storage bucket or a designated database table. The caging check verifies that the write targets the designated storage, not arbitrary storage.
5. **Local-first persistence**: This is the pattern that changes most. The persistence layer may be a cloud database (PostgreSQL, DynamoDB) instead of local SQLite. The principle -- "minimize remote dependencies, maximize locality" -- applies as "minimize cross-service dependencies, maximize co-location."
6. **Entitlement**: The local file becomes a cloud license service or a per-tenant configuration. The fail-closed property must be preserved: an invalid or missing entitlement means the safest mode, not the most capable. The tenant binding is critical in a multi-tenant system -- a foreign tenant's entitlement must not unlock capabilities for another tenant.
7. **Quota**: The local ledger becomes a per-tenant quota in the cloud database. The quota must be enforced atomically (compare-and-swap) to prevent concurrent requests from exceeding the quota.

### Adapting to a hybrid system {#sec-adapt-hybrid}

In a hybrid system with local state and cloud model, the patterns adapt as follows:

1. **EchoProvider**: The cloud LLM is the primary, and Echo is the fallback. When the cloud is unreachable, the system falls back to Echo and continues operating. The fallback is automatic, not manual.
2. **Local-first persistence**: The state and memory are local; the model is cloud. The boundary between local and cloud is at the model call interface: the local system prepares the prompt, sends it to the cloud, and processes the response. The cloud does not see the local state -- it sees only the prompt.
3. **Hash-bound approval**: The approval is local (the human is on the local machine), and the execution may involve a cloud call. The hash binds the entire action payload, including the cloud call parameters.

The aegis-agent repository is itself a hybrid system: the EchoProvider is the local default, the HTTP adapter is the optional cloud path, and the adapter falls back to Echo when unreachable. The local state (tenant profile, approvals, quota) is always local; only the model call goes to the cloud, and only when configured.

### Adapting to an autonomous system {#sec-adapt-autonomous}

In an autonomous system without a human-in-the-loop, the propose-approve-execute pattern adapts to propose-validate-execute: the approval gate becomes a validation gate that checks the action against a policy before executing. The policy is a set of rules that the action must satisfy, and the validation is automatic, not human.

The risk of an autonomous system is that the validation policy is only as good as the rules it encodes. A rule that does not cover a failure mode is a gap, and the gap is executed without review. The aegis-agent repository's design avoids this risk by keeping the human in the loop: the operator reviews every action, and the validation is the operator's judgment, not a set of rules. For a system that must be autonomous (because the human cannot review every action), the validation policy must be comprehensive, tested, and reviewed by a human before deployment -- the human reviews the policy, not the individual actions.

TABLE: tab-aegis-adaptation | aegis-agent pattern adaptation by system profile
| Pattern | Local-first single-tenant | Cloud multi-tenant | Hybrid | Autonomous |
|:--------|:-------------------------|:-------------------|:-------|:-----------|
| Propose-approve-execute | Human gate, local UI | Human gate, web UI | Human gate, local | Validate-execute, policy gate |
| EchoProvider | Offline default | Degraded mode | Fallback for cloud | N/A |
| Hash-bound approval | Local hash | Same | Same | Same |
| Output caging | Local directory | Cloud bucket/table | Local directory | Depends on topology |
| Local-first persistence | Local SQLite | Cloud database | Local SQLite + cloud model | Depends on topology |
| Entitlement | Local signed file | Per-tenant config | Local signed file | Policy-based |
| Quota | Local ledger | Per-tenant cloud quota | Local ledger | Policy-based |

## 6.11 Anti-patterns to avoid {#sec-aegis-anti}

This section catalogs the anti-patterns that the aegis-agent repository's design explicitly avoids, and that other agent systems should also avoid.

1. **Agent self-approval**: The agent approves its own actions without human review. This is the most dangerous anti-pattern because it eliminates the authority boundary. The aegis-agent repository prevents this by design: specialists propose, the operator approves, and nothing executes without approval.
2. **Ambient credential access**: The agent reads credentials from the environment without explicit grant. The agent should not be able to access a credential that was not explicitly granted to it. The aegis-agent repository's policy is explicit: keys live in the environment or the local data directory, and a missing key stays Echo.
3. **Uncaged output**: The agent writes to arbitrary locations without a boundary check. The aegis-agent repository prevents this by rejecting writes unless the resolved path is inside the designated data directory.
4. **Unbounded retry**: The agent retries failed actions without a maximum count, consuming resources indefinitely. The aegis-agent repository prevents this through the quota ledger, which limits total resource consumption.
5. **Stale entitlement**: The agent uses an expired or invalid entitlement to access capabilities it should not have. The aegis-agent repository prevents this by verifying the entitlement on load and staying Echo-limited when the file is missing, expired, mutated, or bound to another tenant.
6. **Unlogged action**: The agent takes an action without recording it in the audit trail. The aegis-agent repository prevents this by logging every approve and reject with the actor and timestamp.
7. **Unverified provenance**: The agent produces output without provenance metadata that can be verified. The aegis-agent repository prevents this by including a SHA-256 prefix in the signed export.
8. **Silent fallback**: The agent falls back to a degraded mode without notifying the operator. The aegis-agent repository prevents this by showing an honest "Engine offline" banner when the local health probe fails, and by showing the Echo-limited phrase when the entitlement is invalid.

## 6.12 The aegis-agent repository as a teaching example {#sec-aegis-teaching}

The aegis-agent repository is not a framework, a library, or a platform. It is a specific system, built for a specific purpose, with specific design choices. Its value as a teaching example is not that its choices should be copied but that they can be inspected, understood, and adapted.

The repository is public at `https://github.com/aminazimi42-coder/aegis-agent`. A reader who wants to understand how the propose-approve-execute pattern is implemented can inspect the `core/` directory. A reader who wants to understand how the EchoProvider works can inspect the LLM provider configuration. A reader who wants to understand how the hash-bound approval is implemented can inspect the approval gate. The code is the source of truth, not this document's description of it.

The repository's design choices are documented in its README, which functions as a living boundary declaration and architecture decision record. The README lists what is shipped and what is not, what the demo is and is not, and what the local data path is. It is updated when the system changes, and the code is checked against it. A reader who wants to understand the boundary can read the README; a reader who wants to understand the implementation can read the code.

The repository is a local-first system, and some of its patterns are specific to that design. But the principles -- draw the boundary, design the primitives, prevent the failures, observe from day zero, decide deliberately -- are not specific to local-first. They apply to any production agent system, and the aegis-agent repository is one concrete implementation of them.


## 6.13 Practical adoption guide {#sec-aegis-guide}

This section provides a step-by-step guide for adopting the aegis-agent patterns in a new or existing agent system. The guide is structured as a sequence of adoption steps, each building on the previous one.

### Step 1: Adopt the propose-approve-execute loop {#sec-guide-pae}

Before any other pattern, adopt the propose-approve-execute loop. This is the foundation: the agent proposes, a human approves, and the action executes with a receipt. Even if the approval is a simple CLI prompt (y/n), it is a gate. The gate is the difference between an agent that acts and an agent that proposes.

Implementation: Add an approval check before every tool invocation that has a side effect. The check asks the human "approve this action?" and only proceeds on "yes." Log every approve and reject with the timestamp and the actor.

### Step 2: Adopt hash-bound approvals {#sec-guide-hash}

Once the approval gate is in place, bind it to the hash of the action payload. Compute the SHA-256 of the action payload (the tool name, the arguments, and any other relevant data), store it with the approval, and verify it before execution. This prevents the agent from substituting a different action after approval.

Implementation: Before execution, recompute the hash of the action payload and compare it to the stored approval hash. If they differ, reject the execution with an error: "action payload does not match approved hash."

### Step 3: Adopt output caging {#sec-guide-cage}

For every tool that writes to the filesystem, add a path check: the resolved path must be inside a designated directory. If it is not, reject the write. This prevents the agent from writing to system files, configuration directories, or other sensitive locations.

Implementation: Resolve the path to an absolute path, check that it starts with the designated directory prefix, and reject if it does not. Use `os.path.realpath` to resolve symlinks and prevent directory traversal.

### Step 4: Adopt the offline default {#sec-guide-echo}

Design the system so that it functions without any external dependency. If the system uses an LLM, provide an offline default that returns a deterministic response without a network call. The offline default is not a fallback that is activated on failure -- it is the default that is active unless the external dependency is explicitly configured.

Implementation: Create a default provider that returns a fixed response. Use it unless the external provider is explicitly configured (via an environment variable or a configuration file). When the external provider is configured but unreachable, fall back to the default.

### Step 5: Adopt the quota ledger {#sec-guide-quota}

Track the cumulative cost of external calls in a local ledger. When the ledger reaches zero, stop making external calls. The ledger is a local file or a local database table that is updated on every call and checked before every call.

Implementation: Before each external call, check the remaining quota. If it is zero, do not make the call; return a "quota exhausted" error. After each call, deduct the cost from the quota. Reset the quota at the start of each billing period (monthly).

### Step 6: Adopt structured audit logging {#sec-guide-audit}

Log every action with a side effect in a structured, append-only audit trail. The audit entry includes the action ID, the action hash, the actor, the decision, the timestamp, and the effect. The audit trail is the accountability mechanism.

Implementation: Create an audit table (in SQLite or a local file) that is append-only (no update, no delete). Write one row per action, with the fields listed above. The audit trail is the source of truth for "what did the system do and who authorized it."

### Step 7: Adopt provenance metadata {#sec-guide-provenance}

For every output the agent produces, attach provenance metadata: the model that produced it, the tools that were called, the inputs that were used, the approvals that were granted, and the hash of the action payload. The provenance is not metadata that is added later -- it is captured at the point of creation.

Implementation: When the agent produces an output, create a provenance object with the fields listed above and attach it to the output. The provenance is stored alongside the output and can be verified by comparing the hash to the output's content.

TABLE: tab-adoption-guide | Practical adoption guide
| Step | Pattern | Effort | Risk reduction |
|:-----|:--------|:-------|:---------------|
| 1 | Propose-approve-execute | Low | Excessive agency |
| 2 | Hash-bound approvals | Low | Payload substitution |
| 3 | Output caging | Low | Scope violation |
| 4 | Offline default | Medium | External dependency |
| 5 | Quota ledger | Medium | Unbounded cost |
| 6 | Structured audit logging | Medium | Lack of accountability |
| 7 | Provenance metadata | Medium | Unverifiable outputs |

KEY: Chapter summary. The aegis-agent repository implements every foundation-layer principle in this document as a concrete pattern: propose-approve-execute for boundary, hash-bound approvals for authority, output caging for tools, local-first persistence for memory, quota ledger for budget, and signed exports for provenance. The patterns are directly transferable in principle; the specific implementations are adapted to the local-first, single-tenant design. A reader can inspect the repository at `https://github.com/aminazimi42-coder/aegis-agent` to see each pattern in code.

# Checklists and Protocols {#ch-protocols}

OBJECTIVES: Apply the pre-deployment checklist to a hypothetical agent system and identify every gap. || Execute the incident response protocol for a hypothetical failure and document each step. || Conduct an architecture review using the review protocol and produce a review report. || Produce an operational readiness checklist that covers deployment, monitoring, incident response, and recovery.

## Why this exists {#sec-protocols-why}

Principles without protocols are aspirations. A team that understands the principles of boundary definition, primitive design, failure prevention, and observability but does not have checklists and protocols will apply them inconsistently: some decisions will be deliberate, others accidental; some failures will be contained, others will cascade; some deployments will be observed, others will be blind. Checklists and protocols are the bridge between understanding and execution.

A checklist is a finite, ordered list of verifiable items. Each item is either done or not done -- there is no "mostly done." A checklist that cannot be completed is a checklist that identifies a gap, and the gap is the output. A protocol is a finite, ordered sequence of steps. Each step has an entry condition, an action, and an exit condition. The protocol is not a suggestion -- it is the procedure that is followed, and deviation from the protocol is itself an event that should be logged.

The value of checklists and protocols is that they externalize knowledge. A senior engineer who has internalized the principles may not need a checklist, but the team does, and the team is who operates the system. A checklist that lives in a document, not in a person's head, is a checklist that survives turnover, onboarding, and the passage of time. The aegis-agent repository's README functions as a living checklist: it lists what is shipped and what is not, what the demo is and is not, and what the local data path is. It is updated when the system changes, and the code is checked against it.

## How it is executed {#sec-protocols-how}

Checklists and protocols are executed as documents that are stored alongside the code, version-controlled, and reviewed at defined milestones:

- **Pre-deployment checklist**: Reviewed before every deployment. Every item must be checked or the deployment does not proceed.
- **Incident response protocol**: Executed when an incident is detected. The protocol defines the steps from detection to resolution.
- **Architecture review protocol**: Executed at architecture review milestones -- quarterly, before major releases, or when the system undergoes significant change.
- **Security review protocol**: Executed before the system handles new data types, new tools, or new authority grants.
- **Operational readiness checklist**: Reviewed before the system goes live and at every major change.

Each checklist and protocol is a first-class document, not a section of a larger document. It has its own file, its own version history, and its own review cycle. A checklist that is buried in a wiki page that nobody reads is not a checklist -- it is documentation theater.

## 7.1 Pre-deployment checklist {#sec-pre-deploy}

The pre-deployment checklist is reviewed before every deployment. It covers the seven dimensions of this document: boundary, primitives, failure, observability, decisions, patterns, and operations.

### Boundary

- [ ] The system boundary is defined and documented in a boundary declaration.
- [ ] Every interface to the exterior is listed with its trust level.
- [ ] The positive scope is defined: what the agent is responsible for.
- [ ] The negative scope is defined: what the agent is NOT responsible for.
- [ ] The authority chain is documented for every action.
- [ ] The deployment topology is decided and documented.
- [ ] The STRIDE threat model is completed for every trust boundary.
- [ ] The output caging mechanism is implemented and tested.

### Primitives

- [ ] State is a typed object with explicit fields and a defined lifecycle.
- [ ] Every tool is registered with scope, input schema, output boundary, and logging.
- [ ] Memory is persisted with a documented consistency model and retention policy.
- [ ] The control loop has budget, error, approval, and scope governors.
- [ ] Coupling points between primitives are documented and minimized.

### Failure

- [ ] Every state update is validated before it is applied.
- [ ] State has a freshness check before it is used.
- [ ] Tool input is validated against a schema before execution.
- [ ] Tool output is caged to a designated boundary.
- [ ] Memory writes are validated before persistence.
- [ ] The control loop has a maximum iteration count, wall-clock time, and token cost.
- [ ] Transient errors are retried with exponential backoff and jitter.
- [ ] Permanent errors are escalated, not retried.
- [ ] Every failure mode has a documented recovery procedure.

### Observability

- [ ] Structured logging is implemented for every significant event.
- [ ] Tracing is implemented with span propagation through the control loop.
- [ ] Metrics are reported for performance, reliability, cost, and human factors.
- [ ] An audit trail records every action with a side effect, append-only.
- [ ] Every output carries provenance metadata.
- [ ] A dashboard shows session overview, cost, approval metrics, and tool health.
- [ ] Alert rules are defined for error rate, budget, approval time, tool failure, and cost spike.

### Decisions

- [ ] Each of the seven architecture decisions is documented in an ADR.
- [ ] Each ADR has status, context, alternatives, rationale, and reversal cost.
- [ ] The decisions are reviewed by at least one engineer who did not write the ADR.

### Patterns

- [ ] The propose-approve-execute pattern is adopted for actions with side effects.
- [ ] The offline default pattern is adopted: the system functions without external dependencies.
- [ ] The hash-bound approval pattern is adopted for the approval gate.
- [ ] The output caging pattern is adopted for file writes.
- [ ] The fail-closed entitlement pattern is adopted: invalid entitlement means safest mode.

### Operations

- [ ] The deployment procedure is documented and tested.
- [ ] The rollback procedure is documented and tested.
- [ ] The on-call procedure is documented.
- [ ] The incident response protocol is documented and rehearsed.
- [ ] The recovery procedure for each failure mode is documented.

## 7.2 Incident response protocol {#sec-incident}

The incident response protocol is executed when an incident is detected -- an error rate spike, a budget overrun, a security event, or a user report of unexpected behavior.

### Step 1: Detect

The incident is detected by an alert, a user report, or a manual observation. The detecting system (automated alert or human) records the time, the symptom, and the source. If the detection is automated, the alert includes the metric, the threshold, and the current value.

### Step 2: Classify

The incident is classified by severity and type. Severity is Critical (system unsafe, data at risk), Major (system degraded, session affected), or Minor (transient error, handled). Type is State, Tools, Memory, Control, Security, or External. The classification determines the response procedure.

### Step 3: Contain

The incident is contained to prevent further damage. Containment actions include: pausing the control loop (stop accepting new sessions), isolating the affected component (disable a tool, disconnect from an external service), or rolling back to a known-good state. Containment is reversible -- it does not destroy data or state that may be needed for diagnosis.

### Step 4: Diagnose

The incident is diagnosed using the observability signals: logs, traces, metrics, and audit trail. The diagnosis identifies the root cause: what primitive failed, what interface was crossed, what condition was not checked. The diagnosis is documented, not held in memory.

### Step 5: Remediate

The incident is remediated by fixing the root cause. The fix may be a code change, a configuration change, or a procedure change. The fix is tested before it is deployed. If the fix cannot be deployed immediately, a mitigation is put in place and the fix is scheduled.

### Step 6: Recover

The system is recovered to normal operation. Recovery includes: resuming the control loop, re-enabling the isolated component, restoring from a checkpoint, or reconciling memory. Recovery is verified: the observability signals confirm that the system is healthy.

### Step 7: Post-mortem

A post-mortem is written within 48 hours of the incident. The post-mortem includes: the timeline (when the incident started, was detected, was contained, was remediated, was recovered), the root cause, the contributing factors, the remediation, the preventive actions, and the lessons learned. The post-mortem is blameless -- it focuses on the system, not the people.

TABLE: tab-incident-severity | Incident severity levels and response
| Severity | Definition | Response time | Escalation |
|:---------|:----------|:--------------|:-----------|
| Critical | System unsafe, data at risk | Immediate | On-call + team lead |
| Major | System degraded, session affected | 30 minutes | On-call |
| Minor | Transient error, handled | Next business day | On-call reviews log |

## 7.3 Architecture review protocol {#sec-arch-review}

The architecture review protocol is executed at defined milestones: quarterly, before major releases, or when the system undergoes significant change. The review is conducted by at least one engineer who did not build the system under review.

### Step 1: Inventory

The reviewer inventories the current state of the system: the boundary declaration, the primitive specifications, the failure mode catalog, the observability setup, the ADRs, and the operational procedures. Each artifact is checked for existence and currency.

### Step 2: Boundary audit

The reviewer audits the system boundary: is the declaration accurate, is every interface listed, is the enforcement in place, has the scope changed since the last review? The reviewer checks for scope creep -- tools, data sources, or authority grants that were added without a boundary declaration update.

### Step 3: Primitive audit

The reviewer audits the primitives: is state still typed, are tools still registered, is memory still consistent, is the control loop still governed? The reviewer checks for primitive degradation -- the gradual process by which a typed state becomes an untyped dictionary, a registered tool becomes an ad-hoc function call, a governed loop becomes an ungoverned one.

### Step 4: Failure audit

The reviewer audits the failure handling: are the failure modes still cataloged, are the recovery procedures still valid, have new failure modes been observed since the last review? The reviewer checks the incident log for patterns -- recurring failures that indicate a systemic issue.

### Step 5: Observability audit

The reviewer audits the observability: are the logs still structured, are the traces still propagated, are the metrics still reported, are the alerts still firing on threshold crossing? The reviewer checks for observability decay -- the gradual process by which a structured log becomes free-form text, a trace loses spans, a metric stops being reported.

### Step 6: Decision audit

The reviewer audits the ADRs: are the decisions still valid, have any been superseded, are there decisions that were made without an ADR? The reviewer checks for decision debt -- decisions that were made in code without a corresponding ADR.

### Step 7: Report

The reviewer writes a report that lists the findings, the gaps, and the recommended actions. The report is stored in the repository and tracked to completion. Each finding has a severity, a recommended action, and an owner.

## 7.4 Security review protocol {#sec-security-review}

The security review protocol is executed before the system handles new data types, new tools, or new authority grants. It is a focused review, not a full architecture review.

### Step 1: Scope the review

Define what is being reviewed: a new tool, a new data source, a new authority grant, or a new deployment topology. The scope is a single change, not the entire system.

### Step 2: Threat model

Apply the STRIDE threat model to the change. For each threat category (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege), identify the specific threat, the control that prevents it, and the residual risk.

### Step 3: Authority check

Verify that the change does not expand the agent's authority beyond what is documented in the boundary declaration. If the change adds a new tool, verify that the tool's scope is within the declared boundary. If the change adds a new authority grant, verify that the grant is from a human principal and is documented.

### Step 4: Data flow

Map the data flow for the change: what data enters the system, what data is persisted, what data is sent to external services. Verify that sensitive data is not exposed, that persisted data is encrypted at rest, and that external transmissions are encrypted in transit.

### Step 5: Entitlement and quota

If the change affects the entitlement or quota model, verify that the fail-closed property is preserved: an invalid entitlement means the safest mode, not the most capable mode. If the change adds a new capability, verify that the capability is gated by the entitlement.

### Step 6: Report

Write a security review report that lists the threats, the controls, the residual risks, and the approval or rejection of the change. The report is stored in the repository and signed by the reviewer.

## 7.5 Operational readiness checklist {#sec-ops-readiness}

The operational readiness checklist is reviewed before the system goes live and at every major change. It covers deployment, monitoring, incident response, and recovery.

### Deployment

- [ ] The deployment procedure is documented with step-by-step instructions.
- [ ] The deployment procedure has been tested in a staging environment.
- [ ] The rollback procedure is documented and tested.
- [ ] The deployment is automated -- no manual steps that could be forgotten.
- [ ] The deployment is idempotent -- running it twice produces the same result.
- [ ] The deployment is verifiable -- a health check confirms the system is running.

### Monitoring

- [ ] The dashboard is accessible to the on-call engineer.
- [ ] The alerts are configured and tested -- they fire on threshold crossing.
- [ ] The logs are searchable and retained for the required period.
- [ ] The traces are searchable and retained for the required period.
- [ ] The metrics are retained for the required period.
- [ ] The audit trail is append-only and tamper-evident.

### Incident response

- [ ] The on-call rotation is defined and current.
- [ ] The incident response protocol is documented and accessible.
- [ ] The escalation path is defined: who to contact, in what order, with what information.
- [ ] The post-mortem template is available and the 48-hour deadline is enforced.
- [ ] The incident log is maintained and reviewed for patterns.

### Recovery

- [ ] The recovery procedure for each failure mode is documented.
- [ ] The recovery procedures have been tested in a staging environment.
- [ ] The backup and restore procedure is documented and tested.
- [ ] The state checkpoint and restore procedure is documented and tested.
- [ ] The memory reconciliation procedure is documented and tested.
- [ ] The data retention and eviction policy is documented and enforced.

## 7.6 Agent lifecycle protocol {#sec-lifecycle}

The agent lifecycle protocol defines the stages of an agent system from conception to retirement.

### Stage 1: Conception

The system is conceived. The boundary is drafted, the scope is defined, the authority chain is designed. The ADRs are written. No code is written yet.

### Stage 2: Prototype

A prototype is built to validate the core loop. The prototype uses the simplest possible implementation of each primitive. The boundary is enforced but the enforcement may be simple (a path prefix check, not a full ACL). The observability is minimal (structured logs, no traces or metrics yet). The prototype is not deployed to production.

### Stage 3: Foundation

The foundation is built. The primitives are implemented with their full interfaces. The boundary enforcement is hardened. The observability is implemented with logs, traces, and metrics. The failure handling is implemented with the structured error model. The system is deployed to a staging environment.

### Stage 4: Production

The system is deployed to production. The pre-deployment checklist is completed. The operational readiness checklist is completed. The on-call rotation is established. The incident response protocol is rehearsed. The system is live.

### Stage 5: Operation

The system is operated. The observability signals are monitored. Incidents are handled by the protocol. The architecture review is conducted quarterly. The security review is conducted before every change that introduces new data, tools, or authority. The ADRs are updated when decisions change.

### Stage 6: Retirement

The system is retired. The retirement plan includes: notifying the users, exporting the data, decommissioning the infrastructure, and archiving the ADRs and the audit trail. The retirement is a deliberate act, not an abandonment.

## 7.7 Master decision table {#sec-master-decision}

The master decision table is the single-page summary of all architecture decisions in the system. It is the first artifact a new engineer should read, and the last artifact that should go stale.

TABLE: tab-master-decision | Master decision table for a production agent system
| Decision | Default | Alternatives | Reversal cost | Key risk |
|:---------|:--------|:-------------|:---------------|:---------|
| Build vs. compose | Compose | Build, Buy | High (rewrite) | Over-engineering |
| State model | Typed, per-session | Untyped, global | High (refactor all primitives) | State corruption |
| Execution model | Synchronous | Asynchronous | Medium (add concurrency) | Concurrent state bugs |
| Deployment topology | Local-first | Cloud, Hybrid | Medium (re-architect persistence) | Network exposure |
| Human-in-the-loop | Before every action | Before side effects, risk-based, audit-only | Low (change gate placement) | Excessive agency |
| Security model | OS identity, tool scope | Password, token, vault | Medium (add auth layer) | Unauthorized access |
| Observability | Logs + traces + metrics + audit | Logs only | High (add after deployment) | Blind operation |
| Failure handling | Structured errors, retry, escalate | Try/except, hope | High (refactor all error paths) | Cascading failure |
| Entitlement | Fail-closed local file | Cloud license, none | Medium (add entitlement layer) | Unauthorized capability |
| Persistence | Local SQLite | Remote database | High (change persistence layer) | Network dependency |

## 7.8 Protocol index {#sec-protocol-index}

This section indexes all protocols in this document for quick reference.

TABLE: tab-protocol-index | Protocol index
| Protocol | Chapter | Section | When to use |
|:---------|:--------|:--------|:------------|
| Boundary declaration | 1 | 1.8 | Before writing any agent code |
| Primitive specification | 2 | 2.7 | Before implementing any primitive |
| Failure response | 3 | 3.8 | When a failure is detected |
| Observability setup | 4 | 4.8 | Before the first deployment |
| Architecture decision records | 5 | 5.7 | Before implementing any architecture decision |
| Pattern adoption | 6 | 6.9 | When adopting aegis-agent patterns |
| Pre-deployment | 7 | 7.1 | Before every deployment |
| Incident response | 7 | 7.2 | When an incident is detected |
| Architecture review | 7 | 7.3 | Quarterly or before major releases |
| Security review | 7 | 7.4 | Before new data, tools, or authority |
| Operational readiness | 7 | 7.5 | Before going live and at major changes |
| Agent lifecycle | 7 | 7.6 | From conception to retirement |

## 7.9 Glossary of terms {#sec-glossary-ref}

This section provides a quick reference for the key terms used throughout this document.

GLOSSARY: system boundary | The set of components, data, and authority that belongs to the agent system, distinct from the environment it operates in.
GLOSSARY: trust boundary | The interface across which a component assumes a level of trust about another component's behavior.
GLOSSARY: primitive | One of the four irreducible components of an agent: state, tools, memory, or control.
GLOSSARY: state | The set of information the agent holds about the world at a given moment, within a single execution cycle.
GLOSSARY: tool | A function the agent can invoke to observe or affect its environment, mediated by the tool registry.
GLOSSARY: memory | The mechanism by which the agent persists knowledge across time, distinct from ephemeral state.
GLOSSARY: control loop | The mechanism by which the agent decides what to do next, with governors for budget, error, approval, and scope.
GLOSSARY: output caging | The practice of rejecting tool-output writes unless the resolved path is inside a designated boundary.
GLOSSARY: hash-bound approval | An approval that binds to the SHA-256 digest of the action payload, preventing substitution.
GLOSSARY: propose-approve-execute | A control loop pattern where actions are proposed by the agent, approved by a human, and executed with a receipt.
GLOSSARY: fail-closed | A design property where an invalid or missing input causes the system to enter the safest mode, not the most capable.
GLOSSARY: entitlement | A signed file that controls the active capability tier, verified on load and tenant-bound.
GLOSSARY: quota | A local ledger that tracks a resource allowance and prevents consumption beyond the allowance.
GLOSSARY: provenance | Metadata that traces an output back to its inputs: model, tools, approvals, and action hash.
GLOSSARY: audit trail | An append-only, tamper-evident record of every action with a side effect.
GLOSSARY: ADR | Architecture Decision Record: a short document recording a decision, its context, alternatives, and rationale.
GLOSSARY: STRIDE | A threat model framework: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.
GLOSSARY: EchoProvider | An offline default LLM provider that returns a deterministic response without any network call.


## 7.10 Worked example: applying the full framework {#sec-worked}

This section applies the full framework -- boundary, primitives, failure, observability, decisions, patterns, and protocols -- to a hypothetical agent system. The example is labeled HYPOTHETICAL and is not a report of a specific real system.

### Scenario {#sec-worked-scenario}

A company is building an agent that helps software engineers review pull requests. The agent reads a pull request from the version control system, analyzes the changes, and produces a review comment for a human reviewer to approve and post. The agent runs on a cloud server and uses a cloud LLM for analysis.

### Boundary {#sec-worked-boundary}

The interior includes the agent's state (the current pull request, the analysis result, the draft review), its tools (the PR reader, the LLM caller, the review poster), its memory (the review history, the coding guidelines), and its control loop (read, analyze, draft, submit).

The interfaces are: the version control API (read PR), the LLM API (analyze), the human review interface (submit draft), and the review poster (post approved review). The trust levels: the VCS API is trusted (internal), the LLM API is untrusted (external), the human review is trusted (human gate), and the review poster is critical (external side effect).

The authority chain: the human reviewer is the principal. They grant the agent authority to read PRs, analyze them, and draft reviews. The agent does not have authority to post reviews -- that is held by the human, who approves and posts.

### Primitives {#sec-worked-primitives}

State: a typed object with fields for the PR ID, the diff content, the analysis result, and the draft review. The state is per-session and persisted to a local store at session boundaries.

Tools: the PR reader is a scoped reader (reads one PR by ID), the LLM caller is a budget-limited caller (tracks token cost), the review poster is a human-gated executor (requires approval before posting). Each tool is registered in the tool registry with scope, input schema, and output boundary.

Memory: the review history is persisted in a cloud database with strong consistency (PostgreSQL). The coding guidelines are persisted in a configuration store. The retention policy keeps review history for 90 days and guidelines indefinitely.

Control: the loop is synchronous (read, analyze, draft, submit, wait for approval). The budget governor limits the loop to 10 iterations (10 comments per PR), 120 seconds wall-clock, and 10,000 tokens per session. The approval governor requires human approval before posting.

### Failure {#sec-worked-failure}

State failures: invalid state (the PR ID does not exist) is detected by the PR reader and returned as a structured error. Stale state (the PR was updated after the agent read it) is detected by a freshness check that compares the PR's last-modified timestamp.

Tool failures: the PR reader may fail if the VCS API is unavailable (transient, retry 3 times). The LLM caller may fail if the API is rate-limited (transient, retry with backoff) or if the token budget is exhausted (permanent, escalate). The review poster may fail if the human rejects the draft (permanent, log the rejection and terminate).

Memory failures: the cloud database may be unavailable (transient, retry). A stale coding guideline is detected by a freshness check. Data loss is prevented by database backups.

Control failures: an infinite loop is prevented by the iteration budget (10 comments max). Thrashing is prevented by the error governor (escalate after 3 retries with the same error).

### Observability {#sec-worked-obs}

Logs: every tool invocation is logged with the tool name, input hash, output hash, duration, and status. Every approval is logged with the action hash, approver, decision, and reason. Every state transition is logged with the field name and the old and new value hashes.

Traces: each review session produces a trace with a session span, a PR reader span, an LLM call span, a draft span, and an approval span. The trace is propagated through the control loop.

Metrics: session duration (p50, p95), error rate, token cost per session, approval rate, rejection reason distribution, time-to-approval.

Audit trail: every posted review is recorded in an append-only audit table with the PR ID, the review content hash, the approver, the timestamp, and the action hash.

Provenance: every review comment carries provenance metadata (the PR ID, the LLM model, the token count, the approval hash) that is stored alongside the comment.

### Decisions {#sec-worked-decisions}

Build vs. compose: compose. The VCS client, the LLM client, and the database are existing libraries; the control loop, the approval gate, and the tool registry are custom.

Stateful vs. stateless: stateful at the session level (the agent maintains context within a review session), stateless at the instance level (any instance can serve any session by loading the session state from the database).

Synchronous vs. asynchronous: synchronous. The human approval is the bottleneck, and asynchronicity would not improve throughput.

Local vs. cloud: cloud. The agent runs on a cloud server and uses cloud services. The boundary is larger than a local-first system, but the STRIDE threat model addresses each trust boundary.

Human-in-the-loop: before every action with a side effect. The agent can read and analyze autonomously but cannot post without human approval.

Security: API key authentication for the VCS and LLM APIs. Tool scope enforcement for the tool registry. Encryption in transit (TLS) and at rest (database encryption).

### Patterns {#sec-worked-patterns}

The propose-approve-execute pattern is adopted: the agent proposes a review comment, the human approves, and the comment is posted. The hash-bound approval binds the approval to the hash of the review content. The output caging cages the review to the designated PR (the agent cannot post to a different PR). The budget governor limits the token cost per session.

### Protocols {#sec-worked-protocols}

The pre-deployment checklist is completed before the first deployment. The incident response protocol is documented for the case where the agent posts an incorrect review (rollback: delete the comment, notify the reviewer). The architecture review is scheduled quarterly. The security review is conducted before adding new tools or data sources.

TABLE: tab-worked-summary | Worked example summary
| Dimension | Decision | Key artifact |
|:----------|:---------|:--------------|
| Boundary | Cloud, single-tenant, human-gated | Boundary declaration |
| State | Typed, per-session, PostgreSQL | State specification |
| Tools | Scoped reader, budget caller, human-gated executor | Tool registry |
| Memory | Cloud database, strong consistency, 90-day retention | Memory specification |
| Control | Synchronous, 10-iteration budget, 120s wall-clock | Control specification |
| Failure | Transient retry, permanent escalate, critical contain | Failure catalog |
| Observability | Structured logs, traces, metrics, audit trail | Observability setup |
| Decisions | Compose, stateful session, synchronous, cloud | ADRs |
| Patterns | Propose-approve-execute, hash-bound, caged, budgeted | Pattern adoption |
| Protocols | Pre-deployment, incident, review, security | Protocol documents |

## 7.11 Cross-cutting concerns {#sec-cross-cutting}

Cross-cutting concerns are the issues that span multiple chapters and cannot be assigned to a single dimension. This section addresses the cross-cutting concerns that affect boundary, primitives, failure, observability, decisions, and patterns simultaneously.

### Performance {#sec-performance}

Performance is a cross-cutting concern because it affects every primitive: state access latency, tool execution time, memory read/write speed, control loop overhead. Performance is not a feature that is added after the system works -- it is a property that is designed into the primitives from the start.

The performance budget for a production agent system is:

- State access: less than 10ms for a local read, less than 50ms for a remote read.
- Tool execution: less than 1s for a local tool, less than 5s for a remote API call.
- Memory read: less than 10ms for a local read, less than 50ms for a remote read.
- Control loop overhead: less than 100ms per iteration (excluding tool execution and model call time).
- Model call: less than 5s for a standard prompt, less than 30s for a long context.

The performance budget is not a guarantee -- it is a target. When the target is not met, the performance gap is a defect that should be diagnosed and remediated, not accepted as "the agent is slow."

### Security as a cross-cutting concern {#sec-security-cross}

Security is not a dimension of the agent system -- it is a property of every dimension. The boundary is a security mechanism. The primitives have security properties (scope enforcement, output caging, input validation). The failure handling has security properties (fail-closed, containment). The observability has security properties (tamper-evident audit trail, provenance verification). The decisions have security properties (security model ADR, security review protocol).

The cross-cutting nature of security means that a security review cannot be a single checkpoint -- it must be woven into every dimension's review. The boundary review checks the threat model. The primitive review checks the tool registry's scope enforcement. The failure review checks the fail-closed behavior. The observability review checks the audit trail's tamper-evidence. The decision review checks the security model ADR. The pattern review checks the fail-closed entitlement. Each review is a security review for its dimension, and together they form a comprehensive security posture.

The aegis-agent repository treats security as cross-cutting: the approval gate is a security mechanism (prevents unauthorized execution), the output caging is a security mechanism ( prevents unauthorized writes), the entitlement is a security mechanism (prevents unauthorized capability), and the audit trail is a security mechanism (provides accountability). Security is not a separate chapter -- it is woven into every chapter.

### Maintainability {#sec-maintainability}

Maintainability is the ability to change the system without breaking it. It is a cross-cutting concern because it depends on every dimension: the boundary must be updateable (new tools, new data sources), the primitives must be replaceable (new state model, new memory store), the failure handling must be extensible (new failure modes), and the observability must be adaptable (new signals, new alerts).

The maintainability practices are:

1. **Documented interfaces**: Every primitive has a documented interface that can be implemented by a replacement. A primitive without a documented interface is a primitive that cannot be replaced.
2. **Test coverage**: Every primitive has tests that verify its interface contract. A replacement that passes the tests is a replacement that preserves the contract.
3. **Decoupled components**: The primitives are decoupled through their interfaces, not through shared internals. A change to one primitive does not require changes to others.
4. **Versioned schema**: The state, memory, and tool schemas are versioned. A schema change is a migration, not a breaking change. The version is recorded in the schema and checked on load.
5. **Reviewable changes**: Every change is reviewable through the architecture review protocol. A change that bypasses the review is a change that may break the system.

The aegis-agent repository's maintainability is demonstrated by its evolution history: the optional HTTP adapter was added without changing the EchoProvider interface; the entitlement file was added without changing the approval gate; the quota ledger was added without changing the execution path. Each addition was a decoupled change that did not break existing components.

## 7.12 Conclusion {#sec-conclusion}

This document has presented the foundation layer of a production agent system as seven dimensions: boundary, primitives, failure, observability, decisions, patterns, and protocols. Each dimension has been developed with principles, examples, diagrams, tables, checklists, and decision frameworks. The aegis-agent repository at `https://github.com/aminazimi42-coder/aegis-agent` has been used as a living example, with its design choices mapped to the abstract principles.

The foundation layer is not the most visible part of an agent system -- the model, the prompt, and the user interface are more visible. But the foundation layer is the most important part, because it determines whether the system is safe to deploy, observable in operation, and maintainable over time. A system with a strong foundation can survive a weak model; a system with a weak foundation cannot survive a strong model, because the model's capabilities are only as safe as the boundary that contains them.

The principles in this document are not novel -- they are drawn from established software engineering practice, adapted for the specific concerns of agent systems. The boundary is a standard concept from systems engineering. The primitives are a standard decomposition from agent theory. The failure modes are a standard taxonomy from reliability engineering. The observability is a standard practice from site reliability engineering. The decision frameworks are a standard practice from architecture. The patterns are a standard concept from software design. The checklists and protocols are a standard practice from operations.

What is novel is not the individual principles but their application to agent systems as a coherent framework. The seven dimensions are not independent -- they are interdependent, and the strength of the foundation layer depends on the strength of all seven together. A system with a strong boundary but weak observability is a system that fails silently. A system with strong observability but weak failure handling is a system that detects failures but cannot recover. A system with strong failure handling but weak decisions is a system that recovers from failures but cannot evolve.

The aegis-agent repository is one concrete implementation of all seven dimensions. It is not the only implementation, and it is not the right implementation for every system. But it is an inspectable, documented, and tested implementation that a reader can study to understand how the principles translate to code. The repository is at `https://github.com/aminazimi42-coder/aegis-agent`.

KEY: Chapter summary. This document presents the foundation layer of a production agent system as seven interdependent dimensions, each developed with principles, examples, and protocols. The aegis-agent repository provides a concrete, inspectable implementation. The foundation layer determines whether an agent system is safe, observable, and maintainable -- and its strength depends on all seven dimensions together, not any one in isolation.

 A checklist is a finite, ordered list of verifiable items; a protocol is a finite, ordered sequence of steps. The pre-deployment checklist, incident response protocol, architecture review protocol, security review protocol, operational readiness checklist, and agent lifecycle protocol together form the operational backbone of a production agent system. Each artifact is stored alongside the code, version-controlled, and reviewed at defined milestones.
