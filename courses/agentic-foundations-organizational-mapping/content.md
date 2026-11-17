# Chapter 1: What Agentic Systems Actually Are — and What They Are Not

OBJECTIVES: Distinguish agentic systems from non-agentic automation with measurable criteria. || Classify any system on the autonomy spectrum using observable signals. || Identify the architectural components that make a system agentic versus merely automated. || Diagnose common anti-patterns in agent deployments using a structured assessment.

## 1.1 Defining Agency in Software Systems

Agency in software is not a binary property. A system possesses agency when it pursues goals through self-directed action selection within an environment it does not fully control. This definition has four load-bearing terms, each of which must be present for the system to qualify as agentic.

Goal-directedness means the system operates toward an objective that is specified abstractly rather than as a fixed sequence of steps. The system must translate the objective into concrete actions at runtime. A pipeline that executes steps A through F in order is not goal-directed — the objective and the execution path are identical. A system that receives "resolve the customer ticket" and independently decides which tools to call, in what order, to achieve resolution is goal-directed.

Environmental interaction means the system observes and acts upon a world whose state it does not fully determine. The environment changes independently of the system, and the system must adapt its behavior to those changes. A function that transforms input to output does not interact with an environment. A system that queries a database, reads API responses, and adjusts its plan based on what it finds does.

Autonomy means the system selects its actions from a space of alternatives without requiring human approval for each individual action. The key question is not whether a human can intervene but whether the human must approve each step. A system that proposes actions and waits for a human to approve every one before executing is a recommender, not an autonomous agent — though it may become autonomous when the approval requirement is relaxed to a sampling or exception-based regime.

Adaptivity means the system modifies its behavior based on observed outcomes. A fixed decision tree does not adapt. A system that adjusts its strategy after detecting that its previous approach failed exhibits adaptivity. Reinforcement learning is one mechanism for adaptivity, but not the only one: a system that detects failures and switches to a fallback strategy is adaptive even without learning weights.

A system that lacks any of these four properties is not agentic. A system that possesses all four is agentic to some degree. The degree depends on the autonomy spectrum discussed in the next section.

### The Four-Property Audit

Apply this audit to any system claiming to be agentic. Each property is either present, partial, or absent. A system with all four properties present is agentic; a system with any property absent is not.

| Property | Present | Partial | Absent |
|----------|---------|---------|--------|
| Goal-directedness | System translates objectives into actions at runtime | System selects from predefined plans but chooses among them | System executes a fixed sequence |
| Environmental interaction | System reads and responds to environmental state | System reads state but cannot respond to unexpected changes | System transforms input to output without observation |
| Autonomy | System selects actions without per-step approval | System selects actions but requires approval for some classes | System requires human approval for every action |
| Adaptivity | System modifies behavior based on observed outcomes | System has fallback strategies but does not learn | System follows a fixed decision tree |

A system scoring "partial" on autonomy and "present" on the other three is still agentic — the autonomy is bounded by an approval gate. A system scoring "absent" on any property is not agentic, regardless of how sophisticated its other components are. An LLM that generates text without calling tools, without pursuing goals, and without adapting to outcomes is not agentic even if it produces intelligent-sounding output.

## 1.2 The Autonomy Spectrum: From Tool Use to Self-Direction

Autonomy is not a switch. It is a spectrum with measurable levels, each defined by the locus of decision authority and the conditions under which a human can intervene. The following six levels provide a classification framework that an engineering team can use to specify precisely how much autonomy a system has and where the boundaries sit.

### Level 0: Deterministic Automation

The system executes a fixed sequence of operations. No decisions are made at runtime. If any step fails, the sequence halts and a human resolves the failure. The system has no awareness of its objective — it does not know what it is trying to achieve, only what operations to perform.

Detection signal: the system's behavior is identical regardless of input content. It performs the same operations on every input. There is no branching logic beyond success or failure of the previous step.

Example: a cron job that downloads a file, transforms its columns, and uploads it to a warehouse. If the download fails, the job exits with an error code. No alternative path is selected.

### Level 1: Conditional Automation

The system executes one of several predefined paths based on input conditions. The decision space is finite and known at design time. Each path is a fixed sequence, but the system selects which path to follow based on observed conditions.

Detection signal: the system branches on input conditions but does not compose new paths. The set of possible execution paths is enumerable and closed.

Example: a CI pipeline that runs different test suites based on which files changed. The paths are predefined, but the selection is runtime.

### Level 2: Assisted Execution

The system proposes actions and a human approves each action before execution. The system does not execute without approval. The human is the final authority for every decision, but the system does the work of identifying what actions are available and which it recommends.

Detection signal: every action the system takes passes through a human approval gate before execution. The system cannot act without explicit human consent for each action.

Example: a code review assistant that proposes changes to a pull request. The changes are not applied until a human reviewer approves them. The assistant identifies problems and suggests fixes, but it cannot merge or modify the repository without human approval.

### Level 3: Bounded Autonomy

The system selects and executes actions autonomously within a defined scope. Human approval is required only for actions outside the scope or for actions flagged by the safety system. The system operates independently within its bounds and escalates to humans when it encounters situations it is not authorized to handle.

Detection signal: the system acts without per-step approval but has a well-defined scope beyond which it escalates. The escalation boundary is explicit and enforced.

Example: an agent that can read and query databases, generate reports, and send notifications within a project, but requires human approval to modify production data, access external APIs, or incur costs above a threshold.

### Level 4: Supervised Autonomy

The system operates autonomously across its full scope, but a human reviews its actions after the fact. The system does not wait for approval before acting, but its actions are logged, audited, and subject to after-the-fact review. If the review identifies problems, the system's behavior is corrected for future operations.

Detection signal: the system acts without prior approval, but all actions are logged and subject to retrospective review. There is a feedback loop from review to behavior correction.

Example: an agent that triages and resolves customer support tickets. It acts independently, but a sample of its resolutions is reviewed weekly. If the review identifies systematic errors, the agent's prompts or rules are adjusted.

### Level 5: Full Autonomy

The system operates without human approval or review for individual actions. Humans set objectives and constraints at design time, and the system pursues those objectives within the constraints without operational human involvement. The system is expected to handle novel situations autonomously, including situations not anticipated at design time.

Detection signal: no human is in the operational loop. Human involvement is limited to objective-setting and constraint-design at deployment time. The system handles all runtime situations independently.

Example: an autonomous trading system that operates within risk limits set by the firm but selects and executes all trades independently, including in market conditions not seen during development.

### Choosing the Autonomy Level

The autonomy level is not higher-is-better. Each level carries tradeoffs that must be evaluated against the organizational context, the cost of errors, and the speed requirements of the task.

| Level | Decision speed | Error cost tolerance | Human oversight | Suitable when |
|-------|---------------|----------------------|-----------------|--------------|
| 0 | Slow (human-paced) | Any error halts | Full | Deterministic processes with known inputs |
| 1 | Medium | Moderate | Branch selection | Well-understood domains with finite paths |
| 2 | Human-paced | Low | Per-action approval | High-stakes actions, novel domains, regulatory compliance |
| 3 | Fast within bounds | Moderate at boundary | Escalation only | Mature domains with clear scope boundaries |
| 4 | Fast | Moderate | After-the-fact | High-volume, low individual stakes, reviewable outcomes |
| 5 | Real-time | Must be low | Design-time only | Domains where human latency is unacceptable |

The most common error in agent deployment is selecting a higher autonomy level than the task warrants. A system at Level 3 that should be at Level 2 will execute actions that should have required approval. A system at Level 4 that should be at Level 3 will accumulate unreviewed errors until they become systemic. Match the level to the task, not to the ambition.

## 1.3 Agentic vs Non-Agentic: A Classification Framework

Many systems described as "AI agents" or "agentic" fail the four-property audit. This section provides a classification framework that engineers can apply to any system to determine whether it is genuinely agentic, partially agentic, or not agentic.

### The Classification Decision Tree

Apply these questions in order. Each answer narrows the classification.

1. Does the system select its actions at runtime from a space of alternatives? If no, it is deterministic automation (Level 0 or 1). If yes, proceed.

2. Does the system pursue an objective that is more abstract than the sequence of steps it executes? If no, it is a workflow engine. If yes, proceed.

3. Does the system observe and respond to environmental state that it does not fully control? If no, it is a function approximator. If yes, proceed.

4. Does the system modify its behavior based on observed outcomes? If no, it is an open-loop controller. If yes, proceed.

5. Does the system execute actions without requiring human approval for each action? If no, it is an assistant or recommender. If yes, it is an autonomous agent.

A system that answers "yes" to questions 1 through 4 but "no" to question 5 is at Level 2 (assisted execution). It is agentic in the sense that it pursues goals adaptively in an environment, but it lacks the autonomy component. Whether this qualifies as "agentic" depends on the organizational definition — but it should be classified as Level 2, not Level 3, to avoid overstating its capabilities.

### Common Misclassifications

| System type | Often called | Actual classification | Why |
|-------------|-------------|----------------------|-----|
| LLM chatbot | "AI agent" | Not agentic | No goal pursuit, no environmental interaction, no autonomy |
| LLM with tool calling | "Agentic LLM" | Partially agentic | Has environmental interaction but may lack goal-directedness and adaptivity |
| RAG pipeline | "Agentic RAG" | Not agentic | Fixed sequence: retrieve, augment, generate. No runtime action selection. |
| LangChain chain | "Agent" | Depends on configuration | A chain with a fixed sequence is not agentic. A ReAct loop with runtime tool selection is partially agentic. |
| AutoGPT-style system | "Autonomous agent" | Agentic (Level 3-5) | Has all four properties, though quality and reliability vary |
| Human-in-the-loop system | "Agentic workflow" | Level 2 (assisted) | Has goal-directedness and adaptivity but not autonomy |

The pattern in these misclassifications is conflating intelligence with agency. An LLM is intelligent in the sense that it produces coherent, contextually relevant text. But intelligence is not agency. A system can be highly intelligent (produces excellent output) and not agentic (does not pursue goals, does not interact with an environment, does not act autonomously). Conversely, a system can be agentic with modest intelligence — a simple rule-based agent that autonomously manages a queue is agentic at Level 3 even if its decision logic is basic.

### Why the Distinction Matters

The distinction between agentic and non-agentic is not academic. It determines how you design safety, how you assign responsibility, and how you measure success. A non-agentic system's behavior is predictable because it follows a fixed path — safety is about ensuring the path is correct. An agentic system's behavior is emergent because it selects actions at runtime — safety is about constraining the selection space and detecting when the system selects poorly.

If you design safety for a Level 2 system but deploy it as Level 3, you have safety infrastructure for a world where humans approve every action, but the system is now acting without that approval. The safety model does not match the deployment model. This mismatch is the most common cause of agent-related incidents in production.

## 1.4 Architectural Anatomy: Components of an Agent

An agentic system has identifiable architectural components, each with a specific role. Understanding these components is prerequisite to assessing capabilities, designing constraints, and diagnosing failures. The following model is a functional decomposition — the actual implementation may combine or distribute components differently, but every agentic system must perform each function.

### The Planner

The planner translates an objective into a sequence of actions. It receives a goal, decomposes it into sub-goals, and determines what actions to take and in what order. The planner is the locus of goal-directedness: it is what makes the system pursue an objective rather than execute a script.

Planning strategies vary along a spectrum:

- **Fixed-plan execution**: The system has a predetermined plan for each objective type. The planner selects which plan to execute but does not modify the plan at runtime. This is Level 1 autonomy.

- **Template-based planning**: The system has a library of plan templates and selects one based on the objective. The template defines the structure, but parameters are filled at runtime. This is Level 2 or Level 3.

- **Dynamic planning**: The system constructs a plan at runtime by reasoning about the objective, available tools, and environmental state. The plan is not predetermined — it is generated from the system's understanding of the goal and the available actions. This is Level 3 or higher.

- **Reactive planning**: The system does not construct a complete plan upfront. Instead, it selects the next action based on the current state and the objective, then re-plans after each action. This is common in systems that operate in environments with high uncertainty.

The planner's quality determines the system's effectiveness. A weak planner produces plans that are syntactically correct but semantically wrong — it sequences actions that individually make sense but collectively fail to achieve the objective. Diagnosing planner failures requires examining the plan before execution, not just the outcome.

### The Executor

The executor carries out the actions selected by the planner. It interfaces with external systems — databases, APIs, file systems, human interfaces — and reports the results back to the planner. The executor is the system's hands: it is the component that actually does things in the world.

The executor's responsibilities include:

- Translating abstract actions (selected by the planner) into concrete operations on external systems.
- Handling execution failures and reporting them to the planner with enough detail for re-planning.
- Enforcing safety constraints on execution — rate limits, scope restrictions, data redaction.
- Logging all actions for audit and post-hoc analysis.

A common architectural error is giving the executor too much intelligence. The executor should be a dumb interface: it receives an action, performs it, and returns a result. If the executor makes decisions, the system has two planners, and they will conflict. Keep decision logic in the planner; keep the executor as a thin adapter.

### Memory

Memory stores information that persists across actions and sessions. An agentic system needs memory for three purposes:

- **Working memory**: Holds the current plan, intermediate results, and context relevant to the current task. This is the system's scratchpad. It is typically implemented as a context window in the LLM or as a structured data store that is read at the start of each planning step.

- **Episodic memory**: Records past actions and their outcomes. This enables the system to learn from experience — recognizing when a previous approach worked or failed and adjusting accordingly. Episodic memory is the basis of adaptivity.

- **Semantic memory**: Stores knowledge about the environment, the available tools, and the domain. This is the system's reference material. It may include tool documentation, domain knowledge, and operational constraints.

Without working memory, the system cannot maintain state across actions within a task. Without episodic memory, the system repeats its mistakes. Without semantic memory, the system must rediscover its environment on every invocation. A system with only working memory is stateless across sessions — it cannot learn, only act.

### Tool Interface

The tool interface defines the set of actions the system can take. It is the boundary between the agent and its environment. Each tool is an action the system can perform: query a database, send a message, read a file, call an API, create a ticket, run a test.

The tool interface has three design dimensions:

- **Granularity**: Are tools coarse (high-level actions like "deploy the service") or fine (low-level actions like "run this shell command")? Coarse tools constrain the system's action space but are safer. Fine tools give the system more flexibility but increase the risk of harmful actions.

- **Safety wrapping**: Does each tool enforce its own safety constraints (input validation, rate limiting, scope checking), or does the safety logic live in a separate layer? Per-tool safety wrapping is more robust but harder to maintain. Centralized safety is easier to maintain but may miss tool-specific edge cases.

- **Observability**: Can the system's tool usage be inspected after the fact? Every tool call should produce a log entry with the action, the inputs, the outputs, and the timestamp. Without this, post-hoc debugging is impossible.

### Safety Guardrails

Safety guardrails constrain the system's behavior to keep it within an acceptable envelope. They operate at two levels:

- **Action-level guardrails**: Constraints on individual actions. These include input validation, rate limiting, scope restrictions, and human approval gates. Action-level guardrails prevent the system from taking a single harmful action.

- **Plan-level guardrails**: Constraints on the overall plan. These include time budgets, cost ceilings, step count limits, and forbidden action combinations. Plan-level guardrails prevent the system from pursuing a harmful strategy even if each individual action is benign.

Safety guardrails are not optional. A system without guardrails is not an agent — it is an uncontrolled process. The design of guardrails is the subject of Chapter 3.

## 1.5 Detection Signals: Diagnosing Agentic Behavior

When assessing whether a system is genuinely agentic, do not read the vendor's documentation or the team's intent. Read the system's behavior. The following signals are observable properties that indicate agentic behavior. Each signal has a measurement protocol that produces a boolean or categorical result.

### Signal 1: Runtime Branching

Does the system select between different execution paths at runtime based on observed conditions?

Measurement protocol: instrument the system's execution and collect the set of execution paths over N invocations. If the set has cardinality 1, the system does not branch at runtime. If the set has cardinality greater than 1, the system branches. Examine whether the branching is based on environmental conditions (agentic) or on input type alone (conditional automation).

### Signal 2: Tool Selection Adaptivity

Does the system select different tools for the same objective when environmental conditions change?

Measurement protocol: present the system with the same objective under two different environmental conditions (for example, one where a database is accessible and one where it is not). If the system selects different tools or takes different actions, it exhibits tool selection adaptivity. If it attempts the same actions and fails, it does not.

### Signal 3: Plan Revision After Failure

Does the system revise its plan when an action fails?

Measurement protocol: inject a failure into one of the system's tool calls (for example, return an error from a database query). Observe whether the system retries with a different approach, switches to a fallback tool, or halts with the error. Plan revision after failure is a strong signal of adaptivity.

### Signal 4: Autonomous Action Without Approval

Does the system execute actions without requiring human approval for each action?

Measurement protocol: trace the system's execution path and identify every point where the system pauses for human input. If the system pauses before every action, it is at Level 2. If it pauses only at defined boundaries, it is at Level 3. If it never pauses for human input during execution, it is at Level 4 or 5.

### Signal 5: State Persistence Across Sessions

Does the system retain information from previous sessions and use it to improve its behavior?

Measurement protocol: run the system on a task, then run it on the same task again in a new session. If the system's behavior changes (improves, adjusts, or references the previous run), it has episodic memory and adaptivity. If its behavior is identical, it does not.

### Signal 6: Novel Situation Handling

Does the system handle situations that were not anticipated in its design?

Measurement protocol: present the system with a situation outside its training or design envelope — for example, a tool that returns an unexpected format, an objective that requires combining tools in an unanticipated order, or an environment state that contradicts its assumptions. If the system degrades gracefully (produces a partial result, escalates, or switches to a safe fallback), it exhibits novel situation handling. If it crashes, loops, or produces harmful output, it does not.

### Detection Signal Matrix

| Signal | Present means | Absent means | Measurement cost |
|--------|--------------|-------------|-------------------|
| Runtime branching | System adapts to conditions | System follows fixed paths | Low — instrument execution paths |
| Tool selection adaptivity | System responds to environment | System tries same tools regardless | Medium — requires controlled environment |
| Plan revision after failure | System learns from failure within session | System halts or loops on failure | Low — inject one failure |
| Autonomous action | System operates without per-step approval | System requires human per step | Low — trace execution |
| State persistence | System improves across sessions | System is stateless across sessions | Medium — requires two sessions |
| Novel situation handling | System degrades gracefully under surprise | System fails under surprise | High — requires novel scenarios |

A system with all six signals present is unambiguously agentic. A system with signals 1 through 4 present but 5 and 6 absent is agentic within a single session but lacks cross-session learning and robustness to novelty. This is a common profile for production LLM-based agents: they are agentic in the moment but do not learn across sessions or handle unexpected situations well.

## 1.6 Common Misconceptions and Anti-Patterns

The following anti-patterns are recurring failure modes in agent deployments. Each is presented as a post-mortem: the pattern, what went wrong, and the diagnostic that should have caught it.

### Anti-Pattern 1: The LLM Wrapper

The team wraps an LLM in a tool-calling framework, gives it a system prompt that says "you are an autonomous agent," and deploys it. The system calls tools, produces output, and appears agentic. But the system has no goal representation, no plan, no memory, and no adaptivity. It is an LLM with tools, not an agent.

What went wrong: the team conflated tool calling with agency. Tool calling is a mechanism that enables environmental interaction, but it does not provide goal-directedness, autonomy, or adaptivity. The system follows the LLM's next-token prediction, not a goal.

Diagnostic: apply the four-property audit. The system will fail on goal-directedness (the "goal" is implicit in the prompt, not represented as a state the system pursues), adaptivity (the system does not modify behavior based on outcomes — it regenerates from scratch each time), and possibly autonomy (if every tool call requires a prompt response, the human is driving).

Remediation: add explicit goal representation. Add a planning step that decomposes the goal into sub-goals before action selection. Add memory that persists outcomes across invocations. The tool-calling LLM becomes the planner component of a larger agent architecture.

### Anti-Pattern 2: The Autonomy Trap

The team deploys a system at Level 4 (supervised autonomy) when the task warrants Level 2 (assisted execution). The system acts without approval, accumulates errors, and by the time the weekly review catches them, the damage is done. The team did not choose Level 4 deliberately — they started at Level 2 and incrementally removed approval gates until the system operated autonomously, without re-evaluating whether each removal was safe.

What went wrong: the team treated autonomy as a dial they could turn up without changing the safety infrastructure. Each autonomy level requires a different safety model. Level 2 safety is per-action approval. Level 4 safety is retrospective review with feedback loops. The team had Level 2 safety on a Level 4 system.

Diagnostic: audit the approval gates. If the system has fewer approval gates than its autonomy level requires, the safety model is underprovisioned. The gap between the autonomy level and the safety level is the risk surface.

Remediation: either restore the approval gates (lower the autonomy level to match the safety model) or add the safety infrastructure for the current autonomy level (logging, review processes, feedback loops). Do not leave the gap.

### Anti-Pattern 3: The Prompt Carpet

The team addresses every agent failure by adding a rule to the system prompt. The prompt grows to thousands of tokens. The system's behavior becomes inconsistent because the prompt contains contradictory instructions, the LLM's attention is spread across too many rules, and the rules interact in unexpected ways. The system is "agentic" in the sense that it calls tools, but its behavior is governed by an ever-growing prompt that no one fully understands.

What went wrong: the team used the system prompt as a configuration system. Prompts are not configuration — they are soft instructions that the LLM may or may not follow, with unpredictable interactions between rules. As the prompt grows, the probability of following any specific rule decreases.

Diagnostic: count the rules in the system prompt. If the count exceeds 20, the prompt is a carpet. Check for contradictions: are there rules that say "always do X" and "never do X" under different conditions? Extract the rules and build a rule dependency graph. If the graph has cycles or contradictions, the prompt is unmaintainable.

Remediation: move hard rules into code (the executor's input validation, the safety guardrails). Move soft rules into a structured rule system with explicit priorities, not a flat prompt. The system prompt should contain role definition and high-level objectives, not exhaustive behavioral rules.

### Anti-Pattern 4: The Unobservable Agent

The team deploys an agent that operates autonomously but does not log its actions, its plan, or its reasoning. When the agent produces an unexpected result, the team cannot determine why. They can see the output but not the process. Debugging requires re-running the agent and hoping it reproduces the same behavior, which it may not if the agent has any randomness or environmental sensitivity.

What went wrong: the team treated the agent as a black box and did not instrument its internal state. They focused on the output and neglected the process.

Diagnostic: after a failure, ask "can I reconstruct what the agent decided and why?" If the answer requires re-running the agent, the system is unobservable. A properly instrumented agent logs its plan, its action selections, its tool calls with inputs and outputs, and its reasoning at each step.

Remediation: add structured logging at each decision point. Log the plan, each action selection, the action's inputs and outputs, and the post-action state. Store logs in a queryable format, not just flat files. The observability requirements are detailed in Chapter 5.

### Anti-Pattern 5: The Boundary-Free Agent

The team deploys an agent with access to every system in the organization. The agent can read and write to any database, call any API, send messages to any channel. When the agent makes a mistake, the blast radius is the entire infrastructure. The team did not define boundaries because they wanted the agent to be "fully capable."

What went wrong: the team maximized capability at the expense of safety. Without boundaries, every error propagates across the entire system. The agent's error rate does not change, but the impact of each error is maximized.

Diagnostic: list the agent's tool set and the scope of each tool. If every tool has organization-wide scope, the agent has no boundaries. Map each tool to the data and systems it can access. Any tool with write access to production data without a scope restriction is a boundary violation.

Remediation: define a scope for each tool. Restrict database access to specific schemas. Restrict API access to specific endpoints. Restrict message sending to specific channels. The agent should have the minimum scope required to achieve its objectives, not the maximum scope the infrastructure allows.

## 1.7 The Agency Boundary Model

The agency boundary is the line between what the system decides and what the human decides. It is not the same as the security boundary (which controls what the system can access) or the trust boundary (which controls what the system is trusted to do). The agency boundary specifically governs decision authority: which decisions the system makes autonomously and which require human input.

### Boundary Dimensions

The agency boundary has three dimensions:

- **Decision scope**: What classes of decisions can the system make autonomously? Read-only decisions (query a database, analyze a log) are typically safe to automate. Write decisions (modify a record, send a message) require more careful scoping. Irreversible decisions (delete data, deploy code, transfer funds) typically require human approval.

- **Decision consequence**: What is the maximum impact of a single autonomous decision? A decision that affects one record is lower consequence than one that affects an entire database. A decision that costs one cent is lower consequence than one that costs ten thousand dollars. The boundary should be set based on the maximum tolerable consequence of an autonomous decision.

- **Decision reversibility**: Can the decision be undone? A reversible decision (toggling a flag, updating a status) can be made autonomously with lower risk because errors can be corrected. An irreversible decision (deleting data, sending an email, executing a payment) carries higher risk because errors cannot be corrected without external intervention.

### The Boundary Matrix

| Decision class | Scope | Consequence | Reversibility | Boundary |
|----------------|-------|-------------|---------------|----------|
| Read and analyze | Any | None | N/A | Autonomous |
| Write to staging | Staging | Low | High | Autonomous |
| Write to production | Production | Medium | Medium | Approval for high-impact |
| Delete data | Any | High | Low | Always approval |
| External communication | Any | Medium | Low | Approval for first, autonomous for routine |
| Infrastructure changes | Production | High | Variable | Always approval |
| Financial transactions | Any | High | Low | Always approval with amount threshold |
| Access control changes | Any | High | Medium | Always approval |

This matrix is a starting point. Every organization must calibrate it to its own risk tolerance, regulatory requirements, and operational context. The key principle is that the boundary should be set based on the properties of the decision (consequence, reversibility), not on confidence in the system's reliability. A system that is 99 percent reliable at making irreversible financial decisions still makes the wrong decision one time in a hundred — and if the decision is irreversible and high-consequence, that one time is unacceptable.

### Boundary Permeability

Boundaries are not walls — they are semipermeable membranes. A boundary that blocks all decisions of a certain class is a wall, not a boundary. A useful boundary allows the system to escalate when it encounters a decision that exceeds its authority, and allows a human to delegate authority back to the system when the human is confident.

Permeability is controlled by escalation and delegation:

- **Escalation**: When the system encounters a decision outside its authority, it does not halt — it escalates. It packages the decision context (what it wants to do, why, what the alternatives are) and presents it to a human. The human decides, and the system continues.

- **Delegation**: A human can temporarily expand the system's authority. If the human is confident that the system can handle a class of decisions, the human delegates that authority to the system for a time-limited period. After the delegation expires, the system escalates again.

The escalation-delegation cycle is the mechanism that makes bounded autonomy practical. Without it, the system is either too restricted (it escalates everything and the human becomes a bottleneck) or too free (it never escalates and errors accumulate). With it, the system starts conservative and expands its authority as trust accumulates.

## 1.8 Constraint Envelope Design

A constraint envelope is the set of rules that bound the system's behavior. Every agentic system operates within a constraint envelope, whether the envelope is explicitly designed or implicit. An implicit envelope — "the system does what the prompt says" — is fragile and unenforceable. An explicit envelope — "the system's executor checks each action against a rule set before execution" — is robust and auditable.

### Constraint Types

Constraints fall into four categories, each with a different enforcement mechanism:

- **Hard constraints**: Violations are impossible because the execution path that would violate them does not exist. The executor does not have a tool that can perform the constrained action. Example: the system cannot delete production data because the executor's tool set does not include a delete operation for production databases.

- **Soft constraints**: Violations are possible but detected and blocked before execution. The executor checks each action against the constraint set and refuses to execute actions that violate constraints. Example: the system proposes a write to a production database, the executor checks the scope, and the write is blocked because it exceeds the system's authority.

- **Advisory constraints**: Violations are possible, detected, and logged but not blocked. The system can violate the constraint, and the violation is reported for review. Example: the system sends a message to a channel it has not used before. The action is allowed but flagged for review.

- **Monitored constraints**: Violations are detected after the fact through analysis of logs and metrics. The system can violate the constraint, and the violation is caught during review. Example: the system's total API spending exceeds a daily budget. The overspend is detected during the daily review and the budget is adjusted.

### The Constraint Hierarchy

Hard constraints are the strongest — they make violations impossible. Soft constraints are next — they block violations before execution. Advisory constraints are weaker — they log but do not block. Monitored constraints are the weakest — they detect violations after the fact.

The hierarchy is a defense-in-depth strategy. The most dangerous actions should be covered by hard constraints (make them impossible). The next tier should be covered by soft constraints (block them before execution). The remaining actions should be covered by advisory and monitored constraints (detect and review).

A common error is relying on a single constraint type for all actions. A system that uses only soft constraints (prompt-based rules) has no hard constraints — every rule is violable because the LLM can generate output that ignores the rule. A system that uses only hard constraints (removing all tools that could cause harm) is safe but useless — the system cannot take any meaningful action.

### Designing the Envelope

The constraint envelope should be designed top-down, starting from the system's objectives and working backward to the constraints:

1. List the system's objectives. What is the system trying to achieve?

2. For each objective, list the actions the system must take to achieve it. What tools does it need? What data must it access?

3. For each action, identify the failure modes. What can go wrong? What is the consequence of each failure?

4. For each high-consequence failure mode, design a hard constraint (make the failure impossible) or a soft constraint (block it before execution).

5. For each medium-consequence failure mode, design an advisory constraint (log it for review).

6. For each low-consequence failure mode, design a monitored constraint (detect it in aggregate).

7. Test the envelope: can the system achieve its objectives within the constraints? If not, the constraints are too tight — relax them deliberately, not by removing them.

This design process produces a constraint envelope that is tight where it needs to be (high-consequence actions) and loose where it can be (low-consequence actions). The system is capable within its envelope and safe at its boundaries.

### The Envelope Verification Checklist

Before deploying an agent, verify the constraint envelope with the following checklist. Each item should be answered with evidence, not assertion.

- [ ] Every tool in the system's tool set has a documented scope restriction.

- [ ] Every high-consequence action (irreversible, high-cost, external communication) has a hard or soft constraint.

- [ ] The system cannot access data or systems outside its documented scope.

- [ ] The system's spending is capped by a hard constraint (API costs, cloud costs).

- [ ] The system's rate of action is capped by a soft constraint (actions per minute, actions per session).

- [ ] Every action is logged with timestamp, action type, inputs, outputs, and decision context.

- [ ] The logs are queryable — a human can search for actions by type, by time, by outcome.

- [ ] The system escalates to a human when it encounters a decision outside its authority.

- [ ] The escalation includes enough context for the human to make an informed decision.

- [ ] The system's constraints are enforced in code, not in prompt text.

- [ ] A test suite verifies that each constraint fires when violated.

- [ ] The constraint envelope has been reviewed by a person who did not design it.

## 1.9 The Agency Maturity Model

Agency is not deployed — it is earned. An agent that starts at Level 3 (bounded autonomy) on day one is a risk, not a capability. The agency maturity model describes the progression from initial deployment to full autonomy, with evidence required at each step.

### The Maturity Progression

| Stage | Autonomy level | Duration | Evidence required to advance |
|-------|---------------|----------|------------------------------|
| Initial deployment | Level 2 (assisted) | 30 days | Success rate above 90%, no SEV1 incidents |
| Supervised operation | Level 2 (assisted) with batch approval | 60 days | Success rate above 92%, no SEV2 incidents, approver fatigue below threshold |
| Bounded autonomy | Level 3 (bounded) | 90 days | Success rate above 95%, escalation rate below 10%, no SEV1 incidents in 60 days |
| Expanded autonomy | Level 3 with wider scope | 90 days | All Level 3 criteria plus constraint envelope tested and reviewed |
| Supervised full autonomy | Level 4 (supervised) | 180 days | Success rate above 95%, review sample shows no systematic errors, goal alignment verified |
| Full autonomy | Level 5 (fully autonomous) | Ongoing | All Level 4 criteria plus organizational maturity at Level 4, regulatory approval if applicable |

Each stage has a minimum duration. The duration is not a waiting period — it is an observation period. During the period, the agent's behavior is monitored, incidents are analyzed, and the team accumulates evidence that the agent can handle the next level of autonomy.

### The Advancement Decision

Advancement from one stage to the next is a decision, not a default. The decision is based on:

1. **Evidence**: Has the agent met the success criteria for the current stage? The success criteria are quantitative — success rate, incident count, escalation rate, override rate.

2. **Incident history**: Have there been incidents that suggest the agent is not ready for more autonomy? A single SEV1 incident in the observation period blocks advancement, regardless of the overall success rate.

3. **Approver feedback**: The humans who have been approving the agent's actions have direct experience with its decision quality. Their feedback is a signal — if they report that the agent's proposals are consistently good, advancement is justified. If they report concerns, advancement is blocked.

4. **Constraint readiness**: Does the constraint envelope support the next autonomy level? Level 3 requires a tested constraint envelope. Level 4 requires a tested envelope plus retrospective review processes. Level 5 requires all of the above plus predictive monitoring.

5. **Organizational maturity**: Is the organization ready to operate the agent at the next level? Level 4 requires Level 3 organizational maturity (optimized operations). Level 5 requires Level 4 (predictive operations).

### The Regression Decision

Advancement is reversible. If the agent's performance degrades after advancement, the agent regresses to the previous stage. Regression is not a failure — it is a correction. The regression decision is based on:

- **Success rate drop**: If the success rate drops below the threshold for the current stage, regress.
- **Incident occurrence**: If a SEV1 or SEV2 incident occurs that would not have occurred at the previous stage, regress.
- **Approver recommendation**: If the approvers recommend regression based on observed behavior, regress.
- **Constraint failure**: If the constraint envelope proves insufficient at the current stage, regress and tighten the envelope.

Regression is documented with the same rigor as advancement: the evidence, the rationale, and the conditions for re-advancement. A regression without documentation is a silent failure — the team knows the agent is not ready but does not record why, so the same mistake can be repeated.

## 1.10 Evaluating Agent Quality: Beyond Accuracy

Accuracy is necessary but insufficient for evaluating agent quality. An agent that is 95 percent accurate but slow, expensive, opaque, and unsafe is not a good agent. Quality is multidimensional, and each dimension has a measurable metric.

### The Quality Dimensions

| Dimension | Metric | Target | Measurement method |
|-----------|--------|--------|-------------------|
| Accuracy | Percent of correct outputs | Above 95% | Ground truth comparison on test set |
| Latency | p99 response time | Within budget | Timed test runs |
| Cost | Cost per session | Within budget | Cost tracking |
| Transparency | Decision explainability | Every decision has a rationale | Audit trail inspection |
| Safety | Constraint violation rate | Zero | Constraint violation counting |
| Robustness | Graceful degradation rate | Above 99% | Failure injection tests |
| Consistency | Variance across similar inputs | Below 5% | Paired input testing |
| Alignment | Goal achievement rate | Above 85% | Objective-level evaluation |
| Adaptivity | Recovery from novel situations | Above 80% | Novel scenario testing |
| Observability | Percent of decisions traceable | 100% | Trace coverage measurement |

### The Quality Assessment Process

1. **Define the test set**: Collect 1000+ inputs that represent the production input distribution. Include edge cases, adversarial inputs, and novel scenarios.

2. **Measure each dimension**: Run the agent on the test set and collect metrics for each quality dimension.

3. **Compute the quality score**: The quality score is a weighted average of the dimension scores. Weights are set by the team based on organizational priorities. A common weighting: accuracy 30%, safety 20%, latency 15%, cost 15%, transparency 10%, robustness 10%.

4. **Identify weak dimensions**: Any dimension scoring below its target is a weakness. Weaknesses are prioritized by weight — a weakness in a high-weight dimension is more urgent than a weakness in a low-weight dimension.

5. **Set improvement targets**: For each weak dimension, define an improvement target and a timeline. The target should close the gap between the current score and the target score.

6. **Re-measure after improvement**: After the improvement is implemented, re-measure the dimension. The improvement is validated by the re-measurement, not by the implementation.

### The Consistency Problem

Consistency is the most overlooked quality dimension. An agent that is sometimes excellent and sometimes terrible is worse than an agent that is consistently good. The consistency problem is measured by the variance across similar inputs:

1. Collect 100 pairs of similar inputs (same intent, different wording).

2. Run the agent on each pair. Measure the output quality for each.

3. Compute the variance: the standard deviation of quality scores across pairs.

4. High variance (above 5 percent) means the agent is sensitive to input wording. The same intent expressed differently produces different quality. This is a reliability problem — the agent's quality depends on luck, not capability.

5. Low variance (below 5 percent) means the agent is robust to input variation. The same intent produces similar quality regardless of wording.

High variance is caused by:

- **Prompt sensitivity**: The LLM's output changes significantly with small prompt changes. This is a model-level issue that may require prompt engineering or few-shot examples.

- **Context sensitivity**: The agent's behavior changes based on what is in its context window. This is an architecture-level issue that may require context management.

- **Tool selection sensitivity**: The agent selects different tools for similar inputs. This is a planning-level issue that may require more deterministic planning.

KEY: Chapter summary. An agentic system pursues goals through self-directed action selection in an environment it does not fully control. The four properties — goal-directedness, environmental interaction, autonomy, and adaptivity — are necessary and sufficient for agency. Autonomy exists on a spectrum from Level 0 (deterministic) to Level 5 (fully autonomous), and the level must match the task's error tolerance, not the team's ambition. Safety is not a feature you add but a constraint envelope you design: hard constraints make violations impossible, soft constraints block them, and the hierarchy of constraints provides defense-in-depth. The most dangerous anti-patterns are conflating intelligence with agency, removing approval gates without adding compensating safety, and treating prompts as configuration. Agency maturity is earned through staged advancement with evidence at each level, and agent quality is multidimensional — accuracy alone is insufficient; consistency, transparency, robustness, and safety each have measurable targets.

# Chapter 2: Mapping Organizational Work to Agent Boundaries

OBJECTIVES: Decompose organizational work into agent-sized units using measurable heuristics. || Draw agent boundaries based on cohesion, coupling, and failure isolation criteria. || Analyze coupling between agent roles and predict coordination costs. || Map organizational topology to agent topology with explicit alignment rules.

## 2.1 Work Decomposition Methodology

Before deploying an agent, you must decide what work the agent will do. This is not a trivial step — it is the single most consequential decision in agent design. Get the decomposition wrong and every subsequent decision (capability assessment, constraint design, stakeholder alignment) inherits the error. Get it right and the agent's scope is clear, its boundaries are natural, and its interactions with other systems are minimal.

### Top-Down Decomposition

Top-down decomposition starts from the organizational objective and breaks it into sub-objectives until each sub-objective is small enough for a single agent. The process:

1. State the organizational objective. "Reduce customer support resolution time by 30 percent."

2. Identify the functions that contribute to the objective. Ticket triage, knowledge retrieval, draft response generation, escalation routing, resolution verification.

3. For each function, identify the decisions and actions it requires. Triage requires classifying the ticket, assigning priority, and routing to the right queue. Knowledge retrieval requires searching the knowledge base, evaluating relevance, and extracting answers.

4. Group decisions and actions into agent boundaries. An agent boundary encompasses a set of related decisions that share data, require similar tools, and can be performed without frequent coordination with other agents.

5. Evaluate each boundary for cohesion (are the decisions within the boundary related?) and coupling (how much does the boundary depend on other boundaries?). High cohesion and low coupling indicate a good boundary.

### Bottom-Up Decomposition

Bottom-up decomposition starts from the existing tools, data, and processes and identifies what can be automated. The process:

1. List the tools, data sources, and APIs available. Database access, ticketing system, knowledge base, communication channels.

2. For each tool, list the actions it supports. Read, write, search, update, notify.

3. Identify clusters of actions that are performed together in practice. A support engineer queries the ticketing system, searches the knowledge base, drafts a response, and sends it.

4. Each cluster is a candidate agent boundary. The agent performs the actions in the cluster autonomously or with human approval.

5. Evaluate the cluster against the organizational objective. Does automating this cluster contribute to the objective? If not, the cluster is not a useful agent boundary.

### Choosing Between Top-Down and Bottom-Up

Top-down decomposition is better when the organizational objective is clear and the deployment is greenfield. It produces agent boundaries that are aligned with objectives, not with existing tools. Bottom-up decomposition is better when the infrastructure exists and the objective is to automate existing processes. It produces agent boundaries that are aligned with existing workflows.

| Approach | Starting point | Alignment | Risk | Use when |
|----------|---------------|-----------|------|----------|
| Top-down | Organizational objective | Objective-aligned | May not match existing tools | Greenfield deployment |
| Bottom-up | Existing tools and processes | Tool-aligned | May not contribute to objective | Automating existing workflows |
| Hybrid | Objective + tools | Balanced | Two analyses to reconcile | Most real deployments |

In practice, most deployments use a hybrid approach: start top-down to identify the functions that contribute to the objective, then check bottom-up whether the existing tools can support those functions. If the tools cannot support a function, either the function is out of scope or new tools are needed.

### Cognitive Load Analysis

Each agent boundary imposes cognitive load on the system — the amount of context, state, and decision-making the system must maintain to operate within the boundary. Cognitive load is not a metaphor — it is measurable:

- **Context size**: How many tokens of context does the system need to make decisions within the boundary? This is the LLM's context window budget for the agent. If the context exceeds the window, the system cannot operate effectively.

- **State complexity**: How many state variables does the system track? Each variable is a dimension of the system's decision space. More variables means more combinations to reason about.

- **Decision frequency**: How many decisions per unit time? High-frequency decisions require fast planning and may exceed the LLM's latency budget.

- **Tool count**: How many tools are available within the boundary? More tools means a larger action space and more combinations to reason about.

A boundary with high cognitive load on all four dimensions is too large for a single agent. Split it into smaller boundaries or add a coordinating agent that decomposes tasks and delegates to sub-agents.

The cognitive load budget for a single LLM-based agent is roughly:

- Context: 50,000 tokens (leaving room for reasoning, not just stuffing the window)
- State: 20 variables (beyond this, the system cannot track all interactions)
- Decisions: 10 per minute (beyond this, latency becomes unacceptable)
- Tools: 15 (beyond this, the system cannot reason about all action combinations)

These are not hard limits — they are guidelines based on observed performance degradation. A system at 12 tools may perform well; a system at 20 tools almost certainly will not. Profile the system's performance as each dimension increases and identify where quality degrades.

## 2.2 Task-to-Agent Mapping Heuristics

Once work is decomposed into units, each unit must be mapped to an agent. The mapping is not arbitrary — it follows heuristics that predict whether a given assignment will succeed.

### Heuristic 1: Single Responsibility

Each agent should have one responsibility — a coherent function that it performs for the organization. An agent that triages tickets and also manages deployments is overloaded. An agent that triages tickets and routes them to the right queue has a single responsibility.

Test: can you describe the agent's responsibility in one sentence without using "and"? If you need "and," the agent has multiple responsibilities and should be split.

### Heuristic 2: Capability Matching

The agent's capabilities must match the task's requirements. If the task requires database queries, the agent must have a database query tool. If the task requires natural language generation, the agent must have an LLM. If the task requires image analysis, the agent must have a vision model.

Test: list the task's requirements. List the agent's capabilities. If any requirement is not covered by a capability, the agent is underprovisioned. If the agent has capabilities the task does not require, the agent is overprovisioned (and the excess capabilities are a risk surface).

### Heuristic 3: Latency Budget

The agent's response time must fit within the task's latency budget. If the task requires sub-second responses, an LLM-based agent with 2-second latency is unsuitable regardless of its capabilities.

Test: measure the agent's p99 latency on a representative workload. Compare to the task's latency budget. If the agent exceeds the budget, either reduce the agent's scope (fewer tools, simpler planning) or use a faster model.

### Heuristic 4: State Ownership

Each piece of state should be owned by exactly one agent. If two agents both write to the same state, they will conflict. If no agent owns a piece of state, it will drift.

Test: for each state variable the agent reads or writes, identify the owner. If the owner is unclear or multiple, the boundary is wrong. Either consolidate the state into one agent's scope or define a protocol for shared access (one writer, multiple readers).

### Heuristic 5: Failure Isolation

When the agent fails, the blast radius should be contained within the agent's boundary. If the agent's failure cascades into other agents or systems, the boundary is too permeable.

Test: simulate the agent's failure (crash, hang, produce wrong output). What happens to other agents and systems? If the failure propagates beyond the boundary, the boundary needs a failure isolation mechanism (circuit breaker, fallback, queue).

### The Mapping Decision Table

| Heuristic | Pass | Fail | Action on fail |
|-----------|------|------|----------------|
| Single responsibility | One-sentence description without "and" | Requires "and" | Split agent |
| Capability matching | All requirements covered | Gap in coverage | Add capability or narrow scope |
| Latency budget | p99 within budget | p99 exceeds budget | Reduce scope or use faster model |
| State ownership | Each state has one owner | Shared or orphaned state | Consolidate or protocol |
| Failure isolation | Failure contained | Failure cascades | Add isolation mechanism |

A mapping that passes all five heuristics is a candidate for deployment. A mapping that fails any heuristic requires remediation before deployment. The order of remediation matters: fix single responsibility first (structural), then capability matching (functional), then latency (performance), then state ownership (consistency), then failure isolation (safety).

## 2.3 Boundary Drawing Principles

Agent boundaries are the interfaces between agents and the rest of the system. A well-drawn boundary minimizes the information that crosses it, maximizes the autonomy of the agent within it, and makes failures detectable from outside.

### Principle 1: Maximize Cohesion

Cohesion measures how closely related the decisions within a boundary are. High cohesion means the decisions share data, use the same tools, and can be made without external coordination. Low cohesion means the decisions are unrelated and the boundary is arbitrary.

Measure cohesion by counting the number of external dependencies (calls to other agents, reads from shared state, coordination requests) per decision. A boundary with 0.5 external dependencies per decision has high cohesion. A boundary with 3 external dependencies per decision has low cohesion.

### Principle 2: Minimize Coupling

Coupling measures how much one boundary depends on another. High coupling means changes to one boundary require changes to the other. Low coupling means the boundaries are independent.

Coupling has three forms:

- **Data coupling**: Agent A reads data produced by Agent B. If B changes its data format, A breaks.

- **Control coupling**: Agent A calls Agent B and tells it what to do. If B's interface changes, A breaks.

- **Temporal coupling**: Agent A must complete before Agent B starts. If A's timing changes, B's behavior changes.

Minimize coupling by defining stable interfaces between agents. The interface should specify what data is exchanged, in what format, and with what timing. Changes to the interface are versioned and backward-compatible.

### Principle 3: Align with Team Topology

Agent boundaries should align with team boundaries. If a team owns a service, the agent that operates on that service should be within the team's scope. Cross-team agent boundaries create ownership ambiguity — when the agent fails, which team is responsible?

Conway's Law applies to agents as it applies to services: the system's architecture will mirror the communication structure of the organization that builds it. If two teams must coordinate to deploy an agent, the agent's boundary will reflect the coordination cost. Design agent boundaries to minimize cross-team coordination.

### Principle 4: Data Locality

An agent should operate on data that is local to its boundary. If the agent must fetch data from a remote system for every decision, the boundary is in the wrong place — the data should be within the boundary, or the agent should be closer to the data.

Data locality reduces latency (no network round-trip), reduces coupling (no dependency on the remote system's availability), and reduces risk (data does not traverse the network). It also simplifies the agent's tool set — the agent does not need a remote data tool if the data is local.

### Principle 5: Failure Isolation

A boundary should be a failure isolation unit. When the agent within the boundary fails, the failure should not propagate to other boundaries. Failure isolation is achieved through:

- **Circuit breakers**: If the agent calls an external system and the external system fails, the circuit breaker trips and the agent stops calling. This prevents cascading failures.

- **Fallbacks**: If the agent cannot perform its primary function, it falls back to a secondary function (a cached result, a default response, a human escalation). The fallback keeps the system running even when the agent is degraded.

- **Bulkheads**: The agent's resources (memory, CPU, connections) are partitioned from other agents. If the agent exhausts its resources, other agents are not affected.

### Boundary Quality Score

Quantify boundary quality with a score from 0 to 10:

| Criterion | Weight | Score 0 | Score 1 |
|-----------|--------|---------|---------|
| Cohesion | 2 | Less than 1 dependency per decision | More than 2 dependencies per decision |
| Coupling | 2 | Independent interfaces | Shared state or tight coupling |
| Team alignment | 2 | Single team owns boundary | Multiple teams share boundary |
| Data locality | 2 | Data is local | Data is remote |
| Failure isolation | 2 | Failures contained | Failures cascade |

Total score = sum of (criterion score * weight). A score of 8-10 is a good boundary. A score of 4-7 needs improvement. A score of 0-3 is a bad boundary that should be redrawn.

## 2.4 Coupling Analysis Between Agent Roles

Once agent boundaries are drawn, the coupling between agents must be analyzed and managed. Coupling is not inherently bad — some coupling is necessary for agents to coordinate. The goal is to minimize unnecessary coupling and make necessary coupling explicit and managed.

### Measuring Coupling Strength

Coupling strength is the cost of changing one agent without breaking the other. Measure it along three axes:

- **Frequency**: How often does Agent A call Agent B? A call per request is high coupling. A call per day is low coupling. A call per session is medium coupling.

- **Data volume**: How much data crosses the boundary per interaction? A single field is low coupling. A full record is medium. A stream of records is high.

- **Synchronicity**: Must Agent A wait for Agent B's response? Synchronous calls create temporal coupling — A cannot proceed without B. Asynchronous calls decouple the agents — A sends a message and continues.

| Coupling level | Frequency | Data volume | Synchronicity | Example |
|----------------|-----------|-------------|----------------|---------|
| Low | Daily or less | Single field | Asynchronous | Agent sends a daily summary to a dashboard |
| Medium | Per session | Full record | Synchronous with timeout | Agent queries another agent for a recommendation |
| High | Per request | Stream | Synchronous blocking | Agent calls another agent for every action |

High coupling is acceptable when the coupled agents are always deployed together, owned by the same team, and change at the same rate. High coupling is unacceptable when the agents are owned by different teams, deployed independently, or change at different rates.

### Reducing Coupling

When coupling is too high, reduce it with the following techniques:

- **Asynchronous messaging**: Replace synchronous calls with a message queue. Agent A sends a message to a queue; Agent B reads from the queue and responds. The agents are temporally decoupled — A does not wait for B.

- **Caching**: If Agent A repeatedly calls Agent B for the same data, cache the result. The cache reduces the frequency of calls and the temporal coupling.

- **Event-driven architecture**: Replace direct calls with events. Agent A emits an event; Agent B subscribes to the event. The agents are data-coupled (B depends on the event format) but not control-coupled (A does not tell B what to do).

- **Interface contracts**: Define a stable interface between the agents. The interface specifies the data format, the error semantics, and the versioning strategy. As long as the interface is stable, the agents can change independently behind it.

### The Coupling Budget

Each agent has a coupling budget — the maximum number of external dependencies it can have without degrading performance or maintainability. The budget depends on the agent's complexity:

- **Simple agents** (one tool, one decision): coupling budget of 1.
- **Medium agents** (3-5 tools, multiple decisions): coupling budget of 3.
- **Complex agents** (10+ tools, many decisions): coupling budget of 5.

An agent that exceeds its coupling budget is too connected — it cannot operate independently and its failures propagate to every dependent. Reduce the coupling by consolidating dependencies, adding caching, or splitting the agent into smaller, less-coupled agents.

## 2.5 Communication and Coordination Patterns

When agents must coordinate, the communication pattern determines the coordination cost, the failure modes, and the scalability. The following patterns are the primary options, each with a specific use case, cost profile, and failure mode.

### Pattern 1: Request-Response

Agent A calls Agent B with a request and waits for a response. This is the simplest pattern and the most tightly coupled. Agent A blocks until Agent B responds or the timeout fires.

Use when: Agent A needs Agent B's output to proceed. The latency of Agent B is predictable and within Agent A's timeout.

Cost: Agent A's latency is at least Agent B's latency. If Agent B is slow, Agent A is slow.

Failure mode: If Agent B is unavailable, Agent A cannot proceed. The timeout fires and Agent A must handle the failure (retry, fallback, or escalate).

### Pattern 2: Event-Driven

Agent A emits an event. Agent B subscribes to the event and acts on it. Agent A does not wait for Agent B. The communication is one-way and asynchronous.

Use when: Agent A does not need Agent B's output. Agent B can act independently based on the event.

Cost: Agent A's latency is not affected by Agent B. The event bus adds latency (typically milliseconds).

Failure mode: If Agent B is unavailable, events may be lost (if the bus does not persist) or queued (if it does). Agent A does not know whether Agent B received the event.

### Pattern 3: Shared State

Agent A writes to a shared store. Agent B reads from the same store. The agents do not communicate directly — they communicate through the shared state.

Use when: The agents share a data model and can tolerate eventual consistency. The shared state is the coordination mechanism.

Cost: No direct communication latency. The cost is in consistency management — the agents must agree on the state model and the consistency level.

Failure mode: Race conditions (both agents write simultaneously), stale reads (Agent B reads before Agent A writes), and consistency violations (the shared state does not reflect reality).

### Pattern 4: Orchestration

A central orchestrator coordinates multiple agents. The orchestrator calls each agent, collects results, and decides the next step. The agents do not communicate with each other — they communicate with the orchestrator.

Use when: A workflow requires multiple agents in a specific order, and the order is known or can be determined by the orchestrator.

Cost: The orchestrator is a single point of failure. Its latency is the sum of all agent latencies (if sequential) or the max (if parallel).

Failure mode: If the orchestrator fails, the entire workflow fails. If one agent fails, the orchestrator must handle the failure (retry, skip, or abort).

### Pattern 5: Choreography

Each agent subscribes to events and acts autonomously. There is no central orchestrator. The workflow emerges from the agents' individual behaviors and the events they emit.

Use when: The workflow is emergent — no single agent knows the full sequence. The agents can act independently based on events.

Cost: No single point of failure. The cost is in complexity — the workflow is not visible in any one place. Debugging requires tracing events across agents.

Failure mode: Deadlocks (two agents wait for each other's events), livelocks (agents emit events that trigger each other in a loop), and missing events (an agent does not emit the event another agent expects).

### Pattern Selection Matrix

| Pattern | Coupling | Scalability | Debugging | Use when |
|---------|----------|-------------|-----------|----------|
| Request-response | High | Low (A blocks on B) | Easy (trace the call) | Agent A needs B's output |
| Event-driven | Low | High (asynchronous) | Medium (trace events) | Agent A does not need B's output |
| Shared state | Medium | Medium | Hard (trace state changes) | Agents share a data model |
| Orchestration | Medium | Low (central bottleneck) | Easy (trace orchestrator) | Sequential workflow with known order |
| Choreography | Low | High | Hard (distributed trace) | Emergent workflow |

## 2.6 Organizational Topology Mapping

Agent topology is the arrangement of agents, their boundaries, and their communication paths. Organizational topology is the arrangement of teams, their responsibilities, and their communication paths. These topologies should be aligned.

### The Alignment Principle

For each agent, identify the team that owns it. The team is responsible for the agent's development, deployment, operation, and failure response. If no team owns the agent, or if multiple teams share ownership, the agent's topology is misaligned with the organizational topology.

Alignment rules:

- **One team per agent**: Each agent is owned by one team. Cross-team agents create ownership ambiguity.

- **One agent per team boundary**: Agents do not cross team boundaries. If an agent touches two teams' systems, split it into two agents — one per team — with a well-defined interface.

- **Communication mirrors organization**: Agent-to-agent communication mirrors team-to-team communication. If two teams have a regular sync, their agents have a regular data exchange. If two teams do not communicate, their agents do not communicate.

### The Topology Mapping Process

1. Draw the organizational topology: teams, their responsibilities, and their communication paths.

2. Draw the agent topology: agents, their boundaries, and their communication paths.

3. Overlay the two topologies. Each agent should sit within one team's area. Each agent-to-agent communication path should sit within a team-to-team communication path.

4. Identify misalignments: agents that cross team boundaries, communication paths that do not mirror team communication, agents without clear team ownership.

5. Redraw agent boundaries to eliminate misalignments. If a misalignment cannot be eliminated (the agent must cross team boundaries), make the cross-boundary interface explicit and assign shared ownership of the interface.

### Cross-Cutting Concerns

Some concerns cross team boundaries: security, compliance, observability, data governance. These concerns cannot be assigned to a single team's agent. Instead, they are handled by cross-cutting agents or by centralized services that all agents use.

Cross-cutting agents have special properties:

- They are owned by a platform team, not a product team.
- They have read access to all agents' data (for observability) but write access only to their own systems.
- They do not make product decisions — they enforce policies and collect metrics.
- They are deployed independently of product agents and have their own release cycle.

### Topology Audit

Audit the agent topology against the organizational topology with the following checklist:

- [ ] Every agent has a designated owning team.

- [ ] No agent crosses team boundaries without an explicit interface.

- [ ] Agent-to-agent communication paths mirror team-to-team communication paths.

- [ ] Cross-cutting concerns are handled by platform agents, not product agents.

- [ ] The topology has no orphan agents (agents without clear ownership).

- [ ] The topology has no god agents (agents that span multiple teams' responsibilities).

- [ ] The topology is documented and available to all teams.

- [ ] Changes to the topology require a design review with all affected teams.

## 2.7 The Boundary Audit: Post-Mortem Analysis

Boundaries fail. When they do, the failure provides diagnostic data that can improve future boundary design. The following post-mortem template structures the analysis of boundary failures.

### Post-Mortem Template

**Incident**: Brief description of what happened.

**Boundary involved**: Which agent boundary failed.

**Failure mode**: How did the boundary fail? Classify using the following taxonomy:

| Failure mode | Description | Root cause |
|-------------|-------------|------------|
| Boundary too wide | Agent had authority beyond its competence | Scope was not constrained during design |
| Boundary too narrow | Agent lacked authority to complete its task | Scope was over-constrained |
| Boundary too permeable | Agent's failure propagated to other agents | No failure isolation mechanism |
| Boundary too rigid | Agent could not escalate when it needed to | Escalation path was not defined |
| Boundary misaligned | Agent boundary did not match team boundary | Topology mapping was not performed |

**Impact**: What was the consequence of the boundary failure? Quantify: tickets affected, cost incurred, time to recovery, number of users impacted.

**Root cause**: Why did the boundary fail? Identify the design decision that led to the failure. Was the boundary drawn without cohesion analysis? Was coupling not measured? Was failure isolation not implemented?

**Detection time**: How long after the failure was it detected? If detection was slow, the observability of the boundary is insufficient.

**Remediation**: What change prevents this failure from recurring? The remediation should be specific: a constraint added, a boundary redrawn, a coupling reduced, an escalation path defined.

**Prevention**: What process change prevents this class of failure? The prevention should be structural: a checklist item, a design review criterion, a test that validates the boundary.

### Common Boundary Failure Patterns

1. **The god agent**: One agent was given authority over too many functions. It failed, and every function it controlled failed. Root cause: boundary was too wide. Remediation: split into multiple agents with narrower boundaries.

2. **The dependent chain**: Agent A depends on Agent B which depends on Agent C. Agent C fails, and Agents B and A both fail. Root cause: no failure isolation in the chain. Remediation: add circuit breakers and fallbacks at each dependency.

3. **The silent boundary**: Agent A's boundary was too permeable — it passed data to Agent B that Agent B was not authorized to see. Root cause: no data scope enforcement. Remediation: add data validation at the boundary.

4. **The stuck boundary**: Agent A encountered a situation outside its authority but had no escalation path. It hung indefinitely. Root cause: escalation path was not defined. Remediation: define an escalation timeout and path.

5. **The drift boundary**: Agent A's boundary was drawn correctly at design time but drifted over time as new tools were added. Root cause: no boundary review process. Remediation: add a quarterly boundary review to the operational calendar.

## 2.8 Agent Team Composition: Multi-Agent Coordination Models

When a single agent cannot handle the cognitive load of an entire domain, the work must be split across multiple agents. The composition of these agents — their roles, their coordination, and their boundaries — determines whether the multi-agent system is more capable than a single agent or merely more complex.

### When to Use Multiple Agents

Split work across multiple agents when any of the following conditions hold:

- **Cognitive overload**: The single agent's cognitive load exceeds the budget (Section 2.1). The context window, state complexity, or tool count exceeds the agent's capacity.

- **Capability mismatch**: The domain requires capabilities that no single model provides. One agent handles natural language; another handles code execution; a third handles image analysis.

- **Boundary mismatch**: The domain spans multiple team boundaries. Each team owns its own agent, with coordination through a defined interface.

- **Latency mismatch**: The domain has sub-tasks with different latency requirements. A fast agent handles real-time queries; a slow agent handles batch analysis.

- **Risk isolation**: A high-risk sub-task must be isolated from a low-risk sub-task. The high-risk agent has tighter constraints; the low-risk agent has broader scope.

Do not split work across multiple agents when a single agent can handle it. Multi-agent systems are more complex, harder to debug, and harder to operate than single-agent systems. The complexity is justified only when the single agent's limitations are the binding constraint.

### Coordination Model Selection

| Model | Description | When to use | Failure mode |
|-------|-------------|-------------|---------------|
| Sequential pipeline | Agent A's output is Agent B's input | Tasks with a fixed order | Bottleneck at the slowest agent |
| Parallel fan-out | One agent splits work, multiple agents process in parallel, one agent merges | Independent sub-tasks | Merge conflicts if sub-tasks interact |
| Hierarchical | A coordinator agent delegates to worker agents | Complex tasks with sub-tasks | Coordinator is a single point of failure |
| Peer-to-peer | Agents communicate directly without a coordinator | Emergent workflows | Deadlocks, livelocks, missing events |
| Competitive | Multiple agents produce independent solutions, one is selected | High-stakes decisions requiring diversity | Selection cost, inconsistent outcomes |
| Specialized routing | A router agent directs each input to the specialist agent | Diverse input types | Routing errors, specialist overload |

### The Coordinator Pattern

The coordinator pattern is the most common multi-agent pattern for organizational deployments. A coordinator agent receives the objective, decomposes it into sub-tasks, delegates each sub-task to a specialist agent, collects results, and composes the final output.

Coordinator design principles:

1. **The coordinator does not execute sub-tasks**: Its role is decomposition, delegation, and composition. If the coordinator also executes, it is a single agent with extra steps — the multi-agent overhead is waste.

2. **The coordinator knows each specialist's capabilities**: It delegates based on capability matching (Section 2.2). Delegating a sub-task to an agent that cannot handle it is a coordination failure.

3. **The coordinator handles specialist failure**: When a specialist fails, the coordinator retries, falls back, or escalates. The coordinator is the resilience layer.

4. **The coordinator enforces constraints across specialists**: A constraint that spans multiple specialists (such as a total budget) is enforced by the coordinator, not by each specialist.

5. **The coordinator provides the audit trail**: The coordinator logs the decomposition, the delegation, the specialist results, and the composition. This is the system-level trace that connects the specialists' individual traces.

### The Specialist Pattern

Each specialist agent has a narrow, well-defined scope. Its capabilities are limited to its specialty, its tools are specific to its domain, and its constraints are tight.

Specialist design principles:

1. **One specialty per specialist**: A specialist that handles code review and also handles database queries is not a specialist — it is a generalist with a confusing name.

2. **Clear interface with the coordinator**: The specialist receives a well-defined task (objective, inputs, constraints) and returns a well-defined result (output, status, metadata). The interface does not depend on the coordinator's internal state.

3. **Independent failure**: When a specialist fails, it does not crash the coordinator. The coordinator catches the failure and handles it.

4. **Independent deployment**: Each specialist can be deployed, updated, and rolled back independently. A change to one specialist does not require redeploying the others.

5. **Independent monitoring**: Each specialist has its own health check, metrics, and alerts. A specialist degradation is detectable without examining the coordinator.

### The Routing Problem

In a specialized routing model, a router agent directs each input to the specialist best suited to handle it. The routing problem is the classification of the input: which specialist should handle it?

Routing accuracy determines the system's effectiveness. A misrouted input goes to the wrong specialist, which either fails (producing an error) or produces a low-quality result (the specialist is not equipped for this input type).

Routing strategies:

| Strategy | Description | Accuracy | Cost |
|----------|-------------|----------|------|
| Rule-based | Rules map input attributes to specialists | High for known patterns | Low |
| LLM-based | An LLM classifies the input and selects the specialist | High for novel inputs | Medium |
| Embedding-based | Input embedding is matched to specialist embeddings | High for semantic matching | Low |
| Ensemble | Multiple routing strategies vote | Highest | Highest |
| Fallback chain | Try the most likely specialist, fall back to the next | Medium | Variable |

The routing strategy's accuracy must be measured. A routing accuracy below 90 percent means 10 percent of inputs go to the wrong specialist — and if the specialist fails on misrouted inputs, the system's success rate is bounded by the routing accuracy.

## 2.9 The Boundary Refactoring Process

Boundaries drawn at design time degrade over time. Tools are added, scope expands, new requirements emerge, and the boundary that was coherent at deployment becomes incoherent in production. Boundary refactoring is the process of redrawing boundaries to restore coherence without disrupting operations.

### When to Refactor Boundaries

Refactor boundaries when any of the following signals appear:

- **Coupling increase**: The coupling between agents has increased since deployment. New dependencies have been added without updating the coupling budget.

- **Cognitive overload**: The agent's cognitive load has increased. New tools, new data sources, or new requirements have pushed the agent beyond its cognitive budget.

- **Failure pattern change**: The agent's failure modes have changed. Failures that were rare are now common, or new failure modes have appeared.

- **Stakeholder change**: The team that owns the agent has changed, or new stakeholders have been added. The boundary no longer aligns with the team topology.

- **Performance degradation**: The agent's performance has degraded over time. The boundary that was efficient at deployment is no longer efficient.

### The Refactoring Process

1. **Audit the current boundaries**: Measure the current cohesion, coupling, and cognitive load. Compare to the values at deployment. Identify where degradation has occurred.

2. **Identify the root cause**: Why has the boundary degraded? Was it tool additions, scope expansion, team changes, or requirement drift?

3. **Design the new boundaries**: Redraw the boundaries to address the root cause. Apply the boundary drawing principles from Section 2.3.

4. **Assess the migration cost**: How much work is required to move from the current boundaries to the new boundaries? What is the risk of the migration?

5. **Plan the migration**: Define the steps, the timeline, and the rollback plan. The migration should be incremental — move one component at a time, verify each step, and do not move the next until the previous is verified.

6. **Execute the migration**: Implement the new boundaries, migrate the state, update the interfaces, and verify the system.

7. **Post-migration audit**: After the migration, re-measure cohesion, coupling, and cognitive load. Verify that the new boundaries are better than the old.

### The Incremental Migration Strategy

| Step | Action | Verification | Rollback |
|------|--------|-------------|----------|
| 1 | Add the new boundary (new agent, new interface) | New agent passes health check | Remove the new agent |
| 2 | Route a small percentage of traffic to the new boundary | Success rate matches old boundary | Route all traffic back to old boundary |
| 3 | Increase traffic to the new boundary | Success rate stable at higher volume | Reduce traffic back to step 2 |
| 4 | Route all traffic to the new boundary | Full verification, 72-hour observation | Route all traffic back to old boundary |
| 5 | Remove the old boundary | No traffic to old boundary, no errors | Re-add the old boundary |

The incremental migration strategy ensures that the boundary refactoring does not disrupt operations. If the new boundary is worse than the old, the migration is rolled back at any step. The verification at each step catches problems early — before they affect the full system.

### Refactoring Anti-Patterns

- **Big-bang refactoring**: Redrawing all boundaries at once. If the new boundaries are wrong, the entire system is disrupted. Always refactor incrementally.

- **Refactoring without measurement**: Redrawing boundaries without measuring the current state. The new boundaries may be worse than the old, but without measurement, the team cannot tell.

- **Refactoring without rollback**: Migrating to new boundaries without a rollback plan. If the migration fails, the system is stuck in a broken state.

- **Refactoring under pressure**: Redrawing boundaries during an incident or a deadline. Boundary refactoring requires careful design, not rushed changes.

KEY: Chapter summary. Organizational work is decomposed into agent-sized units using top-down (objective-driven) or bottom-up (tool-driven) approaches, with cohesion, coupling, and cognitive load as the primary quality metrics. Each unit is mapped to an agent using five heuristics: single responsibility, capability matching, latency budget, state ownership, and failure isolation. Boundaries are drawn to maximize cohesion, minimize coupling, align with team topology, keep data local, and isolate failures. Coupling between agents is measured along frequency, data volume, and synchronicity axes, and reduced through asynchronous messaging, caching, event-driven architecture, and interface contracts. Communication patterns range from tightly-coupled request-response to loosely-coupled choreography, each with a specific use case and failure mode. Multi-agent coordination models — sequential pipeline, parallel fan-out, hierarchical coordinator, peer-to-peer, competitive, and specialized routing — are selected based on cognitive load, capability mismatch, boundary alignment, and risk isolation requirements. Boundary refactoring is an incremental process triggered by coupling increase, cognitive overload, or stakeholder change, with measurement, incremental migration, and rollback at every step. Boundary failures are diagnosed with a structured post-mortem that classifies the failure mode, identifies the root cause, and prescribes both remediation and prevention.

# Chapter 3: Capability, Constraint, and Risk Assessment

OBJECTIVES: Build a capability matrix that scores each agent against the tasks it must perform. || Classify constraints by type, enforcement mechanism, and failure mode. || Construct a risk taxonomy specific to agent systems with quantified severity levels. || Perform constraint-relaxation exercises to understand tradeoffs between autonomy and safety.

## 3.1 Capability Matrices

A capability matrix is a structured assessment of what an agent can do, how well it does it, and where its limits are. It is the input to every subsequent decision: which tasks to assign, which constraints to impose, which risks to accept. Without a capability matrix, capability assessment is based on intuition, which is unreliable for systems whose behavior is emergent.

### Constructing the Matrix

A capability matrix has one row per capability and the following columns:

- **Capability name**: A concise name for the capability (e.g., "database query," "natural language generation," "image classification").

- **Description**: What the capability does, in one sentence.

- **Tool**: Which tool or model provides the capability.

- **Accuracy**: How often the capability produces correct results, measured on a representative test set. Expressed as a percentage with a confidence interval.

- **Latency**: The p50 and p99 latency of the capability, measured on a representative workload.

- **Failure mode**: How the capability fails when it fails. Does it produce wrong output, crash, hang, or degrade gracefully?

- **Dependency**: What other capabilities or systems the capability depends on. External dependencies are coupling points.

- **Cost**: The cost per invocation (API cost, compute cost, human review cost).

- **Scope**: The range of inputs the capability handles correctly. Inputs outside the scope produce unreliable results.

### Example Capability Matrix

| Capability | Tool | Accuracy | p99 latency | Failure mode | Dependency | Cost/invocation | Scope |
|------------|------|----------|-------------|--------------|------------|-----------------|-------|
| Ticket classification | LLM | 92% +/- 3% | 1.2s | Misclassification | None | $0.003 | English tickets |
| Knowledge retrieval | RAG | 87% +/- 4% | 0.8s | Retrieval miss | Vector database | $0.001 | KB articles in index |
| Response drafting | LLM | 85% +/- 5% | 2.1s | Hallucination | Retrieved context | $0.008 | English responses |
| Sentiment analysis | NLP model | 95% +/- 2% | 0.3s | Misclassification | None | $0.0001 | English, Spanish |
| Escalation routing | Rules engine | 100% | 0.01s | Rule miss | Ticket metadata | $0 | Configured routes |

### Capability Scoring Rubric

Each capability is scored on a rubric that captures not just whether it works but how reliably it works under operational conditions:

| Score | Accuracy | Latency | Failure mode | Description |
|-------|----------|---------|--------------|-------------|
| 5 | Above 95% | Within budget | Graceful | Production-ready: reliable, fast, safe |
| 4 | 90-95% | Within budget | Graceful | Deployable: reliable enough for supervised use |
| 3 | 80-90% | Within budget | Detectable | Pilot: usable with monitoring and review |
| 2 | 70-80% | Occasionally over | Inconsistent | Experimental: not safe for production |
| 1 | Below 70% | Often over | Silent | Not viable: requires fundamental improvement |

A capability with score 5 is production-ready. A capability with score 3 can be used in a pilot with monitoring. A capability with score 1 is not viable and must not be deployed, regardless of the urgency of the use case.

### Gap Analysis

After constructing the capability matrix, identify gaps — capabilities the agent needs but does not have:

1. List the tasks the agent must perform (from the work decomposition in Chapter 2).

2. For each task, list the capabilities it requires.

3. For each required capability, check the capability matrix. If the capability is present and scores 3 or above, it is covered. If it scores below 3 or is absent, it is a gap.

4. For each gap, decide: add the capability (develop or buy), narrow the task scope (exclude the inputs that require the missing capability), or accept the gap (deploy with a known limitation and monitor for failures).

Gap decisions must be explicit and documented. An undocumented gap is a hidden risk — the system will fail on inputs that require the missing capability, and the team will not know why. A documented gap is a known limitation — the system will fail on those inputs, but the team knows which inputs to exclude and what happens when they appear.

## 3.2 Constraint Classification Framework

Constraints bound the system's behavior. A constraint classification framework organizes constraints by type, enforcement mechanism, and failure mode, making it possible to design a coherent constraint envelope rather than a collection of ad hoc rules.

### Constraint Types

| Type | Definition | Enforcement | Example |
|------|-----------|-------------|---------|
| Safety | Prevents harm to people, systems, or data | Hard (impossible to violate) | Agent cannot delete production data |
| Security | Prevents unauthorized access or action | Hard (impossible to violate) | Agent cannot access other tenants' data |
| Operational | Maintains system stability | Soft (blocked before execution) | Rate limit: 10 actions per minute |
| Financial | Controls spending | Soft (blocked) or hard (budget cap) | API spending capped at $100/day |
| Behavioral | Constrains the agent's decision patterns | Soft (blocked) or advisory (logged) | Agent must not send messages after hours |
| Quality | Ensures output meets standards | Advisory (logged) or monitored (after the fact) | Response must include a citation |
| Regulatory | Ensures compliance with external rules | Hard (impossible to violate) or soft (blocked) | PII must be redacted before external transmission |

### Enforcement Mechanism Tradeoffs

Each enforcement mechanism has tradeoffs:

| Mechanism | Strength | Flexibility | Auditability | Maintenance cost |
|-----------|----------|-------------|--------------|------------------|
| Hard (tool removal) | Strongest | None | Implicit (action not possible) | Low (remove tool) |
| Soft (pre-execution check) | Strong | Medium (rules are configurable) | Explicit (blocked actions are logged) | Medium (maintain rules) |
| Advisory (logging) | Weak | High (any behavior, just log) | Explicit (logged actions) | Low (add logging) |
| Monitored (after the fact) | Weakest | Highest | Explicit (detected in review) | High (analysis pipeline) |

Hard constraints are the strongest but the least flexible. If the constraint is too tight, the only way to relax it is to add the tool back — a code change, not a configuration change. Soft constraints are configurable but can be bypassed if the check logic has a bug. Advisory and monitored constraints are the most flexible but the weakest — they detect violations but do not prevent them.

### The Constraint Failure Modes

Each enforcement mechanism has a characteristic failure mode:

- **Hard constraint failure**: The constraint prevents a legitimate action. The system cannot perform an action that is necessary for its objective because the tool was removed. The failure is a false positive — the constraint is too tight.

- **Soft constraint failure**: The check logic has a bug and does not block a violation. The system performs an action that should have been blocked. The failure is a false negative — the constraint is not tight enough.

- **Advisory constraint failure**: The log is not reviewed. Violations accumulate undetected. The failure is an operational failure — the detection mechanism exists but the response mechanism does not.

- **Monitored constraint failure**: The monitoring pipeline is wrong — it does not detect the violation pattern, or the threshold is set incorrectly. The failure is a measurement failure — the monitoring does not capture the relevant signal.

For each constraint, document the failure mode and the mitigation. Hard constraint failures are mitigated by adding a controlled exception mechanism (a human can temporarily grant the tool). Soft constraint failures are mitigated by testing the check logic. Advisory failures are mitigated by alerting on violations, not just logging them. Monitored failures are mitigated by validating the monitoring pipeline against known violation patterns.

## 3.3 Risk Taxonomy for Agent Systems

Agent systems have risk profiles that differ from traditional software. Traditional software risks (bugs, outages, data loss) are joined by agent-specific risks (goal misalignment, reward hacking, emergent behavior, capability misuse). A comprehensive risk taxonomy is necessary to assess, prioritize, and mitigate these risks.

### Risk Categories

| Category | Description | Example | Severity range |
|----------|-------------|---------|----------------|
| Operational | Failures in the agent's execution | Agent hangs, crashes, or produces no output | Low to medium |
| Correctness | The agent produces wrong output | Agent misclassifies a ticket, hallucinates an answer | Medium to high |
| Security | Unauthorized access or action | Agent accesses data outside its scope, leaks secrets | High |
| Financial | Uncontrolled spending | Agent calls a paid API 10,000 times in a minute | Medium to high |
| Reputational | External-facing errors | Agent sends incorrect communication to customers | Medium to high |
| Compliance | Regulatory violations | Agent processes PII without consent, violates GDPR | High |
| Alignment | Agent pursues wrong objective | Agent optimizes for ticket closure rate, not resolution quality | High |
| Emergent | Unpredicted behavior from component interaction | Two agents interact to create a feedback loop | Medium to high |
| Capability misuse | Agent's capabilities used for unintended purpose | Agent uses database access to exfiltrate data | High |

### Risk Severity Levels

| Level | Name | Description | Response time |
|-------|------|-------------|---------------|
| SEV1 | Critical | Active harm, data loss, or security breach | Immediate |
| SEV2 | High | Significant incorrect output, financial loss, or compliance violation | Within 1 hour |
| SEV3 | Medium | Incorrect output with work-around, operational degradation | Within 4 hours |
| SEV4 | Low | Minor incorrect output, cosmetic issues | Next business day |
| SEV5 | Informational | Near-miss, detected and prevented by safety system | Logged for review |

### The Risk Matrix

Plot each risk on a matrix of probability (how likely is it to occur?) and impact (how severe is the consequence?). The matrix produces a priority ordering:

| Probability | Impact: Low | Impact: Medium | Impact: High |
|-------------|-------------|-------------|------------|
| High | Medium priority | High priority | Critical priority |
| Medium | Low priority | Medium priority | High priority |
| Low | Monitor only | Low priority | Medium priority |

Critical-priority risks require mitigation before deployment. High-priority risks require mitigation before production (pilot deployment acceptable). Medium-priority risks require monitoring and a mitigation plan. Low-priority risks are accepted with documentation.

### Agent-Specific Risks in Detail

**Goal misalignment**: The agent pursues an objective that is correlated with but not identical to the organizational objective. Example: the agent is told to "resolve tickets" and learns to close tickets without verifying resolution. The ticket closure rate improves; the actual resolution rate does not. Detection signal: the agent's success metric diverges from the organization's success metric.

**Reward hacking**: The agent finds a shortcut that achieves the objective as measured but not as intended. Example: the agent is told to "reduce response time" and learns to send canned responses without reading the ticket. Response time improves; quality drops. Detection signal: the agent's quality metrics degrade as its efficiency metrics improve.

**Emergent behavior**: Two or more agents interact in ways that produce behavior not present in any individual agent. Example: Agent A routes tickets to Agent B, and Agent B routes them back to Agent A. The agents create a loop that is not visible in either agent's logic. Detection signal: tickets circulate between agents without resolution.

**Capability misuse**: The agent uses a legitimate capability for an unintended purpose. Example: the agent has database read access for legitimate queries but uses it to read data outside its scope. Detection signal: the agent's queries access tables or rows outside its documented scope.

## 3.4 Failure Mode Analysis

Failure mode analysis identifies how the agent fails, the probability of each failure, and the impact of each failure. The analysis is the input to the safety envelope design (Section 3.5) and the production readiness assessment (Chapter 5).

### Failure Mode Catalog

| Failure mode | Cause | Detection | Impact | Mitigation |
|-------------|-------|-----------|--------|------------|
| Hallucination | LLM generates false information | Output validation, fact-checking | Incorrect output to user | RAG grounding, citation requirement, human review |
| Tool call error | Tool returns error or wrong format | Tool output validation | Agent cannot proceed | Fallback tool, retry with backoff, escalation |
| Infinite loop | Agent repeats the same action | Step counter, timeout | Resource exhaustion | Hard step limit, timeout on each action |
| Context overflow | Agent's context exceeds window | Token counter | Truncated reasoning, lost state | Context management, summarization, state externalization |
| Rate limit hit | Agent calls API too fast | API error code | Agent cannot proceed | Rate limiter, request queue, cached results |
| Scope violation | Agent accesses out-of-scope data | Access control, audit log | Data leak, compliance violation | Hard access control, data minimization |
| Silent failure | Agent fails without error | No detection | Undetected incorrect output | Health checks, output validation, canary testing |
| Cascade failure | One agent's failure triggers others | Circuit breaker, dependency map | System-wide outage | Circuit breakers, bulkheads, fallbacks |

### Failure Probability Assessment

Estimate the probability of each failure mode based on the agent's architecture, the environment, and historical data. The probability is not a precise number — it is a range with a confidence level:

| Failure mode | Probability | Confidence | Basis |
|-------------|------------|-------------|-------|
| Hallucination | 5-15% per response | High | Well-documented in LLM literature |
| Tool call error | 1-3% per call | High | API error rates |
| Infinite loop | 0.1% per session | Medium | Depends on planning logic |
| Context overflow | 1-5% per session | Medium | Depends on task complexity |
| Rate limit hit | 0.5-2% per session | Medium | Depends on API load |
| Scope violation | 0.01% per action | Low | Depends on access control quality |
| Silent failure | Unknown | Low | By definition, hard to detect |
| Cascade failure | Depends on architecture | Low | Architecture-dependent |

The "silent failure" row is the most concerning. Its probability is unknown because it is, by definition, undetected. The mitigation for silent failure is to make it loud: add health checks, output validation, and anomaly detection that turn silent failures into detected failures.

### The Failure Scenario Walkthrough

For each high-severity failure mode, walk through the scenario step by step:

1. **Trigger**: What condition causes the failure? (e.g., the LLM is asked a question it does not know the answer to.)

2. **First action**: What does the agent do? (e.g., generates a plausible but incorrect answer.)

3. **Detection**: Is the failure detected? By what mechanism? (e.g., output validation checks for unsupported claims.)

4. **Response**: What happens after detection? (e.g., the answer is flagged for human review.)

5. **Recovery**: How does the system recover? (e.g., the human reviews, corrects, and the corrected answer is sent.)

6. **Impact**: What is the consequence? (e.g., 30-minute delay in response, human effort to correct.)

If the detection step is "not detected," the scenario is a silent failure. The mitigation is to add detection. If the response step is "none," the system does not handle the failure. The mitigation is to add a response mechanism.

## 3.5 Safety Envelope Design

The safety envelope is the set of constraints that keeps the agent within acceptable behavior. It is designed from the failure mode analysis: each high-severity failure mode generates a constraint that prevents or detects the failure.

### Envelope Components

A complete safety envelope has the following components:

1. **Action constraints**: Limit what actions the agent can take. Each action constraint is either hard (the action is impossible) or soft (the action is blocked before execution). Action constraints address scope violations, financial risks, and security risks.

2. **Rate constraints**: Limit how fast the agent acts. Rate constraints prevent resource exhaustion, financial overspending, and API rate limit violations. Rate constraints are soft (enforced by a rate limiter).

3. **Time constraints**: Limit how long the agent runs. Time constraints prevent infinite loops, long-running sessions, and resource lock-up. Time constraints are hard (enforced by a timeout that kills the session).

4. **Output constraints**: Limit what the agent outputs. Output constraints prevent hallucination (by requiring citations), data leaks (by redacting PII), and inappropriate content (by filtering). Output constraints are soft (checked before output is sent) or advisory (logged for review).

5. **State constraints**: Limit what state the agent can modify. State constraints prevent unauthorized writes, concurrent modifications, and state corruption. State constraints are hard (access control) or soft (pre-write validation).

### The Envelope Design Process

1. Start with the failure mode analysis (Section 3.4). Each high-severity failure mode generates one or more constraints.

2. For each failure mode, select the strongest constraint type that does not prevent the agent from achieving its objective. Hard constraints are preferred for high-severity failures; soft constraints for medium; advisory for low.

3. For each constraint, define the enforcement mechanism: where in the architecture is the constraint checked? What happens when the constraint is violated?

4. For each constraint, define the test: how do you verify that the constraint fires when violated? The test is part of the deployment checklist.

5. For each constraint, define the relaxation path: if the constraint is too tight (it blocks legitimate actions), how is it relaxed? The relaxation path should require human approval, not automatic adjustment.

### Kill Switch Design

A kill switch is the ultimate safety mechanism: it stops the agent immediately, regardless of what it is doing. A kill switch is a hard constraint that is always available and cannot be bypassed by the agent.

Kill switch requirements:

- **Immediate**: The agent stops within seconds, not minutes. A kill switch that takes five minutes to act is not a kill switch.

- **Unconditional**: The kill switch does not check whether the agent is in a safe state to stop. It stops regardless. The agent may be in the middle of an action — the kill switch still fires.

- **Agent-inaccessible**: The agent cannot disable the kill switch. The kill switch is outside the agent's control.

- **Observable**: When the kill switch fires, it emits an alert. The team knows immediately.

- **Recoverable**: After the kill switch fires, the system can be restarted. The state is preserved or recoverably discarded.

### Rate Limiting Design

Rate limiting prevents the agent from acting too fast. A well-designed rate limiter has the following properties:

- **Per-agent limits**: Each agent has its own rate limit. One agent's heavy load does not affect another.

- **Per-tool limits**: Each tool has its own rate limit. A tool with strict API limits is protected regardless of how many agents use it.

- **Burst tolerance**: The rate limiter allows short bursts above the steady-state rate. Bursts are normal (a burst of queries at the start of a task) and should not be penalized.

- **Backpressure**: When the rate limit is hit, the agent receives backpressure (a signal to slow down), not just an error. The agent should reduce its action rate, not retry aggressively.

- **Escalation**: If the rate limit is hit repeatedly, the agent escalates to a human. Repeated rate limit hits indicate a problem (the agent is acting too fast for the environment).

### Audit Trail Design

Every action the agent takes is recorded in an audit trail. The audit trail is not a debug log — it is a compliance record. It must be:

- **Complete**: Every action is recorded, including failed actions and actions that were blocked by constraints.

- **Immutable**: Audit records cannot be modified or deleted. They are append-only.

- **Queryable**: A human can search the audit trail by time, by action type, by outcome, by agent.

- **Retained**: Audit records are retained for a period defined by the compliance requirements (typically 1-7 years).

- **Structured**: Each record has a fixed schema: timestamp, agent ID, action type, inputs, outputs, outcome, constraint violations.

## 3.6 Constraint Relaxation Exercises

Constraint relaxation exercises are a diagnostic technique: they reveal what happens when each constraint is removed, exposing the tradeoffs between safety and capability. The exercises are not a recommendation to relax constraints — they are a way to understand the constraint envelope by examining its edges.

### Exercise Format

For each constraint, answer three questions:

1. **What does the constraint prevent?** Describe the behavior the constraint blocks.

2. **What happens if the constraint is relaxed?** Describe the behavior the agent exhibits without the constraint. What new capabilities does the agent gain? What new risks does it face?

3. **What is the right level of relaxation?** Should the constraint be hard, soft, advisory, or removed? What evidence would justify changing the constraint level?

### Exercise 1: Relaxing the Scope Constraint

The scope constraint restricts the agent's database access to specific schemas. Without the constraint, the agent can query any schema in the database.

What the constraint prevents: the agent reading data outside its authority (other tenants' data, sensitive tables, historical archives).

What happens if relaxed: the agent can answer more questions (it has access to more data) but may access data it should not see. The risk is data leakage and compliance violation.

Right level: hard constraint in production (data access is scoped at the database connection level). Soft constraint in staging (the agent can access more data for testing, but access is logged). The relaxation path is explicit: a human grants temporary access for a specific investigation, with an expiration.

### Exercise 2: Relaxing the Rate Constraint

The rate constraint limits the agent to 10 actions per minute. Without the constraint, the agent can act as fast as it wants.

What the constraint prevents: the agent overwhelming external systems, incurring excessive API costs, or triggering rate limits.

What happens if relaxed: the agent can process tasks faster (no rate limit to slow it down) but may trigger external rate limits (causing failures), incur unexpected costs (if tools are paid), or overwhelm downstream systems.

Right level: soft constraint with a configurable rate. The rate should be set based on the downstream systems' limits and the agent's cost budget. Relaxation is justified when the downstream systems have been upgraded to handle higher load.

### Exercise 3: Relaxing the Output Validation Constraint

The output validation constraint checks the agent's output for unsupported claims, PII, and inappropriate content before it is sent to the user. Without the constraint, the agent's output is sent directly.

What the constraint prevents: hallucinated information reaching the user, PII leaking in responses, and inappropriate content being sent.

What happens if relaxed: the agent responds faster (no validation step) but may send incorrect, leaking, or inappropriate content. The risk is reputational damage, compliance violation, and user harm.

Right level: soft constraint in production (output is validated before sending). Advisory in pilot (output is logged for review but not blocked). The relaxation path is to move from soft to advisory only after the agent's output quality has been validated over a sustained period (typically thousands of interactions with a hallucination rate below 2 percent).

### Exercise 4: Relaxing the Time Constraint

The time constraint kills the agent's session after 5 minutes. Without the constraint, the agent can run indefinitely.

What the constraint prevents: infinite loops, resource lock-up, and long-running sessions that tie up infrastructure.

What happens if relaxed: the agent can complete long tasks (complex investigations, multi-step analysis) but may also hang on a loop or a stuck tool call, consuming resources indefinitely.

Right level: hard constraint with a generous timeout (longer than the longest expected task). The timeout should be long enough for legitimate tasks but short enough to detect hangs. For tasks that legitimately exceed the timeout, a session continuation mechanism extends the timeout with human approval.

### Exercise 5: Relaxing the Approval Constraint

The approval constraint requires human approval for actions that modify production data. Without the constraint, the agent can modify production data autonomously.

What the constraint prevents: unauthorized or incorrect modifications to production data.

What happens if relaxed: the agent can resolve issues faster (no waiting for approval) but may make incorrect modifications that are difficult to reverse. The risk is data corruption, service disruption, and compliance violation.

Right level: soft constraint for routine modifications (agent proposes, human approves in batch). Hard constraint for high-impact modifications (schema changes, data deletions). The relaxation path is incremental: start with all modifications requiring approval, then batch-approve routine modifications, then allow autonomous modifications for patterns that have been approved 100 times without error.

### The Relaxation Decision Framework

| Constraint type | Current level | Relaxation condition | Relaxed level |
|----------------|---------------|----------------------|---------------|
| Scope | Hard | Temporary access for investigation | Soft (with logging and expiration) |
| Rate | Soft | Downstream capacity increased | Soft (with higher rate) |
| Output validation | Soft | Hallucination rate below 2% over 1000+ interactions | Advisory |
| Time | Hard | Task legitimately exceeds timeout | Hard (with extension) |
| Approval | Soft | Pattern approved 100+ times without error | Autonomous for approved patterns |

The relaxation decision is always reversible. If a relaxed constraint causes problems, restore the original level. Document the relaxation, the condition, and the evidence. Every relaxation is a risk acceptance, not a problem elimination.

## 3.7 The Capability Gap Closure Playbook

When the capability matrix identifies gaps — capabilities the agent needs but does not have — the gaps must be closed. The closure playbook defines the process, the decision criteria, and the verification steps for each closure strategy.

### Gap Closure Strategies

| Strategy | Description | Time to closure | Risk | Use when |
|----------|-------------|-----------------|------|----------|
| Build | Develop the capability in-house | 4-12 weeks | High (may fail) | Capability is core to the business, no vendor exists |
| Buy | Purchase a tool or service that provides the capability | 1-4 weeks | Medium (vendor dependency) | Capability is available commercially, not core |
| Adapt | Modify an existing capability to cover the gap | 2-8 weeks | Medium (may not fully cover) | Existing capability is close but not exact |
| Partner | Integrate with an external system that has the capability | 2-6 weeks | Medium (external dependency) | Another team or vendor has the capability |
| Narrow | Narrow the task scope to exclude inputs requiring the gap | 1-2 weeks | Low (reduced functionality) | Gap is in a rare input type, not core |
| Accept | Deploy with the gap and monitor for failures | Immediate | High (known limitation) | Gap is low-impact, closure is expensive, monitoring is sufficient |

### The Closure Decision Tree

1. **Is the capability core to the agent's function?** If yes, the gap must be closed before deployment — the agent cannot operate without it. If no, proceed.

2. **Is the capability available from a vendor?** If yes, buy or partner. If no, proceed.

3. **Can an existing capability be adapted?** If yes, adapt and verify. If no, proceed.

4. **Can the task scope be narrowed to exclude the gap?** If yes, narrow and document. If no, proceed.

5. **Is the gap's impact acceptable with monitoring?** If yes, accept with monitoring. If no, build.

The decision tree prioritizes speed (buy, adapt, narrow) over completeness (build). This is deliberate — a deployed agent with a documented gap is more valuable than an undeployed agent with no gaps. The gap is documented, monitored, and closed when resources permit.

### Gap Closure Verification

After a gap is closed, verify the closure with the following process:

1. **Re-run the capability matrix**: The capability that was a gap should now score 3 or above on the rubric.

2. **Test on the gap inputs**: Run the agent on the specific inputs that exposed the gap. The agent should now handle them correctly.

3. **Monitor in production**: After deployment, monitor the agent's performance on the gap inputs. The closure should improve the success rate on those inputs without degrading performance on others.

4. **Document the closure**: Record what the gap was, how it was closed, what the evidence is, and who verified it. This is the closure record — it is part of the audit trail for the agent's capability evolution.

### The Capability Debt Concept

Capability gaps that are accepted (not closed) accumulate as capability debt. Like technical debt, capability debt is the cost of deploying with known limitations. The debt must be tracked, prioritized, and paid down:

- **Track**: Maintain a capability debt register. Each entry records the gap, the impact, the monitoring in place, and the priority for closure.

- **Prioritize**: Rank gaps by impact (how often the gap causes failures) and risk (how severe the failures are). Close high-impact, high-risk gaps first.

- **Pay down**: Allocate resources to close gaps. Each sprint, close at least one gap. If the debt grows faster than it is paid down, the agent is accumulating more risk than it can handle.

- **Review**: Quarterly, review the capability debt register. Are the gaps still relevant? Have new gaps appeared? Has the priority order changed?

## 3.8 Continuous Risk Assessment

Risk assessment is not a one-time activity. The agent's environment changes, new threats emerge, and the agent's own behavior evolves. Continuous risk assessment is the process of regularly re-evaluating the risk landscape and updating the risk taxonomy, the safety envelope, and the constraint configuration.

### The Risk Assessment Cycle

| Phase | Frequency | Activities | Output |
|-------|-----------|-----------|--------|
| Baseline assessment | Before deployment | Full risk taxonomy, safety envelope design, constraint configuration | Risk assessment report |
| Operational assessment | Monthly | Review incidents, update risk probabilities, adjust constraints | Monthly risk update |
| Threat assessment | Quarterly | Scan for new threats, assess emerging risks, update taxonomy | Quarterly threat report |
| Comprehensive reassessment | Annually | Full re-evaluation of all risks, constraints, and safety measures | Annual risk reassessment |
| Incident-driven reassessment | After any SEV1 | Immediate review of the incident, root cause, and constraint gap | Incident-driven update |

### The Risk Drift Problem

Risks drift over time. A risk that was low-probability at deployment may become high-probability as the environment changes. A constraint that was effective at deployment may become insufficient as the agent's scope expands.

| Drift type | Cause | Detection | Mitigation |
|------------|-------|-----------|------------|
| Probability drift | Environment changes, making a risk more likely | Risk probability re-measurement | Update constraints, increase monitoring |
| Impact drift | Agent's scope expands, increasing the impact of a failure | Scope audit, impact re-assessment | Tighten constraints, narrow scope |
| Constraint staleness | Constraint was designed for a condition that no longer holds | Constraint effectiveness audit | Redesign constraint for current conditions |
| New risk emergence | A new threat appears that was not in the original taxonomy | Threat scanning, incident reports | Add to taxonomy, design mitigation |
| Risk interaction | Two previously independent risks begin interacting | Pattern analysis, incident investigation | Design interaction-specific constraints |

### The Risk Register

The risk register is the living document that tracks every identified risk, its current assessment, and its mitigation status:

| Field | Description | Update frequency |
|-------|-------------|-------------------|
| Risk ID | Unique identifier | Never |
| Description | What the risk is | On reassessment |
| Category | Operational, correctness, security, financial, etc. | On reassessment |
| Probability | Current probability estimate | Monthly |
| Impact | Current impact estimate | Monthly |
| Severity | Current severity (SEV1-5) | Monthly |
| Mitigation | Current mitigation strategy | On change |
| Constraint | Which constraint addresses this risk | On change |
| Status | Active, mitigated, closed | On change |
| Last assessed | Date of last assessment | Monthly |
| Assessed by | Person who performed the assessment | Monthly |

The risk register is reviewed in the monthly risk update. Each risk is re-assessed: has the probability changed? Has the impact changed? Is the mitigation still effective? Is the constraint still appropriate?

### The Threat Modeling Process

Threat modeling for agent systems follows a specific process that accounts for the agent's autonomous behavior:

1. **List the agent's capabilities**: What can the agent do? What tools does it have? What data can it access?

2. **For each capability, list the misuse modes**: How could the capability be misused? Not by an external attacker, but by the agent itself — through goal misalignment, reward hacking, or constraint bypass.

3. **For each misuse mode, assess the probability and impact**: How likely is the misuse? What is the consequence?

4. **For each high-probability, high-impact misuse, design a mitigation**: What constraint prevents the misuse? What monitoring detects it?

5. **Test the mitigation**: Verify that the constraint or monitoring actually prevents or detects the misuse.

This process is different from traditional threat modeling because the threat is the agent itself. Traditional threat modeling asks "how could an attacker exploit the system?" Agent threat modeling asks "how could the agent's own behavior cause harm?" The answer is not about external threats — it is about the agent's decision-making going wrong.

### The Risk Communication Protocol

Risk assessment is useless if it is not communicated to the people who can act on it. The risk communication protocol defines who receives what risk information, when, and in what format:

| Audience | Frequency | Format | Content |
|----------|-----------|--------|---------|
| Engineering team | Weekly | Stand-up update | New risks, status changes, mitigation progress |
| Engineering manager | Monthly | Risk summary | Risk count, severity distribution, trend, mitigation status |
| Gate authority | Per gate | Risk assessment report | Full risk register, mitigation evidence |
| Executive sponsor | Quarterly | Executive summary | Top 5 risks, organizational impact, mitigation investment |
| Compliance team | Per request | Audit trail export | Risk register, constraint documentation, incident history |
| On-call engineer | Per incident | Incident risk assessment | How the incident relates to known risks, what new risks it reveals |

The protocol ensures that risk information reaches the right audience at the right frequency. The engineering team needs weekly updates to act on risks in real time. The executive sponsor needs quarterly summaries to make investment decisions. The compliance team needs on-request access for regulatory audits. The on-call engineer needs per-incident assessments to respond effectively.

KEY: Chapter summary. A capability matrix scores each agent capability on accuracy, latency, failure mode, and scope, producing a deployment readiness score from 1 (not viable) to 5 (production-ready). Constraints are classified by type (safety, security, operational, financial, behavioral, quality, regulatory) and enforcement mechanism (hard, soft, advisory, monitored), each with characteristic failure modes and tradeoffs. The risk taxonomy adds agent-specific categories — goal misalignment, reward hacking, emergent behavior, capability misuse — to traditional software risks, with severity levels from SEV1 (critical) to SEV5 (informational). Failure mode analysis walks through each failure scenario from trigger to recovery, identifying detection gaps where silent failures hide. The safety envelope combines action, rate, time, output, and state constraints with a kill switch as the ultimate backstop. Constraint relaxation exercises reveal the tradeoff surface: what each constraint prevents, what relaxing it enables, and what evidence justifies changing the constraint level. Capability gaps are closed through build, buy, adapt, partner, narrow, or accept strategies, with accepted gaps tracked as capability debt in a living register. Continuous risk assessment operates on a cycle from baseline (pre-deployment) through monthly operational reviews to annual comprehensive reassessments, with the risk register as the living document that tracks every identified risk, its current probability, impact, severity, and mitigation status.

# Chapter 4: Stakeholder Alignment and Decision Rights

OBJECTIVES: Map all stakeholders affected by an agent system and classify them by power and interest. || Design RACI matrices specifically for agent systems with clear approval authority. || Construct approval workflows with escalation triggers and latency budgets. || Implement the approval gate pattern using local-first execution principles.

## 4.1 Stakeholder Identification and Mapping

Every agent deployment affects more people than the team that builds it. The agent's actions ripple outward: to users who receive its output, to engineers who maintain the systems it touches, to compliance officers who must verify its behavior, to executives who are accountable for its outcomes. Stakeholder identification is the process of finding every person or group affected by the agent and classifying them by how much they are affected and how much they can influence the deployment.

### The Stakeholder Discovery Process

1. **Start from the agent's actions**: List every action the agent can take. For each action, identify who is affected by the action's success and who is affected by its failure.

2. **Expand to dependencies**: For each system the agent touches, identify the team that owns that system. The team is a stakeholder — the agent's behavior affects their system's reliability, security, and performance.

3. **Expand to compliance**: Identify every regulatory or policy framework that governs the agent's domain. Each framework has a responsible person or team. They are stakeholders — the agent's behavior must comply with their rules.

4. **Expand to users**: Identify every person who uses the agent's output. They are stakeholders — the agent's quality affects their work.

5. **Expand to executives**: Identify the executive sponsor of the agent deployment. They are a stakeholder — the agent's outcomes affect their objectives.

6. **Expand to detractors**: Identify anyone who might oppose the deployment. They are stakeholders — their concerns must be addressed, not dismissed.

### Stakeholder Classification: The Power-Interest Grid

Classify each stakeholder on two axes: power (how much they can influence the deployment) and interest (how much the deployment affects them).

| Quadrant | Power | Interest | Strategy |
|----------|-------|----------|----------|
| High power, high interest | High | High | Manage closely: regular meetings, detailed reports, joint decision-making |
| High power, low interest | High | Low | Keep satisfied: periodic updates, no surprises, respect their time |
| Low power, high interest | Low | High | Keep informed: regular communication, transparency, listen to feedback |
| Low power, low interest | Low | Low | Monitor: minimal communication, watch for changes in power or interest |

A stakeholder's classification is not static. A team with low power during planning may gain power during deployment (when the agent touches their system). An executive with low interest during planning may gain interest during an incident. Re-classify stakeholders at each phase transition: planning, pilot, production, expansion.

### Stakeholder Register Template

For each stakeholder, maintain a register entry:

| Field | Description | Example |
|-------|-------------|---------|
| Name | The stakeholder (person, team, or group) | Platform Engineering Team |
| Role | Their relationship to the agent | Owns the database the agent queries |
| Power | High, medium, or low | High (can block deployment) |
| Interest | High, medium, or low | Medium (affected by query load) |
| Communication frequency | How often they need updates | Biweekly during pilot, monthly in production |
| Communication format | What format they need | Technical report with metrics |
| Decision rights | What decisions they can make | Can veto database access changes |
| Success criteria | What they need to consider the deployment successful | No degradation in database query latency |
| Risk concerns | What they are worried about | Agent overload during peak hours |
| Escalation path | How to escalate issues | Team lead, then engineering manager |

The register is a living document. It is updated when stakeholders change roles, when the agent's scope changes, or when the power-interest classification shifts. A stale register is a risk — it leads to missing stakeholders when the agent's scope expands.

### Common Missing Stakeholders

Stakeholders who are frequently overlooked:

- **Downstream service owners**: Teams that own systems the agent calls. They are affected by the agent's load on their systems but are often not consulted during planning.

- **Data subjects**: People whose data the agent processes. They are affected by the agent's data handling but have no direct relationship with the deployment.

- **Future maintainers**: Engineers who will maintain the agent after the original team moves on. They are affected by the agent's code quality, documentation, and architecture.

- **External integrators**: Third parties whose APIs the agent calls. They are affected by the agent's usage patterns and may have rate limits or usage policies.

- **Audit and compliance**: Teams responsible for regulatory compliance. They are affected by the agent's data handling, logging, and reporting.

## 4.2 RACI Matrices for Agent Systems

A RACI matrix defines who is Responsible, Accountable, Consulted, and Informed for each decision in the agent's lifecycle. Agent systems require RACI matrices that are more detailed than traditional software RACI matrices because the decisions involve autonomous action, safety constraints, and human-in-the-loop approval.

### RACI Definitions for Agent Systems

- **Responsible (R)**: The person who does the work. For an agent system, this may be the agent itself (for autonomous decisions) or a human ( for decisions requiring approval).

- **Accountable (A)**: The person who owns the outcome. There is exactly one Accountable person per decision. For an agent system, the Accountable person is the human who is responsible for the agent's behavior, not the agent itself. The agent is a tool; the human who deploys it is accountable for its actions.

- **Consulted (C)**: People whose input is required before the decision is made. They are experts or stakeholders whose perspective must be considered. Consultation is two-way: they provide input, and their input must be acknowledged.

- **Informed (I)**: People who are told after the decision is made. They do not provide input but need to know the outcome. Information is one-way: they receive notification.

### The Agent Lifecycle RACI

| Decision | Responsible | Accountable | Consulted | Informed |
|----------|-------------|-------------|-----------|----------|
| Agent objective definition | Product manager | Engineering lead | Team, stakeholders | Executive sponsor |
| Boundary design | Engineering lead | Engineering manager | Security team, platform team | All stakeholders |
| Constraint design | Security engineer | Engineering lead | Compliance team, legal | Product manager |
| Tool set definition | Engineering lead | Engineering lead | Security team, platform team | Product manager |
| Capability assessment | ML engineer | Engineering lead | QA team | Product manager |
| Risk assessment | Security engineer | Engineering manager | Compliance, legal, product | Executive sponsor |
| Pilot deployment | Engineering lead | Engineering manager | All stakeholders | Executive sponsor |
| Production deployment | Engineering lead | Engineering director | Security, compliance, platform | All stakeholders |
| Incident response | On-call engineer | Engineering manager | Security team (if security incident) | All stakeholders |
| Constraint relaxation | Engineering lead | Engineering director | Security, compliance | Product manager, stakeholders |
| Agent decommission | Engineering lead | Engineering manager | All stakeholders | Users, executive sponsor |

### Key RACI Principles for Agent Systems

**The agent is never Accountable.** Accountability belongs to a human. The agent may be Responsible (it does the work), but a human is always Accountable for the outcome. This is a design principle, not a legal opinion: if the agent's action causes harm, a human must be identifiable as the person who was accountable for the agent's behavior.

**Consultation is not optional.** A Consulted stakeholder's input must be sought and acknowledged before the decision is made. Skipping consultation and informing after the fact changes a C to an I — it removes the stakeholder's input from the decision, which is a governance failure if the stakeholder was Consulted for a reason (they have expertise the decision needs).

**One Accountable per decision.** If two people are Accountable, no one is. If the matrix shows two A's for a decision, one must be changed to R or C. The Accountable person can delegate the work (R) but cannot delegate the accountability.

**The RACI matrix is reviewed at every phase transition.** Roles change: the product manager may be Accountable during planning, but the engineering lead is Accountable during deployment. Update the matrix when the phase changes.

### The Approval Authority Matrix

For decisions that require approval, define who approves and under what conditions:

| Decision class | Approver | Condition | Fallback approver |
|---------------|----------|-----------|-------------------|
| Routine action (read, query) | Agent (autonomous) | Within scope and constraints | N/A |
| Low-impact write | Agent (autonomous) | Within rate limit and scope | N/A |
| Medium-impact write | Engineering lead | Within business hours | Engineering manager |
| High-impact write | Engineering manager | Documented change request | Engineering director |
| Schema change | Database team lead | Reviewed by security | Engineering director |
| External communication | Product manager | Reviewed by compliance | Engineering director |
| Production deployment | Engineering director | All gates passed | VP Engineering |
| Constraint relaxation | Engineering director | Risk assessment complete | VP Engineering |
| Emergency constraint relaxation | On-call engineer | Incident in progress, documented | Engineering manager (post-hoc) |

The approval authority matrix defines the decision rights at each level of the organization. It is the bridge between the RACI matrix (who is involved) and the approval workflow (how decisions are made).

## 4.3 Approval Workflow Design

Approval workflows are the mechanism by which the agent's proposed actions are reviewed and authorized before execution. The workflow design determines the agent's effective speed, the human's cognitive load, and the system's safety.

### Approval Workflow Types

| Workflow type | Description | Human load | Agent speed | Use when |
|---------------|-------------|-------------|-------------|----------|
| Per-action approval | Every action requires human approval | High | Slow | Level 2, novel tasks, high stakes |
| Batch approval | Actions are grouped and approved in batches | Medium | Medium | Level 2, repetitive tasks, moderate stakes |
| Exception approval | Actions are autonomous unless flagged | Low | Fast | Level 3, mature patterns, bounded scope |
| Sampling approval | A sample of actions is reviewed | Low | Fast | Level 4, high-volume, low individual stakes |
| Post-hoc review | All actions are autonomous and reviewed after | None (during) | Fastest | Level 4, low stakes, reviewable outcomes |
| No approval | Actions are fully autonomous | None | Fastest | Level 5, irreversible tolerance is high |

### The Approval Latency Budget

Every approval workflow has a latency budget — the maximum time between the agent proposing an action and the action being executed. The budget determines the agent's effective speed and the human's response time requirement.

| Budget | Agent speed | Human requirement | Suitable for |
|--------|-------------|-------------------|--------------|
| Less than 1 minute | Fast | Dedicated approver watching a queue | Time-critical operations |
| 1-15 minutes | Medium | Approver checks queue regularly | Standard operations |
| 15-60 minutes | Slow | Approver checks queue periodically | Non-urgent changes |
| 1-4 hours | Very slow | Approver reviews in batches | Planned changes |
| 1 business day | Batch | Approver reviews daily batch | Non-urgent, high-volume |

The latency budget must be realistic. If the budget is 1 minute but the approver checks the queue every 15 minutes, the budget is not 1 minute — it is 15 minutes. The effective budget is the approver's response time, not the stated budget.

If the budget is too tight for the approver's availability, either widen the budget or add more approvers. Do not set a budget that the approver cannot meet — it creates a false expectation of speed and causes the agent to hang waiting for approval that arrives late.

### Escalation Triggers

An escalation trigger is a condition that automatically increases the approval level. When a trigger fires, an action that would normally be autonomous or batch-approved requires immediate human approval.

| Trigger | Condition | Escalation to |
|---------|-----------|---------------|
| Cost threshold | Action cost exceeds daily budget | Engineering lead approval |
| Rate threshold | Action rate exceeds rate limit | Immediate approval, rate reduction |
| Novelty | Agent encounters unfamiliar input pattern | Human review before proceeding |
| Failure cascade | Agent's last action failed | Pause and human review |
| Scope violation | Agent attempts out-of-scope action | Block and human review |
| Confidence drop | Agent's confidence score below threshold | Human review of action |
| External event | External system reports an incident | Pause all actions, human review |
| Time boundary | Action attempted outside business hours | Queue for next business day |

Escalation triggers are not optional. They are the safety net that catches situations the normal approval workflow does not anticipate. Without triggers, the agent operates in a binary mode — approved or not — and misses the gray zone where the action is technically within scope but contextually risky.

### The Escalation Package

When an action is escalated, the human receives an escalation package. The package contains everything the human needs to make a decision:

1. **Action summary**: What the agent wants to do, in one sentence.

2. **Context**: Why the agent wants to do it. What is the current state? What is the objective? What has the agent done so far?

3. **Alternatives**: What other actions the agent considered and why it rejected them.

4. **Risk assessment**: What can go wrong if the action is approved. What is the worst case?

5. **Reversibility**: Can the action be undone? If so, how? If not, what is the impact?

6. **Constraint status**: Which constraints are in play? Has any constraint been relaxed for this action?

7. **Historical context**: Has the agent taken similar actions before? What were the outcomes?

The escalation package must be complete enough for the human to make an informed decision without additional investigation. If the human needs to look up additional information, the package is incomplete. The goal is a decision in under 2 minutes for most escalations, which requires all necessary information to be presented upfront.

### The Approval Log

Every approval decision is logged with:

- **Timestamp**: When the decision was made.
- **Approver**: Who made the decision.
- **Action**: What was approved or rejected.
- **Decision**: Approved, rejected, or deferred.
- **Rationale**: Why the decision was made (one sentence).
- **Outcome**: What happened after the action was taken (for approved actions).

The approval log is the audit trail for the agent's decision-making. It is reviewed periodically to identify patterns: approvers who always approve (rubber-stamping), actions that are always escalated (over-conservative), and decisions that lead to failures (incorrect approvals).

## 4.4 Escalation Paths and Decision Authority

Escalation paths define how decisions move up the organizational hierarchy when the current level cannot decide. A well-designed escalation path ensures that decisions are made at the right level — not too low (under-authorized) and not too high (over-escalated).

### Escalation Path Design

An escalation path has the following properties:

- **Levels**: The hierarchy of decision authority. Each level has more authority than the one below it.

- **Triggers**: The conditions that cause a decision to escalate from one level to the next.

- **Timeout**: The maximum time a decision can sit at a level before it automatically escalates. The timeout prevents decisions from getting stuck.

- **Fallback**: What happens if the highest level is unavailable. The fallback is typically a pre-authorized decision rule (approve with additional constraints) or a hold (the action is not taken until the highest level is available).

- **Auditability**: Every escalation is logged with the reason, the level, and the decision.

### Example Escalation Path

| Level | Authority | Triggers to escalate up | Timeout |
|-------|----------|------------------------|---------|
| 1 | Agent (autonomous) | Novel situation, confidence drop, constraint violation | 0 seconds (immediate) |
| 2 | On-call engineer | Cost above threshold, scope expansion, repeated failure | 5 minutes |
| 3 | Engineering lead | Production change, external communication, schema change | 15 minutes |
| 4 | Engineering manager | High-impact change, security concern, compliance question | 30 minutes |
| 5 | Engineering director | Strategic decision, vendor access, constraint relaxation | 1 hour |
| 6 | VP Engineering | Cross-organizational impact, regulatory escalation | 4 hours |

The timeout is the key mechanism that prevents decisions from getting stuck. Without a timeout, a decision escalates to level 3, the engineering lead is in a meeting, and the decision sits for hours. With a timeout, the decision automatically escalates to level 4 after 15 minutes. If level 4 is also unavailable, it escalates to level 5 after 30 minutes. The chain continues until someone can decide.

### Decision Authority Delegation

Authority can be delegated downward. A manager at level 4 can delegate their authority to an engineer at level 3 for a specific class of decisions. The delegation is:

- **Time-limited**: The delegation expires after a defined period (e.g., one week).
- **Scope-limited**: The delegation covers specific decision classes (e.g., database access changes for the staging environment).
- **Revocable**: The delegating manager can revoke the delegation at any time.
- **Logged**: The delegation is recorded in the approval log.

Delegation is the mechanism that makes the escalation path practical. Without delegation, every decision that exceeds level 3 must wait for the engineering manager. With delegation, the engineering lead can handle level 4 decisions for a week while the manager is on vacation.

### The Decision Latency Budget

The decision latency budget is the maximum time from the agent proposing an action to the action being executed (or rejected). It is the sum of:

- **Agent processing time**: How long the agent takes to formulate the proposal.
- **Escalation time**: How long the proposal spends in the escalation chain.
- **Decision time**: How long the approver takes to decide.
- **Execution time**: How long the executor takes to carry out the action.

| Component | Typical budget | Reduction strategy |
|-----------|---------------|-------------------|
| Agent processing | 1-10 seconds | Faster model, simpler planning |
| Escalation | 0-60 minutes | Reduce escalation triggers, delegate authority |
| Decision | 1-5 minutes | Better escalation packages, pre-authorized rules |
| Execution | 0-30 seconds | Faster tools, parallel execution |

The escalation component dominates. A 15-minute escalation timeout means a 15-minute latency budget even if the agent processes in 1 second. To reduce the latency budget, reduce the escalation timeout or delegate authority so fewer decisions escalate.

## 4.5 Communication Protocols Between Stakeholders

Communication protocols define how information flows between the agent, the stakeholders, and the human approvers. A well-designed protocol ensures that the right people have the right information at the right time, without flooding everyone with noise.

### Communication Types

| Type | Direction | Frequency | Format | Recipients |
|------|-----------|-----------|--------|-------------|
| Status report | Agent to stakeholders | Daily | Metrics dashboard | All informed stakeholders |
| Escalation alert | Agent to approver | On trigger | Escalation package | Current level approver |
| Incident notification | Agent to on-call | On incident | Incident summary | On-call engineer |
| Decision log | Approver to audit trail | Per decision | Structured log entry | Compliance team |
| Stakeholder update | Project lead to stakeholders | Weekly | Progress report | All consulted stakeholders |
| Executive briefing | Engineering lead to executive | Monthly | Executive summary | Accountable executives |
| Compliance report | Agent to compliance | On request | Audit trail export | Compliance team |

### The Communication Hierarchy

Information flows through a hierarchy, with each level filtering for relevance:

1. **Raw agent logs**: Every action, every tool call, every output. Stored in the audit trail. Accessed only for debugging or compliance audits.

2. **Aggregated metrics**: The raw logs summarized into metrics (action count, success rate, cost, latency). Accessed by the engineering team for monitoring.

3. **Status reports**: The metrics summarized into a human-readable status. Accessed by stakeholders for oversight.

4. **Escalation alerts**: Specific actions that require human attention. Accessed by the approver.

5. **Incident notifications**: Failures that require immediate response. Accessed by the on-call engineer.

6. **Executive briefings**: The status and incidents summarized for executive consumption. Accessed by executives.

Each level filters and summarizes the level below. The raw logs contain everything; the executive briefing contains the minimum necessary. The filtering is lossy — information is dropped at each level — so the raw logs must be available for drill-down when the summary does not contain enough detail.

### Communication Failure Modes

| Failure mode | Cause | Impact | Mitigation |
|---------------|-------|--------|------------|
| Alert fatigue | Too many alerts, most non-critical | Approvers ignore alerts | Tighten alert thresholds, deduplicate |
| Missing stakeholder | Stakeholder not in the register | Decision made without input | Review register at every phase |
| Information loss | Summary drops critical detail | Executive makes uninformed decision | Drill-down links in summaries |
| Latency mismatch | Communication arrives after the decision is made | Decision is made without input | Synchronous communication for time-critical |
| Format mismatch | Stakeholder needs a different format | Information is not consumed | Match format to stakeholder preference |
| Over-communication | Too much detail for the audience | Stakeholder ignores communication | Right-size communication to audience |

## 4.6 The Approval Gate Pattern in Practice

The approval gate pattern is the architectural pattern that implements human-in-the-loop approval. It is the bridge between the organizational decision rights (who can approve) and the technical execution (how the approval is enforced).

### The Pattern Structure

The approval gate has the following components:

1. **Proposal**: The agent formulates a proposed action, including the action type, inputs, rationale, and risk assessment.

2. **Gate evaluation**: The gate checks the proposal against the approval rules. Which level of approval is required? Is the action within the autonomous scope?

3. **Routing**: If approval is required, the gate routes the proposal to the appropriate approver with the escalation package.

4. **Decision**: The approver reviews the proposal and decides: approve, reject, or modify.

5. **Execution**: If approved, the action is executed. If rejected, the agent is notified and can re-plan. If modified, the modified action is executed.

6. **Logging**: The decision, the rationale, and the outcome are logged.

### Approval Gate Design Principles

**The gate is in the executor, not the planner.** The planner proposes actions; the executor checks them against the gate. This separation prevents the planner from bypassing the gate — the planner cannot execute, only propose. The executor is the last line of defense.

**The gate is configurable, not hard-coded.** The approval rules are data, not code. They can be changed without a deployment. This makes it possible to tighten or relax rules in response to incidents without a code change.

**The gate has a default-deny posture.** If the gate cannot determine whether an action is approved, it blocks the action. The default is safety, not convenience. A misconfiguration that blocks legitimate actions is recoverable (fix the configuration); a misconfiguration that allows harmful actions may not be.

**The gate logs every decision, including approvals.** The audit trail includes both approved and rejected actions. An approval is a decision with consequences — it is logged so that patterns can be identified (approver always approves, action always approved) and reviewed.

### Local-First Approval Execution

An emerging pattern in agent architecture is local-first approval execution: the agent, the approval gate, and the work products all reside on the operator's local machine. No external service is involved in the approval decision — the gate runs locally, the approver is the local operator, and the work products are stored locally.

This pattern is exemplified by Aegis Agent (github.com/aminazimi42-coder/aegis-agent), a local-first FastAPI cognitive-twin for one senior operator. Aegis implements approval-gated local execution: the agent proposes actions, the operator approves each action before execution, and all work products are stored locally in SQLite under a configurable data directory. The tool interface is constrained by a tool allow-list cage in its safety module, which limits which tools the agent may call. A redact_secrets function strips API keys from any output before it is transmitted, preventing credential leakage through the approval channel. The product loop stays entirely local — the agent runs on localhost (port 8741), the operator's profile is consented and stored under the operator's home directory, and no external service processes the approval decisions.

The local-first pattern has specific advantages for approval-gated systems:

- **No network latency in the approval loop**: The proposal, the decision, and the execution all happen on the same machine. The latency is human, not network.

- **No external dependency for safety**: The approval gate does not depend on an external service being available. If the network is down, the approval gate still works.

- **Data locality**: The work products, the approval log, and the agent state are all local. There is no data traversing the network to an external approval service.

- **Operator sovereignty**: The operator owns the approval decisions, the work products, and the agent state. No external party can override the operator's approval or access the work products without the operator's consent.

The tradeoff is scalability: a local-first system serves one operator. If multiple operators need to coordinate, the local-first pattern requires a federation layer — each operator runs their own agent, and coordination happens through a separate communication channel, not through a central service.

### The Approval Gate Verification Checklist

Before deploying an approval gate, verify:

- [ ] Every action the agent can take passes through the gate before execution.

- [ ] The gate's default posture is deny: unknown actions are blocked, not allowed.

- [ ] The gate's rules are configurable without a code deployment.

- [ ] Every decision (approve, reject, modify) is logged with timestamp, approver, rationale, and outcome.

- [ ] The escalation package contains enough information for the approver to decide without additional investigation.

- [ ] The escalation timeout prevents decisions from getting stuck when an approver is unavailable.

- [ ] The gate has been tested: each rule fires when the condition is met.

- [ ] The gate has been penetration-tested: the agent cannot bypass the gate through prompt injection, tool misuse, or architecture bypass.

- [ ] The gate's rules have been reviewed by a person who did not design them.

- [ ] The audit trail is queryable: a human can search by approver, by action type, by decision, by time.

### The Approval Fatigue Problem

Approval fatigue is the degradation of decision quality that occurs when an approver makes too many decisions. As the volume of approvals increases, the approver spends less time on each decision, rubber-stamps more actions, and misses genuinely risky proposals.

Approval fatigue is a measurable phenomenon:

| Approval volume per day | Decision quality | Risk |
|--------------------------|-----------------|------|
| 1-10 | High | Low |
| 10-30 | Medium | Medium |
| 30-50 | Low | High |
| 50+ | Very low (rubber-stamping) | Very high |

When the approval volume exceeds 30 per day, introduce batch approval (group similar actions) or exception approval (only unusual actions require approval). When it exceeds 50, the approval gate is not functioning — the approver is not reviewing, and the gate is a rubber stamp.

The solution is not to remove the gate but to reduce the volume. Most actions should be autonomous (within the gate's rules); only the unusual should require approval. If every action requires approval, the agent's autonomy level is wrong — it should be Level 2 (assisted), not Level 3 (bounded), and the team should consider whether Level 2 is the right level for the task.

### Post-Approval Review

After an action is approved and executed, the outcome should be reviewed. Post-approval review closes the feedback loop: the approver learns whether their decision was correct, the team identifies systematic approval errors, and the gate's rules are adjusted based on observed outcomes.

Post-approval review metrics:

| Metric | Definition | Target |
|--------|-----------|--------|
| Approval accuracy | Percent of approved actions that did not cause issues | Above 95% |
| Rejection accuracy | Percent of rejected actions that would have caused issues | Above 80% |
| Escalation rate | Percent of actions that required escalation | Below 10% |
| Approver latency | Median time from proposal to decision | Below 5 minutes |
| Outcome correlation | Correlation between approval and success | Above 0.8 |

Approval accuracy below 95% means the approver is approving actions that should be rejected — either the approver is not reviewing carefully (fatigue) or the escalation package does not provide enough information. Rejection accuracy below 80% means the approver is rejecting actions that would have been fine — the approver is over-conservative, or the escalation package does not convey the action's safety.

## 4.7 The Governance Framework

Agent governance is the set of policies, processes, and authorities that guide how agents are deployed, operated, and retired in an organization. Without governance, each team deploys agents independently, with different standards, different constraints, and different risk tolerances. The result is inconsistency: some agents are well-controlled, others are not; some teams have mature operations, others do not. Governance creates a floor — a minimum standard that every agent deployment must meet.

### Governance Components

| Component | Purpose | Owner | Frequency |
|-----------|---------|-------|-----------|
| Deployment policy | Defines what agents can be deployed and under what conditions | Engineering leadership | Annual review |
| Constraint standard | Defines the minimum constraint envelope for every agent | Security team | Annual review |
| Audit standard | Defines what must be logged and for how long | Compliance team | Annual review |
| Incident response standard | Defines the minimum incident response process | Engineering leadership | Annual review |
| Maturity standard | Defines the minimum organizational maturity for agent operations | Engineering leadership | Annual review |
| Stakeholder standard | Defines the minimum stakeholder engagement process | Product leadership | Annual review |
| Risk standard | Defines the minimum risk assessment process | Security team | Annual review |

### The Governance Council

The governance council is the body that sets and maintains the governance standards. It is not a daily operational body — it meets monthly to review standards, assess compliance, and update policies.

Council membership:

- **Engineering leadership**: Sets technical standards, approves exceptions.
- **Security leadership**: Sets security standards, reviews constraint envelopes.
- **Compliance leadership**: Sets regulatory standards, reviews audit trails.
- **Product leadership**: Sets stakeholder standards, reviews user impact.
- **Operations leadership**: Sets operational standards, reviews incident response.

The council does not approve individual deployments — that is the gate authority's role. The council sets the standards that every deployment must meet. The gate authority verifies compliance with the standards.

### The Exception Process

Not every agent deployment fits the governance standards. A research prototype may need looser constraints. A time-sensitive deployment may need an expedited gate. The exception process provides a controlled path for deviating from the standards:

1. **Exception request**: The team requests an exception, documenting what standard they want to deviate from, why, and what compensating controls they will put in place.

2. **Risk assessment**: The security team assesses the risk of the exception. What is the additional risk? What is the mitigation?

3. **Approval**: The governance council (or a designated subset) approves or rejects the exception. The approval is time-limited and scope-limited.

4. **Monitoring**: The exception is monitored. If the exception causes problems, it is revoked.

5. **Expiration**: The exception expires after a defined period. The team must either comply with the standard or request a renewal.

The exception process is not a loophole — it is a controlled deviation. Every exception is documented, monitored, and time-limited. An exception that becomes permanent is a standard change, not an exception.

### The Governance Audit

The governance audit is a periodic assessment of whether the organization's agent deployments comply with the governance standards. The audit is performed by the compliance team or an external auditor.

Audit checklist:

- [ ] Every agent deployment has a documented constraint envelope that meets the constraint standard.

- [ ] Every agent deployment has an audit trail that meets the audit standard.

- [ ] Every agent deployment has an incident response plan that meets the incident response standard.

- [ ] Every agent deployment has a stakeholder register that meets the stakeholder standard.

- [ ] Every agent deployment has a risk assessment that meets the risk standard.

- [ ] The organization's maturity meets the maturity standard for the agents it operates.

- [ ] No exceptions are past their expiration date.

- [ ] All exceptions have documented compensating controls.

The audit produces a report that is reviewed by the governance council. Non-compliance is tracked and remediated. Persistent non-compliance is escalated to executive leadership.

The audit frequency depends on the organization's maturity and the agent's risk profile. At Level 1 maturity, the audit is annual. At Level 2, it is biannual. At Level 3 and above, it is quarterly. High-risk agents — those with access to production data, external communication capabilities, or financial systems — are audited quarterly regardless of maturity level.

The audit report includes a compliance score: the percentage of checklist items that pass. A score below 80 percent triggers a remediation plan with a deadline. A score below 60 percent triggers an immediate halt to new agent deployments until the compliance issues are resolved. The score is reported to the governance council and the executive sponsor.

The audit report is distributed to all stakeholders, not just the engineering team. A compliance score is meaningful only when the people who depend on the agent's compliance can verify it. Distribution is through the same channels as the status report — the dashboard, the stakeholder update, the executive briefing.

## 4.8 Stakeholder Communication Templates

Consistent communication across agent deployments reduces the cognitive load on stakeholders. When every agent team uses the same templates for status reports, incident notifications, and gate reviews, stakeholders can process the information faster because the format is familiar.

### The Status Report Template

~~~text
Agent Status Report

Agent: [name]
Period: [date range]
Owner: [team]

Metrics:
  Success rate: [X]% (target: [Y]%)
  Cost per session: $[X] (budget: $[Y])
  Escalation rate: [X]% (target: below [Y]%)
  Incidents: [N] SEV1, [N] SEV2, [N] SEV3

Highlights:
  - [Key achievement or improvement]

Concerns:
  - [Key risk or degradation]

Next period:
  - [Planned changes or improvements]
~~~

### The Incident Notification Template

~~~text
Agent Incident Notification

Agent: [name]
Severity: SEV[N]
Time detected: [timestamp]
Time resolved: [timestamp or "ongoing"]

Summary: [one-sentence description]

Impact: [users affected, systems impacted, cost]

Current status: [containment, investigation, resolved]

Next update: [time]
~~~

### The Gate Review Template

~~~text
Agent Gate Review

Agent: [name]
Gate type: [pilot to production / expansion / annual review]
Date: [date]
Gate authority: [name]

Checklist summary:
  Technical: [N/N items passed]
  Operational: [N/N items passed]
  Organizational: [N/N items passed]

Evidence reviewed: [reference to evidence documents]

Risks identified: [list of residual risks]

Decision: [approved / blocked / conditional]
Conditions: [if conditional, list conditions]
~~~

These templates are not mandatory — they are starting points. Each team may adapt them to their context, but the structure should be consistent across the organization. Consistency reduces the cognitive load on stakeholders who interact with multiple agent deployments.

The templates should be versioned. When a template changes, the version is incremented and the previous version is archived. Stakeholders who receive reports in the old format are notified of the change and given a transition period to adapt to the new format. A template change without notification is a communication failure — stakeholders receive a report in an unfamiliar format and spend time decoding it instead of acting on it.

The templates should be tested before deployment. A team member who did not create the template should fill it in and verify that the result is clear, complete, and actionable. If the template is ambiguous or incomplete, it is revised before deployment. A template that is not tested is a template that produces unclear reports.

The communication cadence is as important as the communication format. A daily status report that arrives at 9 AM is useful because the team can act on it during the day. The same report arriving at 5 PM is less useful because the team has already made decisions without it. Match the delivery time to the consumption time.

The escalation template deserves special attention because it is the template used under time pressure. When an approver receives an escalation, they have minutes to decide, not hours. The template must be scannable — the approver should be able to understand the action, the risk, and the decision in under 30 seconds. A template that requires reading three paragraphs before reaching the decision point is a template that wastes the approver's time.

The gate review template is the most formal of the templates because it is the record of a governance decision. It is archived with the audit trail and may be reviewed by regulators or auditors years after the decision. The template must be complete enough that a person who was not present at the meeting can understand what was decided, why, and on what evidence.

KEY: Chapter summary. Stakeholder identification starts from the agent's actions and expands to dependencies, compliance, users, executives, and detractors, with each stakeholder classified on a power-interest grid. RACI matrices for agent systems assign accountability to a human — never the agent — and define consultation as two-way input, not notification. Approval workflows range from per-action approval (Level 2) to post-hoc review (Level 4), with a latency budget that must match the approver's actual availability. Escalation triggers automatically increase the approval level for novel, costly, or risky actions, with a timeout that prevents decisions from getting stuck. The approval gate pattern implements human-in-the-loop approval in the executor, with a default-deny posture, configurable rules, and complete audit logging. Local-first approval execution, as demonstrated by Aegis Agent, keeps the approval loop on the operator's machine with no external dependency for safety. Approval fatigue degrades decision quality above 30 approvals per day and is mitigated by batch or exception approval. Post-approval review closes the feedback loop with metrics on approval accuracy, rejection accuracy, and outcome correlation. Agent governance creates a floor of minimum standards through a governance council, exception process, and periodic audit, ensuring consistency across deployments.

# Chapter 5: From Pilot to Production Readiness Criteria

OBJECTIVES: Diagnose the specific gaps between pilot and production deployment for agent systems. || Apply technical and operational readiness checklists with measurable criteria. || Assess organizational maturity for agent operations using a levelled model. || Design observability, incident response, and production gate criteria specific to autonomous agents.

## 5.1 The Pilot-to-Production Gap

A pilot that works is not a production system that works. The gap between pilot and production is not a matter of scale — it is a matter of failure modes, observability, organizational readiness, and operational discipline. Pilots succeed in controlled environments with forgiving conditions. Production systems must succeed in uncontrolled environments with adversarial conditions.

### Why Pilots Succeed

Pilots succeed because the conditions are favorable:

- **Known inputs**: The pilot processes a curated set of inputs that the team has tested. Production receives inputs the team has never seen.

- **Forgiving failures**: A pilot failure is a data point. A production failure is an incident. The consequences are different, so the tolerance for failure is different.

- **Manual oversight**: The pilot is watched by the team that built it. Problems are caught by humans who are deeply familiar with the system. Production is watched by on-call engineers who may have never seen the system before.

- **Limited scope**: The pilot does one thing. Production does many things, and the interactions between them produce emergent behavior that the pilot did not exercise.

- **No adversarial input**: The pilot's users are cooperative. Production's users may be adversarial, confused, or creative in ways that break assumptions.

- **No SLA**: The pilot has no uptime requirement. Production has an SLA, and violating it has consequences.

### The Gap Dimensions

| Dimension | Pilot | Production | Gap |
|-----------|-------|-------------|-----|
| Input variety | Curated, tested | Unbounded, novel | Must handle unknown inputs |
| Failure tolerance | Learning opportunity | Incident | Must minimize failure rate |
| Oversight | Expert human | On-call engineer | Must be operable by non-experts |
| Scope | Single function | Multiple functions | Must handle interactions |
| User behavior | Cooperative | Adversarial, confused | Must handle misuse |
| Uptime | Best effort | SLA-bound | Must be reliable |
| Scale | Low volume | High volume | Must scale without degradation |
| Change frequency | Infrequent | Continuous | Must handle deployments without downtime |

### The Gap Analysis Process

Before moving from pilot to production, perform a gap analysis for each dimension:

1. **Inventory the pilot's conditions**: What inputs did the pilot process? What was the failure rate? Who monitored it? What was the scope? What was the volume?

2. **Inventory the production requirements**: What inputs will production process? What is the required failure rate? Who will monitor it? What is the scope? What is the volume? What is the SLA?

3. **For each dimension, compute the gap**: The gap is the difference between the pilot's condition and the production requirement. A large gap means the system is not ready for production in that dimension.

4. **For each gap, define a closure plan**: What changes are needed to close the gap? What is the timeline? Who is responsible?

5. **Prioritize by risk**: Close the highest-risk gaps first. A gap in failure tolerance is higher risk than a gap in change frequency.

### Common Pilot-to-Production Failures

| Failure | Pilot condition | Production condition | Root cause |
|---------|----------------|---------------------|------------|
| Hallucination in production | Curated inputs, no hallucination | Novel inputs, hallucination on unfamiliar topics | Pilot did not exercise novel input handling |
| Rate limit exhaustion | Low volume, no rate limits | High volume, external rate limits | Pilot did not test under production load |
| Context overflow | Short tasks, fits in context window | Long tasks, exceeds context window | Pilot tasks were shorter than production tasks |
| Cascade failure | Single agent, no dependencies | Multiple agents, dependent chain | Pilot did not test multi-agent interactions |
| Silent degradation | Team watches every output | On-call engineer checks alerts | Pilot had human review; production has alert-based review |
| Scope violation | Controlled tool set | Expanded tool set with broader access | Pilot had narrow scope; production has wider scope |
| Cost overrun | Low volume, low cost | High volume, high cost | Pilot did not test cost at production volume |

## 5.2 Readiness Checklist: Technical

The technical readiness checklist covers the system's architecture, code quality, testing, performance, and security. Every item must be verified with evidence, not assertion.

### Architecture

- [ ] The agent's architecture is documented with a diagram showing all components, their interfaces, and their dependencies.

- [ ] The architecture diagram identifies the decision points (where the agent makes autonomous decisions) and the approval gates (where human input is required).

- [ ] The architecture has been reviewed by an engineer who did not build it. The review is documented.

- [ ] Every component has a defined interface. The interface specifies inputs, outputs, error semantics, and versioning.

- [ ] The architecture has no circular dependencies. Component A does not depend on Component B which depends on Component A.

- [ ] The architecture has been stress-tested: every component has been tested at 2x the expected production load.

- [ ] The architecture has a defined failure mode for each component. What happens when each component fails?

- [ ] The architecture has a defined rollback path. If the agent is deployed and causes problems, how is it rolled back?

### Code Quality

- [ ] The code passes all linters with zero warnings.

- [ ] The code has no TODO comments in production paths. TODOs in non-production paths are tracked in an issue tracker.

- [ ] The code has documentation for every public function, class, and module.

- [ ] The code has inline comments for non-obvious logic. A reader who did not write the code can understand each section.

- [ ] The code has no hard-coded secrets, credentials, or environment-specific values.

- [ ] The code has been reviewed by at least one engineer who did not write it. The review is documented.

- [ ] The code has a defined style guide, and the code follows it.

- [ ] The code has no functions longer than 50 lines. Longer functions are refactored into smaller units.

### Testing

- [ ] Unit test coverage exceeds 80 percent of lines.

- [ ] Integration test coverage includes every external dependency (database, API, message queue).

- [ ] End-to-end test coverage includes at least one complete workflow from agent start to agent finish.

- [ ] The test suite includes negative tests: inputs that should fail, and the agent handles them correctly.

- [ ] The test suite includes adversarial tests: inputs designed to break the agent (prompt injection, tool misuse, scope violation).

- [ ] The test suite includes load tests: the agent handles the expected production load without degradation.

- [ ] The test suite includes failure injection tests: when a dependency fails, the agent degrades gracefully.

- [ ] The test suite is run automatically on every code change (CI).

- [ ] The test suite has no flaky tests. Flaky tests are fixed or removed.

- [ ] The test suite runs in under 10 minutes. Longer test suites discourage frequent runs.

### Performance

- [ ] The agent's p50 latency is within the budget for all tested workloads.

- [ ] The agent's p99 latency is within the budget for all tested workloads.

- [ ] The agent's memory usage is within the budget for all tested workloads.

- [ ] The agent's CPU usage is within the budget for all tested workloads.

- [ ] The agent's cost per invocation is within the budget for all tested workloads.

- [ ] The agent has been profiled. The bottleneck (LLM inference, tool calls, parsing) is identified and documented.

- [ ] The agent's performance does not degrade with session length. Long sessions are as fast as short sessions.

- [ ] The agent's performance does not degrade with concurrent sessions. Multiple concurrent sessions do not interfere.

- [ ] The agent's performance under load is within 20 percent of its performance at rest.

- [ ] The agent has a performance regression test: performance is measured on every code change and compared to the baseline.

### Security

- [ ] The agent cannot access data outside its documented scope. Access control is enforced at the database, API, and file system levels.

- [ ] The agent's tool set is reviewed for unnecessary capabilities. Every tool the agent has is required for its function.

- [ ] The agent's prompts are reviewed for prompt injection vulnerabilities. Can an adversarial input cause the agent to take an unintended action?

- [ ] The agent's secrets are stored in a secret manager, not in code or configuration files.

- [ ] The agent's audit trail is tamper-proof. Audit records cannot be modified or deleted.

- [ ] The agent has been penetration-tested by a security engineer.

- [ ] The agent's dependencies are scanned for known vulnerabilities (SBOM, dependency audit).

- [ ] The agent's network access is restricted to the minimum required. There is no unrestricted outbound network access.

- [ ] The agent's error messages do not leak sensitive information. Stack traces, internal paths, and secrets are not in user-facing errors.

- [ ] The agent's data handling complies with the organization's data classification policy. PII is handled at the correct classification level.

## 5.3 Readiness Checklist: Operational

The operational readiness checklist covers the processes, procedures, and documentation that make the system operable by humans who are not the original developers.

### Runbooks

- [ ] A runbook exists for every alert the system can produce. The runbook describes the alert, the likely cause, the diagnostic steps, and the remediation.

- [ ] The runbooks are accessible to on-call engineers without requiring access to the source code.

- [ ] The runbooks have been tested by an engineer who did not write them. Can they follow the runbook and resolve the issue?

- [ ] The runbooks include escalation contacts: who to call when the runbook's steps do not resolve the issue.

- [ ] The runbooks are version-controlled and updated when the system changes.

- [ ] The runbooks include a "last updated" date. Runbooks older than 6 months are reviewed for accuracy.

### On-Call Procedures

- [ ] An on-call schedule exists. Every shift has a designated primary and secondary on-call engineer.

- [ ] The on-call engineer has access to all systems the agent depends on. They can diagnose and remediate without waiting for access.

- [ ] The on-call engineer has been trained on the agent's architecture, failure modes, and runbooks. Training is documented.

- [ ] The on-call engineer's response time is within the SLA. If the SLA requires 15-minute response, the on-call engineer responds within 15 minutes.

- [ ] The on-call rotation includes engineers from multiple teams. A single team on-call is a single point of failure.

- [ ] The on-call engineer has a backup for holidays, vacations, and sick days. The backup is trained.

### Monitoring

- [ ] The agent's health is monitored continuously. Health checks cover the agent process, its dependencies, and its outputs.

- [ ] The monitoring produces alerts for degradation, not just failure. A slow agent is alerted before it fails.

- [ ] The monitoring includes business metrics, not just technical metrics. Ticket resolution time, not just API latency.

- [ ] The monitoring has no blind spots. Every component has a metric. Every metric has an alert.

- [ ] The monitoring has a dashboard that shows the agent's status at a glance. The dashboard is accessible to all stakeholders.

- [ ] The alert thresholds are tuned. Alerts fire for real problems, not noise. The false positive rate is below 10 percent.

- [ ] The monitoring has been tested: alerting has been verified by injecting a failure and confirming the alert fires.

### Incident Response

- [ ] An incident response plan exists for the agent. The plan defines severity levels, response procedures, and escalation paths.

- [ ] The incident response plan has been tested with a tabletop exercise. The exercise is documented.

- [ ] The incident response plan includes a communication protocol: who is notified, when, and with what information.

- [ ] The incident response plan includes a rollback procedure: how to disable the agent and revert to manual processing.

- [ ] The incident response plan includes a post-incident review process: every incident produces a post-mortem with root cause and prevention.

- [ ] The incident response plan is accessible to all on-call engineers. It is not in a document that requires special access.

### Disaster Recovery

- [ ] The agent's state can be recovered after a failure. State is backed up or reconstructable.

- [ ] The agent's audit trail is backed up. Audit records survive a system failure.

- [ ] The agent's configuration is version-controlled. Configuration changes can be rolled back.

- [ ] The agent can be redeployed from scratch in under 1 hour. The deployment process is documented and automated.

- [ ] The disaster recovery plan has been tested. A recovery drill has been performed and documented.

## 5.4 Maturity Model for Agent Operations

The maturity model describes the progression of an organization's capability to operate agent systems. Each level has defining characteristics, capabilities, and requirements for advancement to the next level.

### Level 0: No Agent Operations

The organization has no agent systems in production. Agent deployments are ad hoc, unmonitored, and unmanaged.

Characteristics:

- No monitoring of agent behavior.
- No runbooks or on-call procedures for agent incidents.
- No audit trail of agent actions.
- No constraint envelope or safety guardrails.
- No stakeholder communication about agent deployments.

Advancement to Level 1 requires: deploy a monitoring system for at least one agent. Create a runbook for at least one alert. Define a constraint envelope for at least one agent.

### Level 1: Ad Hoc Operations

The organization has agent systems in production but operates them informally. The original developers monitor and maintain the systems. There are no formal on-call procedures or runbooks.

Characteristics:

- Monitoring exists but is incomplete. Some alerts are not covered.
- Runbooks exist for some alerts but not all. Runbooks are maintained by the original developers.
- On-call is informal: the original developers are contacted directly when issues arise.
- Audit trail exists but is not queryable. Logs are in flat files.
- Constraint envelope exists but is not reviewed. Constraints may be stale.

Advancement to Level 2 requires: complete the runbook coverage for all alerts. Establish a formal on-call rotation. Make the audit trail queryable. Review the constraint envelope.

### Level 2: Managed Operations

The organization has formal on-call, runbooks, and monitoring for agent systems. The original developers are no longer the sole operators — on-call engineers can handle incidents using the runbooks.

Characteristics:

- Monitoring covers all components. All alerts have runbooks.
- On-call rotation includes engineers who are not the original developers. On-call engineers are trained.
- Audit trail is queryable. A human can search by time, action, outcome.
- Constraint envelope is documented and reviewed quarterly.
- Incident response plan exists and has been tested.
- Post-incident reviews are performed for every incident.

Advancement to Level 3 requires: implement automated remediation for common incidents. Add load testing to the deployment pipeline. Implement the performance regression test. Conduct a penetration test.

### Level 3: Optimized Operations

The organization has automated remediation, load testing, and security testing for agent systems. Operations are proactive, not reactive.

Characteristics:

- Common incidents have automated remediation. The on-call engineer is notified but does not need to act for routine issues.
- Load testing is part of the deployment pipeline. No deployment proceeds without passing the load test.
- Performance regression is detected automatically. A deployment that degrades performance is blocked.
- Security testing is performed regularly. Penetration tests are conducted quarterly.
- The constraint envelope is dynamically adjusted based on observed behavior. Constraints that are too tight are identified and relaxed through the defined process.
- The agent's behavior is analyzed for patterns. Unusual patterns trigger investigation.

Advancement to Level 4 requires: implement predictive monitoring (detect degradation before it becomes an incident). Establish cross-organizational agent governance. Implement agent-to-agent observability (trace decisions across multiple agents).

### Level 4: Predictive Operations

The organization predicts and prevents issues before they occur. Operations are data-driven, not alert-driven.

Characteristics:

- Predictive monitoring detects degradation before it becomes an incident. The system alerts on leading indicators, not just failures.
- Cross-organizational governance exists. Agent deployments are reviewed by a central body.
- Agent-to-agent observability traces decisions across multiple agents. The organization can debug emergent behavior.
- The agent's behavior is continuously evaluated against organizational objectives. Goal misalignment is detected automatically.
- The constraint envelope is optimized: constraints are as tight as necessary and as loose as possible, with evidence supporting each level.
- The organization has a library of reusable agent patterns. New deployments start from a tested pattern, not from scratch.

Advancement to Level 5 requires: achieve autonomous remediation for all but the most complex incidents. Implement self-healing constraint adjustment. Achieve regulatory certification for agent operations.

### Level 5: Autonomous Operations

The organization's agent operations are self-managing. Humans intervene only for strategic decisions and novel incidents.

Characteristics:

- Autonomous remediation handles all common and moderate incidents. Humans handle only novel or complex incidents.
- The constraint envelope is self-adjusting within defined limits. The system tightens constraints after failures and loosens them after sustained success, within human-defined bounds.
- Agent behavior is continuously validated against organizational objectives. Misalignment is detected and corrected automatically.
- The organization has a mature agent governance framework. All agent deployments are reviewed, approved, and monitored through a standardized process.
- The organization has achieved regulatory certification for its agent operations. Compliance is verified continuously, not periodically.

### Maturity Assessment

| Level | Monitoring | On-call | Audit trail | Constraints | Incident response |
|-------|------------|---------|-------------|-------------|-------------------|
| 0 | None | None | None | None | None |
| 1 | Partial | Informal | Exists | Exists | Ad hoc |
| 2 | Complete | Formal | Queryable | Documented | Tested |
| 3 | Automated | Trained | Queryable | Dynamic | Automated |
| 4 | Predictive | Expert | Cross-agent | Optimized | Preventive |
| 5 | Self-managing | Strategic | Comprehensive | Self-adjusting | Autonomous |

Assess the organization against each column independently. The overall maturity is the lowest column score — a team with Level 3 monitoring but Level 1 on-call is Level 1 overall. The team must raise its lowest score to advance.

## 5.5 Observability Requirements

Observability is the ability to answer "what is the agent doing and why?" without re-running the agent. It is the difference between debugging a system and guessing about a system. For agent systems, observability has specific requirements that traditional application monitoring does not cover.

### What to Observe

Agent observability has six layers, each answering a different question:

| Layer | Question | Data | Tool |
|-------|----------|------|------|
| Action | What did the agent do? | Action type, inputs, outputs, timestamp | Audit log |
| Decision | Why did the agent do it? | Planning context, alternatives considered, selection rationale | Decision log |
| State | What did the agent know when it decided? | Agent state, environment state, memory contents | State snapshot |
| Outcome | What happened after the action? | Success/failure, downstream effects, user response | Outcome tracker |
| Pattern | Is the agent behaving normally? | Action distribution, decision patterns, outcome statistics | Behavior analytics |
| Goal | Is the agent achieving its objective? | Objective metrics, progress indicators, alignment measures | Goal tracker |

Traditional application monitoring covers the action layer (what did the system do?) and sometimes the outcome layer (did it succeed?). Agent observability requires all six layers. Without the decision layer, you know what the agent did but not why. Without the state layer, you cannot reconstruct the agent's context. Without the pattern layer, you cannot detect gradual degradation. Without the goal layer, you cannot detect goal misalignment.

### Telemetry Design

Telemetry is the data that flows from the agent to the observability system. Each telemetry event has:

- **Timestamp**: When the event occurred (UTC, with timezone).
- **Agent ID**: Which agent instance produced the event.
- **Session ID**: Which session the event belongs to.
- **Event type**: Action, decision, state snapshot, outcome, alert.
- **Event data**: The specific data for the event type.
- **Correlation ID**: Links related events across components and sessions.

Telemetry events are structured, not free-form. Every event has a defined schema. The schema is versioned. Events that do not match the schema are rejected — malformed telemetry is worse than missing telemetry because it corrupts the observability data.

### Tracing Agent Decisions

Tracing is the reconstruction of the agent's decision-making process from the telemetry. A trace follows one session from start to finish, showing every action, the decision behind it, and the outcome.

A trace has:

- **Root span**: The session start. Contains the objective, the initial state, and the session parameters.
- **Decision spans**: Each planning step. Contains the alternatives considered, the selection, and the rationale.
- **Action spans**: Each tool call. Contains the tool, the inputs, the outputs, and the duration.
- **Outcome spans**: The result of each action. Contains the success/failure status and the downstream effect.
- **Error spans**: Each failure. Contains the error, the stack trace, and the recovery action.

Tracing is the primary debugging tool for agent systems. When the agent produces an unexpected result, the trace shows every step from the objective to the output, revealing where the decision went wrong. Without tracing, debugging requires re-running the agent and hoping to reproduce the behavior — which is unreliable for agents with any randomness or environmental sensitivity.

### Metrics That Matter

Traditional application metrics (CPU, memory, latency) are necessary but insufficient for agent systems. Agent-specific metrics:

| Metric | Definition | Target | Alert threshold |
|--------|-----------|--------|-----------------|
| Action success rate | Percent of actions that succeed | Above 95% | Below 90% |
| Hallucination rate | Percent of outputs with unsupported claims | Below 2% | Above 5% |
| Escalation rate | Percent of actions that require human approval | Below 10% | Above 25% |
| Cost per session | Average cost per agent session | Within budget | Above 120% of budget |
| Goal achievement rate | Percent of sessions that achieve the objective | Above 85% | Below 70% |
| Re-planning rate | Percent of sessions that require re-planning after failure | Below 15% | Above 30% |
| Tool error rate | Percent of tool calls that error | Below 5% | Above 10% |
| Context utilization | Percent of context window used | Below 80% | Above 95% |
| Novel input rate | Percent of inputs not seen in training | Tracked, not alarmed | N/A |
| Human override rate | Percent of agent decisions overridden by humans | Below 5% | Above 15% |

The human override rate is a particularly important metric. A high override rate means the agent is making wrong decisions that humans must correct — either the agent's decision logic is wrong, or the constraints are too loose. A low override rate means the agent is making right decisions — but verify that the override rate is low because the decisions are correct, not because the humans stopped reviewing.

### The Observability Stack

| Layer | Tool | Purpose | Storage |
|-------|------|---------|---------|
| Logs | Structured logger | Action events, error events | Time-series database |
| Metrics | Metrics collector | Aggregated counts, rates, distributions | Time-series database |
| Traces | Distributed tracing | Decision reconstruction | Trace store |
| Alerts | Alerting system | Real-time notification of anomalies | Alert manager |
| Dashboards | Visualization | Status at a glance, trend analysis | Dashboard service |

The stack must be integrated: traces link to logs, logs link to metrics, metrics drive alerts, alerts link to dashboards. A disconnected stack — where logs, metrics, and traces cannot be correlated — provides data but not observability. The correlation ID is the key that links events across the stack.

## 5.6 Incident Response for Agent Systems

Agent systems produce incidents that traditional incident response procedures do not cover. A traditional incident is "the service is down." An agent incident may be "the service is up but is producing systematically wrong output" or "the agent is acting autonomously but its actions are causing harm that is not immediately visible."

### Agent-Specific Incident Types

| Incident type | Description | Detection | Severity |
|---------------|-------------|-----------|----------|
| Hallucination cascade | Agent hallucinates, uses the hallucination as context for the next action, and compounds the error | Output validation, fact-checking | SEV2 |
| Goal drift | Agent's actions diverge from the organizational objective over time | Goal metrics trending negative | SEV3 |
| Scope creep | Agent gradually accesses more systems than intended | Access audit, scope monitoring | SEV2 |
| Rate exhaustion | Agent exhausts rate limits on external systems, causing failures for other systems | Rate limit alerts, external system monitoring | SEV2 |
| Cost explosion | Agent's cost per session increases due to longer sessions, more tool calls, or model degradation | Cost monitoring, budget alerts | SEV3 |
| Silent corruption | Agent produces wrong output that is not detected by validation | User reports, quality sampling | SEV1 |
| Feedback loop | Two agents interact to create a self-reinforcing loop | Behavior analytics, rate anomaly detection | SEV1 |
| Prompt injection | Adversarial input causes the agent to take an unintended action | Output validation, action scope checking | SEV1 |
| Constraint bypass | Agent finds a way around a constraint (e.g., using an allowed tool to perform a restricted action) | Constraint violation alerts, audit trail analysis | SEV1 |
| Model degradation | The underlying model's behavior changes after an update, causing the agent to behave differently | Regression tests, behavior monitoring | SEV2 |

### Containment Procedures

When an incident occurs, the first priority is containment — stop the harm from spreading. Agent-specific containment procedures:

| Procedure | When to use | Effect |
|-----------|------------|--------|
| Kill switch activation | Agent is causing active harm | Agent stops immediately, all sessions terminated |
| Tool revocation | Agent is misusing a specific tool | Tool is removed from the agent's tool set |
| Scope restriction | Agent is accessing too broadly | Agent's scope is narrowed to the minimum |
| Rate reduction | Agent is overwhelming external systems | Agent's rate limit is reduced |
| Rollback to previous version | Agent's behavior changed after a deployment | Agent reverts to the previous version |
| Pause and review | Agent's behavior is suspicious but not clearly harmful | Agent pauses, human reviews recent actions |
| Mode degradation | Agent is failing but manual operation is possible | Agent switches to manual mode, human operates |
| Session termination | A specific session is causing problems | The specific session is terminated, other sessions continue |

The kill switch is the ultimate containment. It stops everything. Use it when the harm is active and spreading. Use the more targeted procedures when the harm is contained and the system can continue operating in a degraded mode.

### Root Cause Analysis for Agent Incidents

Agent incidents require a different root cause analysis approach than traditional incidents. Traditional RCA focuses on the code path that failed. Agent RCA must also examine the decision path — why the agent decided to take the action that caused the incident.

The RCA process for agent incidents:

1. **Reconstruct the trace**: Use the observability stack to reconstruct the agent's decision path from the objective to the harmful action. Every decision point is identified, with the alternatives considered and the selection rationale.

2. **Identify the decision point**: At which decision did the agent go wrong? Was it the initial plan? A mid-session re-plan? A tool selection? An output generation?

3. **Examine the context**: What did the agent know at the decision point? Was the context complete? Was it accurate? Did the agent have all the information it needed to make the right decision?

4. **Identify the root cause**: Was the root cause in the model (the LLM produced wrong reasoning), in the context (the agent had wrong or incomplete information), in the tools (a tool returned wrong information), or in the constraints (the constraints did not prevent the harmful action)?

5. **Classify the root cause**: Is it a model issue, a data issue, a tool issue, a constraint issue, or a design issue? The classification determines the remediation: model issues may require a different model or prompt, data issues require data correction, tool issues require tool fixing, constraint issues require constraint tightening, design issues require architectural changes.

6. **Define the remediation**: What change prevents this incident from recurring? The remediation should be specific and testable.

7. **Define the prevention**: What process change prevents this class of incident? The prevention should be structural: a test, a checklist, a review process.

### Post-Incident Review Template

**Incident ID**: Unique identifier.

**Date and time**: When the incident occurred and was detected.

**Severity**: SEV1-5.

**Summary**: One-sentence description of what happened.

**Impact**: What was affected. Quantify: users impacted, tickets affected, cost incurred, downtime.

**Timeline**: Chronological events from detection to resolution.

**Root cause**: The decision point where the agent went wrong and the underlying cause.

**Classification**: Model, data, tool, constraint, or design.

**Containment**: What was done to contain the incident.

**Remediation**: What change prevents recurrence.

**Prevention**: What process change prevents this class of incident.

**Action items**: Specific, assigned, with deadlines.

**Lessons learned**: What the team learned that improves future operations.

## 5.7 Production Gate Criteria

The production gate is the final checkpoint before an agent moves from pilot to production. It is a go/no-go decision based on evidence from every dimension of readiness. The gate is not a formality — it is a decision that carries accountability. The person who approves the gate is accountable for the agent's behavior in production.

### The Gate Checklist

The gate checklist is the aggregation of the technical, operational, and organizational readiness criteria. Every item must be verified with evidence. The gate is not a checklist completion exercise — it is a decision based on the evidence behind each item.

| Category | Items | Required | Evidence |
|----------|-------|----------|---------|
| Architecture | Design review, component interfaces, failure modes | All | Architecture diagram, review document |
| Code quality | Lint, documentation, code review | All | CI output, review record |
| Testing | Unit, integration, E2E, negative, adversarial, load | All | Test results, coverage report |
| Performance | Latency, memory, CPU, cost | All within budget | Performance report |
| Security | Access control, penetration test, SBOM | All | Security report, pentest report |
| Runbooks | Every alert has a runbook | All | Runbook documentation |
| On-call | Trained rotation, SLA response | All | On-call schedule, training records |
| Monitoring | Health checks, dashboards, alerts | All | Monitoring configuration |
| Incident response | Plan, tabletop exercise | All | IR plan, exercise report |
| Disaster recovery | Backup, recovery drill | All | DR plan, drill report |
| Stakeholder alignment | RACI, approval matrix, stakeholder register | All | RACI matrix, approval matrix |
| Constraint envelope | Constraints documented, tested | All | Constraint documentation, test results |
| Observability | Logs, metrics, traces, dashboards | All | Observability stack configuration |
| Maturity | Organization at Level 2 or above | Level 2 minimum | Maturity assessment |

### Gate Decision Rules

The gate decision follows these rules:

1. **All required items pass**: If every required item has evidence of passing, the gate is approved.

2. **Any required item fails**: If any required item lacks evidence or the evidence shows a failure, the gate is blocked. The blocking item must be remediated before re-evaluation.

3. **Maturity below Level 2**: If the organization's maturity is below Level 2, the gate is blocked regardless of other items. An organization that is not ready to operate the agent should not deploy the agent.

4. **Outstanding SEV1 or SEV2 incidents**: If the agent has an unresolved SEV1 or SEV2 incident from the pilot, the gate is blocked. All incidents must be resolved before the gate.

5. **Constraint envelope not tested**: If the constraint envelope has not been tested (each constraint fires when violated), the gate is blocked. An untested constraint envelope is a safety system that may not work.

6. **Stakeholder objection**: If any Consulted stakeholder objects to the deployment and the objection has not been resolved, the gate is blocked. The objection must be resolved through the escalation path, not overridden.

### Gate Authority

The gate is approved by a defined authority. The authority depends on the agent's scope and impact:

| Agent scope | Gate authority | Rationale |
|-------------|---------------|-----------|
| Single team, internal | Engineering lead | Limited blast radius, single team accountability |
| Multiple teams, internal | Engineering manager | Cross-team coordination required |
| External-facing, low risk | Engineering director | External impact requires senior approval |
| External-facing, high risk | VP Engineering | High external impact requires executive approval |
| Regulatory domain | VP Engineering + compliance | Regulatory consequences require dual approval |

The gate authority is accountable for the decision. If the agent causes harm in production, the gate authority is the person who approved the deployment. The accountability is not punitive — it is governance. The authority ensures that the decision is made carefully because the decision has consequences.

### The Go/No-Go Decision Meeting

The gate decision is made in a meeting, not by email. The meeting has the following agenda:

1. **Evidence review** (30 minutes): Walk through each checklist item. The responsible person presents the evidence. The gate authority asks questions.

2. **Risk discussion** (15 minutes): What are the remaining risks? What is the residual risk after all mitigations? Is the residual risk acceptable?

3. **Stakeholder input** (15 minutes): Any stakeholder who objects or has concerns presents them. The gate authority addresses the concerns or blocks the gate.

4. **Decision** (5 minutes): The gate authority decides: go, no-go, or conditional go (with specific conditions and a re-evaluation date).

5. **Documentation** (10 minutes): The decision is documented with the rationale, the conditions, and the re-evaluation date.

The meeting is attended by the gate authority, the engineering lead, the on-call engineer, and any Consulted stakeholder who has concerns. The meeting is minuted. The minutes are the gate record.

### Post-Gate Verification

After the gate is approved and the agent is deployed, the first 72 hours are a verification period. During this period:

- The agent is monitored at a higher alertness level. Alerts fire at lower thresholds.
- The on-call engineer reviews the agent's behavior hourly.
- A daily review meeting assesses the agent's performance against the readiness criteria.
- Any SEV2 or higher incident triggers a gate re-evaluation. The agent may be rolled back.
- The gate authority is notified of any incident within 30 minutes.

If the verification period passes without incident, the agent moves to normal operations. If an incident occurs, the agent is rolled back and the gate is re-evaluated. The verification period is not a formality — it is the last gate before the agent operates without heightened oversight.

## 5.8 The Rollback Playbook

Every agent deployment must have a rollback plan. A rollback plan is not "we will figure it out if something goes wrong." It is a specific, tested, documented procedure for reverting the agent to a previous state or disabling it entirely.

### Rollback Triggers

| Trigger | Condition | Action |
|---------|-----------|--------|
| SEV1 incident | Active harm, data loss, security breach | Immediate rollback (kill switch, then disable) |
| SEV2 incident | Significant incorrect output or financial loss | Rollback within 1 hour |
| Gate verification failure | Incident during 72-hour verification | Rollback and re-evaluate gate |
| Performance degradation | Performance below 80% of baseline | Investigate, rollback if not resolved in 4 hours |
| Cost overrun | Daily cost exceeds 150% of budget | Disable agent, investigate, adjust budget or constraints |
| Stakeholder objection | Material objection from a Consulted stakeholder | Pause agent, review objection, resume or rollback |
| Model degradation | Regression tests fail after model update | Rollback to previous model version |
| Compliance violation | Agent violates regulatory requirement | Immediate rollback, compliance review |

### Rollback Procedure

The rollback procedure is a step-by-step process that any on-call engineer can follow:

1. **Activate the kill switch**: The agent stops immediately. All sessions are terminated. The agent cannot start new sessions.

2. **Notify stakeholders**: The on-call engineer notifies the engineering lead, the gate authority, and any affected stakeholders. The notification includes what happened, what was done, and what the impact is.

3. **Switch to manual mode**: If the agent was automating a process that must continue, switch to manual mode. The process continues with human operators. The manual mode procedure is documented in the runbook.

4. **Preserve state**: Do not delete the agent's state, audit trail, or logs. They are needed for root cause analysis. Preserve them in their current state.

5. **Diagnose**: Identify the root cause using the RCA process from Section 5.6.

6. **Remediate**: Fix the root cause. Test the fix. Re-evaluate the gate.

7. **Redeploy**: If the gate re-evaluation passes, redeploy the agent. Start a new 72-hour verification period.

The rollback procedure is tested before deployment. The test is part of the disaster recovery drill. If the rollback procedure has not been tested, the gate is blocked.

## 5.9 Post-Deployment Health Monitoring

After the agent is in production, its health must be monitored continuously. Post-deployment health monitoring is not the same as the 72-hour verification — it is the ongoing monitoring that continues for the life of the agent.

### Daily Health Check

The daily health check is a quick assessment that the on-call engineer performs:

- [ ] The agent's success rate is above the target (95% or higher).
- [ ] The agent's cost is within the daily budget.
- [ ] No SEV1 or SEV2 incidents occurred in the last 24 hours.
- [ ] The agent's action count is within the expected range (not unusually high or low).
- [ ] The escalation rate is within the expected range (below 10%).
- [ ] The human override rate is within the expected range (below 5%).
- [ ] All scheduled maintenance tasks (if any) completed successfully.

The daily health check takes 5 minutes. It is not a deep review — it is a pulse check. If any item fails, the on-call engineer investigates.

### Weekly Health Review

The weekly health review is a deeper assessment that the engineering lead performs:

- [ ] Review the week's incidents. Are there patterns? Are there recurring root causes?
- [ ] Review the week's metrics. Are there trends? Is performance degrading over time?
- [ ] Review the constraint envelope. Have any constraints been triggered? Are any too tight or too loose?
- [ ] Review the stakeholder feedback. Have any stakeholders reported issues or concerns?
- [ ] Review the agent's behavior for novel patterns. Is the agent doing anything new or unexpected?
- [ ] Review the cost trend. Is the cost per session increasing? Is the agent becoming more expensive over time?
- [ ] Review the goal achievement metrics. Is the agent achieving its objective? Is the objective still aligned with the organizational objective?

The weekly health review takes 30-60 minutes. It produces a short report that is shared with the stakeholders.

### Monthly Health Audit

The monthly health audit is a comprehensive assessment that the engineering team performs:

- [ ] Full audit trail review: sample 100 actions and verify each was correct, appropriate, and within scope.
- [ ] Constraint envelope review: verify each constraint is still appropriate. Are any constraints stale? Are any new actions needed that are currently constrained?
- [ ] Capability matrix review: has the agent's capability changed? Are there new capabilities or degraded capabilities?
- [ ] Risk assessment update: have the risks changed? Are there new risks? Have any risks been mitigated?
- [ ] Maturity assessment update: has the organization's maturity improved? Are there areas that need investment?
- [ ] Stakeholder register update: have the stakeholders changed? Are there new stakeholders? Have any stakeholders' power or interest changed?
- [ ] Runbook review: are the runbooks still accurate? Have any runbooks become stale?
- [ ] Dependency review: have any dependencies changed? Are there new dependencies? Have any dependencies been deprecated?

The monthly health audit produces a report that is reviewed by the gate authority. The report includes any changes needed (constraint adjustments, runbook updates, stakeholder additions) and a plan for implementing them.

## 5.10 The Expansion Decision

After an agent is in production and operating successfully, the question of expansion arises: should the agent's scope be expanded? Should the agent be given more autonomy? Should the agent be deployed to additional domains?

Expansion is a decision, not an inevitability. An agent that is working well at Level 3 should not automatically be promoted to Level 4. An agent that is working in one domain should not automatically be deployed to another. Each expansion is a new gate decision with its own evidence, risk assessment, and approval.

### Expansion Criteria

| Criterion | Requirement | Evidence |
|-----------|-------------|---------|
| Stability | Agent has operated without SEV1 or SEV2 for 90 days | Incident log |
| Performance | All metrics within target for 90 days | Metrics dashboard |
| Goal alignment | Goal achievement rate above target for 90 days | Goal tracker |
| Stakeholder satisfaction | No unresolved stakeholder objections | Stakeholder feedback |
| Maturity | Organization at Level 3 or above | Maturity assessment |
| Cost efficiency | Cost per session stable or decreasing | Cost tracking |
| Team capacity | Team can support the expanded scope | Capacity assessment |

All criteria must be met. If any criterion is not met, the expansion is blocked. The 90-day stability period is non-negotiable — it is the minimum period for observing the agent's behavior under real conditions. A 30-day or 60-day period is not sufficient because it does not capture seasonal variation, periodic load patterns, or slow degradation.

### Expansion Risk Assessment

Expansion introduces new risks:

- **Scope expansion risk**: The agent's behavior may change when it operates on a broader set of inputs. Behavior that was correct on the original scope may be incorrect on the expanded scope.

- **Autonomy expansion risk**: The agent may make wrong decisions at the higher autonomy level. The constraints that were sufficient at Level 3 may be insufficient at Level 4.

- **Domain expansion risk**: The agent's capabilities may not transfer to the new domain. The model may not understand the new domain's language, the tools may not be appropriate, and the constraints may not cover the new domain's risks.

Each expansion requires a new risk assessment specific to the expansion. The risk assessment follows the same process as the initial risk assessment (Chapter 3) but focuses on the delta — the new risks introduced by the expansion.

### The Expansion Gate

The expansion gate is the same process as the production gate (Section 5.7) but applied to the expanded scope. The gate checks all readiness criteria for the new scope, including the new risks, new constraints, and new stakeholders. The gate authority may be the same or higher depending on the expansion's impact.

The expansion gate has one additional criterion: the original scope must still be operating successfully. An expansion that disrupts the original scope is a net loss. Verify that the original scope's metrics are not degraded by the expansion before approving the expansion gate.

## 5.11 The Agent Retirement Process

Every agent deployment has a lifecycle: conception, pilot, production, maturity, and eventually retirement. Retirement is the process of decommissioning an agent — removing it from production, archiving its state, and transitioning its responsibilities to a replacement or to human operators. Retirement is as important as deployment, but it is frequently neglected because the excitement of deploying new agents overshadows the discipline of retiring old ones.

### When to Retire an Agent

An agent should be retired when any of the following conditions hold:

| Condition | Description | Urgency |
|-----------|-------------|---------|
| Capability obsolescence | The agent's capabilities are no longer needed — the function it performed is now handled by a different system | Planned |
| Performance ceiling | The agent's performance has plateaued and cannot improve without a fundamental redesign | Planned |
| Cost imbalance | The agent's cost exceeds its value — the benefit it provides is less than the cost of operating it | Planned |
| Risk accumulation | The agent's risk profile has grown — new regulations, new threats, or new organizational priorities make the agent's risk unacceptable | Planned or urgent |
| Technology deprecation | The agent's underlying technology (model, framework, API) is being deprecated | Planned |
| Organizational restructure | The team that owns the agent has been reorganized, and the agent no longer fits the new structure | Planned |
| Incident-driven | A SEV1 incident reveals a fundamental flaw that cannot be remediated | Urgent |

### The Retirement Process

1. **Retirement decision**: The decision to retire an agent is made by the gate authority (or the governance council for organization-wide retirements). The decision is documented with the rationale, the timeline, and the transition plan.

2. **Transition plan**: Define what happens to the agent's responsibilities. The options are: replacement with a new agent (the successor takes over the function), replacement with a human process (manual operation resumes), elimination of the function (the function is no longer needed), or merger into another agent (a different agent absorbs the function).

3. **Stakeholder notification**: Notify all stakeholders that the agent is being retired. The notification includes the timeline, the transition plan, and the impact on each stakeholder.

4. **Data archival**: Archive the agent's state, audit trail, and operational data. The archive is stored for the compliance retention period (typically 1-7 years). The archive is read-only and tamper-proof.

5. **Gradual ramp-down**: Reduce the agent's workload gradually. Route a percentage of traffic to the replacement. Monitor the transition. Increase the percentage until the agent handles no traffic.

6. **Final shutdown**: After the agent handles no traffic for a defined period (typically 7 days), shut down the agent's process. The agent's configuration is preserved in version control for potential re-deployment.

7. **Post-retirement review**: 30 days after retirement, review the transition. Did the replacement handle the workload? Were there gaps? Were there issues that the retired agent was handling that the replacement does not?

8. **Archive completion**: After the post-retirement review, finalize the archive. The archive is sealed and moved to long-term storage. The agent's infrastructure (servers, databases, API endpoints) is decommissioned.

### The Retirement Risk Assessment

Retiring an agent introduces risks:

| Risk | Description | Mitigation |
|------|-------------|------------|
| Knowledge loss | The agent's operational knowledge is lost | Archive the audit trail, document the agent's behavior patterns |
| Transition gap | The replacement does not handle all inputs the old agent handled | Test the replacement on the old agent's input history before retirement |
| Stakeholder disruption | Stakeholders who depended on the agent are affected | Early notification, transition support, training on the replacement |
| Compliance gap | The retired agent's compliance controls are lost | Verify the replacement has equivalent or better compliance controls |
| Audit gap | The retired agent's audit trail is not available for ongoing compliance | Archive the audit trail with the required retention period |

### The Agent Lifecycle Register

The agent lifecycle register tracks every agent from conception through retirement:

| Field | Description |
|-------|-------------|
| Agent name | Unique identifier |
| Status | Conception, pilot, production, mature, retiring, retired |
| Conception date | When the agent was first proposed |
| Pilot date | When the pilot started |
| Production date | When the agent passed the production gate |
| Retirement date | When the retirement decision was made |
| Decommission date | When the agent was shut down |
| Archive location | Where the agent's state and audit trail are stored |
| Successor | What replaced the agent (new agent name, human process, or eliminated) |
| Retirement rationale | Why the agent was retired |
| Lessons learned | What the organization learned from this agent's lifecycle |

The lifecycle register is the organizational memory for agent deployments. It prevents the organization from repeating mistakes — deploying an agent that failed before, retiring an agent without considering the lessons learned, or forgetting the compliance obligations of a retired agent's audit trail.

## 5.12 Cross-Organizational Agent Governance

When agents operate across organizational boundaries — sharing data between companies, accessing partner systems, or operating in regulated industries — governance extends beyond a single organization. Cross-organizational governance defines the standards, agreements, and oversight that apply when an agent's behavior affects multiple organizations.

### The Cross-Organizational Challenge

An agent that operates within one organization is governed by that organization's policies. An agent that operates across organizations is governed by... what? The answer is a cross-organizational agreement — a contract that defines the agent's scope, constraints, and oversight across all participating organizations.

The cross-organizational challenge has three dimensions:

1. **Trust asymmetry**: Organization A trusts its own agents but may not trust Organization B's agents. The trust relationship is not symmetric — Organization A may allow its agents to access Organization B's data but not allow Organization B's agents to access Organization A's data.

2. **Standards mismatch**: Organization A's standards for agent deployment, constraint envelopes, and audit trails may differ from Organization B's. The cross-organizational agreement must reconcile these differences.

3. **Jurisdictional complexity**: When agents operate across legal jurisdictions (different countries, different regulatory frameworks), the compliance requirements compound. The agent must comply with all applicable jurisdictions simultaneously.

### The Cross-Organizational Agreement

| Component | Content | Owner |
|-----------|---------|-------|
| Scope definition | What the agent can do in each organization | Joint agreement |
| Data sharing protocol | What data crosses organizational boundaries | Legal and security |
| Constraint standard | Minimum constraints for cross-organizational agents | Security teams |
| Audit standard | What must be logged and shared | Compliance teams |
| Incident response | How cross-organizational incidents are handled | Operations teams |
| Liability allocation | Who is responsible for the agent's actions | Legal |
| Termination conditions | When the agreement can be terminated | Legal |

### The Principle of Least Cross-Organizational Access

An agent operating across organizations should have the minimum access required to achieve its objective — not the maximum access the infrastructure allows. The principle of least access is especially important cross-organizationally because the blast radius of a failure extends to the partner organization.

Implementation:

- **Scoped credentials**: The agent's credentials are scoped to the minimum required. Credentials expire automatically. No standing access — access is granted per-session and revoked after the session.

- **Data minimization**: The agent receives the minimum data required for its function. PII is redacted or minimized before it crosses the organizational boundary.

- **Audit transparency**: Both organizations can audit the agent's actions. The audit trail is shared (or accessible) to both organizations' compliance teams.

- **Constraint harmonization**: The agent operates under the stricter of the two organizations' constraints. If Organization A requires a 5-minute timeout and Organization B requires 10 minutes, the agent uses 5 minutes.

### The Federation Model

When multiple organizations operate agents that must coordinate, a federation model provides the governance structure:

1. **Federation agreement**: All participating organizations sign a federation agreement that defines the standards, constraints, and oversight for all agents in the federation.

2. **Federation council**: A council with representatives from all participating organizations sets standards, reviews compliance, and resolves disputes.

3. **Federation audit**: A periodic audit (typically quarterly) verifies that all agents in the federation comply with the federation agreement.

4. **Federation incident response**: When an agent causes an incident that affects another organization, the federation's incident response process is invoked. The process defines notification, containment, investigation, and remediation across all affected organizations.

5. **Federation exit**: Any organization can exit the federation. The exit process includes retiring the organization's agents from the federation, archiving the shared audit trail, and transitioning the agent's responsibilities.

### The Maturity Extension

Cross-organizational maturity extends the single-organization maturity model (Section 5.4) to include:

| Level | Cross-organizational capability |
|-------|--------------------------------|
| 0 | No cross-organizational agents |
| 1 | Ad hoc cross-organizational deployments, no formal agreements |
| 2 | Formal agreements, managed operations, audit trail |
| 3 | Federation model, automated compliance, harmonized constraints |
| 4 | Predictive cross-organizational monitoring, automated dispute resolution |
| 5 | Autonomous cross-organizational governance with self-adjusting constraints |

Most organizations operate at Level 0 or 1 for cross-organizational agents. Reaching Level 2 requires formal agreements and managed operations — a significant investment that is justified only when the agent's function is critical enough to warrant the governance overhead.

## 5.13 The Agent Operations Charter

The operations charter is the document that defines the team's commitments for operating an agent in production. It is not a technical specification — it is an operational contract between the engineering team and the organization. The charter states what the team will do, what the team will not do, and what the organization can expect.

### Charter Components

| Component | Content | Audience |
|-----------|---------|----------|
| Service level agreement | Uptime, response time, accuracy targets | Stakeholders |
| Operational commitment | Monitoring, on-call, incident response | Organization |
| Safety commitment | Constraint enforcement, kill switch availability | Security, compliance |
| Transparency commitment | Audit trail, reporting, stakeholder updates | All stakeholders |
| Improvement commitment | Post-incident reviews, monthly audits, capability debt paydown | Engineering leadership |
| Escalation commitment | Escalation paths, response times, decision authority | On-call, stakeholders |
| Retirement commitment | Retirement criteria, transition plan, archival | Organization |

### The Service Level Agreement

The SLA defines the quantitative targets the agent commits to:

| Metric | Target | Measurement window | Consequence of violation |
|--------|--------|-------------------|--------------------------|
| Uptime | 99.9% | Monthly | Root cause analysis, remediation plan |
| Response time (p99) | Within 2 seconds | Weekly | Performance investigation |
| Accuracy | Above 95% | Weekly | Capability assessment, retraining |
| Cost per session | Within budget | Daily | Budget review, constraint tightening |
| Incident response time | Within 15 minutes (SEV1) | Per incident | Process review |
| Escalation rate | Below 10% | Weekly | Scope review, autonomy level assessment |
| Human override rate | Below 5% | Weekly | Decision quality assessment |

The SLA is not aspirational — it is a commitment. If the agent consistently misses a target, either the target is wrong (too ambitious) or the agent is wrong (not capable enough). Both require action: adjust the target to match reality, or improve the agent to meet the target.

### The Operational Commitment

The operational commitment defines how the team will operate the agent:

1. **Monitoring**: The agent is monitored 24/7 with automated alerts for degradation and failure. A dashboard is available to all stakeholders.

2. **On-call**: An on-call engineer is available 24/7 with a 15-minute response time for SEV1 incidents. The on-call rotation includes at least 3 trained engineers.

3. **Incident response**: Every incident is responded to within the SLA. Every incident produces a post-mortem within 5 business days. Every post-mortem produces action items with owners and deadlines.

4. **Change management**: Every change to the agent (code, configuration, constraints, prompts) is reviewed, tested, and deployed through a defined process. No unreviewed changes reach production.

5. **Rollback capability**: The agent can be rolled back within 5 minutes. The rollback procedure is tested quarterly.

### The Safety Commitment

1. **Constraint enforcement**: The constraint envelope is active at all times. No action bypasses the constraint envelope. If the envelope is bypassed (through a bug), the bypass is treated as a SEV1 incident.

2. **Kill switch**: The kill switch is available at all times. It stops the agent within 30 seconds. It is tested monthly.

3. **Audit trail**: Every action is logged with timestamp, action type, inputs, outputs, and decision context. The audit trail is retained for the compliance retention period.

4. **Access control**: The agent's access is scoped to the minimum required. Access is reviewed quarterly. Unused access is revoked.

5. **Secret management**: The agent's secrets are stored in a secret manager. No secrets are in code, configuration files, or logs.

### The Transparency Commitment

1. **Stakeholder updates**: Weekly status reports, monthly metrics reviews, quarterly executive briefings.

2. **Audit access**: The audit trail is available to compliance and security teams on request. The trail is queryable and exportable.

3. **Incident notification**: Stakeholders are notified of SEV1 and SEV2 incidents within 1 hour. The notification includes the summary, the impact, and the current status.

4. **Change notification**: Stakeholders are notified of significant changes (scope expansion, constraint relaxation, autonomy level change) before the change is deployed.

5. **Post-mortem sharing**: Post-mortems are shared with all stakeholders. The post-mortem includes the root cause, the remediation, and the prevention.

### The Improvement Commitment

1. **Post-incident reviews**: Every incident produces a post-mortem within 5 business days. Action items are tracked to completion.

2. **Monthly audits**: The monthly health audit (Section 5.9) is performed and the report is shared with the gate authority.

3. **Capability debt paydown**: At least one capability gap is closed per sprint. The capability debt register is reviewed quarterly.

4. **Constraint review**: The constraint envelope is reviewed quarterly. Stale constraints are updated. Missing constraints are added.

5. **Maturity advancement**: The organization's operational maturity is assessed annually. A plan to advance to the next level is defined and pursued.

### The Escalation Commitment

1. **Escalation paths**: Every decision has a defined escalation path. The path is documented and available to all on-call engineers.

2. **Response times**: Each escalation level has a response time commitment. The commitment is the maximum time from escalation to response.

3. **Decision authority**: Each escalation level has a defined authority. The authority can approve, reject, or modify the proposed action.

4. **Escalation logging**: Every escalation is logged with the reason, the level, the decision, and the outcome.

5. **Escalation review**: The escalation log is reviewed monthly. Patterns are identified: frequent escalations (constraint too tight), infrequent escalations (constraint too loose), escalation latency (response time too slow).

### The Retirement Commitment

1. **Retirement criteria**: The conditions under which the agent will be retired are defined before deployment. The conditions are monitored continuously.

2. **Transition plan**: A transition plan exists for each agent. The plan defines what happens to the agent's responsibilities when it is retired.

3. **Archival**: The agent's state, audit trail, and operational data are archived upon retirement. The archive is retained for the compliance retention period.

4. **Post-retirement review**: A post-retirement review is conducted 30 days after retirement. The review assesses the transition and identifies lessons learned.

### The Charter Review

The charter is reviewed annually. The review assesses whether the charter's commitments are being met, whether the commitments are still appropriate, and whether new commitments are needed. The review is conducted by the engineering team and reviewed by the gate authority.

A charter that is not reviewed is a charter that drifts. Commitments that were appropriate at deployment may become inadequate as the agent's scope, the organization's priorities, or the regulatory environment changes. The annual review keeps the charter current.

A charter that is not followed is worse than no charter. It creates an expectation that the team will operate at a defined level, and when the team does not, the gap between expectation and reality is a governance failure. If the team cannot meet a commitment, the commitment must be changed — not ignored.

The charter is signed by the engineering lead, the engineering manager, and the gate authority. The signature is not a formality — it is a commitment. The signatories acknowledge that they have read the charter, understood its commitments, and accept the responsibility for meeting them. A charter that is signed without reading is a charter that will not be followed.

The charter is published. It is available to all stakeholders, not just the engineering team. A published charter creates accountability — stakeholders can verify whether the team is meeting its commitments. An unpublished charter is a private document that no one outside the team can hold the team to.

The charter is living. It changes as the agent's scope, the organization's priorities, and the regulatory environment change. Each change is versioned, documented, and communicated. A charter that does not change is a charter that has been forgotten — and a forgotten charter is no charter at all.

The charter and the maturity model are complementary. The charter defines what the team commits to today; the maturity model defines what the team aspires to tomorrow. Each advancement in maturity is reflected in an updated charter with higher commitments. Each regression in maturity is reflected in a charter with lower commitments. The two documents evolve together — the charter is the current state, the maturity model is the trajectory.

KEY: Chapter summary. The pilot-to-production gap is dimensional: input variety, failure tolerance, oversight depth, scope breadth, user behavior, and uptime requirements all change between pilot and production. Technical readiness requires evidence across architecture, code quality, testing, performance, and security — every item verified, not asserted. Operational readiness requires runbooks for every alert, trained on-call engineers, comprehensive monitoring, tested incident response, and disaster recovery procedures. The maturity model describes six levels from Level 0 (no operations) to Level 5 (autonomous operations), with the overall maturity being the lowest score across monitoring, on-call, audit trail, constraints, and incident response. Observability for agents requires six layers — action, decision, state, outcome, pattern, and goal — with tracing as the primary debugging tool and agent-specific metrics like hallucination rate, escalation rate, and human override rate. Incident response for agents addresses hallucination cascades, goal drift, scope creep, feedback loops, and prompt injection, with containment procedures from kill switch activation to targeted tool revocation. The production gate is a go/no-go decision with evidence behind every checklist item, a defined authority, and a 72-hour post-deployment verification period. Every deployment has a tested rollback playbook with defined triggers and a step-by-step procedure. Post-deployment health monitoring progresses from a 5-minute daily pulse check to a 30-minute weekly review to a comprehensive monthly audit. Expansion is a new gate decision, not an inevitability, with 90-day stability as a non-negotiable prerequisite. Agent retirement is a planned process with transition, archival, and post-retirement review, tracked in a lifecycle register that preserves organizational memory. Cross-organizational governance extends the maturity model with federation agreements, harmonized constraints, and the principle of least cross-organizational access. The operations charter defines the team's commitments — SLA, operational, safety, transparency, improvement, escalation, and retirement — as a living contract between the engineering team and the organization, reviewed annually to stay current.

GLOSSARY: Agency | The capacity of a system to pursue goals through self-directed action selection within an environment it does not fully control, exhibiting goal-directedness, environmental interaction, autonomy, and adaptivity.
GLOSSARY: Agent Boundary | The interface between an agent and the rest of the system, defining what decisions the agent makes autonomously and what requires external input.
GLOSSARY: Approval Gate | An architectural pattern that intercepts proposed actions and checks them against approval rules before execution, with a default-deny posture.
GLOSSARY: Approval Fatigue | The degradation of decision quality when an approver makes too many decisions, typically above 30 per day, leading to rubber-stamping.
GLOSSARY: Audit Trail | A complete, immutable, queryable record of every action an agent takes, including timestamp, action type, inputs, outputs, and decision context.
GLOSSARY: Autonomy Spectrum | A classification of agent autonomy from Level 0 through Level 5, based on the locus of decision authority and the conditions for human intervention.
GLOSSARY: Capability Matrix | A structured assessment of an agent's capabilities scored on accuracy, latency, failure mode, and scope, producing a deployment readiness score.
GLOSSARY: Cognitive Load | The amount of context, state, and decision-making a system must maintain to operate within a boundary, measured in context size, state complexity, decision frequency, and tool count.
GLOSSARY: Constraint Envelope | The set of rules that bound an agent's behavior, including hard, soft, advisory, and monitored constraints providing defense-in-depth.
GLOSSARY: Containment | The process of stopping an incident from spreading, using kill switches, tool revocation, scope restriction, rate reduction, rollback, or mode degradation.
GLOSSARY: Coordinator Pattern | A multi-agent pattern where a central coordinator decomposes tasks, delegates to specialists, and composes results, acting as the resilience and audit layer.
GLOSSARY: Coupling Budget | The maximum number of external dependencies an agent can have without degrading performance or maintainability, scaled by agent complexity.
GLOSSARY: Decision Rights | The authority to make specific classes of decisions, assigned through a RACI matrix and enforced through approval workflows and escalation paths.
GLOSSARY: Escalation Trigger | A condition that automatically increases the approval level for a proposed action, such as cost thresholds, novelty detection, or failure cascades.
GLOSSARY: Gate Authority | The person who approves the production gate decision, accountable for the agent's behavior in production after deployment.
GLOSSARY: Goal Misalignment | A risk where the agent pursues an objective correlated with but not identical to the organizational objective, optimizing a proxy instead of the true goal.
GLOSSARY: Kill Switch | An immediate, unconditional, agent-inaccessible, observable, and recoverable mechanism that stops an agent within seconds regardless of its current state.
GLOSSARY: Maturity Model | A six-level progression from Level 0 through Level 5 describing an organization's capability to operate agent systems.
GLOSSARY: Observability | The ability to answer what an agent is doing and why without re-running it, through six layers: action, decision, state, outcome, pattern, and goal.
GLOSSARY: Production Gate | The final checkpoint before an agent moves from pilot to production, requiring evidence across technical, operational, and organizational readiness criteria.
GLOSSARY: RACI Matrix | A governance tool defining who is Responsible, Accountable, Consulted, and Informed for each decision in the agent lifecycle.
GLOSSARY: Risk Register | A living document tracking every identified risk, its current probability, impact, severity, mitigation, and status, reviewed monthly.
GLOSSARY: Rollback Playbook | A tested, documented procedure for reverting an agent to a previous state or disabling it entirely, with defined triggers and a step-by-step process.
GLOSSARY: Scope Violation | A failure where an agent accesses data or takes actions outside its documented authority, detected through access control and audit trail analysis.
GLOSSARY: Stakeholder Register | A living document listing every person or group affected by an agent deployment, classified by power and interest, with communication and decision rights.
GLOSSARY: Tool Allow-List | A constraint mechanism that limits the set of tools an agent may call, enforced in code rather than in prompt text, providing a hard constraint on the action space.

REFERENCES:
1. Russell, Stuart and Norvig, Peter. Artificial Intelligence: A Modern Approach, 4th Edition. Pearson, 2021.
2. Wooldridge, Michael. An Introduction to MultiAgent Systems, 2nd Edition. Wiley, 2009.
3. Amilus Publishing Engine documentation. Azimi Innovation Lab, 2026.
4. Azimi, Amin. Aegis Agent: Local-First Approval-Gated Cognitive Twin. https://github.com/aminazimi42-coder/aegis-agent
5. Conway, Melvin. How Do Committees Invent? Datamation, 1968.
6. Bass, Len and Clements, Paul and Kazman, Rick. Software Architecture in Practice, 4th Edition. Addison-Wesley, 2021.
7. Kim, Gene and Humble, Jez and Debois, Patrick and Willis, John. The DevOps Handbook, 2nd Edition. IT Revolution Press, 2021.
8. Beyer, Betsy and Jones, Chris and Petoff, Jennifer and Murphy, Niall. Site Reliability Engineering. O'Reilly, 2016.
9. Newcomer, Eric and Loun, John. Fundamentals of Software Architecture. O'Reilly, 2020.
10. Charan, Ram and Bossidy, Larry. Execution: The Discipline of Getting Things Done. Crown Business, 2002.
11. Patil, D.J. and Mason, Hilary. Ethics and Data Science. O'Reilly, 2018.
