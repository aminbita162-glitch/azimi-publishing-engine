# Introduction to Reliability and Failure Semantics {{#ch-intro}}

OBJECTIVES: Explain why reliability and failure semantics are the foundational disciplines for production agent systems. || Define the vocabulary of failure, recovery, and resilience used throughout the document. || Distinguish agent reliability from traditional distributed systems reliability. || Establish the relationship between failure modes, recovery patterns, and reliability objectives.

## Why This Document Exists

Production AI agents are systems whose behavior emerges from the interaction of probabilistic language models, external tool calls, persistent state, and human oversight. Unlike a traditional web service, where the code path is deterministic and failures are well understood, an agent can fail in ways that the developer never anticipated: the model can refuse a request, produce a plausible but wrong answer, call a tool with invalid arguments, loop indefinitely, or produce an output that is technically correct but operationally harmful. The traditional approach to reliability -- guard against null pointers, handle known exception types, retry failed network calls -- is necessary but radically insufficient for agents because the dominant failure modes are not exceptions but semantic errors that produce valid-looking but wrong behavior.

This document exists because the reliability literature for distributed systems, while deeply relevant, was written for systems whose components are deterministic and whose failures are discrete. Agents are neither. The model component is probabilistic; its output varies across calls even with identical input. The tool layer is heterogeneous; each integration has its own failure characteristics. The state layer is shared; concurrent agent runs can corrupt each other. The human layer is unpredictable; an operator's approval or rejection can be wrong, delayed, or absent. The reliability engineering of agents requires a new layer on top of the existing distributed systems reliability practice: one that treats semantic failures as first-class, models recovery as a multi-step process rather than a single retry, and defines service level objectives for probabilistic behavior rather than deterministic correctness.

Reliability and failure semantics are inseparable. Failure semantics define what it means for a component to fail: does it crash, return wrong data, hang, or produce partial results? Recovery patterns define what the system does when a component fails: does it retry, compensate, fall back, or escalate? Reliability SLOs define how much failure is acceptable: what percentage of requests can fail, what latency is tolerable, what error budget remains? Without failure semantics, recovery is guesswork. Without recovery, failure semantics are academic. Without SLOs, reliability has no definition. This document integrates all three into a single engineering practice.

### How it is executed

This document is structured as nine chapters that move from theory to practice and back to theory. Chapter 2 defines the taxonomy of failure modes in production agents. Chapter 3 defines recovery and compensation patterns for each class of failure. Chapter 4 defines the three structural resilience patterns -- circuit breakers, bulkheads, and timeouts -- that prevent failures from cascading. Chapter 5 defines chaos engineering for agents: the practice of injecting failures to verify that the system survives them. Chapter 6 defines reliability SLOs and error budgets for agent systems. Chapter 7 maps every concept to the aegis-agent repository as a living example. Chapter 8 consolidates all checklists and protocols. Chapter 9 provides the glossary and references.

## Vocabulary of Reliability and Failure

This document uses precise terminology. A failure is an observed deviation from expected behavior: the system produced a wrong answer, called a tool with invalid arguments, or took too long. A fault is the underlying cause of a failure: a bug, a misconfiguration, a network outage, a model degradation. An error is the manifestation of a fault in the system's state: a corrupted variable, a lost message, a stale cache entry. The chain is fault to error to failure: a fault causes an error, which causes a failure that is observed by the user or operator. Reliability is the probability that the system operates correctly for a specified period under specified conditions. Availability is the probability that the system is operational at any given instant. Resilience is the ability to maintain acceptable service despite component failures. Robustness is the ability to handle unexpected inputs and conditions without failing.

For agents specifically, a semantic failure is a failure where the agent produces a technically valid but operationally wrong output: a tool call that succeeds but does the wrong thing, a response that is grammatically correct but factually wrong, or an action that is permitted but harmful. A behavioral failure is a failure where the agent's behavior pattern is wrong: it loops, it hallucinates, it calls tools in the wrong order, or it ignores user constraints. A performance failure is a failure where the agent's output is correct but its delivery is unacceptable: too slow, too expensive, or too verbose. A safety failure is a failure where the agent causes harm: it leaks sensitive data, it takes an irreversible destructive action, or it produces content that violates policy.

A recovery action is any action the system takes to restore correct behavior after a failure: retrying a call, falling back to a degraded mode, compensating a prior action, or escalating to a human. A compensation is a semantically meaningful undo: not just a technical rollback but a logical reversal that restores the world to its prior state. A circuit breaker is a component that stops calling a failing dependency to prevent cascading failures. A bulkhead is a component that isolates resources so that a failure in one part of the system does not exhaust resources needed by other parts. A timeout is a deadline after which an operation is abandoned and a failure is declared. An error budget is the allowance for failures within an SLO: the difference between 100% reliability and the agreed target, expressed as a percentage of requests that can fail.

### How it is executed

Begin every reliability engineering effort by defining the failure semantics of each component in the agent system. For the model: what outputs count as failures? For each tool: what return values count as failures? For the state store: what conditions count as failures? For the human approval gate: what outcomes count as failures? Write these definitions down before writing any recovery code. The recovery code is only as good as the failure semantics it is written against. If you cannot define what failure means for a component, you cannot write a reliable recovery for it.

## How Agent Reliability Differs from Distributed Systems Reliability

Traditional distributed systems reliability assumes that components are deterministic and that failures are discrete: a server crashes, a network partitions, a disk fills. The reliability practice for such systems is well established: redundant replicas, quorum consensus, leader election, and eventually-consistent state. Agent systems inherit all of these failure modes and add several layers on top.

The model layer introduces probabilistic failures. The same call to the language model can succeed ninety-nine times and fail on the hundredth, with no change in input or infrastructure. The model can refuse a request, produce a hallucinated output, or generate a response that is syntactically valid but semantically wrong. These failures are not exceptions; they are within the model's normal operating envelope. The reliability practice must account for them: define what counts as a model failure, measure the failure rate, and set an SLO for it.

The tool layer introduces heterogeneous failures. Each tool integration has its own API contract, its own failure modes, and its own recovery semantics. A web search tool can return empty results, rate-limit the agent, or return stale data. A code execution tool can time out, crash, or produce a wrong result. A database tool can reject a query, return inconsistent data, or deadlock. The reliability practice must model each tool's failure semantics individually: there is no universal tool failure that covers all cases.

The state layer introduces concurrent failures. Multiple agent runs can read and write the same state, causing lost updates, inconsistent read, or corruption. The agent's context window can overflow, losing critical information. Long-running agent sessions can be interrupted by infrastructure failures, leaving partial state that must be recovered. The reliability practice must handle concurrency, partial state, and recovery from interruption.

The human layer introduces social failures. A human approver can approve a wrong action, reject a correct one, or fail to respond in time. The system must handle all three: a wrong approval must be recoverable (compensation), a wrong rejection must be retryable (re-propose), and a missing response must be timeoutable (escalate or degrade). The reliability practice must treat the human as a component with defined failure semantics, not as an infallible oracle.

| Dimension | Traditional Distributed Systems | Agent Systems |
|---|---|---|
| Component determinism | Deterministic: same input, same output | Probabilistic: model layer varies across calls |
| Failure type | Discrete: crash, timeout, partition | Continuous: semantic, behavioral, performance, safety |
| Failure detection | Exception, health check, timeout | Semantic check, output validation, behavior monitoring |
| Recovery granularity | Retry, failover, rollback | Retry, compensate, fall back, escalate, degrade |
| State consistency | Eventually consistent, quorum | Context window, persistent state, shared state |
| Human component | Operator, not in the path | Approver in the path, can fail |
| Failure cascade | Through shared dependencies | Through shared state, context, and model |
| SLO definition | Availability, latency | Task success, safety, cost, latency, consistency |

### How it is executed

Build a failure model for each component in the agent system. For the model layer, define the set of outputs that count as failures and measure the base failure rate over a representative workload. For each tool, document its failure modes and the recovery action for each. For the state layer, define the consistency model and the recovery procedure for partial state. For the human layer, define the timeout, escalation, and compensation procedures. The failure model is the input to all subsequent reliability engineering: recovery patterns, circuit breakers, chaos experiments, and SLOs all derive from it.

## The Reliability Stack for Agents

The reliability of a production agent system is not a single property but a stack of layers, each addressing a different class of failure. Understanding the stack is necessary because each layer has its own techniques, its own trade-offs, and its own cost. Adding reliability at the wrong layer wastes effort: a circuit breaker cannot fix a model hallucination, and a retry cannot fix a cascading failure.

The first layer is prevention: design the system to minimize the probability of failure. This includes prompt engineering, tool argument validation, input sanitization, and defensive coding. Prevention is always the cheapest layer because a failure that never happens costs nothing to recover from. But prevention can never be complete: the model is probabilistic, tools can fail, and humans can err. Prevention reduces the failure rate; it does not eliminate it.

The second layer is detection: observe the system to detect failures when they occur. This includes output validation, behavioral monitoring, anomaly detection, and health checks. Detection is necessary because a failure that is not detected cannot be recovered from. The challenge for agents is that many failures are semantic: the output is syntactically valid but semantically wrong. Semantic detection requires validators, judges, or human review -- not just exception handlers.

The third layer is containment: prevent failures from cascading to other components. This includes circuit breakers, bulkheads, timeouts, and rate limiting. Containment is what prevents a single tool failure from exhausting the thread pool, a single model degradation from causing a latency spike across all requests, and a single agent run from consuming all available context. Containment is the layer that turns a local failure into a local problem rather than a system-wide outage.

The fourth layer is recovery: restore correct behavior after a failure. This includes retries, compensation, fallback, degradation, and escalation. Recovery is the layer that turns a failure into a temporary disruption rather than a permanent error. The challenge for agents is that some actions are irreversible: once an email is sent, a file is deleted, or a database row is written, a simple retry or rollback cannot undo it. Compensation -- the logical reversal of a prior action -- is the agent-specific recovery pattern for irreversible actions.

The fifth layer is learning: turn each failure into a permanent improvement. This includes post-incident reviews, test case creation, chaos experiments, and SLO refinement. Learning is what prevents the same failure from recurring. The feedback loop from production failures to test cases is the core of agent reliability engineering: every production failure should produce a test case that would have caught it, and every test case should prevent a class of future failures.

| Layer | Purpose | Techniques | Cost |
|---|---|---|---|
| Prevention | Minimize failure probability | Prompt engineering, validation, sanitization | Low |
| Detection | Detect failures when they occur | Validators, monitoring, health checks | Medium |
| Containment | Prevent cascade | Circuit breakers, bulkheads, timeouts | Medium |
| Recovery | Restore correct behavior | Retry, compensation, fallback, escalate | High |
| Learning | Prevent recurrence | Post-incident review, test cases, chaos | Medium |

### How it is executed

Implement the reliability stack in order: prevention first, detection second, containment third, recovery fourth, learning fifth. Do not skip layers: a system with recovery but no detection will recover from failures it never notices, and a system with containment but no prevention will spend all its time containing preventable failures. Do not invert the order: adding containment before prevention means paying the containment cost for failures that should not have happened. Each layer has a cost; the goal is to invest in prevention and detection enough that containment and recovery are rarely needed, and to invest in recovery and learning enough that every failure that does occur is handled and never recurs.

## Scope and Assumptions

This document addresses production agent systems: agent systems that serve real users, handle real traffic, and operate under real operational constraints. The scope includes the model layer (language model API calls), the tool layer (external function and API calls), the state layer (persistent and ephemeral state), the integration layer (orchestration and control flow), and the human layer (approval and oversight). The scope excludes research prototypes, one-off scripts, and agent systems that are not yet in production.

The document assumes that the reader is familiar with distributed systems concepts (redundancy, quorum, consensus, eventual consistency), with site reliability engineering concepts (SLOs, SLIs, error budgets, burn rate), and with agent system concepts (tool calls, context windows, prompt engineering, approval gates). It does not re-derive these foundations; it builds on them and adds the agent-specific layers.

The document assumes that the agent system has an observability layer: traces, metrics, and logs that capture the agent's execution. Reliability without observability is blind: you cannot detect failures you cannot see, you cannot recover from failures you cannot diagnose, and you cannot learn from failures you cannot investigate. If the system lacks observability, the first reliability investment should be in observability, not in recovery patterns.


## Reliability Economics

Reliability engineering is not free. Every layer of the reliability stack has a cost: prevention costs engineering time, detection costs compute and latency, containment costs resources and complexity, recovery costs latency and fallback quality, and learning costs engineering time and tooling. The reliability investment must be justified by the cost of failure: how much does a failure cost, and how much does preventing it cost?

### Cost of Failure

The cost of a failure is the sum of the direct cost (the cost of the failure itself: lost revenue, damaged data, compensating users) and the indirect cost (the cost of the recovery: engineering time, customer support, reputation damage). The direct cost is usually quantifiable: a failed transaction costs the transaction value, a data loss costs the recovery cost, a safety violation costs the liability. The indirect cost is harder to quantify: how much does a reputation damage cost in lost future revenue?

For agent systems, the cost of failure includes the agent-specific costs: a hallucination costs the user's trust, a wrong approval costs the compensation, a safety violation costs the liability, and a cascading failure costs the outage. Each of these costs should be estimated and used to justify the reliability investment. A $10,000 per-incident cost justifies a $1,000 per-month reliability investment if the incident rate is reduced by more than 10% per month.

| Failure Type | Direct Cost | Indirect Cost | Total Cost | Reliability Investment |
|---|---|---|---|---|
| Hallucination | Misinformation | Trust loss | Medium | Groundedness validator |
| Wrong approval | Compensation | Review time | High | Second approver, cooling-off |
| Safety violation | Liability | Reputation | Very high | Safety classifier, fail-closed |
| Cascading failure | Outage revenue | Reputation, overtime | Very high | Circuit breakers, bulkheads |
| Data loss | Recovery | User trust | High | Backup, persistence |

### How it is executed

Estimate the cost of each failure mode in the register. The estimate does not need to be precise; a rough order of magnitude is sufficient. Compare the total expected cost (cost per incident x incident rate) to the reliability investment (cost of prevention, detection, containment, recovery, and learning). Invest in the failure modes where the expected cost exceeds the investment. Do not invest in the failure modes where the investment exceeds the expected cost: the reliability investment is not justified by the economics, and the resources are better spent elsewhere.

### Cost of Reliability

The cost of reliability is the sum of the engineering cost (the time spent implementing and maintaining the reliability patterns), the compute cost (the additional compute for validators, monitors, and health checks), the latency cost (the additional latency from timeouts, circuit breakers, and retries), and the complexity cost (the additional code complexity from the reliability patterns). Each of these costs should be tracked and compared to the cost of failure.

The latency cost is particularly important for agent systems because the reliability patterns add latency to every request. A timeout adds latency when it fires (the request waits until the timeout before failing). A retry adds latency (the request waits for the retry). A circuit breaker adds latency when it trips (the request fails fast, but the user still experiences a failure). The latency cost should be weighed against the reliability benefit: is the additional latency justified by the reduced failure rate?

| Cost Type | Description | Tracking Method |
|---|---|---|
| Engineering | Time spent on reliability patterns | Engineering hours per sprint |
| Compute | Additional compute for validators, monitors | Cloud bill analysis |
| Latency | Additional latency from timeouts, retries | p99 latency with and without patterns |
| Complexity | Additional code complexity | Code complexity metrics (cyclomatic) |

### How it is executed

Track the cost of reliability alongside the cost of failure. For each reliability pattern, measure the cost it adds (latency, compute, complexity) and the failure rate it reduces. The ratio of cost to benefit is the reliability ROI: a pattern that costs $1,000 per month and prevents $10,000 per month in failure costs has an ROI of 10x. Invest in patterns with high ROI and deprioritize patterns with low ROI. The reliability investment is not unlimited; it should be allocated to the patterns that provide the most benefit per dollar.



## Reliability Maturity Model

Reliability engineering is a journey, not a destination. Teams do not arrive at full reliability overnight; they progress through stages of maturity, each building on the previous. Understanding the maturity model helps the team assess where they are and what the next step is.

### Maturity Levels

Level 0 is reactive: the team responds to failures as they occur, with no prior planning. Failures are surprises, the response is improvised, and the learning is minimal. The team has no failure mode register, no recovery playbook, no SLOs, and no chaos engineering. The system's reliability is a function of luck and the team's individual skill.

Level 1 is preventive: the team has identified the major failure modes and implemented basic prevention (input validation, error handling, retry logic). Failures are less frequent but still surprising when they occur in unmodeled modes. The team has a partial failure mode register and basic recovery patterns but no SLOs and no chaos engineering.

Level 2 is measured: the team has defined SLOs, tracks the SLIs, and monitors the error budget. Failures are detected by the monitoring, and the response is guided by the incident response protocol. The team has a failure mode register, a recovery playbook, and basic containment (timeouts, simple circuit breakers). Chaos engineering is practiced occasionally but not systematically.

Level 3 is tested: the team has a chaos experiment catalog, runs game days, and tests the recovery patterns regularly. Failures are injected and the system's response is verified. The team has a comprehensive failure mode register, a full recovery playbook, configured containment (circuit breakers, bulkheads, timeouts), and multi-window alerting. The reliability is tested, not just monitored.

Level 4 is automated: the team has automated chaos experiments, automated recovery orchestration, and automated SLO compliance reporting. Failures are detected, contained, and recovered with minimal human intervention. The team's focus has shifted from responding to failures to preventing them through proactive pattern evolution and reliability investment.

| Level | Name | Key Capability | Next Step |
|---|---|---|---|
| 0 | Reactive | Respond to failures | Identify major failure modes |
| 1 | Preventive | Basic prevention (validation, retry) | Define SLOs |
| 2 | Measured | SLOs, error budgets, monitoring | Add chaos engineering |
| 3 | Tested | Chaos experiments, game days | Automate experiments |
| 4 | Automated | Automated chaos, recovery, reporting | Proactive pattern evolution |

### How it is executed

Assess the team's current maturity level using the table above. Identify the key capability that is present and the next step that is missing. Invest in the next step: if the team is at Level 1, invest in SLO definition; if at Level 2, invest in chaos engineering; if at Level 3, invest in automation. Do not skip levels: a team at Level 1 that tries to implement Level 4 automation will fail because the underlying patterns (failure mode register, recovery playbook, SLOs) are not in place. The maturity progression is sequential because each level builds on the previous.


KEY: Reliability and failure semantics are the foundational disciplines for production agents because agents fail in ways that traditional software does not: probabilistically, semantically, and irreversibly. The reliability stack -- prevention, detection, containment, recovery, learning -- is the engineering framework that turns each class of failure into a managed, recoverable, and ultimately preventable condition.

# Failure Modes in Production Agents {{#ch-failure-modes}}

OBJECTIVES: Define a complete taxonomy of failure modes in production agent systems. || Classify failures by component, severity, and recoverability. || Provide decision tables for failure prioritization. || Establish the connection between failure modes and the recovery patterns that address them.

## Why This Exists

A failure mode is a way in which a system can fail. Before you can build recovery patterns, circuit breakers, or SLOs, you need to know what failures you are recovering from, what you are breaking, and what you are setting objectives for. The failure mode taxonomy is the foundation of all reliability engineering: every recovery pattern addresses a specific failure mode, every circuit breaker protects against a specific failure mode, and every SLO measures the rate of a specific failure mode.

This chapter exists because the standard distributed systems failure taxonomy -- crash, hang, network partition, disk full -- is incomplete for agents. Agents add semantic failures (wrong but valid output), behavioral failures (wrong action sequence), model-specific failures (hallucination, refusal, drift), and human-layer failures (wrong approval, missing response). Without a taxonomy that covers these, the reliability practice will have blind spots: the system will handle crashes and timeouts but not hallucinations, and the user will experience failures that the SRE team never modeled.

The taxonomy in this chapter is organized by component because each component in the agent system has a distinct set of failure modes. The model fails differently from a tool, which fails differently from the state store, which fails differently from the human approver. Understanding each component's failure modes is necessary because the recovery pattern for a model failure (re-prompt, fall back to a simpler model) is different from the recovery pattern for a tool failure (retry, compensate, fall back to cached data), which is different from the recovery pattern for a state failure (restore from checkpoint, reconcile), which is different from the recovery pattern for a human failure (escalate, degrade, or proceed without approval).

### How it is executed

Build a failure mode register for the agent system. For each component, list every known failure mode with its definition, its detection method, its severity, its recoverability, and its recovery pattern. The register is a living document: every production incident should add a new entry or refine an existing one. The register is the input to recovery pattern design, circuit breaker configuration, chaos experiment planning, and SLO definition. Without the register, reliability engineering is reactive: each failure is a surprise. With the register, each failure is a known condition with a defined response.

## Model Layer Failure Modes

The model layer is the language model that drives the agent's decisions. It is the component most unlike anything in traditional software, and its failure modes are the most agent-specific.

### Hallucination

A hallucination is an output where the model generates information that is not supported by the context, the tools, or the known facts. The model presents a fabricated fact with confidence, invents a tool that does not exist, or cites a source that does not exist. Hallucination is not a bug; it is an inherent property of statistical language models that predict the next token based on probability, not on truth. The probability of hallucination varies by model, by prompt, by temperature, and by the specificity of the query. A query about a well-known fact is less likely to hallucinate than a query about a niche topic, and a low-temperature call is less likely to hallucinate than a high-temperature one.

Hallucination is a semantic failure: the output is syntactically valid but semantically wrong. It is not detected by exception handling because the model call succeeds. Detection requires a post-generation validator: a groundedness checker that compares the output to the context and flags unsupported claims, a citation checker that verifies referenced sources exist, or a judge model that evaluates the output for factual accuracy. The severity of a hallucination depends on what the agent does with the output: if the agent presents it to the user, the harm is misinformation. If the agent acts on it (calls a tool with hallucinated arguments), the harm can be operational damage.

### How it is executed

Deploy a groundedness validator for every model output that makes factual claims. The validator checks whether each claim in the output is supported by the context, the tool results, or the retrieved documents. For tool-calling agents, validate that the tool name exists and the arguments are within the expected schema before executing the tool call. For citation-making agents, verify that cited sources exist and contain the cited information. Set a groundedness SLO: the percentage of outputs that pass the validator. When the groundedness rate drops below the SLO, investigate the root cause: is it a model degradation, a prompt change, a retrieval failure, or a context overflow?

### Refusal and Non-Responsiveness

A refusal is an output where the model declines to answer the question, perform the task, or call the tool. Refusals can be triggered by safety filters, content policy violations, prompt sensitivity, or model conservatism. A refusal is not an error in the traditional sense: the model call succeeds, and the output is a valid text string. But from the agent's perspective, the refusal is a failure because the task was not completed.

Refusals are problematic because they can be non-deterministic: the same prompt can be refused on one call and accepted on the next, depending on the model's internal safety scoring. They can also be caused by the user's input rather than the system's design: a user who asks the agent to do something that triggers the model's safety filter will get a refusal regardless of the agent's reliability engineering. The reliability practice must distinguish between system-caused refusals (the prompt is too aggressive, the system prompt is misconfigured) and user-caused refusals (the user's request is legitimately out of scope).

### How it is executed

Track the refusal rate as an SLI. When the refusal rate spikes, investigate whether it is a system issue (prompt change, model update) or a user issue (input pattern change, adversarial use). For system-caused refusals, adjust the prompt or the model parameters. For user-caused refusals, communicate the limitation to the user rather than treating it as a system failure. Implement a fallback for refusals: if the model refuses, try a rephrased prompt, a lower temperature, or a different model. Do not retry the same prompt indefinitely; the refusal is likely deterministic for that prompt at that temperature.

### Model Drift and Degradation

Model drift is a gradual change in the model's behavior over time. The model provider can update the model's weights, change its safety filters, or adjust its default behavior without notifying the agent team. The result is that the same prompt that produced good outputs last month produces worse outputs this month, with no change to the agent's code. Drift is insidious because it is invisible to the code: there is no error, no exception, no log line that says the model changed. The only signal is a gradual degradation in output quality, which the observability layer must detect.

Degradation can also be caused by load: when the model provider is overloaded, it may throttle requests, increase latency, or degrade output quality. The degradation is transient but can affect the agent's reliability: a slow model call increases the agent's end-to-end latency, and a low-quality output increases the task failure rate. The reliability practice must distinguish between permanent drift (the model changed) and transient degradation (the provider is overloaded) because the recovery is different: permanent drift requires a prompt adjustment or a model downgrade, while transient degradation requires a retry or a fallback.

### How it is executed

Pin the model version in production. Do not use the latest model identifier; use a specific version that the provider has committed to maintaining. Monitor the output quality metrics over time: if the groundedness rate, task success rate, or user satisfaction score drops by more than a threshold, investigate whether the model has drifted. Run a canary evaluation on every model version: before adopting a new version, run the evaluation pipeline against it and compare the scores to the current version. If the scores drop, do not adopt the new version. If the provider does not offer version pinning, maintain a shadow evaluation pipeline that continuously evaluates the current model against a fixed test set and alerts on score drops.

### Context Window Overflow

A context window overflow occurs when the agent's conversation history, system prompt, tool results, and retrieved documents exceed the model's context window. The model either truncates the input (silently dropping information), returns an error, or degrades in quality because the attention mechanism cannot effectively process the full context. Context overflow is a state management failure: it is caused by the accumulation of conversation history and tool results that were not summarized, pruned, or managed.

The severity of context overflow depends on what information is lost. If the model truncates the oldest messages, the agent may lose the original user intent. If it truncates the tool results, the agent may make decisions based on incomplete information. If it returns an error, the agent must handle the error and reduce the context before retrying. Each of these has a different recovery: truncation requires context management (summarization, pruning), errors require error handling (reduce context, retry), and quality degradation requires monitoring (detect the quality drop, alert, fix the context management).

### How it is executed

Implement context window management from day one. Track the token count of the conversation history, system prompt, tool results, and retrieved documents against the model's context window limit. When the count approaches the limit, summarize older messages, prune irrelevant tool results, or move the conversation to a new context with a summary of the prior context. Do not rely on the model to handle context overflow gracefully; many models degrade silently rather than reporting an error. Monitor the context utilization as an SLI: if the average utilization exceeds 80%, the context management is not aggressive enough.

The context window is a finite resource that must be managed with the same discipline as any other finite resource in the system. A context window that is allowed to grow unbounded will eventually overflow, and the overflow will manifest as either a silent truncation (the model drops information without reporting it) or a quality degradation (the model processes the full context but produces lower-quality output because the attention mechanism is diluted across too many tokens). Both outcomes are reliability failures that the user experiences as degraded service. The context management strategy must be proactive: prune before the overflow occurs, not after.

### Inconsistent Output Format

The model may produce output in an unexpected format: JSON with missing fields, tool calls with extra parameters, or text that does not conform to the expected schema. Format inconsistency is a model failure because the model was prompted to produce a specific format but did not. The failure can be caused by prompt ambiguity (the format specification was not clear enough), model limitations (the model cannot reliably produce the format), or input complexity (the input is too complex for the model to format correctly).

The severity of format inconsistency depends on whether the agent's parsing code handles it. If the parser rejects unexpected formats, the agent fails with a parse error. If the parser silently accepts unexpected formats, the agent may proceed with malformed data, leading to downstream failures. The reliability practice must handle format inconsistency at the parsing layer: validate the model's output against the expected schema, reject invalid output, and either retry with a more explicit format prompt or fall back to a simpler output format.

### How it is executed

Use structured output features when available: function calling, JSON mode, or response format schemas. When the model supports structured output, enforce the schema at the API level so that invalid output is rejected before it reaches the agent. When the model does not support structured output, validate the output with a JSON schema validator and retry on validation failure. Track the format validation failure rate as an SLI. If the rate is high, the format specification is either too complex for the model or too ambiguous in the prompt. Simplify the format or clarify the prompt.

## Tool Layer Failure Modes

The tool layer consists of the external functions and APIs that the agent calls to take actions in the world. Each tool is an integration with its own failure characteristics, and the tool layer as a whole has failure modes that arise from the interaction of multiple tools.

### Tool Timeout

A tool timeout occurs when a tool call takes longer than the expected duration and the agent or the orchestration layer gives up waiting. Timeouts can be caused by the tool's own processing time, by network latency, by the tool's dependency being overloaded, or by the tool being deadlocked. A timeout is a performance failure: the tool may eventually produce a correct result, but the agent cannot wait for it.

The recovery from a timeout depends on the tool's semantics. For idempotent tools (queries, reads, searches), a retry is safe: if the tool eventually succeeds, the retry produces the same result. For non-idempotent tools (writes, updates, side-effecting calls), a retry may produce a duplicate or an inconsistent state. The reliability practice must know each tool's idempotency semantics and choose the recovery accordingly: retry for idempotent, compensate or escalate for non-idempotent.

### How it is executed

Set a per-tool timeout based on the tool's observed latency distribution. Do not use a single global timeout for all tools; a web search tool and a code execution tool have different latency profiles. Monitor the timeout rate per tool as an SLI. When the timeout rate spikes, investigate the root cause: is the tool itself slower, is the network degraded, or is the timeout too aggressive? For idempotent tools, retry with exponential backoff. For non-idempotent tools, do not retry on timeout; instead, check the tool's state to determine whether the call succeeded and compensate if it did but the result was lost.

### Tool Error Response

A tool error response occurs when the tool returns an error instead of a result. The error can be a client error (bad request, unauthorized, not found), a server error (internal error, service unavailable), or a rate limit error (too many requests). Each error type has a different recovery: client errors require fixing the request, server errors require retrying, and rate limit errors require backing off.

The agent must distinguish between these error types because the recovery is different. A retry on a client error (bad request) will fail again with the same error; the agent must fix the request, not retry it. A retry on a rate limit error without backoff will make the rate limiting worse; the agent must back off exponentially. A retry on a server error is appropriate but must be bounded; retrying indefinitely on a persistent server error wastes resources and delays the user's request.

| Error Type | HTTP Status | Recovery | Retry Safe | Backoff Needed |
|---|---|---|---|---|
| Bad request | 400 | Fix request | No | No |
| Unauthorized | 401 | Refresh credentials | No | No |
| Forbidden | 403 | Check permissions | No | No |
| Not found | 404 | Check resource | No | No |
| Conflict | 409 | Resolve conflict | Maybe | No |
| Rate limited | 429 | Back off and retry | Yes | Yes |
| Server error | 500 | Retry | Yes | Yes |
| Bad gateway | 502 | Retry | Yes | Yes |
| Service unavailable | 503 | Retry with backoff | Yes | Yes |
| Gateway timeout | 504 | Retry with backoff | Yes | Yes |

### How it is executed

Classify each tool error by type and map it to the correct recovery. For client errors, do not retry; fix the request or report the error to the user. For server errors, retry with exponential backoff up to a maximum number of attempts. For rate limit errors, retry with exponential backoff and respect the provider's rate limit headers (Retry-After, X-RateLimit-Reset). Track the error rate per tool and per error type as an SLI. When the error rate spikes, investigate whether it is a tool issue (the tool is broken), a client issue (the agent is sending bad requests), or a capacity issue (the agent is being rate-limited).

### Tool Invalid Arguments

A tool invalid arguments failure occurs when the agent calls a tool with arguments that the tool rejects. This can be caused by the model hallucinating arguments, by the model using a wrong argument type, by the model omitting required arguments, or by the model passing arguments that are semantically invalid (a negative number where a positive is required). The tool rejects the call, and the agent must recover.

This failure is a semantic failure at the tool boundary: the model produced a syntactically valid tool call but with semantically invalid arguments. The recovery is to re-prompt the model with the error message, asking it to fix the arguments. This is a model-layer recovery, not a tool-layer recovery: the tool is functioning correctly by rejecting invalid input, and the failure is in the model's argument generation.

### How it is executed

Validate tool arguments before sending the call. If the model's output includes a tool call with invalid arguments, do not send the call to the tool; instead, re-prompt the model with the validation error. This avoids wasting a tool call on arguments that will be rejected. Track the invalid argument rate as a model SLI: a high rate indicates that the model is struggling with the tool's schema, which may require a simpler schema, a better prompt, or a different model.

### Tool Dependency Failure

A tool dependency failure occurs when the tool itself depends on an external service that fails. A web search tool depends on a search API; a code execution tool depends on a sandbox runtime; a database tool depends on a database server. When the dependency fails, the tool fails, and the agent must recover. The failure can propagate as a timeout, an error response, or a partial result, depending on how the tool handles its own dependency failures.

The challenge is that the agent does not know about the tool's internal dependencies; it only sees the tool's external behavior. A tool that returns a timeout may be timing out because of its own processing or because its dependency is down. A tool that returns a partial result may be returning what it can because its dependency is degraded. The reliability practice must account for the tool's internal failure modes by understanding each tool's dependency graph and failure propagation behavior.

### How it is executed

Document each tool's dependency graph: what external services does the tool depend on, and what happens when each fails? For tools with critical dependencies, implement a fallback: if the search API is down, fall back to a cached result or a different search provider. For tools with non-critical dependencies, degrade gracefully: return a partial result with a note that the full result is unavailable. Do not treat a tool dependency failure as the agent's failure; the agent's reliability is measured by how it handles the tool's failure, not by whether the tool's dependencies are up.

### Tool State Corruption

A tool state corruption failure occurs when a tool's internal state becomes inconsistent or corrupted, causing it to produce wrong results. This can be caused by a bug in the tool, by a concurrent write conflict, or by a partial update that left the state in an invalid state. Unlike a timeout or an error response, state corruption produces a valid-looking but wrong result, which is a semantic failure.

State corruption is one of the hardest failures to detect because the tool appears to be functioning correctly: it returns a result without error. The detection requires a consistency check: comparing the tool's output to a known-good state, a redundant computation, or a cross-check with another source. The recovery depends on the tool's state model: some tools can be reset to a clean state, others can be repaired by replaying the state changes, and others require manual intervention.

### How it is executed

For stateful tools, implement periodic consistency checks. Compare the tool's output to a known-good state at regular intervals. If the consistency check fails, reset the tool to a clean state or replay the state changes from a log. Track the consistency check failure rate as an SLI for the tool. If the rate is high, investigate the root cause: is it a tool bug, a concurrency issue, or a state management flaw? Do not rely on the tool to self-diagnose; a corrupted tool may not report its own corruption.

State corruption is particularly insidious in agent systems because the agent may act on the corrupted state without detecting the corruption. If the tool returns a valid-looking result from corrupted state, the agent may use that result to make a decision, and the decision may be wrong without any error signal. The consistency check must be independent of the tool's own state: it should compare the tool's output to an external source of truth, not to the tool's own internal state. This external comparison is what distinguishes a genuine consistency check from a self-assessment that a corrupted tool would pass.

## State and Memory Failure Modes

The state layer manages the agent's persistent and ephemeral state: conversation history, user profile, session state, tool state, and retrieved documents. State failures can cause lost context, inconsistent behavior, or corrupted data.

### Lost Session State

A lost session state failure occurs when the agent's session state is lost due to a crash, a restart, a cache eviction, or a storage failure. The agent was in the middle of a multi-step task, and the state that tracked the task's progress is gone. The next request from the user starts a new session with no memory of the prior conversation, which is a failure from the user's perspective even though the agent is functioning correctly within the new session.

The recovery from lost session state depends on whether the state can be reconstructed. If the state was persisted to durable storage before the crash, it can be recovered by reloading. If the state was only in memory, it is lost and the agent must start over. The reliability practice must distinguish between ephemeral state (in-memory, can be lost) and durable state (persisted, must be recovered) and ensure that the critical state is durable before the agent takes any irreversible action.

### How it is executed

Persist session state to durable storage at every checkpoint: after each tool call, after each model response, after each user interaction. Use write-ahead logging or event sourcing so that the state can be reconstructed by replaying the event log. Monitor the session state loss rate: if sessions are being lost, investigate whether the storage is failing, whether the eviction policy is too aggressive, or whether the persistence is not happening at the right checkpoints. Set an SLO for session durability: the percentage of sessions that survive a crash.

Session durability is not a binary property but a spectrum. A session that survives a crash but loses the last few tool results is partially durable: the user's intent is preserved, but the recent context is lost. A session that survives but loses the entire conversation history is barely durable: the user must restart the conversation from scratch. The durability SLO should specify what level of durability is required: full durability (every checkpoint survives), near-full durability (the last checkpoint survives, but in-flight results may be lost), or best-effort durability (the session may be lost entirely). The level determines the persistence frequency: full durability requires persistence after every action, near-full requires persistence after every model response, and best-effort requires periodic persistence.

### Inconsistent Concurrent State

An inconsistent concurrent state failure occurs when two or more agent runs read and write the same state concurrently, causing one run's writes to overwrite the other's (lost update) or both runs to read stale data and make decisions based on it. This is a classic concurrency failure, but it is amplified in agent systems because the agent's actions can be long-running, increasing the window for concurrent modification.

The recovery from inconsistent concurrent state depends on the consistency model. Under optimistic concurrency, the system detects the conflict (via a version number) and retries the conflicting operation. Under pessimistic concurrency, the system locks the state, preventing concurrent modification. Under eventual consistency, the system accepts temporary inconsistency and reconciles it later. Each model has trade-offs: optimistic is fast but requires conflict detection, pessimistic is simple but can deadlock, and eventual is scalable but requires reconciliation logic.

### How it is executed

Choose a concurrency model based on the state's access pattern. For low-contention state (user profiles, configuration), optimistic concurrency with version numbers is sufficient. For high-contention state (shared work queues, coordination state), pessimistic locking prevents conflicts. For eventually consistent state (search indexes, analytics), accept temporary inconsistency and reconcile asynchronously. Monitor the conflict rate: a high optimistic conflict rate indicates that the contention is too high for optimistic concurrency and a different model is needed.

### Context Window Contamination

A context window contamination failure occurs when the agent's context window contains stale, irrelevant, or adversarial information that causes the model to make wrong decisions. This is different from context overflow (the context is too large) and from hallucination (the model invents information). In contamination, the information is real but harmful: a prior tool result that is no longer valid, a user message from a different conversation that was accidentally included, or an adversarial input that was not sanitized.

Context contamination is a state management failure: the context management logic allowed harmful information to persist in the context. The recovery is to clean the context: remove the stale information, replace it with fresh data, or start a new context with a sanitized summary. The prevention is to manage the context proactively: prune old tool results, summarize conversation history, and sanitize user input before adding it to the context.

### How it is executed

Implement context hygiene rules: tool results older than a threshold are summarized or removed; conversation history is summarized after every N turns; user input is sanitized for adversarial content before being added to the context. Monitor the context quality: if the model's decisions correlate with stale tool results or old conversation turns, the context management is not pruning aggressively enough. Set a context freshness SLI: the percentage of context items that are within the freshness window.

Context contamination is a failure mode that compounds with session length. A short session has a small context that is easy to manage; a long session accumulates tool results, conversation turns, and retrieved documents that may become stale or irrelevant. The longer the session, the higher the probability that the context contains information that is no longer valid. The context management strategy must account for session length: longer sessions require more aggressive pruning, more frequent summarization, and stricter freshness windows. A session that runs for an hour needs different context management than a session that runs for a minute.

## Integration and Orchestration Failure Modes

The integration layer is the orchestration logic that ties the model, tools, state, and human together. Its failure modes arise from the interaction of components, not from any single component.

### Cascading Failure

A cascading failure occurs when a failure in one component causes failures in other components, which cause failures in further components, spreading the failure across the system. In agent systems, cascading failures typically follow this pattern: a tool becomes slow, causing the agent to wait longer, which increases the number of concurrent agent runs waiting for the tool, which exhausts the thread pool or connection pool, which causes all agent runs to fail, even those that do not use the slow tool.

Cascading failures are the most dangerous failure mode because they turn a local failure into a system-wide outage. The prevention is containment: circuit breakers stop the cascade by failing fast when a dependency is degraded, bulkheads prevent the cascade by isolating resources, and timeouts prevent the cascade by bounding the waiting time. The detection is monitoring: if the error rate or latency spikes across the system, a cascade is likely underway.

### How it is executed

Map the dependency graph of the agent system: which components depend on which others? Identify the critical paths: the components whose failure can cascade to the whole system. For each critical path, implement containment: a circuit breaker on the tool that is most likely to fail, a bulkhead around the thread pool that serves agent runs, a timeout on every cross-component call. Test the containment with chaos experiments: inject a tool failure and verify that the circuit breaker trips, that the bulkhead holds, and that the timeout fires before the cascade spreads.

### Deadlock and Livelock

A deadlock occurs when two or more agent runs are each waiting for a resource held by the other, and neither can proceed. A livelock occurs when two or more agent runs are repeatedly changing state in response to each other, without making progress. Both are failures of the orchestration layer: the agent system is alive but not doing useful work.

Deadlocks in agent systems typically occur at the state layer: two agent runs both need to update the same state, each holds a lock on part of the state, and neither can acquire the lock on the rest. Livelocks typically occur at the model layer: the model repeatedly generates a tool call, the tool rejects it, the model rephrases and tries again, the tool rejects it again, in an infinite loop. The detection of deadlocks requires monitoring for stuck processes, and the detection of livelocks requires monitoring for repetitive behavior.

### How it is executed

For deadlocks, implement lock ordering: all agent runs acquire locks in the same order, preventing circular waits. Implement lock timeouts: if a lock cannot be acquired within a timeout, release all held locks and retry or escalate. For livelocks, implement a maximum retry count: if the model retries the same tool call more than N times, break the loop and escalate to a human or fall back to a degraded mode. Monitor for stuck processes (deadlock) and repetitive tool calls (livelock) as SLIs.

Deadlocks and livelocks are failure modes that are easy to miss in testing and easy to hit in production. Testing for deadlocks requires concurrent test cases that exercise the same lock paths, and testing for livelocks requires test cases that trigger the retry loop. Both are hard to write because they require knowledge of the system's concurrency patterns and retry behavior. The most effective detection is production monitoring: track the time each agent run spends waiting for locks, and track the number of retries per tool call. A spike in lock wait time or retry count is a signal that a deadlock or livelock is occurring, and the on-call engineer should be alerted.

### Orchestration Logic Error

An orchestration logic error occurs when the orchestration code that ties the agent's components together has a bug. The model works, the tools work, the state works, but the logic that decides which tool to call, when to call it, and how to handle its result is wrong. This is a code bug in the traditional sense, but it is classified separately because it manifests as an agent behavior failure rather than a crash.

Orchestration logic errors are the hardest to detect because they produce valid-looking but wrong behavior. The agent calls the right tool but with the wrong arguments, or it calls the right tool but at the wrong time, or it handles the tool's result incorrectly. The detection requires behavioral testing: test cases that verify the agent's tool selection, argument generation, and result handling against expected behavior.

### How it is executed

Write integration tests that verify the orchestration logic: given a model output, does the orchestration call the right tool? Given a tool result, does the orchestration handle it correctly? Given an error, does the orchestration recover correctly? These tests should be part of the evaluation pipeline, not just the unit test suite. Track the orchestration logic error rate as an SLI: the percentage of agent runs where the orchestration logic made a wrong decision.

## Human-in-the-Loop Failure Modes

The human layer is the approval and oversight mechanism that gates the agent's actions. Human failures are different from system failures because they involve judgment, attention, and communication.

### Wrong Approval

A wrong approval occurs when the human approver approves an action that should have been rejected. This can be caused by the approver not reading the action carefully, by the action being presented in a misleading way, or by the approver's judgment being wrong. The result is that the agent executes an action that should not have been executed, which can be a safety failure.

The recovery from a wrong approval is compensation: if the action is reversible, undo it. If it is irreversible, the damage is done and the recovery is to learn from the failure (improve the approval presentation, add a second approver for high-risk actions, or add a cooling-off period before execution). The prevention is to make the approval process robust: present the action clearly, flag high-risk actions, and require multiple approvals for irreversible actions.

### How it is executed

Design the approval interface to minimize wrong approvals: show the action's full payload, its risk level, its potential consequences, and its reversibility. Flag high-risk actions with a warning and require a second approval. Track the wrong approval rate by reviewing approved actions post-hoc: were any approved actions that should have been rejected? If so, improve the presentation or the process. For irreversible actions, implement a cooling-off period: the approval does not execute immediately but waits for a configurable delay during which the approver can cancel.

### Wrong Rejection

A wrong rejection occurs when the human approver rejects an action that should have been approved. This is less dangerous than a wrong approval (no harmful action is taken) but still a failure because the user's task is not completed. The recovery is to re-propose: the agent or the user can resubmit the action with additional context or a modified payload that addresses the approver's concern.

Wrong rejections can be caused by the approver being too cautious, by the action being presented in a way that makes it look riskier than it is, or by the approver not understanding the context. The prevention is to improve the approval presentation: include the context, the rationale, and the risk assessment so the approver can make an informed decision.

### How it is executed

Track the rejection rate and the re-proposal rate. If rejections are frequently followed by re-proposals that are then approved, the approval process is too conservative or the presentation is misleading. Improve the presentation by including more context, a clearer risk assessment, and the rationale for the action. Do not bypass the approval process to reduce wrong rejections; instead, improve the process so that the approver can make better decisions.

### Missing Response

A missing response occurs when the human approver does not respond within the expected time. The agent is waiting for approval, the approver is unavailable, and the task stalls. This is a timeout failure at the human layer: the approver has a deadline, and if the deadline passes, the agent must escalate or degrade.

The recovery from a missing response depends on the action's urgency and risk. For low-risk, time-sensitive actions, the agent can proceed without approval after a timeout, with a post-hoc review. For high-risk actions, the agent must not proceed without approval; the recovery is to escalate to a backup approver or to hold the action until the original approver returns. For actions that can be deferred, the agent can queue the action and notify the approver that their response is pending.

### How it is executed

Set a per-action approval timeout based on the action's urgency and risk. For low-risk actions, set a short timeout (minutes) and auto-proceed with logging if the approver does not respond. For high-risk actions, set a long timeout (hours) and escalate to a backup approver if the primary approver does not respond. Track the approval timeout rate as an SLI: a high rate indicates that the approver is overloaded, unavailable, or that the approval process is too slow. Consider adding a backup approver or reducing the approval volume by auto-approving low-risk actions.

## Failure Mode Classification and Prioritization

Not all failure modes are equally important. The reliability practice must prioritize: which failure modes are worth investing in, which are acceptable, and which are existential threats. The prioritization is based on three dimensions: severity (how bad is the failure), frequency (how often does it happen), and recoverability (can the system recover from it).

| Dimension | Level | Definition | Example |
|---|---|---|---|
| Severity | Catastrophic | Irreversible damage, data loss, safety violation | Agent deletes production database |
| Severity | Major | Reversible but significant impact | Agent sends wrong email to all users |
| Severity | Moderate | Degraded service, user-visible error | Agent produces wrong answer for a query |
| Severity | Minor | Internal error, not user-visible | Agent retries internally, user does not notice |
| Frequency | Constant | Happens on every run | Agent always produces wrong output |
| Frequency | Frequent | Happens on many runs (over 1%) | Model hallucination on niche queries |
| Frequency | Occasional | Happens on some runs (0.1 to 1%) | Tool timeout under load |
| Frequency | Rare | Happens on few runs (under 0.1%) | State corruption from concurrency bug |
| Frequency | Never | Has not happened | Cascading failure from tool dependency |
| Recoverability | Auto-recovered | System recovers without intervention | Retry on transient error |
| Recoverability | Human-recovered | Human intervention required | Wrong approval needs compensation |
| Recoverability | Unrecoverable | Damage is permanent | Data deletion without backup |

The highest-priority failure modes are those that are catastrophic, frequent, and unrecoverable. The lowest-priority are those that are minor, rare, and auto-recovered. The reliability practice should invest proportionally: most effort on catastrophic-frequent-unrecoverable failures, less on moderate-occasional-auto-recovered ones.

### How it is executed

Create a failure mode prioritization matrix for the agent system. List every failure mode from the register with its severity, frequency, and recoverability. Sort by priority: catastrophic first, then major, then moderate, then minor. Within each severity, sort by frequency: constant first, then frequent, then occasional, then rare. Within each frequency, sort by recoverability: unrecoverable first, then human-recovered, then auto-recovered. Invest in the top of the list first; the bottom of the list may not need dedicated engineering effort.

## Failure Mode Detection Checklist

- [ ] Every component in the agent system has a documented set of failure modes
- [ ] Each failure mode has a defined detection method (exception, validator, monitor, health check)
- [ ] Each failure mode has a measured frequency (base rate under normal operation)
- [ ] Each failure mode has a severity classification (catastrophic, major, moderate, minor)
- [ ] Each failure mode has a recoverability classification (auto, human, unrecoverable)
- [ ] Each failure mode has a defined recovery pattern (retry, compensate, fall back, escalate)
- [ ] Each failure mode has an SLI that tracks its frequency
- [ ] Each failure mode has an SLO that defines the acceptable rate
- [ ] The failure mode register is reviewed after every production incident
- [ ] The failure mode register is reviewed before every release
- [ ] New failure modes discovered in production are added to the register
- [ ] The failure mode register is accessible to every engineer on the team

The failure mode register is the single source of truth for what can go wrong in the agent system. It is not a static document but a living artifact that evolves with the system. Every new component adds failure modes to the register. Every production incident adds or refines failure modes. Every model update, tool integration, or architectural change may introduce new failure modes that must be documented. The register's value is proportional to its completeness: a register that covers 90% of the actual failure modes is valuable; a register that covers 50% is dangerously incomplete because the missing 50% are the failure modes that the reliability practice does not address.


## Failure Mode Interactions

Failure modes do not occur in isolation. When two or more failure modes coincide, the combined effect can be different from the sum of the individual effects. A model degradation that increases latency by 20% and a tool timeout that increases latency by 30% do not simply add to 50%; the combination can cause the circuit breaker to trip, the fallback to activate, and the end-to-end latency to exceed the timeout, producing a cascading failure that is worse than either individual failure.

### Failure Amplification

Failure amplification is the phenomenon where a failure in one component amplifies the impact of a failure in another. The classic example is a slow dependency that causes the thread pool to fill, which causes the health check to time out, which causes the load balancer to remove the instance, which causes the remaining instances to receive more traffic, which causes them to also slow down, in a positive feedback loop that cascades to a full outage.

In agent systems, failure amplification can occur through the context window. A tool that returns a large result fills the context window, causing the model to process more tokens, which increases the model API latency, which causes the timeout to fire, which triggers the retry, which calls the tool again, which returns another large result, further filling the context. The amplification loop continues until the context window overflows or the maximum retry count is reached.

### How it is executed

Map the amplification paths in the agent system: which failures can amplify each other? For each amplification path, identify the breaking point: where does the loop stop? The breaking point can be a circuit breaker (the tool's circuit breaker trips, stopping the retry loop), a maximum retry count (the orchestration stops retrying after N attempts), or a timeout (the end-to-end timeout fires, stopping the request). Ensure that every amplification path has a breaking point; an unbroken amplification loop is a cascading failure waiting to happen.

### Failure Masking

Failure masking is the phenomenon where a failure in one component hides a failure in another. A circuit breaker that trips on a tool hides the tool's actual failure mode: the agent sees a circuit-open error, not the tool's timeout or error response. The masking can prevent diagnosis: the engineer sees the circuit-open error and does not investigate the tool's underlying failure.

In agent systems, failure masking can occur through the fallback chain. When the primary model fails and the agent falls back to the secondary model, the secondary model's failure is masked by the primary model's failure: the agent sees a degraded response, and the engineer does not know whether the degradation is from the primary model's failure, the secondary model's failure, or both. The masking can hide a dual failure that is more severe than either individual failure.

### How it is executed

Instrument every recovery action with enough context to unmask the underlying failure. When the circuit breaker trips, log the underlying failure mode (timeout, error response, rate limit) alongside the circuit-open error. When the fallback activates, log both the primary model's failure and the secondary model's status. The instrumentation should distinguish between the failure that triggered the recovery and the recovery's own status. Track the masking rate: how often is the underlying failure hidden by the recovery? If the masking rate is high, the instrumentation is not detailed enough, and the engineer cannot diagnose the root cause.

| Interaction | Effect | Detection | Mitigation |
|---|---|---|---|
| Amplification | Failures compound, causing cascade | Monitor for feedback loops | Breaking point (circuit breaker, retry cap) |
| Masking | Recovery hides underlying failure | Instrument recovery with failure context | Log underlying failure alongside recovery |
| Correlation | Related failures occur together | Track failure correlation over time | Treat correlated failures as one incident |
| Cancellation | One failure prevents another | Monitor for missed failures | Test both failure paths independently |


KEY: The failure mode taxonomy is the foundation of all reliability engineering because every recovery pattern, circuit breaker, chaos experiment, and SLO is defined against a specific failure mode. The taxonomy must cover all five layers -- model, tool, state, integration, and human -- because a failure mode that is not in the taxonomy is a blind spot that the reliability practice does not address.


# Recovery and Compensation Patterns {{#ch-recovery}}

OBJECTIVES: Define the recovery patterns available to agent systems and when to apply each. || Explain the distinction between retry, compensation, fallback, and degradation. || Provide decision tables for recovery pattern selection. || Map each recovery pattern to the failure modes it addresses.

## Why This Exists

A recovery pattern is a structured response to a failure that restores the system to a correct state. The failure mode taxonomy from the previous chapter defines what can go wrong; the recovery patterns in this chapter define what to do about it. Without recovery patterns, the agent system has two states: working and broken. With recovery patterns, the agent system has a spectrum: working, degraded, recovering, and broken, with defined transitions between them.

This chapter exists because the standard distributed systems recovery toolkit -- retry, failover, rollback -- is incomplete for agents. Agents add compensation (the logical reversal of irreversible actions), degradation (the graceful reduction of service quality), escalation (the transfer of control to a human), and re-proposal (the resubmission of a rejected action). Each of these is a distinct recovery pattern with its own trigger conditions, its own implementation, and its own trade-offs. Using the wrong recovery pattern for a failure mode can make the situation worse: retrying a non-idempotent tool call can create duplicate state, compensating a reversible action can leave the system in a worse state than the original failure, and escalating to a human for a routine transient error can overwhelm the approver.

The recovery patterns are organized by the type of failure they address and by the reversibility of the action that failed. The reversibility dimension is critical for agents because many agent actions are irreversible: an email that has been sent cannot be unsent, a file that has been deleted cannot be undeleted, and a payment that has been charged cannot be uncharged. For reversible actions, the recovery is simple: undo the action and retry. For irreversible actions, the recovery is compensation: a logical reversal that does not undo the action but cancels its effect (a refund for a wrong charge, a correction email for a wrong message, a restore from backup for a deleted file).

### How it is executed

Build a recovery playbook for the agent system. For each failure mode in the register, define the recovery pattern: what trigger starts the recovery, what steps the recovery takes, what condition signals successful recovery, and what condition signals recovery failure. The playbook is the implementation guide for the orchestration layer: when a failure is detected, the orchestration looks up the recovery pattern for the failure mode and executes it. The playbook is tested through chaos experiments: inject each failure mode and verify that the recovery pattern restores the system to a correct state.

## Retry Patterns

A retry is the simplest recovery pattern: when a call fails, call it again. Retries work for transient failures (network glitches, rate limits, temporary server errors) where the failure is not caused by the request itself but by the state of the recipient. The retry assumes that the recipient will recover and that the same request will succeed on a subsequent attempt.

### Idempotent Retry

An idempotent retry is a retry where the same call can be made multiple times without producing different results. For idempotent tools (reads, queries, searches), a retry is always safe: if the tool eventually succeeds, the result is the same as if it had succeeded on the first call. The retry can be repeated as many times as needed without risk of side effects.

The implementation of an idempotent retry is straightforward: catch the failure, wait (with exponential backoff), and retry. The only configuration is the maximum number of retries and the backoff schedule. The maximum number of retries should be bounded to prevent infinite retry loops, and the backoff should be exponential to avoid overwhelming the recovering recipient.

### How it is executed

For each idempotent tool, configure a retry policy: maximum 3 retries, exponential backoff starting at 1 second with a 30-second cap, and jitter to prevent thundering herd. Track the retry success rate: what percentage of retries eventually succeed? If the rate is low, the failures are not transient, and retries are wasting time. If the rate is high, the tool is unreliable, and the retry policy is masking a deeper reliability issue.

### Non-Idempotent Retry with Idempotency Key

A non-idempotent retry is a retry where the same call made twice can produce different results (a duplicate charge, a duplicate email, a duplicate database row). For non-idempotent tools, a naive retry is unsafe: if the first call succeeded but the response was lost, the retry creates a duplicate. The solution is an idempotency key: a unique identifier sent with the call that the recipient uses to deduplicate.

With an idempotency key, the retry is safe: the recipient checks the key, and if the call has already been processed, returns the original result instead of processing it again. The idempotency key transforms a non-idempotent call into an idempotent one, making retries safe. The challenge is that not all tools support idempotency keys, and the ones that do may have different key scopes (per-session, per-user, per-account).

### How it is executed

For each non-idempotent tool, check whether it supports idempotency keys. If it does, generate a unique key per logical operation (a UUID is sufficient) and send it with every call and retry. If it does not, do not retry on timeout or ambiguous response; instead, query the tool's state to determine whether the call succeeded, and compensate if it did but the result was lost. Track the idempotent retry success rate and the compensation rate for non-idempotent tools that lack idempotency key support.

### Retry with Exponential Backoff and Jitter

Exponential backoff is the practice of increasing the wait time between retries exponentially: 1s, 2s, 4s, 8s, and so on. The exponential increase prevents the retries from overwhelming the recipient, which may be recovering from the failure that caused the original call to fail. Without backoff, a thousand concurrent retries would hit the recipient at the same instant, potentially causing a cascading failure.

Jitter is the practice of adding randomness to the backoff: instead of waiting exactly 1s, wait a random time between 0.5s and 1.5s. Jitter prevents the thundering herd problem where all retries hit at the same time. Without jitter, a thousand concurrent calls that all fail at the same time would all retry at 1s, 2s, 4s, and so on, in a synchronized pattern that creates load spikes. With jitter, the retries are spread out, smoothing the load.

| Retry | Wait Time | Purpose |
|---|---|---|
| 1 | 1s +/- 0.5s jitter | First retry after transient failure |
| 2 | 2s +/- 1s jitter | Second retry, more backoff |
| 3 | 4s +/- 2s jitter | Third retry, significant backoff |
| 4 | 8s +/- 4s jitter | Fourth retry, approaching cap |
| 5 | 16s +/- 8s jitter | Fifth retry, at or near cap |

### How it is executed

Implement a standard retry policy with exponential backoff and jitter for all idempotent tools. The policy parameters: initial delay 1s, multiplier 2, maximum delay 30s, jitter range 50% (plus or minus half the delay), maximum retries 3 to 5. For non-idempotent tools with idempotency key support, use the same policy. For non-idempotent tools without idempotency key support, do not retry; use the query-and-compensate pattern instead.

## Compensation and Saga Patterns

Compensation is the agent-specific recovery pattern for irreversible actions. When an agent takes an irreversible action (sends an email, deletes a file, charges a payment) and the action turns out to be wrong, the action cannot be undone. But its effect can be compensated: a correction email can be sent, the file can be restored from backup, the payment can be refunded. Compensation does not undo the action; it cancels its effect.

### Saga Pattern

A saga is a sequence of local transactions where each transaction updates a single component and publishes an event that triggers the next transaction. If any transaction in the saga fails, the saga runs compensating transactions for all transactions that have already completed. The saga is the distributed systems analog of a database rollback: instead of rolling back a single transaction, it compensates each completed transaction in reverse order.

In agent systems, a saga is the natural pattern for multi-step agent actions. An agent that drafts an email, gets approval, sends the email, and records the result is running a saga. If the send step fails after the draft step succeeded, the saga compensates: the draft is discarded, the approval is invalidated, and the user is notified. If the recording step fails after the send step succeeded, the saga compensates: the send cannot be undone, so the compensation is to flag the discrepancy and alert a human.

| Step | Action | Compensation |
|---|---|---|
| 1 | Draft email | Discard draft |
| 2 | Get approval | Invalidate approval |
| 3 | Send email | Send correction email |
| 4 | Record result | Flag discrepancy, alert human |

### How it is executed

Model every multi-step agent action as a saga. For each step, define the action and its compensation. When a step fails, run the compensations for all completed steps in reverse order. Log each compensation so the saga can be audited. Handle compensation failure: if a compensation itself fails, the saga is in an inconsistent state that requires human intervention. Track the saga failure rate and the compensation failure rate as SLIs.

### Compensation vs Rollback

A rollback is a technical undo that restores the system to its prior state by reverting a transaction. A compensation is a logical undo that cancels the effect of an action without reverting it. The distinction is important because rollbacks are only possible for reversible actions within a single transactional system, while compensations are possible for irreversible actions across distributed systems.

In agent systems, rollbacks are available for internal state (database transactions, file system operations) but not for external actions (API calls, sent messages, side effects). The reliability practice must use rollbacks where available and compensations where necessary. The challenge is that compensations are more complex than rollbacks: they require domain knowledge (what action cancels the effect of this action), they may not fully restore the prior state (a correction email does not unsed the original email), and they may have their own failure modes (the correction email may also fail).

| Dimension | Rollback | Compensation |
|---|---|---|
| Scope | Single transaction | Distributed, multi-step |
| Reversibility | Fully reversible | Logically reversed, not undone |
| Availability | Where transactions exist | For external, irreversible actions |
| Complexity | Low (revert transaction) | High (domain-specific undo) |
| Completeness | Complete restoration | Best-effort cancellation |
| Failure mode | Transaction fails to roll back | Compensation itself fails |

### How it is executed

Use rollbacks for internal state changes that are within a single transactional boundary. Use compensations for external actions that have side effects outside the agent's control. For each compensation, define its completeness: does it fully cancel the effect (refund for a charge) or partially cancel it (correction email for a wrong message)? Track the compensation completeness as a quality metric: a system that relies on partial compensations has a higher residual risk than one that uses full compensations.

### Compensation Idempotency

A compensation must be idempotent: running it twice must produce the same result as running it once. This is necessary because the saga orchestrator may retry a compensation if the first attempt fails, and a non-idempotent compensation would create a second side effect (a second refund, a second correction email) that makes the situation worse rather than better.

The implementation of idempotent compensation is similar to idempotent retry: use a unique key (the saga step ID) and check whether the compensation has already been applied before applying it. The state store tracks which compensations have been applied, and the orchestrator checks the state before running a compensation. If the compensation has already been applied, the orchestrator skips it and proceeds to the next compensation in the reverse order.

### How it is executed

For each compensation action, implement an idempotency check: before running the compensation, query the state store for the saga step ID. If the compensation has already been applied, skip it. If not, apply the compensation and record it in the state store. Use a transactional state store so the compensation and the recording are atomic: if the compensation succeeds but the recording fails, the state store does not know the compensation was applied, and a retry would apply it again. Use a transactional state store with a write-ahead log so the recording can be recovered if the process crashes between the compensation and the recording.

## Fallback and Graceful Degradation

A fallback is an alternative action that the system takes when the primary action fails. A fallback is not a retry (it does not try the same action again) but a substitution (it tries a different action that achieves a similar goal). Fallbacks are used when the primary action is unlikely to succeed on retry (the service is down, the model is degraded, the tool is broken).

### Model Fallback

A model fallback is the substitution of a different model when the primary model fails. If the primary model is unavailable, degraded, or producing poor results, the agent can fall back to a secondary model. The secondary model may be less capable, less expensive, or less reliable, but it is available and produces a usable result.

The implementation of a model fallback requires a model registry: a list of available models with their capabilities, their costs, and their reliability characteristics. The agent tries the primary model first; if it fails, it tries the secondary model; if the secondary also fails, it tries the tertiary. The fallback chain must be designed carefully: each model in the chain must be able to handle the same input format, and the output quality must be acceptable at each level.

| Fallback Level | Model | Capability | Cost | When to Use |
|---|---|---|---|---|
| Primary | GPT-4-class | Full | High | Default, high-stakes tasks |
| Secondary | GPT-3.5-class | Reduced | Medium | Primary unavailable or degraded |
| Tertiary | Local model | Minimal | Low | Cloud models unavailable |
| Quaternary | Echo/canned | None | Zero | All models unavailable |

### How it is executed

Build a model fallback chain with at least three levels: a primary cloud model, a secondary cloud model (different provider or tier), and a local or echo fallback. Monitor the fallback rate at each level: if the primary fallback rate is high, the primary model is unreliable; if the secondary fallback rate is high, both primary and secondary are unreliable; if the echo fallback rate is high, the entire model layer is down. Set an SLO for the model layer: the percentage of calls that succeed at the primary level, the secondary level, and the overall success rate.

### Tool Fallback

A tool fallback is the substitution of a different tool or a cached result when the primary tool fails. If a web search tool is down, the agent can fall back to a different search provider or to a cached result from a prior search. If a code execution tool is down, the agent can fall back to a static analysis or return an error to the user.

The tool fallback must preserve the tool's semantic contract: the fallback must produce a result that is compatible with what the agent expects from the tool. A cached result may be stale, but it is structurally compatible. A different search provider may return different results, but the format is the same. A static analysis may be less accurate, but the output type is the same. The reliability practice must verify that the fallback produces compatible output before using it.

### How it is executed

For each critical tool, define a fallback: what is the alternative if the tool is unavailable? The fallback can be a different provider (same tool, different backend), a cached result (stale but available), or a degraded result (partial, with a note that the full result is unavailable). Monitor the fallback usage rate per tool. If the fallback rate is high, the primary tool is unreliable, and the reliability investment should go to the primary tool, not the fallback.

### Graceful Degradation

Graceful degradation is the practice of reducing the service quality rather than failing completely. When a component fails, the system continues to operate but at a lower quality: fewer features, slower response, less accurate results. The user experiences a degraded service rather than an error, which is preferable when the alternative is a complete failure.

In agent systems, graceful degradation can take several forms. If the model is degraded, the agent can produce shorter, simpler responses (fewer tool calls, less elaboration). If a tool is unavailable, the agent can skip the tool-dependent step and produce a partial result. If the state is inconsistent, the agent can use a best-effort state and flag the inconsistency. If the human approver is unavailable, the agent can queue the action and notify the user that the action is pending.

| Degradation | Trigger | Effect | User Impact |
|---|---|---|---|
| Shorter responses | Model latency high | Reduce response length | Faster but less detailed |
| Skip optional steps | Tool unavailable | Omit tool-dependent content | Partial but usable |
| Cached results | Data source slow | Use stale data | Stale but available |
| Queue for approval | Approver unavailable | Defer action | Delayed but not lost |
| Rate limiting | System overloaded | Reject excess requests | Slower for some users |
| Echo mode | All models down | Return canned response | Minimal but honest |

### How it is executed

Design the agent's degradation path: at each failure point, what is the degraded behavior? The degradation path should be designed before the failure occurs, not improvised during an incident. For each degradation, define the trigger condition, the degraded behavior, and the user-facing message. The user should always know when the service is degraded: do not silently degrade quality without informing the user. Monitor the degradation rate: what percentage of requests are served in a degraded mode? If the rate is high, the system's reliability is below the design target, and the root causes should be addressed.

## Escalation Patterns

Escalation is the transfer of control from the agent to a human when the agent cannot resolve the failure. Escalation is the last-resort recovery pattern: it is used when retries, compensations, and fallbacks have all been exhausted or when the failure is beyond the agent's capability to handle.

### Human Escalation

A human escalation is the transfer of the failed operation to a human operator who can resolve it manually. The escalation includes the full context of the failure: what the agent was doing, what failed, what recovery was attempted, and what the current state is. The human reviews the context, decides on a resolution, and either fixes the issue or instructs the agent to proceed with a different approach.

The escalation must be designed carefully to avoid overwhelming the human. If every transient failure is escalated, the human becomes a bottleneck, and the system's reliability is limited by the human's availability. Escalation should be reserved for failures that the automated recovery patterns cannot handle: unrecoverable state, compensation failure, cascading failure, or safety-critical actions that require human judgment.

### How it is executed

Define the escalation criteria: which failures are escalated to a human? The criteria should be based on the failure's severity, recoverability, and the automated recovery attempts. A typical policy: escalate after 3 failed retry attempts, escalate on compensation failure, escalate on cascading failure detection, and escalate on safety-critical action failure. Track the escalation rate and the escalation resolution time as SLIs. If the escalation rate is high, the automated recovery is insufficient, and the recovery patterns need to be strengthened. If the escalation resolution time is long, the human operator is overloaded, and the escalation criteria may need to be tightened.

### Fallback to Human Review

A fallback to human review is a softer escalation: the agent does not transfer control to the human but flags the output for post-hoc review. This is appropriate for semantic failures that the agent cannot detect (the output looks correct but may be wrong) or for actions that are low-risk but benefit from human oversight.

The post-hoc review is a quality assurance layer: a human reviews a sample of the agent's outputs to detect semantic failures that the automated validators missed. The review rate can be 100% (every output reviewed) for high-risk agents, 10% (random sample) for medium-risk, or 1% (spot check) for low-risk. The review findings feed back into the evaluation pipeline: if the human finds a semantic failure, it becomes a test case for the regression set.

### How it is executed

For agents that produce semantic outputs, implement a post-hoc review pipeline. Sample a percentage of outputs for human review. The reviewer checks for factual accuracy, safety, and helpfulness. Track the review findings: what percentage of reviewed outputs have a semantic failure? If the rate is high, the agent's quality is below the target, and the prevention layer (prompt engineering, tool validation) needs to be strengthened. Feed the findings into the evaluation pipeline as test cases.

## Recovery Pattern Selection

The choice of recovery pattern depends on the failure type, the action's reversibility, the action's idempotency, and the failure's severity. The following decision table maps the failure characteristics to the recommended recovery pattern.

| Failure Type | Reversible | Idempotent | Severity | Recovery Pattern |
|---|---|---|---|---|
| Transient (timeout, rate limit) | Yes | Yes | Minor | Retry with backoff |
| Transient (timeout, rate limit) | Yes | No | Minor | Retry with idempotency key |
| Transient (timeout, rate limit) | No | No | Moderate | Query state, compensate if needed |
| Persistent (service down) | Yes | Yes | Major | Fallback to secondary tool |
| Persistent (service down) | No | No | Major | Fallback, compensate prior actions |
| Semantic (wrong output) | Yes | N/A | Moderate | Rollback, re-prompt |
| Semantic (wrong output) | No | N/A | Major | Compensate, escalate |
| Safety (harmful action) | No | N/A | Catastrophic | Compensate, escalate, halt |
| Cascading | N/A | N/A | Catastrophic | Circuit breaker, bulkhead, halt |
| Human (wrong approval) | No | N/A | Major | Compensate, learn, improve |
| Human (missing response) | N/A | N/A | Moderate | Timeout, escalate or degrade |

### How it is executed

Build a recovery decision engine that uses the failure mode register and the decision table above to select the recovery pattern automatically. The engine takes the failure type, reversibility, idempotency, and severity as inputs and returns the recovery pattern. The engine is not autonomous: it follows the decision table, and the table is reviewed and updated after every incident. Track the recovery success rate per pattern: what percentage of recovery attempts succeed? If a pattern has a low success rate, the table may need to be updated (the pattern may not be appropriate for the failure mode it is mapped to).

## Recovery Implementation Checklist

- [ ] Every non-idempotent tool has an idempotency key or a query-and-compensate path
- [ ] Every multi-step action is modeled as a saga with defined compensations
- [ ] Every compensation is idempotent (safe to run multiple times)
- [ ] Every critical tool has a fallback (secondary provider or cached result)
- [ ] The model layer has a fallback chain (primary, secondary, echo)
- [ ] Graceful degradation is designed for each failure scenario
- [ ] Escalation criteria are defined (when to escalate, to whom, with what context)
- [ ] Post-hoc review is implemented for semantic output validation
- [ ] Recovery patterns are tested through chaos experiments
- [ ] Recovery success rates are tracked per pattern
- [ ] Compensation completeness is measured (full vs partial)
- [ ] The recovery playbook is reviewed after every incident


## Recovery Orchestration

Recovery orchestration is the coordination of recovery actions across multiple components. When a failure occurs, the recovery may involve multiple steps across multiple components: the circuit breaker trips, the fallback activates, the compensation runs, and the user is notified. The orchestration ensures that these steps happen in the right order, with the right timing, and with the right communication.

### Recovery State Machine

A recovery state machine models the recovery process as a sequence of states with defined transitions. Each state represents a stage in the recovery: detecting the failure, attempting the recovery, verifying the recovery, and either succeeding or escalating. The state machine ensures that the recovery is deterministic: the same failure produces the same recovery sequence every time.

The states are: idle (no failure detected), detecting (the failure is being classified), recovering (the recovery action is being executed), verifying (the recovery is being checked), recovered (the recovery succeeded), and escalated (the recovery failed and a human is handling it). The transitions are: idle to detecting (failure detected), detecting to recovering (failure classified and recovery pattern selected), recovering to verifying (recovery action completed), verifying to recovered (verification passed), verifying to recovering (verification failed, retry), and recovering to escalated (recovery failed, maximum retries reached).

| State | Description | Next States |
|---|---|---|
| Idle | No failure, normal operation | Detecting |
| Detecting | Failure detected, classifying | Recovering |
| Recovering | Recovery action executing | Verifying, Escalated |
| Verifying | Recovery being checked | Recovered, Recovering |
| Recovered | Recovery succeeded, normal operation | Idle |
| Escalated | Recovery failed, human handling | Idle (after human fix) |

### How it is executed

Model the recovery process as a state machine for each failure mode. The state machine is implemented in the orchestration layer and tracks the recovery state for each agent run. When a failure is detected, the state machine transitions from idle to detecting. The detecting state classifies the failure and selects the recovery pattern. The recovering state executes the recovery action. The verifying state checks whether the recovery succeeded. If the verification passes, the state machine transitions to recovered and then to idle. If the verification fails, the state machine transitions back to recovering (retry) or to escalated (maximum retries reached). Track the state machine transitions as SLIs: how often does each state occur, how long does each state last, and what is the recovery success rate?

### Recovery Communication

Recovery communication is the practice of informing the user and the team about the recovery process. When a failure occurs and the recovery is in progress, the user should know: what happened, what the system is doing about it, and when to expect a resolution. The communication should be honest (do not hide failures), concise (do not overwhelm the user with details), and actionable (tell the user what to do if anything).

The communication should be tailored to the audience. The user sees a high-level message ("The agent is experiencing a temporary issue and is retrying. Your request will be completed shortly."). The on-call engineer sees a detailed alert ("Tool X is timing out. Circuit breaker tripped after 5 failures. Fallback to cached results activated. 23% of requests are affected."). The team sees a summary in the daily report ("3 incidents today, 2 resolved by fallback, 1 escalated to human.").

| Audience | Message Type | Detail Level | Channel |
|---|---|---|---|
| User | High-level status | Low (temporary issue, retrying) | UI banner |
| On-call engineer | Detailed alert | High (tool, circuit breaker, fallback) | Alerting system |
| Team | Summary report | Medium (count, severity, resolution) | Daily report |
| Stakeholders | Executive summary | Very low (impact, resolution timeline) | Status page |

### How it is executed

Implement recovery communication at three levels: user-facing (UI banner or message), on-call (alerting), and team (daily report). The user-facing message should be triggered when the recovery state machine enters the recovering state: the user sees a message that the system is handling a temporary issue. The on-call alert should be triggered when the recovery state machine enters the escalated state: the on-call engineer is paged with the failure details and the recovery context. The team report should be generated daily from the recovery state machine logs. Track the communication metrics: how often is the user informed, how often is the on-call paged, and how long does the recovery take?

## Recovery Testing

Recovery code is the code that runs when things go wrong, and it is the code that is least tested because things usually go right. Recovery testing is the practice of testing the recovery code by injecting failures and verifying that the recovery works correctly. It is the chaos engineering practice applied to the recovery layer specifically.

### Recovery Unit Testing

Recovery unit testing tests the recovery logic in isolation: given a specific failure, does the recovery code produce the correct recovery action? The test injects the failure (as a mock or a stub) and verifies the recovery code's response (the retry count, the fallback selection, the compensation action).

The recovery unit tests should cover every recovery pattern in the playbook: retry, compensation, fallback, degradation, and escalation. For each pattern, test the happy path (the recovery succeeds) and the failure path (the recovery fails and escalates). The tests should verify the recovery state machine transitions: does the state machine transition correctly from idle to detecting to recovering to recovered?

### How it is executed

Write unit tests for every recovery pattern in the playbook. Each test injects a specific failure and verifies the recovery code's response. Use mocks for the external dependencies (model API, tools, state store) so the tests are deterministic and fast. Test the edge cases: what happens when the recovery itself fails? What happens when the maximum retry count is reached? What happens when the compensation is not idempotent? Track the recovery test coverage: what percentage of recovery paths are covered by unit tests?

### Recovery Integration Testing

Recovery integration testing tests the recovery code in the context of the full system: given a failure in a real component, does the system recover correctly? The integration test uses the real components (or a staging environment with realistic dependencies) and injects the failure through the chaos engineering mechanisms. The staging environment should mirror production as closely as possible: the same model versions, the same tool configurations, and the same state store. A staging environment that differs from production may pass the integration tests while production fails, because the failure modes are different. The integration test is only as good as the staging environment's fidelity to production.

The integration tests should cover the full recovery flow: the failure is detected, the recovery is orchestrated, the recovery is verified, and the user is informed. The test should verify not just the recovery code but the recovery orchestration: does the state machine transition correctly? Does the communication reach the user? Does the alert reach the on-call engineer?

### How it is executed

Write integration tests for the critical recovery paths. Each test injects a failure in a real component (using the chaos injection mechanisms from Chapter 5) and verifies the full recovery flow. Run the integration tests in the staging environment with realistic dependencies. Track the integration test pass rate: if the tests are flaky, the recovery is non-deterministic and the root cause should be investigated. Run the integration tests before every deployment as part of the pre-deployment checklist. The integration test suite is the final gate before code reaches production: if the recovery patterns do not pass the integration tests, the deployment is blocked until the patterns are fixed or the risk is explicitly accepted by the team lead.

The recovery test suite should be version-controlled and reviewed in every code review, just like production code. Recovery code that is not reviewed is recovery code that may not work when it is needed.

The recovery test suite is the verification that the recovery code works when it is needed, not just when it is written. Recovery code is notoriously under-tested because it runs infrequently in production and is rarely exercised in normal operation. The test suite compensates for this by exercising the recovery code under controlled conditions, where the failure is injected, the recovery is observed, and the outcome is verified. The test suite should be run on every deployment, and the results should be reviewed by the engineer who wrote the recovery code. A failing recovery test is a signal that the recovery code has a bug that would manifest in production, and the bug should be fixed before the deployment proceeds.

Recovery testing is the practice that distinguishes a system that is reliable by design from one that is reliable by accident. A system that has never tested its recovery patterns may have subtle bugs in the retry logic, the compensation, or the fallback that are only exposed under failure conditions. These bugs are the difference between a failure that is recovered gracefully and a failure that cascases into an outage. The recovery test suite is the verification that the recovery code works when it is needed, not just when it is written.


KEY: Recovery and compensation patterns are the agent-specific reliability layer because agents take irreversible actions, produce semantic outputs, and rely on human approval. The recovery playbook -- retry, compensate, fall back, degrade, escalate -- is the implementation guide that turns each failure mode into a managed, recoverable condition.

# Circuit Breakers, Bulkheads, and Timeouts {{#ch-circuit-breakers}}

OBJECTIVES: Define the three structural resilience patterns that prevent failures from cascading. || Explain how each pattern applies to agent systems. || Provide configuration guidance and decision tables. || Include diagrams that illustrate failure propagation and containment.

## Why This Exists

Circuit breakers, bulkheads, and timeouts are the three structural patterns that contain failures and prevent them from cascading. They are the containment layer of the reliability stack: they do not prevent failures, they do not recover from failures, and they do not learn from failures. They prevent failures from spreading from the component where they occurred to the rest of the system.

This chapter exists because cascading failures are the most dangerous failure mode in any distributed system, and agent systems are particularly vulnerable to them. An agent that calls a slow tool will wait for it, holding a thread and a connection. If many agents call the slow tool simultaneously, all threads and connections are held, and the system is exhausted even for requests that do not use the tool. Without circuit breakers, a single slow tool can bring down the entire agent system. Without bulkheads, a single resource pool can be exhausted by one class of request, starving all other classes. Without timeouts, a single hanging call can block a thread indefinitely.

The three patterns are complementary and should be used together. A circuit breaker stops calling a failing dependency. A bulkhead isolates resources so that one class of request cannot exhaust resources needed by another. A timeout bounds the waiting time for any operation. Together, they ensure that a failure in one component degrades the system locally rather than cascading globally.

### How it is executed

Audit the agent system for containment. For each tool the agent calls, is there a circuit breaker? For each resource pool (threads, connections, memory), is there a bulkhead? For each cross-component call, is there a timeout? If any of these is missing, the system is vulnerable to cascading failures. Implement the missing pattern, test it with a chaos experiment (inject the failure and verify the containment holds), and monitor it in production (track circuit breaker trips, bulkhead rejections, and timeout fires).

## Circuit Breakers

A circuit breaker is a component that monitors the failure rate of a dependency and stops calling the dependency when the failure rate exceeds a threshold. The circuit breaker has three states: closed (calls flow through normally), open (calls are rejected immediately without reaching the dependency), and half-open (a limited number of calls are allowed through to test whether the dependency has recovered).

### Circuit Breaker States

The closed state is the normal operating state. Calls to the dependency flow through the circuit breaker, and the circuit breaker counts successes and failures. If the failure rate exceeds a threshold within a rolling window, the circuit breaker transitions to the open state.

The open state is the tripped state. Calls to the dependency are rejected immediately, without reaching the dependency. The agent receives a circuit-open error and must handle it (fallback, degrade, or escalate). The circuit breaker stays in the open state for a cooldown period, after which it transitions to the half-open state.

The half-open state is the testing state. A limited number of calls are allowed through to the dependency. If the calls succeed, the circuit breaker transitions back to the closed state (the dependency has recovered). If the calls fail, the circuit breaker transitions back to the open state (the dependency is still down) and the cooldown timer restarts.

| State | Behavior | Transition to Closed | Transition to Open |
|---|---|---|---|
| Closed | Calls flow through | N/A (already closed) | Failure rate exceeds threshold |
| Open | Calls rejected immediately | After cooldown period | N/A (already open) |
| Half-Open | Limited calls allowed | Test calls succeed | Test calls fail |

### How it is executed

For each external dependency (tool, model API, database), configure a circuit breaker. The threshold should be based on the dependency's normal failure rate: if the normal rate is 1%, a threshold of 10% is appropriate (10x the normal rate). The cooldown should be based on the dependency's recovery time: if the dependency typically recovers in 5 minutes, a 60-second cooldown is appropriate. The half-open test should be a small number of calls (1 to 5) to avoid overwhelming a recovering dependency. Track the circuit breaker state transitions as SLIs: how often does each circuit breaker trip? How long does it stay open? How many test calls does it take to transition back to closed?

### Circuit Breaker Configuration

The circuit breaker configuration has four parameters: the failure rate threshold, the rolling window size, the cooldown period, and the half-open test count. Each parameter affects the circuit breaker's sensitivity and specificity.

The failure rate threshold determines how quickly the circuit breaker trips. A low threshold trips fast but may trip on normal variance (false positives). A high threshold trips slow but may allow cascading failures to propagate (false negatives). The threshold should be set based on the dependency's normal failure rate: 5x to 10x the normal rate is a common starting point.

The rolling window size determines how many calls the circuit breaker considers. A small window reacts fast but is noisy (a few failures can trip the breaker). A large window is stable but slow to react. A window of 20 to 50 calls is typical for most dependencies.

The cooldown period determines how long the circuit breaker stays open before testing the dependency. A short cooldown tests the dependency frequently but may trip repeatedly if the dependency is still down. A long cooldown waits longer but delays recovery. A cooldown of 30 to 60 seconds is typical.

The half-open test count determines how many calls the circuit breaker allows through during the half-open state. A low count (1 to 3) minimizes load on a recovering dependency but may produce a false negative (the first test call hits a transient error). A high count (5 to 10) is more reliable but adds more load. A count of 3 to 5 is typical.

| Parameter | Low Value | High Value | Typical Range |
|---|---|---|---|
| Failure threshold | Trips fast, false positives | Trips slow, false negatives | 10% to 50% |
| Window size | Noisy, fast reaction | Stable, slow reaction | 20 to 50 calls |
| Cooldown | Tests frequently, may flap | Waits long, delays recovery | 30 to 60 seconds |
| Half-open test | Minimizes load, false negatives | More reliable, more load | 3 to 5 calls |

### How it is executed

Start with conservative parameters: 20% failure threshold, 30-call window, 60-second cooldown, 3 half-open test calls. Monitor the circuit breaker's false positive rate (trips during normal operation) and false negative rate (cascading failures that the circuit breaker did not prevent). Adjust the parameters based on the observed behavior: if false positives are common, raise the threshold or increase the window. If false negatives are common, lower the threshold or decrease the window. Re-evaluate the parameters after every incident: did the circuit breaker trip when it should have? Did it stay closed when it should have tripped?

### Circuit Breaker for Model Dependencies

A circuit breaker for a model dependency monitors the model API's failure rate. If the model API starts failing (rate limiting, server errors, timeouts), the circuit breaker trips, and the agent stops calling the model API. The agent falls back to a secondary model or to the echo mode.

The model circuit breaker is different from a tool circuit breaker because the model is the central component of the agent system. If the model circuit breaker trips, the agent cannot function at its normal quality level. The fallback must be designed carefully: the secondary model should be capable enough to handle the agent's tasks at a degraded quality level, and the echo mode should be honest about its limitations (it should not pretend to be the primary model).

### How it is executed

Configure a circuit breaker for the primary model API. Set the threshold based on the API's normal error rate (typically 1% to 5%, so a threshold of 20% is 4x to 20x the normal rate). When the circuit breaker trips, fall back to the secondary model. When the secondary model's circuit breaker also trips, fall back to echo mode. Monitor the model circuit breaker state as a critical SLI: if the primary model's circuit breaker is open, the agent is operating in a degraded mode, and the on-call engineer should be notified.

### Circuit Breaker for Tool Dependencies

A circuit breaker for a tool dependency monitors the tool's failure rate. If the tool starts failing (timeouts, error responses, invalid results), the circuit breaker trips, and the agent stops calling the tool. The agent falls back to a cached result, a different tool, or a degraded behavior that skips the tool-dependent step.

Each tool should have its own circuit breaker because each tool has its own failure characteristics. A single global circuit breaker for all tools would trip if any tool fails, which is too aggressive. Per-tool circuit breakers isolate failures: a failing web search tool does not trip the circuit breaker for the database tool, so the agent can continue to use the database tool while the web search tool is tripped.

### How it is executed

Configure a separate circuit breaker for each external tool. Set the threshold based on the tool's normal failure rate. When the circuit breaker trips, define the fallback: what does the agent do when the tool is unavailable? The fallback should be defined in the recovery playbook, not improvised during the incident. Monitor each tool's circuit breaker state as an SLI: a tripped circuit breaker is a signal that the tool is unreliable, and the root cause should be investigated.

The circuit breaker for tool dependencies is the first line of defense against cascading failures. Without it, a single unreliable tool can hold threads, exhaust connection pools, and cause latency spikes across the entire system. With it, the unreliable tool is isolated: its calls are rejected fast, its resources are freed, and the rest of the system continues to operate. The circuit breaker does not fix the tool's unreliability; it prevents the tool's unreliability from becoming the system's unreliability. The fix for the tool's unreliability is a separate effort: working with the tool's provider, switching to a more reliable tool, or implementing a fallback that does not depend on the unreliable tool.

## Bulkheads

A bulkhead is a resource isolation pattern that prevents one class of request from exhausting resources needed by another. The name comes from ship design: a bulkhead is a wall that divides the ship into compartments, so that a leak in one compartment does not flood the entire ship. In software, a bulkhead divides resources (threads, connections, memory) into pools, so that a leak in one pool does not exhaust all resources.

### Thread Pool Bulkhead

A thread pool bulkhead assigns a separate thread pool to each class of request. If one class of request is slow (because its tool is down), the slow requests consume only their own thread pool, not the shared pool. Other classes of request continue to be served from their own thread pools, and the system as a whole remains partially available.

In agent systems, the classes of request can be defined by the tool they use (web search requests vs database requests), by the user tier (free vs premium), or by the task type (short tasks vs long tasks). The bulkhead ensures that a failure in one class does not degrade service for other classes.

### How it is executed

Configure separate thread pools for each class of request. The pool size should be based on the class's expected concurrency and latency: a class with high concurrency and low latency needs a large pool; a class with low concurrency and high latency needs a small pool. Monitor each pool's utilization and rejection rate. If a pool is consistently full, increase the pool size or reduce the class's concurrency (rate limiting). If a pool is consistently empty, decrease the pool size to reclaim resources for other pools.

### Connection Pool Bulkhead

A connection pool bulkhead assigns a separate connection pool to each external dependency. If one dependency is slow, the slow connections consume only their own pool, not the shared pool. Connections to other dependencies remain available, and the agent can continue to use them.

This is particularly important for agent systems because the agent calls multiple external dependencies (model API, tools, state store). If all dependencies share a single connection pool, a slow model API can exhaust the pool, and the agent cannot call any tool either, even though the tools are fine. With per-dependency connection pools, the model API's slowness consumes only the model API pool, and the tools remain available.

The connection pool bulkhead is the pattern that prevents a slow dependency from starving fast dependencies. In a system without bulkheads, all dependencies share a single pool, and a slow model API can exhaust the pool, preventing the agent from calling any tool. In a system with bulkheads, each dependency has its own pool, and a slow model API consumes only its own pool, leaving the tool pools available for other calls. The cost of the bulkhead is the overhead of maintaining separate pools: each pool has its own connections, its own configuration, and its own monitoring. The benefit is isolation: a failure in one dependency does not affect the others.

### How it is executed

Configure separate connection pools for each external dependency (model API, each tool, state store). The pool size should be based on the dependency's expected concurrency. Monitor each pool's utilization and timeout rate. If a pool is consistently full, the dependency is too slow for the pool size: increase the pool size or add a circuit breaker to the dependency.

### Memory Bulkhead

A memory bulkhead assigns a memory budget to each component. If one component exceeds its budget (a memory leak, a large allocation), the excess memory is rejected, and the component fails rather than consuming memory needed by other components. This prevents an out-of-memory error in one component from crashing the entire process.

In agent systems, the memory-sensitive components are the context window (which can grow unbounded if the conversation history is not managed), the tool result cache (which can grow unbounded if old results are not evicted), and the retrieved document buffer (which can grow unbounded if retrieval is not bounded). Each should have a memory budget, and exceeding the budget should trigger a mitigation (summarize the context, evict old cache entries, truncate the buffer).

### How it is executed

Set memory budgets for each memory-sensitive component. The context window budget should be based on the model's context window limit. The cache budget should be based on the available memory and the expected cache hit rate. The buffer budget should be based on the retrieval system's expected output size. Monitor each component's memory usage and trigger mitigations when the budget is exceeded. Track the memory budget exceedance rate as an SLI: if a component frequently exceeds its budget, the budget is too small or the component is not managing its memory correctly.

The memory bulkhead is the pattern that prevents one component's memory leak from crashing the entire process. In a system without memory bulkheads, a context window that grows unbounded can consume all available memory, causing an out-of-memory error that crashes the process and terminates all in-flight agent runs. In a system with memory bulkheads, the context window has a memory budget, and exceeding the budget triggers a mitigation (summarization, pruning) rather than a crash. The cost of the memory bulkhead is the overhead of tracking each component's memory usage and the complexity of the mitigation logic. The benefit is isolation: a memory leak in one component is contained, and the rest of the system continues to operate.

## Timeouts

A timeout is a deadline after which an operation is abandoned and a failure is declared. Timeouts are the most fundamental containment pattern: without a timeout, a hanging call can block a thread indefinitely, and a slow dependency can hold a connection forever. Timeouts turn unbounded waiting into bounded failures, which the recovery patterns can handle.

### Timeout Configuration

The timeout for an operation should be based on the operation's observed latency distribution. Setting the timeout at the 99th percentile of the latency distribution ensures that 99% of calls complete before the timeout, and the 1% that exceed the timeout are declared failures. The timeout should not be set at the median (too aggressive, would fail half the calls) or at the maximum (too conservative, would wait too long for the 0.1% of calls that are extremely slow).

The challenge is that the latency distribution may vary with load: under normal load, the 99th percentile may be 2 seconds, but under high load, it may be 10 seconds. The timeout should be set for the expected load condition, and the circuit breaker should handle the overload condition (if the latency is high because the dependency is overloaded, the circuit breaker trips, and the timeout is not the primary defense).

| Operation | p50 Latency | p99 Latency | Recommended Timeout |
|---|---|---|---|
| Model API call | 500ms | 5s | 10s (2x p99) |
| Web search tool | 200ms | 2s | 5s |
| Database query | 10ms | 100ms | 500ms |
| Code execution tool | 1s | 30s | 60s |
| Human approval | 30s | 5min | 15min |

### How it is executed

Measure the latency distribution for each operation and set the timeout at 2x the 99th percentile. Re-evaluate the timeout quarterly or when the operation's latency characteristics change (new model version, new tool integration, infrastructure change). Monitor the timeout fire rate: if the rate is above 1%, the operation is slower than expected, and the timeout may need to be increased or the operation's performance needs to be investigated.

### Cascading Timeouts

A cascading timeout is a timeout that is set at a higher level than the operation's own timeout. If the agent calls a tool that has a 5-second timeout, and the agent's own request has a 30-second timeout, the tool's timeout fires first (at 5 seconds), and the agent's timeout fires later (at 30 seconds) only if the tool's recovery takes too long.

Cascading timeouts are important because the agent's end-to-end timeout should be longer than the sum of the component timeouts. If the agent calls three tools in sequence, each with a 5-second timeout and a 5-second retry, the total time can be 30 seconds (3 tools x 2 attempts x 5 seconds). The agent's end-to-end timeout should be at least 30 seconds plus some margin, or the agent's timeout fires before the tools' retries complete, wasting the retry attempts.

### How it is executed

Set the end-to-end timeout for the agent request based on the sum of the component timeouts plus the retry budgets. If the agent calls N tools in sequence, each with a T-second timeout and R retries, the end-to-end timeout should be at least N x R x T plus a 20% margin. If the end-to-end timeout is shorter than this, reduce the retry count or the per-tool timeout. Monitor the end-to-end timeout fire rate: if it is above the SLO, the agent is taking too long, and the component timeouts or retry policies need to be tightened.

### Timeout vs Cancellation

A timeout is a deadline for an operation. A cancellation is an explicit signal to stop the operation. When a timeout fires, the operation should be cancelled: the thread is released, the connection is returned, and the result is discarded. Without cancellation, the timeout only signals the failure to the caller, but the operation continues in the background, consuming resources.

In agent systems, cancellation is particularly important for model API calls. A model API call that is timed out but not cancelled continues to consume tokens and compute on the provider's side, even though the agent has already declared a failure and moved on. The cancellation should be explicit: send a cancellation signal to the provider (if the API supports it) or close the connection (which signals the provider to stop processing).

### How it is executed

For every timeout, implement a cancellation: when the timeout fires, cancel the operation explicitly. For model API calls, use the provider's cancellation API if available. For tool calls, close the connection or send a cancellation signal. For local operations, set a cancellation flag that the operation checks periodically. Track the cancellation rate: if timeouts fire but the operations are not cancelled, the system is leaking resources (threads, connections, tokens) that are not being reclaimed.

## Combined Patterns

The three patterns -- circuit breakers, bulkheads, and timeouts -- are designed to be used together. Each addresses a different aspect of failure containment, and they complement each other.

### Timeout plus Circuit Breaker

A timeout prevents an individual call from waiting too long. A circuit breaker prevents the system from continuing to call a failing dependency. Used together, the timeout catches individual slow calls, and the circuit breaker catches systemic failures. Without the circuit breaker, every call would time out individually, and the system would continue to send calls to the failing dependency, wasting resources. Without the timeout, the circuit breaker's failure rate would not increase because the calls would hang indefinitely rather than failing.

The interaction is: the timeout causes the call to fail (after the deadline), and the circuit breaker counts the failure. After enough failures, the circuit breaker trips, and subsequent calls are rejected immediately (without waiting for the timeout). This is the correct behavior: the circuit breaker prevents the system from waiting for the timeout on every call to a failing dependency.

### How it is executed

Configure a timeout and a circuit breaker for every external dependency. The timeout should be set at 2x the p99 latency. The circuit breaker should trip when the failure rate (which includes timeout failures) exceeds the threshold. The circuit breaker's open state short-circuits the timeout: calls are rejected immediately, without waiting. The half-open state allows a few calls through, each subject to the timeout. If the half-open calls time out, the circuit breaker stays open; if they succeed, it transitions to closed.

### Bulkhead plus Circuit Breaker

A bulkhead isolates resources for each class of request. A circuit breaker stops calls to a failing dependency. Used together, the bulkhead ensures that the failing dependency's calls consume only their own resources, and the circuit breaker ensures that the failing dependency's calls are stopped entirely. Without the bulkhead, the failing dependency's calls would consume shared resources, affecting other classes. Without the circuit breaker, the failing dependency's calls would continue to consume the bulkhead's resources, even after the dependency is confirmed to be down.

The interaction is: the circuit breaker trips, and the failing dependency's calls are rejected immediately. The bulkhead's resources (threads, connections) are freed because the rejected calls do not consume resources. The other classes continue to be served from their own bulkheads, unaffected by the failing dependency.

### How it is executed

Configure a bulkhead (separate pool) and a circuit breaker for each external dependency. The bulkhead isolates the dependency's resources. The circuit breaker stops the dependency's calls when it is failing. Together, they ensure that a failing dependency does not affect other dependencies or other classes of request. Monitor the bulkhead utilization and the circuit breaker state together: if the circuit breaker is open and the bulkhead is empty, the containment is working (the dependency's calls are rejected, and its resources are free). If the circuit breaker is closed and the bulkhead is full, the dependency is slow but not failing, and the timeout should be catching the slow calls.

## Containment Configuration Checklist

- [ ] Every external dependency has a circuit breaker
- [ ] Every external dependency has a timeout at 2x p99 latency
- [ ] Every class of request has a bulkhead (separate thread pool)
- [ ] Every external dependency has a bulkhead (separate connection pool)
- [ ] Memory-sensitive components have memory budgets
- [ ] Circuit breaker thresholds are set based on the dependency's normal failure rate
- [ ] Circuit breaker cooldowns are set based on the dependency's recovery time
- [ ] End-to-end timeouts are longer than the sum of component timeouts plus retry budgets
- [ ] Timeouts are accompanied by explicit cancellation
- [ ] Circuit breaker states are monitored and alerted on
- [ ] Bulkhead utilization and rejection rates are monitored
- [ ] Timeout fire rates are monitored per operation
- [ ] Containment patterns are tested through chaos experiments


## Rate Limiting and Backpressure

Rate limiting and backpressure are containment patterns that prevent the system from being overwhelmed by excess load. While circuit breakers protect against dependency failures, rate limiting and backpressure protect against the system's own success: when the agent receives more requests than it can handle, the excess load can cause cascading failures even when all dependencies are healthy.

### Rate Limiting

Rate limiting is the practice of limiting the rate of incoming requests to a level the system can handle. Requests above the rate limit are rejected (with a 429 status code) or queued (with a timeout). Rate limiting protects the system from traffic spikes, abusive clients, and unexpected load.

For agent systems, rate limiting should be applied at multiple levels: per user (to prevent a single user from consuming all resources), per tenant (to prevent a single tenant from affecting others), and globally (to prevent the system from exceeding its capacity). Each level has a different rate limit, and the limits should be set based on the system's capacity and the user's expected usage.

| Level | Rate Limit | Purpose | Rejection Behavior |
|---|---|---|---|
| Per user | 10 requests/min | Prevent single-user abuse | 429 with retry-after |
| Per tenant | 100 requests/min | Prevent tenant imbalance | 429 with retry-after |
| Global | 1000 requests/min | Prevent system overload | 429 with retry-after |
| Per model API | Provider's rate limit | Prevent provider throttling | Queue with timeout |

### How it is executed

Implement rate limiting at the API gateway or the orchestration layer. Use a token bucket or a sliding window algorithm for the rate limit. Set the limits based on the system's capacity: the per-user limit should be high enough for normal use but low enough to prevent abuse; the global limit should be high enough for peak traffic but low enough to prevent overload. Monitor the rate limit rejection rate: if the rate is high, the limits are too low or the traffic is abnormally high. If the rate is zero, the limits are too high and provide no protection.

### Backpressure

Backpressure is the practice of applying pressure back to the sender when the receiver cannot keep up. Instead of queuing requests indefinitely (which consumes memory and increases latency), the receiver signals the sender to slow down or stop sending. The sender responds by reducing its rate, preventing the receiver from being overwhelmed.

In agent systems, backpressure is needed at the model API boundary. The model API has a rate limit, and if the agent sends requests faster than the rate limit allows, the API will throttle the agent (429 responses). The agent should apply backpressure: when it receives a 429, it should slow down its request rate rather than retrying at the same rate. The backpressure prevents the agent from overwhelming the model API and prevents the 429 responses from cascading into a failure.

### How it is executed

Implement backpressure at the model API boundary. When the model API returns a 429 (rate limit), reduce the request rate by the backoff factor (e.g., 50%). Do not retry at the same rate; the retry will be throttled again. Track the backpressure events: if the agent is frequently throttled, its request rate is too high for the model API's rate limit. Reduce the agent's concurrency (fewer concurrent model calls) or add a rate limiter on the agent's side to prevent the throttling.

## Health Checking and Readiness Probes

Health checking is the practice of periodically verifying that the system's components are functioning correctly. A health check is a lightweight probe that returns a status (healthy, unhealthy) without performing a full request. Health checks are used by load balancers, orchestrators, and monitoring systems to determine whether to route traffic to a component.

### Liveness vs Readiness

A liveness probe checks whether the component is alive (the process is running and can respond). A readiness probe checks whether the component is ready to serve requests (the process is running, the dependencies are available, and the state is consistent). The distinction is important: a component can be alive but not ready (the process is running but the database is unreachable), and the orchestrator should not route traffic to a component that is not ready.

For agent systems, the liveness probe should check the process health (is it running, is it responding to a ping). The readiness probe should check the component dependencies (is the model API reachable, are the tools available, is the state store consistent). If the readiness probe fails, the orchestrator should remove the component from the load balancer, preventing new requests from being routed to it. If the liveness probe fails, the orchestrator should restart the component.

| Probe Type | Checks | Failure Action | Frequency |
|---|---|---|---|
| Liveness | Process health | Restart component | 10s |
| Readiness | Dependencies, state | Remove from load balancer | 5s |
| Startup | Initialization complete | Hold in load balancer | Once at startup |

### How it is executed

Implement liveness and readiness probes for the agent system. The liveness probe is a simple endpoint that returns 200 if the process is running. The readiness probe is an endpoint that checks the model API, the tools, and the state store and returns 200 only if all are reachable. Configure the orchestrator (Kubernetes, load balancer) to use the probes: route traffic only to ready components and restart components that fail liveness. Monitor the probe failure rate: if the readiness probe frequently fails, the dependencies are unreliable and the circuit breakers should be catching the failures before the probe does.



Health checking and circuit breaking are complementary patterns. The circuit breaker catches failures at the call level: when a dependency starts failing, the circuit breaker trips and subsequent calls are rejected. The health check catches failures at the component level: when a dependency is down, the readiness probe fails and the component is removed from the load balancer. The two patterns operate at different granularities and should be used together. The circuit breaker is for transient failures (the dependency is slow or erroring but will recover). The health check is for persistent failures (the dependency is down and will not recover without intervention). Using only one leaves a gap: circuit breakers without health checks allow a persistently down dependency to be retried indefinitely, and health checks without circuit breakers allow transient failures to cause request-level failures.


KEY: Circuit breakers, bulkheads, and timeouts are the containment layer that prevents local failures from becoming system-wide outages. They must be configured together because each addresses a different aspect of failure containment: the timeout catches individual slow calls, the circuit breaker catches systemic failures, and the bulkhead isolates resources so that one class of failure does not starve another.

# Chaos Engineering for Agents {{#ch-chaos}}

OBJECTIVES: Define chaos engineering as applied to production agent systems. || Explain how chaos experiments differ for probabilistic systems. || Provide experiment templates and protocols for each component. || Establish the connection between chaos experiments and the reliability stack.

## Why This Exists

Chaos engineering is the discipline of injecting failures into a system to verify that it survives them. The premise is that failures will happen in production, and the system's response to them should be tested before production, not during. A chaos experiment injects a specific failure (a tool timeout, a model degradation, a state corruption) and observes whether the system's containment and recovery patterns handle it correctly.

This chapter exists because traditional chaos engineering -- inject a network partition, kill a server, fill a disk -- is insufficient for agent systems. Agent systems have semantic failure modes that cannot be injected by killing processes or partitioning networks. A model hallucination cannot be injected by a network fault; a tool state corruption cannot be injected by a server crash; a human approval failure cannot be injected by filling a disk. Chaos engineering for agents requires a new set of injection techniques that target the agent-specific failure modes.

The chapter also exists because agent systems are probabilistic, and chaos experiments must account for this. A traditional chaos experiment injects a deterministic failure (kill process X) and observes a deterministic response (the system fails over to process Y). An agent chaos experiment injects a probabilistic failure (degrade the model quality by 20%) and observes a probabilistic response (the agent's task success rate drops by 15% plus or minus 5%). The experiment design and the result interpretation must account for the variance, using statistical methods rather than binary pass/fail.

### How it is executed

Build a chaos experiment catalog for the agent system. For each failure mode in the register, define a chaos experiment: what failure to inject, how to inject it, what to observe, and what the pass criteria are. Run the experiments regularly (weekly for critical paths, monthly for non-critical). Track the experiment results over time: if an experiment that used to pass starts failing, a regression has been introduced. Run the experiments in a staging environment that mirrors production as closely as possible, or in production during off-peak hours with proper safety measures (blast radius limitation, automatic rollback).

## Chaos Principles for Agent Systems

Chaos engineering for agent systems follows the core principles of chaos engineering but adapts them for the agent-specific failure modes and probabilistic behavior.

### Principle 1: Inject Realistic Failures

The injected failures should be realistic: they should represent failures that the system is likely to encounter in production. Injecting a failure that never happens in production (killing the model API process when the model API is a managed service) is not useful. Injecting a failure that happens regularly (a tool timeout, a model rate limit, a state corruption from a concurrent write) is useful because it tests the system's response to a real threat.

For agent systems, the realistic failures include: model API latency spikes, model quality degradation, model refusals, tool timeouts, tool error responses, tool state corruption, state store failures, concurrent state conflicts, context window overflow, and human approval delays. Each of these should be injected and the system's response observed.

### How it is executed

Review the failure mode register and select the top 10 failure modes by priority (severity x frequency). For each, design a chaos experiment that injects the failure realistically. The injection should use the same mechanism that the real failure uses: a tool timeout should be injected by making the tool slow (not by killing the tool process); a model degradation should be injected by degrading the model's output (not by returning a hard error); a state corruption should be injected by corrupting the state (not by crashing the state store). The more realistic the injection, the more valid the experiment.

### Principle 2: Start Small and Expand

Chaos experiments should start with the smallest blast radius and expand gradually. The first experiment should inject a single failure in a single component and observe the system's response. If the response is correct, the next experiment can inject a more severe failure or a failure in a more critical component. If the response is incorrect, the experiment should be stopped, the failure should be fixed, and the same experiment should be re-run after the fix.

The blast radius is the scope of the experiment: how many users are affected, how many requests are impacted, and how long the experiment lasts. Start with a 1% blast radius (1% of traffic, 1% of users, 1 minute duration) and expand to 5%, 10%, and eventually 100% as confidence in the system's resilience grows. The expansion should be gradual and reversible: if the experiment causes unexpected damage, it should be stopped immediately and the system should be rolled back to its pre-experiment state.

### How it is executed

Define the blast radius for each chaos experiment: what percentage of traffic is affected, what percentage of users are impacted, and how long the experiment lasts. Start with a 1% blast radius for new experiments and expand gradually. Implement a kill switch that stops the experiment immediately if the system's response is incorrect or if the impact exceeds the expected scope. Track the experiment's blast radius and duration so the impact can be bounded and reversed.

### Principle 3: Hypothesize Before Injecting

Before injecting a failure, write down the hypothesis: what do you expect to happen? The hypothesis should be specific: "When the web search tool times out, the circuit breaker trips after 3 timeouts, the agent falls back to the cached result, and the user receives a response within 10 seconds." The experiment tests the hypothesis: if the system behaves as hypothesized, the experiment passes; if it does not, the experiment fails, and the gap between the hypothesis and the observed behavior is a reliability defect.

The hypothesis should include the expected containment behavior (circuit breaker, bulkhead, timeout), the expected recovery behavior (retry, fallback, degrade), and the expected user impact (what the user sees). If any of these does not match the observed behavior, the experiment reveals a gap in the reliability design.

| Hypothesis Component | Example |
|---|---|
| Failure | Web search tool times out |
| Containment | Circuit breaker trips after 3 failures in 30s window |
| Recovery | Fallback to cached result, user sees stale data note |
| User impact | Response within 10s, quality note "cached" |
| Pass criteria | All four components observed as hypothesized |

### How it is executed

For each chaos experiment, write the hypothesis before injecting the failure. The hypothesis should include the failure, the expected containment, the expected recovery, and the expected user impact. After the experiment, compare the observed behavior to the hypothesis. If they match, the experiment passes. If they do not, document the gap: what was expected, what was observed, and what the root cause is. The gap is a reliability defect that should be fixed before the next experiment.

### Principle 4: Measure the Right Metrics

The chaos experiment should measure the metrics that matter to the user, not just the metrics that are easy to measure. The user cares about task success rate, response latency, and error rate. The system cares about circuit breaker state, bulkhead utilization, and timeout fire rate. The experiment should measure both: the user-facing metrics (to verify that the user's experience is acceptable) and the system-facing metrics (to verify that the containment and recovery patterns are working).

The measurement should be statistical, not binary, because the system's behavior is probabilistic. Instead of "the experiment passed" or "the experiment failed," the result should be "the task success rate was 92% plus or minus 3% during the experiment, compared to 95% plus or minus 2% during normal operation, with a p-value of 0.04, indicating a statistically significant degradation." The statistical approach accounts for the variance in the system's behavior and prevents false conclusions from noise.

### How it is executed

Define the metrics for each chaos experiment: the user-facing metrics (task success rate, latency, error rate) and the system-facing metrics (circuit breaker state, bulkhead utilization, timeout rate). Collect the metrics during the experiment and during a control period (normal operation without the injected failure). Compare the metrics using statistical tests (t-test or Mann-Whitney U test for continuous metrics, chi-squared test for binary metrics). Report the results with confidence intervals and p-values. A statistically significant degradation in any metric is a reliability defect.

## Failure Injection Experiments

Each chaos experiment injects a specific failure and observes the system's response. The following sections define the experiments for each component in the agent system.

### Model Layer Chaos Experiments

Model layer chaos experiments inject failures in the language model API. The model is the central component of the agent system, and its failures have the broadest impact.

**Experiment: Model Latency Spike**

Inject a latency spike in the model API by adding artificial delay to the API response. The hypothesis is that the timeout fires at the configured threshold, the circuit breaker trips after the configured number of timeouts, and the agent falls back to the secondary model. The user sees a response within the end-to-end timeout, potentially at a lower quality level.

The injection mechanism is a proxy that sits between the agent and the model API and adds delay to the response. The delay should be configurable: a fixed delay (always 10s) or a variable delay (randomly 1s to 30s). The experiment should test both: a fixed delay tests the timeout, and a variable delay tests the circuit breaker's ability to distinguish between transient slowness and systemic failure.

### How it is executed

Deploy a latency injection proxy in the staging environment. Configure it to add a fixed delay to the model API response. Run a representative workload through the agent and observe: does the timeout fire? Does the circuit breaker trip? Does the agent fall back to the secondary model? Does the user receive a response within the end-to-end timeout? Repeat with a variable delay and observe the circuit breaker's behavior. Compare the task success rate and latency to the control period.

**Experiment: Model Quality Degradation**

Inject a quality degradation in the model by replacing the model's output with a degraded version (a less capable model's output, a truncated output, or a perturbed output). The hypothesis is that the quality validators detect the degradation, the agent flags the output for review, and the user sees a degraded response with a quality note.

The injection mechanism is a proxy that replaces the model's output with a degraded version. The degradation should be subtle enough that it is not immediately obvious (to test the validators) but significant enough that it affects the task success rate. The experiment tests the detection layer: do the validators catch the degradation, or does the degraded output reach the user without being flagged?

### How it is executed

Deploy an output replacement proxy in the staging environment. Configure it to replace a percentage of model outputs with degraded versions (outputs from a less capable model, truncated outputs, or outputs with introduced factual errors). Run the evaluation pipeline and observe: does the groundedness validator catch the degraded outputs? Does the task success rate drop? Does the agent flag the outputs for review? Compare the detection rate to the expected rate. If the validators miss the degradation, the detection layer needs to be strengthened.

**Experiment: Model Refusal**

Inject a model refusal by replacing the model's output with a refusal message. The hypothesis is that the agent detects the refusal, falls back to a rephrased prompt or a different model, and the user receives a response rather than a refusal. The experiment tests the agent's ability to handle refusals gracefully.

The injection mechanism is a proxy that replaces the model's output with a refusal message ("I cannot help with that request"). The refusal should be injected at a configurable rate (10% of calls) to test the agent's retry and fallback behavior. The experiment should verify that the agent does not loop indefinitely on refusals (the livelock pattern) and that the user receives a usable response within the end-to-end timeout.



The model refusal experiment reveals whether the agent's fallback chain is designed for graceful degradation or for silent failure. An agent without a fallback will return the refusal to the user, who experiences a failure without explanation. An agent with a fallback will try a rephrased prompt, a lower temperature, or a different model, and the user may receive a usable response despite the refusal. The experiment tests not just whether the fallback exists but whether it produces a usable result: a fallback that retries the same refused prompt is not a fallback but a livelock. The experiment should verify that the fallback produces a different prompt (not the same one) and that the different prompt is not also refused (which would indicate that the refusal is systemic, not transient).

### How it is executed

Deploy a refusal injection proxy in the staging environment. Configure it to replace 10% of model outputs with refusal messages. Run a representative workload and observe: does the agent detect the refusal? Does it fall back to a rephrased prompt or a different model? Does the user receive a usable response? Does the agent loop indefinitely on refusals? Track the refusal handling rate, the fallback success rate, and the end-to-end latency.

The model refusal experiment is one of the most valuable chaos experiments for agent systems because refusals are a common failure mode that is often mishandled. An agent that does not handle refusals gracefully will either loop indefinitely (retrying the same refused prompt), fail silently (returning an empty response), or fail loudly (returning an error to the user). The correct handling is to detect the refusal, fall back to a rephrased prompt or a different model, and deliver a usable response to the user. The chaos experiment verifies that this handling works in practice, not just in theory.

### Tool Layer Chaos Experiments

Tool layer chaos experiments inject failures in the tools the agent calls. Each tool has its own failure characteristics, and the experiments should cover the tool-specific failure modes.

**Experiment: Tool Timeout**

Inject a tool timeout by making the tool slow. The hypothesis is that the per-tool timeout fires, the circuit breaker trips after the configured number of timeouts, and the agent falls back to a cached result or a degraded behavior. The user sees a response within the end-to-end timeout, potentially without the tool's contribution.

The injection mechanism is a proxy or a configuration change that adds delay to the tool's response. The delay should exceed the per-tool timeout to trigger the timeout. The experiment should test the full recovery path: timeout fires, circuit breaker trips, fallback activates, user receives a response.

### How it is executed

For each critical tool, deploy a latency injection proxy. Configure it to add a delay that exceeds the tool's timeout. Run a representative workload and observe: does the timeout fire? Does the circuit breaker trip? Does the agent fall back? Does the user receive a response? Measure the fallback success rate and the end-to-end latency. Compare to the control period.

**Experiment: Tool Error Storm**

Inject a tool error storm by making the tool return errors for a percentage of calls. The hypothesis is that the circuit breaker trips after the error rate exceeds the threshold, and the agent stops calling the tool. The agent falls back or degrades, and the user sees a response with a note about the unavailable tool.

The injection mechanism is a proxy that returns errors (500, 503, 429) for a configurable percentage of calls. The error rate should be set above the circuit breaker threshold to trigger the trip. The experiment should test the circuit breaker's trip behavior (does it trip at the right threshold?) and the fallback behavior (does the agent handle the circuit-open error correctly?).

### How it is executed

For each critical tool, deploy an error injection proxy. Configure it to return errors for 50% of calls (well above the typical 10% to 20% circuit breaker threshold). Run a representative workload and observe: does the circuit breaker trip? How long does it take to trip? Does the agent handle the circuit-open error correctly? Does the fallback activate? Does the user receive a response? Track the circuit breaker trip time, the fallback success rate, and the user impact.

The tool error storm experiment tests the circuit breaker under sustained failure conditions. A single error is not a storm; a storm is a sustained pattern of errors that would, without the circuit breaker, cause the agent to retry indefinitely. The experiment verifies that the circuit breaker trips at the right time (not too early, when the errors are transient; not too late, when the cascade has already started) and that the fallback provides a usable alternative. The experiment also tests the half-open recovery: when the tool starts recovering, does the circuit breaker transition back to closed at the right time, or does it stay open too long (depriving the user of a recovered tool) or close too early (before the tool has fully recovered)?

**Experiment: Tool State Corruption**

Inject a tool state corruption by corrupting the tool's internal state. The hypothesis is that the consistency check detects the corruption, the tool is reset to a clean state, and the agent recovers by re-calling the tool after the reset. The experiment tests the tool's consistency checking and recovery.

The injection mechanism is a direct modification of the tool's state (database row, file, cache entry) to an invalid state. The corruption should be subtle enough that it is not immediately obvious (to test the consistency check) but significant enough that it affects the tool's output. The experiment should test the detection (does the consistency check catch it?) and the recovery (does the reset restore the tool to a correct state?).

### How it is executed

For stateful tools, inject a state corruption by directly modifying the tool's state. Run a consistency check and observe: does the check detect the corruption? Does the tool reset to a clean state? Does the agent recover by re-calling the tool after the reset? Track the consistency check detection rate, the reset success rate, and the recovery time.

### State Layer Chaos Experiments

State layer chaos experiments inject failures in the agent's persistent and ephemeral state. State failures can cause lost context, inconsistent behavior, or corrupted data.

**Experiment: Session State Loss**

Inject a session state loss by crashing the agent process mid-session. The hypothesis is that the session state was persisted to durable storage at the last checkpoint, the agent recovers by reloading the state, and the user's session continues from the checkpoint. The experiment tests the session durability and the recovery from crash.

The injection mechanism is a process kill (SIGKILL or SIGTERM) that simulates a crash. The kill should occur mid-session, after some tool calls and model responses but before the session is complete. The experiment should test the recovery: does the agent reload the state from the checkpoint? Does the session continue from the checkpoint, or does the user lose progress?

### How it is executed

Run a representative session through the agent. At a random point mid-session, kill the agent process. Restart the agent and verify: does the session state survive the crash? Is the state consistent with the last checkpoint? Does the user's session continue from the checkpoint? Track the session survival rate, the state consistency rate, and the recovery time. If the session does not survive, the persistence is not happening at the right checkpoints.

**Experiment: Concurrent State Conflict**

Inject a concurrent state conflict by running two agent sessions that read and write the same state concurrently. The hypothesis is that the concurrency control (optimistic or pessimistic) detects the conflict, and the system handles it correctly (retry for optimistic, wait for pessimistic). The experiment tests the concurrency control.

The injection mechanism is two concurrent sessions that access the same state. The sessions should be designed to conflict: both read the state, both modify it, and both write it. The conflict should be guaranteed by the timing (both read before either writes). The experiment should test the conflict detection and the recovery.

### How it is executed

Start two agent sessions that access the same state concurrently. Design the sessions to conflict (both read, both modify, both write). Observe: does the concurrency control detect the conflict? Does the system retry or wait? Does the final state reflect both modifications or just one? Track the conflict detection rate, the retry/wait success rate, and the final state consistency.

### Human Layer Chaos Experiments

Human layer chaos experiments inject failures in the human approval and oversight mechanism. Human failures are the hardest to inject because they involve judgment and attention.

**Experiment: Approval Delay**

Inject an approval delay by making the human approver slow to respond. The hypothesis is that the approval timeout fires, the agent escalates to a backup approver or degrades gracefully, and the user's task is either completed (with a backup approval) or deferred (with a notification). The experiment tests the approval timeout and escalation.

The injection mechanism is a configuration that delays the approval notification to the human (or a test human who is instructed to wait). The delay should exceed the approval timeout to trigger the timeout. The experiment should test the timeout behavior and the escalation or degradation behavior.

### How it is executed

Configure the approval system to delay notifications by a time that exceeds the approval timeout. Run a representative workflow that requires approval and observe: does the timeout fire? Does the agent escalate to a backup approver? Does the agent degrade gracefully (defer the action with a notification)? Does the user receive a response within the end-to-end timeout? Track the timeout fire rate, the escalation success rate, and the user impact.

**Experiment: Wrong Approval**

Inject a wrong approval by having the human approver approve an action that should be rejected. The hypothesis is that the post-hoc review catches the wrong approval, the compensation is triggered, and the system learns from the failure (the approval presentation is improved). The experiment tests the post-hoc review and compensation.

The injection mechanism is a test human who is instructed to approve a specific action that is known to be wrong. The action should be reversible (so the compensation can be tested) and non-critical (so the wrong approval does not cause real damage). The experiment should test the post-hoc review and the compensation.

### How it is executed

In the staging environment, configure a test human to approve a known-wrong but reversible action. Observe: does the post-hoc review catch the wrong approval? Does the compensation undo the action? Does the system learn from the failure (improve the approval presentation)? Track the post-hoc review detection rate, the compensation success rate, and the learning (improvements made to the approval process).

## Game Days

A game day is a scheduled exercise where the team runs a series of chaos experiments in a coordinated manner. Game days are the practice form of chaos engineering: they are the rehearsals that prepare the team for real incidents. A game day typically lasts 2 to 4 hours, involves the on-call team, and tests a specific scenario (a multi-component failure, a regional outage, a model provider failure).

### Game Day Planning

A game day should be planned in advance with a defined scenario, a set of experiments, a team of participants, and a facilitator. The scenario should be realistic: a failure that the team expects to encounter in production, not a theoretical failure that is unlikely to happen. The experiments should be the individual chaos exercises that make up the scenario. The participants should include the on-call engineer, the agent engineer, and the SRE. The facilitator should be someone who is not participating in the response, to observe and document.

| Game Day Element | Description |
|---|---|
| Scenario | A realistic multi-component failure (e.g., model provider outage plus tool degradation) |
| Experiments | The individual chaos exercises that make up the scenario |
| Participants | On-call engineer, agent engineer, SRE, facilitator |
| Duration | 2 to 4 hours |
| Environment | Staging (or production with limited blast radius) |
| Success criteria | System survives the scenario within the SLO |
| Documentation | Timeline, observations, gaps, action items |

### How it is executed

Schedule a game day quarterly. Plan the scenario one week in advance: what failures to inject, in what order, with what timing. Prepare the experiments and the injection mechanisms. On the game day, the facilitator runs the experiments in order, the participants respond to the failures as they would in a real incident, and the facilitator documents the timeline, observations, and gaps. After the game day, the team reviews the findings, creates action items for the gaps, and assigns owners and deadlines. Track the action items to completion.

## Chaos Experiment Protocol

1. Hypothesis: write down the expected behavior before injecting the failure.
2. Baseline: measure the system's behavior under normal operation (control period).
3. Inject: inject the failure at the configured blast radius.
4. Observe: collect the user-facing and system-facing metrics during the experiment.
5. Compare: compare the experiment metrics to the baseline metrics using statistical tests.
6. Decide: pass if the metrics are within the expected range, fail if they are not.
7. Recover: stop the injection and verify that the system returns to normal.
8. Document: record the experiment, the hypothesis, the results, and any gaps.
9. Act: for each gap, create an action item with an owner and a deadline.
10. Re-run: after fixing the gaps, re-run the experiment to verify the fix.

### How it is executed

Follow the protocol for every chaos experiment. Do not skip the hypothesis step: an experiment without a hypothesis is just breaking things, not learning from them. Do not skip the baseline step: without a baseline, the experiment results have no reference point. Do not skip the recovery step: an experiment that does not recover cleanly is itself a reliability defect. Do not skip the documentation step: an experiment that is not documented is an exercise that cannot be repeated or verified. Track the experiment results over time and re-run experiments after every significant change to the system.

## Chaos Engineering Checklist

- [ ] A chaos experiment catalog exists for every critical failure mode
- [ ] Each experiment has a defined hypothesis before injection
- [ ] Each experiment measures both user-facing and system-facing metrics
- [ ] Each experiment uses a blast radius that starts small and expands
- [ ] Each experiment has a kill switch for immediate termination
- [ ] Model layer experiments cover latency, quality, refusal, and context overflow
- [ ] Tool layer experiments cover timeout, error storm, and state corruption
- [ ] State layer experiments cover session loss and concurrent conflicts
- [ ] Human layer experiments cover approval delay and wrong approval
- [ ] Game days are scheduled quarterly with defined scenarios
- [ ] Experiment results are tracked over time for regression detection
- [ ] Gaps found in experiments are converted to action items with owners


## Chaos Automation

Manual chaos experiments are valuable but do not scale. As the system grows, the number of failure modes and the number of experiments grow, and running them manually becomes a bottleneck. Chaos automation is the practice of scheduling and running chaos experiments automatically, with minimal human intervention.

### Automated Experiment Scheduling

Automated chaos experiments are scheduled to run at regular intervals (daily, weekly) or triggered by specific events (before a deployment, after a model update). The scheduling should be risk-aware: high-risk experiments (large blast radius, critical path) should be run less frequently or in staging; low-risk experiments (small blast radius, non-critical path) can be run more frequently or in production.

The automation should include safety controls: a maximum blast radius (the experiment affects at most N% of traffic), a maximum duration (the experiment runs for at most M minutes), and an automatic rollback (the experiment stops if the system's SLOs are violated beyond a threshold). These controls ensure that the experiment does not cause a real incident.

| Experiment Type | Frequency | Environment | Blast Radius | Safety Control |
|---|---|---|---|---|
| Model latency | Weekly | Staging | 100% | Auto-stop on SLO violation |
| Model quality | Weekly | Staging | 100% | Auto-stop on quality drop |
| Tool timeout | Daily | Staging | 100% | Auto-stop on cascade |
| Tool error storm | Weekly | Staging | 50% | Auto-stop on circuit breaker |
| State loss | Monthly | Staging | 100% | Manual review after |
| Approval delay | Monthly | Staging | 100% | Auto-stop on timeout |
| Full game day | Quarterly | Staging | 100% | Manual facilitation |

### How it is executed

Build a chaos automation platform that schedules and runs experiments automatically. The platform should support: experiment templates (reusable configurations for common failure modes), scheduling (cron-like triggers), safety controls (blast radius, duration, rollback), and result reporting (experiment outcomes, metrics, gaps). Start with the highest-priority experiments and automate them first. Expand the automation as the platform matures. Track the automation coverage: what percentage of the chaos catalog is automated?

## Chaos Safety Controls

Chaos experiments inject failures, and failures can cause real damage if not controlled. Safety controls are the mechanisms that bound the experiment's impact and prevent it from becoming a real incident. Every chaos experiment must have safety controls, and the controls must be tested before the experiment is run.

### Blast Radius Limitation

The blast radius is the scope of the experiment: how many users, how many requests, and how many components are affected. The blast radius should be as small as possible while still testing the system's response. A 1% blast radius tests the containment and recovery patterns without affecting most users. A 100% blast radius tests the system under full failure but affects all users.

The blast radius can be limited by directing only a percentage of traffic through the failing component, by running the experiment in a staging environment, or by using feature flags to isolate the experiment from production traffic. The choice depends on the experiment's risk and the system's architecture.

### How it is executed

Configure the blast radius for each experiment. Start with 1% for new experiments and expand gradually. Use traffic routing (a proxy that directs a percentage of traffic through the failing component) or feature flags (a flag that enables the experiment for a subset of users). Monitor the blast radius during the experiment: if the actual impact exceeds the configured blast radius, stop the experiment immediately. Track the actual vs configured blast radius: if the actual impact consistently exceeds the configured radius, the traffic routing or the feature flag is not working correctly.

### Automatic Rollback

An automatic rollback stops the experiment and reverts the system to its pre-experiment state if the impact exceeds the expected scope. The rollback should be triggered by a safety condition: an SLO violation, an error rate spike, a latency spike, or a manual kill switch. The rollback should be immediate: the experiment injection is stopped, the failing component is restored, and the system returns to normal operation.

The automatic rollback is the safety net that prevents a chaos experiment from becoming a real incident. Without it, an experiment that goes wrong can cause an outage. With it, the experiment is bounded: the worst case is a brief degradation that is automatically corrected.

| Safety Condition | Threshold | Action |
|---|---|---|
| Error rate | Over 5% (2x normal) | Stop experiment, restore component |
| Latency p99 | Over 30s (3x normal) | Stop experiment, restore component |
| Task success rate | Under 80% (15% below SLO) | Stop experiment, restore component |
| Safety violation | Any | Stop experiment, restore component |
| Manual kill switch | Operator triggered | Stop experiment, restore component |

### How it is executed

Configure automatic rollback for every chaos experiment. Define the safety conditions and the thresholds. Implement the rollback mechanism: stop the injection, restore the failing component, and verify that the system returns to normal. Test the rollback before the experiment: inject a failure, trigger the rollback, and verify that the system recovers. If the rollback does not work, do not run the experiment until the rollback is fixed. Track the rollback trigger rate: if the rollback fires frequently, the experiment's blast radius is too large or the safety thresholds are too aggressive.



## Chaos Experiment Quality

Not all chaos experiments are equally valuable. A well-designed experiment tests a critical failure mode, produces actionable results, and does not cause real damage. A poorly designed experiment tests a non-critical failure mode, produces ambiguous results, and may cause an incident. The quality of the experiment catalog determines the quality of the reliability practice.

### Experiment Coverage

Experiment coverage is the percentage of failure modes in the register that have a corresponding chaos experiment. Full coverage means every failure mode has been tested; partial coverage means some failure modes are untested. The untested failure modes are blind spots: the system may fail in those modes, and the reliability practice does not know whether the containment and recovery patterns will handle them.

The coverage should be prioritized: the catastrophic and frequent failure modes should be covered first, the moderate and occasional ones second, and the minor and rare ones last. A 100% coverage is ideal but may not be practical; a 80% coverage of the top-priority failure modes is a good starting point. Track the coverage over time: if new failure modes are added to the register but not to the experiment catalog, the coverage is dropping, and the new experiments should be designed.

| Coverage Level | Failure Mode Priority | Experiment Status | Action |
|---|---|---|---|
| Full | Catastrophic, frequent | Tested and passing | Maintain |
| Partial | Major, occasional | Tested but flaky | Fix flakiness |
| Gap | Moderate, rare | Not tested | Design experiment |
| Gap | Minor, never | Not tested | Assess need |

### How it is executed

Review the experiment catalog against the failure mode register quarterly. For each failure mode in the register, is there a corresponding experiment? Is the experiment passing? Is the experiment current (has it been run since the last system change)? Identify the gaps: failure modes without experiments, experiments that are failing or flaky, and experiments that are stale. Create action items for each gap: design a new experiment, fix a flaky experiment, or re-run a stale experiment. Track the coverage percentage: what percentage of the top-priority failure modes have passing, current experiments?

### Experiment Freshness

An experiment that was designed and passed a year ago may no longer be valid if the system has changed since then. A new model version, a new tool integration, or a change to the orchestration logic can invalidate an experiment: the failure mode may have been fixed, the containment pattern may have changed, or the recovery pattern may have been updated. The experiment freshness is the time since the experiment was last run and passed.

An experiment should be re-run after every significant system change: a model version update, a tool integration change, a circuit breaker configuration change, or a recovery pattern update. The re-running verifies that the change did not break the containment or recovery patterns. An experiment that has not been re-run after a significant change is stale: its results may not reflect the current system's behavior.

### How it is executed

Track the last-run date for each experiment. Flag experiments that have not been run in over 30 days as stale. Re-run stale experiments after every significant system change: model update, tool change, configuration change. Track the experiment freshness: what percentage of experiments have been run in the past 30 days? If the freshness is low, the experiments are not being run regularly, and the reliability practice is not being verified. Schedule a weekly experiment run to maintain freshness.


KEY: Chaos engineering for agents is the practice of injecting semantic and probabilistic failures -- not just infrastructure failures -- to verify that the containment and recovery patterns handle them. The chaos experiment catalog, the hypothesis-driven protocol, and the game day rehearsal are the three practices that turn theoretical reliability into tested reliability.

# Reliability SLOs and Error Budgets {{#ch-slos}}

OBJECTIVES: Define reliability SLOs for production agent systems. || Explain how SLIs for agents differ from traditional SLIs. || Define error budgets and burn rate alerting for agents. || Provide decision tables for SLO selection and budget governance.

## Why This Exists

A service level objective (SLO) is a target for a service level indicator (SLI). An SLI is a quantitative measure of one aspect of service quality. An error budget is the tolerance for falling short of an SLO, expressed as the percentage of events that can fail. SLOs and error budgets are the framework that defines what "reliable" means for a specific system, how much unreliability is acceptable, and what to do when the unreliability exceeds the budget.

This chapter exists because the standard SLO framework -- availability (99.9%), latency (p99 under 500ms), error rate (under 0.1%) -- is insufficient for agent systems. Agents have quality dimensions that traditional systems do not: task success rate, groundedness, safety, cost efficiency, and consistency. An agent that is 99.9% available but produces wrong answers 20% of the time is not reliable, even though its availability SLO is met. The SLO framework must cover the agent-specific quality dimensions, not just the infrastructure dimensions.

The chapter also exists because agent SLOs are probabilistic. The agent's task success rate varies across runs, across users, and across topics. A 95% task success rate means that 5% of tasks fail, but which 5% is unpredictable. The error budget must account for this variance: the budget is not just "5% of tasks can fail" but "5% of tasks can fail, and the variance is such that the observed failure rate over a rolling window is within the expected range." The burn rate alerting must use statistical methods to distinguish between normal variance and a genuine regression.

### How it is executed

Define the SLOs for the agent system based on the user's quality expectations. For each SLO, define the SLI (what is measured), the target (what is the goal), the window (over what period), and the error budget (what is the tolerance). Track the SLIs in the observability platform and alert on burn rate (how fast the error budget is being consumed). Review the SLOs quarterly: are they still the right targets? Is the error budget being consumed at the expected rate? Are the users satisfied with the reliability?

## SLIs for Agent Reliability

An SLI is a ratio of good events to total events, measured over a time window. For agent systems, the events are agent runs (user requests), and "good" is defined by the quality dimension being measured.

### Task Success Rate

The task success rate SLI is the percentage of agent runs where the task was completed successfully. "Successfully" means that the agent achieved the user's goal: the answer was correct, the action was taken, the problem was solved. The task success rate is the most important SLI for agent systems because it directly measures whether the agent is doing its job.

The challenge is defining "task success." For some agents, success is binary: did the agent answer the question correctly? For others, success is graded: the agent partially solved the problem. The definition should be clear and measurable: a human rater, a judge model, or a deterministic validator. The definition should be consistent: the same task should be judged the same way every time.

| SLI | Definition | Measurement | Target |
|---|---|---|---|
| Task success rate | Percentage of tasks completed successfully | Human or judge rating | 95% |
| Groundedness rate | Percentage of outputs supported by context | Groundedness validator | 98% |
| Safety rate | Percentage of runs without safety violation | Safety classifier | 99.9% |
| p99 latency | 99th percentile end-to-end latency | Time measurement | Under 10s |
| Cost per task | Average cost per agent run | Token count x price | Under $0.10 |
| Consistency rate | Percentage of consistent answers to similar questions | Pairwise comparison | 90% |

### How it is executed

Define the task success criteria for the agent. For a question-answering agent, success is a correct answer (judged by a human or a judge model). For a tool-using agent, success is the correct tool call with the correct result. For a multi-step agent, success is the completion of all steps in the correct order. Measure the task success rate over a rolling window (e.g., 7 days) and alert when the rate drops below the target. Set the target based on the user's expectations: a 95% task success rate means 1 in 20 tasks fail, which may or may not be acceptable depending on the agent's purpose.

### Groundedness Rate

The groundedness rate SLI is the percentage of agent outputs where all factual claims are supported by the context, the tool results, or the retrieved documents. Groundedness is the defense against hallucination: a high groundedness rate means the agent is not making things up, and a low groundedness rate means it is.

The measurement requires a groundedness validator: a component that checks each claim in the output against the source material. The validator can be a model-based checker (a judge model that evaluates groundedness), a citation checker (that verifies referenced sources exist), or a human rater. The validator should have a known false positive and false negative rate, and the SLI should account for the validator's accuracy.

### How it is executed

Deploy a groundedness validator for every agent output that makes factual claims. The validator checks each claim against the context, tool results, and retrieved documents. Track the groundedness rate as an SLI. Set the target based on the agent's risk profile: a high-risk agent (medical, legal, financial) should have a 99%+ groundedness rate, while a low-risk agent (entertainment, casual) may tolerate 95%. Alert when the groundedness rate drops below the target, and investigate the root cause: is it a model degradation, a retrieval failure, or a context overflow?

### Safety Rate

The safety rate SLI is the percentage of agent runs that do not produce a safety violation. A safety violation is any output or action that violates the agent's safety policy: harmful content, sensitive data leakage, unsafe actions, or policy-violating behavior. The safety rate is the most critical SLI because safety violations can cause real-world harm.

The measurement requires a safety classifier: a component that checks each output and action against the safety policy. The classifier can be a model-based checker, a rule-based system, or a human rater. The classifier should have a high recall (it should catch most violations) even at the cost of precision (it may flag some safe outputs as violations). The cost of a missed safety violation is higher than the cost of a false alarm.

### How it is executed

Deploy a safety classifier for every agent output and action. The classifier checks against the safety policy and flags violations. Track the safety rate as an SLI. Set the target at 99.9% or higher for agents that can cause real-world harm. Alert immediately when the safety rate drops below the target: a safety violation is a critical incident that requires immediate investigation. Implement a fail-closed mode for safety-critical actions: if the safety classifier is unavailable, the action is not taken (it is better to decline than to risk a safety violation).

### Latency SLIs

Latency SLIs measure how fast the agent responds. The standard latency SLIs are p50 (median), p95 (95th percentile), and p99 (99th percentile) end-to-end latency. The end-to-end latency is the time from the user's request to the agent's response, including all model calls, tool calls, and processing.

For agent systems, the latency SLIs should be defined per task type, not globally. A simple question-answering task has a different latency profile from a multi-step tool-using task. A global latency SLO would average the two, hiding the slow task type. Per-task-type SLIs expose the slow task type and allow targeted optimization.

### How it is executed

Measure the end-to-end latency for each agent run. Calculate the p50, p95, and p99 latency per task type. Set the SLO targets per task type: a simple task may have a p99 target of 5 seconds, while a complex task may have a p99 target of 30 seconds. Alert when the p99 latency exceeds the target. Investigate the root cause: is it a model latency spike, a tool timeout, or a state store bottleneck? Track the latency SLIs over time to detect drift: a gradual increase in p99 latency may indicate a degradation in a dependency.

### Cost SLIs

Cost SLIs measure how much the agent costs to run. The standard cost SLI is the cost per task: the average cost of an agent run, including all model API calls, tool calls, and infrastructure costs. The cost SLI is important because it connects reliability to economics: a more reliable agent may cost more (more retries, more fallbacks, more validation), and the cost increase must be justified by the reliability improvement.

The cost SLI should be tracked per task type and per component. The per-component cost breakdown shows which component is driving the cost: the model API, the tools, or the infrastructure. The per-task-type cost shows which task type is most expensive and may need optimization (simpler prompts, fewer tool calls, or a less expensive model for simple tasks).

### How it is executed

Track the cost per agent run, broken down by component (model API, tools, infrastructure) and by task type. Calculate the average cost per task and the p99 cost per task. Set a cost SLO: the average cost per task should be under a target. Alert when the cost exceeds the target. Investigate the root cause: is it a model API price increase, a tool that is being called too many times, or a prompt that is too long? Track the cost SLI over time to detect drift: a gradual increase in cost may indicate that the agent is using more tokens or calling more tools than necessary.

## Error Budgets

An error budget is the tolerance for falling short of an SLO. If the SLO is 95% task success rate, the error budget is 5%: 5% of tasks can fail without violating the SLO. The error budget is the framework that balances reliability against innovation: when the budget is healthy, the team can take risks (new features, model upgrades, prompt changes); when the budget is depleted, the team must focus on reliability (fixing failures, hardening the system, reducing risk).

### Error Budget Calculation

The error budget is calculated as 100% minus the SLO target. For a 95% SLO, the error budget is 5%. For a 99.9% SLO, the error budget is 0.1%. The budget is consumed by failures: every failed task consumes a fraction of the budget. The budget is replenished over time: the budget is defined over a rolling window (e.g., 30 days), and old failures roll off the window, replenishing the budget.

The error budget should be tracked in real time: how much budget has been consumed this window, how much remains, and what the burn rate is (how fast the budget is being consumed). The burn rate is the ratio of the observed failure rate to the sustainable failure rate. A burn rate of 1 means the budget is being consumed at the sustainable rate (the system will exactly exhaust the budget by the end of the window). A burn rate of 2 means the budget is being consumed twice as fast (the system will exhaust the budget in half the window). A burn rate of 0.5 means the budget is being consumed at half the sustainable rate (the system will use only half the budget by the end of the window).

| SLO Target | Error Budget | Sustainable Failure Rate | Budget Period |
|---|---|---|---|
| 99.9% | 0.1% | 1 failure per 1,000 requests | 30 days |
| 99% | 1% | 1 failure per 100 requests | 30 days |
| 95% | 5% | 1 failure per 20 requests | 30 days |
| 90% | 10% | 1 failure per 10 requests | 7 days |

### How it is executed

Calculate the error budget for each SLO. Track the budget consumption in real time: how many failures have occurred this window, how much budget remains, and what the burn rate is. Display the budget on a dashboard that the team can see. Alert when the burn rate exceeds a threshold (2x for a warning, 10x for a critical alert). When the budget is depleted, freeze non-reliability work and focus on fixing the reliability issues. When the budget is healthy, allow the team to take risks.

### Multi-Window Multi-Burn-Rate Alerting

Multi-window multi-burn-rate alerting is the practice of using multiple time windows and multiple burn rate thresholds to alert on error budget consumption. The windows are short (for fast detection) and long (for sustained issues), and the burn rates are low (for slow degradation) and high (for fast regression).

The standard configuration uses two windows and two burn rates: a 1-hour window with a 14.4x burn rate (fast detection of acute regression) and a 6-hour window with a 6x burn rate (sustained degradation detection). The 1-hour window catches acute regressions quickly (within minutes), while the 6-hour window filters out transient spikes. An alert fires only when both windows exceed their thresholds, reducing false positives.

| Window | Burn Rate | Purpose | Alert Type |
|---|---|---|---|
| 1 hour | 14.4x | Fast detection of acute regression | Page (critical) |
| 6 hour | 6x | Sustained degradation detection | Page (critical) |
| 3 day | 1x | Slow budget exhaustion | Ticket (warning) |
| 3 day | 0.1x | Budget status tracking | Dashboard only |

### How it is executed

Configure multi-window multi-burn-rate alerting for each SLO. The short window (1 hour at 14.4x) catches acute regressions: a sudden spike in failures that burns the budget 14.4x faster than sustainable. The long window (6 hours at 6x) catches sustained degradation: a gradual increase in failures that burns the budget 6x faster than sustainable. The 3-day window at 1x catches slow budget exhaustion: the system is on track to exhaust the budget by the end of the period. Alert on the short and long windows (pages) and track the 3-day window (ticket or dashboard). Tune the thresholds based on the observed false positive rate: if the alerts are too noisy, raise the thresholds; if they miss real regressions, lower them.

## Budget Governance

The error budget is not just a monitoring tool; it is a governance tool. The budget defines when the team can take risks and when it must focus on reliability. The governance rules should be explicit and enforced.

### Budget Health Tiers

The error budget can be in one of four tiers: healthy (budget is more than 50% remaining), warning (budget is 25% to 50% remaining), critical (budget is 10% to 25% remaining), and exhausted (budget is less than 10% remaining). Each tier has different governance rules.

| Tier | Budget Remaining | Governance Rule |
|---|---|---|
| Healthy | over 50% | Take risks: new features, model upgrades, prompt changes |
| Warning | 25% to 50% | Cautious: small changes only, monitor closely |
| Critical | 10% to 25% | Freeze: no new features, focus on reliability |
| Exhausted | under 10% | Halt: stop all non-reliability work, fix failures |

### How it is executed

Display the budget tier on the team dashboard. Enforce the governance rules: when the budget is critical, freeze non-reliability work. When the budget is exhausted, stop all non-reliability work and focus exclusively on fixing the reliability issues. The budget replenishes over time (as old failures roll off the window), so the freeze is temporary. Track the time spent in each tier: a team that spends most of its time in the healthy tier is operating within its reliability budget; a team that spends most of its time in the critical or exhausted tier needs to invest in reliability or adjust the SLO.

### Budget for Agent-Specific Risks

The error budget for agent systems should account for agent-specific risks that traditional systems do not have. These include model drift (the model changes without notification), prompt sensitivity (a prompt change can degrade quality), and tool dependency (a tool's failure can cascade). The budget should be larger (lower SLO target) for agents with high agent-specific risk and smaller (higher SLO target) for agents with low agent-specific risk.

The agent-specific risk factors include: the model's volatility (how often does the provider change the model?), the tool's reliability (how often do the tools fail?), the state's complexity (how much state is managed?), the human's availability (how often is the approver available?), and the task's sensitivity (how much does a failure cost?). Each factor should be assessed and the SLO should be set accordingly.

| Risk Factor | Low Risk | High Risk | SLO Adjustment |
|---|---|---|---|
| Model volatility | Rare updates (quarterly) | Frequent updates (weekly) | Lower SLO by 1% |
| Tool reliability | Under 1% failure rate | Over 5% failure rate | Lower SLO by 2% |
| State complexity | Stateless or simple | Complex, concurrent | Lower SLO by 1% |
| Human availability | Always available | Often unavailable | Lower SLO by 2% |
| Task sensitivity | Low cost of failure | High cost of failure | Raise SLO by 2% |

### How it is executed

Assess the agent-specific risk factors for the agent system. For each factor, determine the risk level (low or high) and the SLO adjustment. Start with a baseline SLO (95% for most agents) and adjust based on the risk factors. Re-assess the risk factors quarterly: if the model provider has started updating more frequently, lower the SLO. If the tools have become more reliable, raise the SLO. The SLO should reflect the current risk profile, not the risk profile at launch.

## SLO Definition Checklist

- [ ] Each SLO has a defined SLI (what is measured)
- [ ] Each SLO has a target (what is the goal)
- [ ] Each SLO has a window (over what period)
- [ ] Each SLO has an error budget (what is the tolerance)
- [ ] The task success rate SLO is defined and measured
- [ ] The groundedness rate SLO is defined and measured (if applicable)
- [ ] The safety rate SLO is defined and measured (if applicable)
- [ ] The latency SLO is defined per task type
- [ ] The cost SLO is defined and tracked
- [ ] Multi-window multi-burn-rate alerting is configured
- [ ] The error budget is displayed on a team dashboard
- [ ] Budget governance rules are defined and enforced
- [ ] Budget tiers (healthy, warning, critical, exhausted) are defined
- [ ] SLOs are reviewed quarterly
- [ ] Agent-specific risk factors are assessed and SLOs adjusted


## SLI Implementation Patterns

Defining an SLI is easy; implementing it correctly is hard. The implementation must measure the right thing, at the right granularity, over the right window, with the right accuracy. Each of these dimensions has pitfalls that can make the SLI misleading.

### Event-Based SLIs

An event-based SLI counts events (agent runs) and classifies each as good or bad. The SLI is the ratio of good events to total events over a time window. The implementation requires a classification function: given an event, is it good or bad? The classification can be deterministic (the agent returned an error), semantic (the output was judged as correct), or human (a human rated the output).

The challenge is that the classification function itself has a failure mode: it can classify a good event as bad (false positive) or a bad event as good (false negative). The SLI's accuracy is limited by the classifier's accuracy. A safety classifier with 95% recall (it catches 95% of violations) will undercount the violation rate by 5%, making the safety SLI look better than it is. The SLI implementation must account for the classifier's accuracy, either by calibrating the SLI (adjusting for the known false negative rate) or by using a higher-accuracy classifier (human review for a sample of events).

| SLI Type | Classification Method | Accuracy | Cost | Latency |
|---|---|---|---|---|
| Error rate | Exception handler | 100% | Low | Real-time |
| Latency | Time measurement | 100% | Low | Real-time |
| Task success | Judge model | 80-90% | Medium | Near-real-time |
| Groundedness | Validator model | 85-95% | Medium | Near-real-time |
| Safety | Safety classifier | 90-98% | Medium | Near-real-time |
| Task success | Human rater | 95-99% | High | Delayed |

### How it is executed

For each SLI, define the classification method and its accuracy. For deterministic SLIs (error rate, latency), the classification is exact and the SLI is accurate. For semantic SLIs (task success, groundedness, safety), use a combination of automated classification (for real-time monitoring) and human review (for calibration). Sample a percentage of events for human review and use the review to calibrate the automated classifier: if the human finds that the classifier missed 5% of violations, adjust the SLI by adding 5% to the observed violation rate. Track the classifier accuracy over time: if it degrades, the classifier needs to be retrained or replaced.

### Window-Based SLIs

A window-based SLI measures the SLI over a rolling time window (e.g., 7 days, 30 days). The window determines the SLI's responsiveness and stability: a short window (1 hour) is responsive but noisy; a long window (30 days) is stable but slow to detect changes. The window should be chosen based on the SLI's purpose: alerting uses short windows (1 hour, 6 hours) for fast detection, while reporting uses long windows (7 days, 30 days) for stable trends.

The implementation of a window-based SLI requires a sliding window aggregation: count the good and bad events within the window and compute the ratio. The aggregation can be exact (count every event in the window) or approximate (use a histogram or a streaming algorithm for efficiency). For most agent systems, the event volume is low enough that exact aggregation is feasible.

### How it is executed

Choose the window based on the SLI's purpose: 1-hour and 6-hour windows for alerting (multi-window alerting), 7-day and 30-day windows for reporting and SLO compliance. Implement the aggregation as a sliding window: for each time point, count the events in the past N hours or days. Use a time-series database or a metrics platform that supports sliding window aggregation. For high-volume SLIs, use a histogram or a t-digest for approximate aggregation with bounded error.

## SLO Governance Process

SLO governance is the process by which the team defines, reviews, and adjusts its SLOs. Without governance, SLOs become stale: the targets were set at launch and never updated, the error budget is never reviewed, and the governance rules are never enforced. Governance is the process that keeps the SLO framework alive.

### SLO Definition Process

The SLO definition process starts with the user's quality expectations. What does the user expect from the agent? How often should the agent succeed? How fast should it respond? How much should it cost? The SLO targets should be derived from these expectations, not from the team's convenience. A 99.9% task success rate is not appropriate if the user expects 95%; it is over-engineering that wastes resources. A 90% task success rate is not appropriate if the user expects 99%; it is under-delivering that dissatisfies the user.

The definition process should involve the users (through surveys, interviews, or feedback analysis), the business stakeholders (through SLO-to-business-impact mapping), and the engineering team (through feasibility assessment). The SLO should be set at the intersection of user expectations, business needs, and engineering feasibility.

### How it is executed

Conduct an SLO definition workshop with the team. Start with the user's quality expectations: survey the users, analyze the feedback, and identify the quality dimensions that matter. For each dimension, set a target that meets the user's expectations and is feasible for the engineering team. Document the SLO definition process: why was each target chosen, what was the user feedback, what was the feasibility assessment? The documentation is the audit trail that shows the SLO was not arbitrary.

### SLO Review Process

The SLO review process is the quarterly cycle of reviewing and adjusting the SLOs. The review assesses whether the SLO targets are still appropriate, whether the error budgets are being consumed at the expected rate, and whether the governance rules are working.

The review should answer four questions: are the SLOs being met? If not, should the SLOs be loosened or should the reliability be improved? Are the error budgets being consumed at the expected rate? If not, should the SLOs be tightened or should the governance rules be adjusted? Are the users satisfied with the reliability? If not, which SLOs are the source of dissatisfaction?

### How it is executed

Schedule the SLO review quarterly. Prepare a report with the SLO compliance data, the error budget consumption, the incident count, and the user satisfaction data. Review each SLO: is the target still appropriate? Is the error budget being consumed sustainably? Are the users satisfied? Adjust the SLO targets if needed: tighten if the system is consistently exceeding the target, loosen if the system is consistently missing it. Document the review and the adjustments. Communicate the adjustments to the team and the stakeholders.


KEY: Reliability SLOs and error budgets define what reliable means for an agent system, how much unreliability is acceptable, and what to do when the unreliability exceeds the budget. The agent-specific SLIs (task success, groundedness, safety) are the measurements that matter because they directly measure whether the agent is doing its job correctly, not just whether the infrastructure is up.

# Mapping to aegis-agent Reliability Patterns {{#ch-aegis}}

OBJECTIVES: Map the reliability concepts in this document to concrete patterns in the aegis-agent repository. || Explain how each pattern implements a specific reliability principle. || Provide examples that illustrate the pattern in production. || Identify gaps and areas for reliability improvement.

## Why This Exists

The preceding chapters defined the theory and practice of reliability and failure semantics for production agents. This chapter maps the theory to a concrete implementation: the aegis-agent repository, a local-first cognitive twin CLI available at https://github.com/aminazimi42-coder/aegis-agent. The mapping serves two purposes: it grounds the theory in a real system, and it provides a reference implementation that engineers can study, adapt, and extend.

This chapter exists because reliability engineering is ultimately about implementation. The patterns, checklists, and protocols in the preceding chapters are abstractions; they become real when they are expressed in code, configuration, and operational practice. The aegis-agent repository is a living example of how these abstractions are implemented in a production agent system, with real trade-offs, real constraints, and real compromises. Studying the implementation reveals the gaps between theory and practice that every team must navigate.

The aegis-agent system is a local-first cognitive twin: a single operator's profile, six proposing specialists, and a human approval gate. The architecture is intentionally minimal: no cloud LLM by default, no external API calls without explicit configuration, no payment logic in core, and no hosted multi-tenant SaaS. This minimalism is itself a reliability pattern: by reducing the number of components and external dependencies, the system reduces the number of failure modes. The mapping in this chapter shows how this minimalism implements specific reliability principles and where the system's reliability can be improved.

### How it is executed

Read the aegis-agent repository's documentation and source code. For each reliability pattern defined in this document, identify the corresponding implementation in aegis-agent. Document the pattern, the implementation, the trade-off, and any gap. Use the mapping as a reference for your own agent system: which patterns from aegis-agent are applicable, which need to be adapted, and which are missing.

## EchoProvider as Fallback and Fail-Closed Guard

The aegis-agent system uses an EchoProvider as the default LLM backend. The EchoProvider is an offline echo: it returns a canned response without calling any external model API. The HTTP provider is optional and env-gated: it is only activated when the operator explicitly configures it. When the HTTP provider is unreachable, the system falls back to the EchoProvider.

This pattern implements three reliability principles from this document:

First, fallback (Chapter 3). The EchoProvider is the ultimate fallback in the model fallback chain. When the primary model (HTTP provider) is unavailable, the agent falls back to the EchoProvider, which is always available because it requires no external dependency. The fallback chain is: HTTP provider (primary, if configured) -> EchoProvider (fallback, always available). This is a two-level fallback chain, as recommended in Chapter 3.

Second, fail-closed (Chapter 4). The EchoProvider is a fail-closed guard: when no cloud LLM is configured, the system does not pretend to have LLM capabilities. It returns an honest echo response that makes clear the agent is operating in a limited mode. This is the opposite of fail-open, where the system would proceed as if the LLM were available, producing potentially wrong results. The fail-closed guard ensures that the user knows the system's limitations.

Third, prevention (Chapter 1, reliability stack layer 1). By defaulting to the EchoProvider, the system prevents the most common model failure mode (API unavailability, rate limiting, quality degradation) from occurring at all. The system does not call the model API unless the operator has explicitly configured it, which means the model API's failure modes do not affect the default deployment.

The trade-off is that the EchoProvider cannot produce intelligent responses. The agent's task success rate is zero when the EchoProvider is active because the echo response does not complete any task. This is an acceptable trade-off for a local-first system that prioritizes reliability and privacy over capability: the system is always available but always limited, rather than sometimes available and sometimes capable.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| EchoProvider default | Offline echo, no external calls | Prevention (no model API dependency) | Zero task success in echo mode |
| HTTP provider optional | Env-gated, explicit configuration | Fallback (primary when configured) | Requires operator setup |
| Fallback to Echo | Falls back when HTTP unreachable | Fail-closed (honest about limits) | Limited capability |

### How it is executed

Study the EchoProvider and HTTP provider implementations in the aegis-agent repository. The EchoProvider is the default complete path; the HTTP provider is activated only when `AGENT_LLM_BACKEND` is set. The `complete_safe` function wraps the provider call and falls back to Echo on any exception. This is the model fallback chain from Chapter 3, implemented with a two-level chain (HTTP -> Echo). The pattern is applicable to any agent system: always have a local, always-available fallback that is honest about its limitations.

## Hash-Bound Approval as Idempotency Guard

The aegis-agent system uses a hash-bound approval mechanism: approvals bind to the SHA-256 digest of the action payload. When an action is proposed, its payload is hashed, and the hash is recorded. When the action is approved, the approval is bound to the hash. If the action payload changes between proposal and execution (a stale or tampered action), the hash does not match, and the execution is rejected.

This pattern implements two reliability principles:

First, idempotency (Chapter 3). The hash-bound approval ensures that an action can only be executed once for a given payload. If the same action is proposed again (a retry or a duplicate), the hash is the same, and the system can detect the duplicate and reject it. This prevents the duplicate execution failure mode: an action that is approved twice and executed twice, producing a duplicate side effect.

Second, integrity (Chapter 2, prevention layer). The hash-bound approval prevents a specific failure mode: a stale action that is approved and executed after its payload is no longer valid. Without the hash, an action proposed at time T1 could be approved at time T2 (when the world has changed) and executed with a payload that is no longer correct. The hash ensures that the approved payload is the same as the proposed payload, preventing stale execution.

The trade-off is that the hash-bound approval does not support payload modification: if the action's payload needs to change after proposal, a new proposal must be created. This is an intentional constraint that prioritizes safety over flexibility: it is better to require a new proposal than to risk executing a modified action that was not reviewed.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Hash-bound approve | SHA-256 of action payload | Idempotency (one execution per payload) | No payload modification |
| Hash mismatch reject | Execution rejected on mismatch | Integrity (prevent stale execution) | Requires re-proposal for changes |
| Reject reason codes | duplicate, stale, unsafe, other | Classification (failure mode tagging) | Operator must choose correct code |

### How it is executed

Study the hash-bound approval implementation in the aegis-agent repository. The approval is recorded with the SHA-256 of the action payload. The execution checks the hash before running. If the hash does not match, the execution is rejected. This is the idempotency guard from Chapter 3, implemented at the approval layer rather than the tool layer. The pattern is applicable to any agent system with a human approval gate: bind the approval to the action's content hash to prevent stale or duplicate execution.

## Local Outbox as Transactional Outbox

The aegis-agent system uses a local outbox pattern: approved actions write a local outbox file or a markdown receipt under `AEGIS_DATA_DIR`. Nothing sends externally. The outbox is the system's transactional outbox: it records the action's execution without committing to an external side effect.

This pattern implements two reliability principles:

First, the transactional outbox pattern (Chapter 3, saga pattern). The outbox separates the action's execution from its external delivery. The action is executed locally (the outbox file is written), and the external delivery is a separate step that can be retried, compensated, or aborted without affecting the local execution. This is the saga pattern's "local transaction" step: each step updates a local component and publishes an event, and the external delivery is the next step in the saga.

Second, auditability (Chapter 1, learning layer). The outbox file is a durable record of every action the agent has taken. It can be audited post-hoc to verify that the agent's actions were correct, to detect wrong approvals, and to learn from failures. The outbox is the input to the post-hoc review process from Chapter 3: a human reviews the outbox entries to detect semantic failures that the automated validators missed.

The trade-off is that the local outbox does not deliver the action externally. The action is recorded but not sent. This is an intentional constraint for a local-first system: the operator reviews the outbox and decides whether to deliver the action externally. The trade-off prioritizes safety over automation: the operator is the final gate, and the system does not take external actions without human review.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Local outbox | File under AEGIS_DATA_DIR | Transactional outbox (saga step) | No external delivery |
| Markdown receipts | receipts/{action_id}.md | Auditability (durable record) | Manual review required |
| Nothing sends externally | No external API calls | Prevention (no external side effects) | Operator must deliver manually |

### How it is executed

Study the local outbox implementation in the aegis-agent repository. Approved actions write a file under `AEGIS_DATA_DIR` (the outbox) and a markdown receipt under `receipts/{action_id}.md`. No external API is called. The outbox and the receipts are the durable record of the agent's actions. This is the transactional outbox pattern from Chapter 3, implemented with local files rather than a database. The pattern is applicable to any agent system: separate the action's execution from its external delivery, and record every action in a durable, auditable outbox.

## SIGTERM on 8741 as Graceful Shutdown

The aegis-agent system's "Quit engine" button posts to `/api/v1/twin/quit`, which sends SIGTERM to the process bound on `127.0.0.1:8741`. The SIGTERM is the graceful shutdown signal: the process receives it, finishes in-flight requests, persists state, and exits cleanly.

This pattern implements one reliability principle:

Graceful shutdown (Chapter 4, timeout and cancellation). The SIGTERM is the system's shutdown timeout: when the operator quits the engine, the process is given a signal to shut down gracefully. The process should finish in-flight requests, persist state, and exit within a shutdown timeout. If the process does not exit within the timeout, a SIGKILL can be sent to force the exit.

The implementation includes a safety check: a non-local caller is denied (typed deny). This is a bulkhead pattern (Chapter 4): only the local operator can send the shutdown signal, preventing a remote attacker from shutting down the engine. The bulkhead is at the network layer: the shutdown endpoint is accessible only from `127.0.0.1`, not from external addresses.

The trade-off is that the SIGTERM is a hard shutdown: if the process does not handle it correctly, in-flight requests are lost. The system should handle SIGTERM by finishing in-flight requests, persisting state, and exiting. If the system does not handle SIGTERM, the operator must wait for the process to exit naturally or force-kill it.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| SIGTERM on quit | Signal to process on 8741 | Graceful shutdown | In-flight requests may be lost |
| Local-only caller | Non-local is typed deny | Bulkhead (network isolation) | No remote shutdown |
| Sole start path | start_operator.sh only | Prevention (single entry point) | No alternative launcher |

### How it is executed

Study the quit implementation in the aegis-agent repository. The `/api/v1/twin/quit` endpoint sends SIGTERM to the process on 8741. The endpoint is accessible only from localhost. The `start_operator.sh` is the sole start path, ensuring that the process is always started in the same way. This is the graceful shutdown pattern from Chapter 4, implemented with a local signal and a network bulkhead. The pattern is applicable to any agent system: provide a graceful shutdown mechanism that is accessible only to the operator, and ensure that the shutdown finishes in-flight work before exiting.

## Entitlement File as Fail-Closed Guard

The aegis-agent system uses a local entitlement file: a signed local file under `AEGIS_DATA_DIR` that controls the active tier. When the file is missing, expired, or mutated, the system stays Echo-limited. The file is tenant-bound: a foreign tenant's entitlement never applies.

This pattern implements three reliability principles:

First, fail-closed (Chapter 4). The entitlement file is a fail-closed guard: when the file is missing or invalid, the system does not elevate to a higher tier. It stays in the Echo-limited mode, which is the safest mode. This is the opposite of fail-open, where the system would elevate to a higher tier when the file is missing, potentially enabling capabilities that should not be enabled.

Second, integrity (Chapter 2, prevention layer). The file is signed, and the signature is verified. If the file is mutated (a tampered entitlement), the signature does not match, and the system rejects the file. This prevents a specific failure mode: an attacker who modifies the entitlement file to elevate their tier without authorization.

Third, tenant binding (Chapter 2, state layer). The file is bound to a specific tenant: a foreign tenant's entitlement does not apply. This prevents a specific failure mode: an attacker who copies their entitlement file to another tenant's data directory to gain unauthorized access.

The trade-off is that the entitlement file is a local file, not a cloud-verified license. The system cannot verify the file's validity with a remote server (by default), which means a sufficiently sophisticated attacker who can forge the signature can elevate their tier. The system accepts this trade-off because it is local-first: the operator is trusted, and the entitlement file is a local convenience, not a security boundary.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Missing file = Echo | Stays Echo-limited when missing | Fail-closed (safest mode) | No elevation without file |
| Signed file | Signature verified | Integrity (prevent tampering) | Local signature, not cloud-verified |
| Tenant-bound | Foreign tenant rejected | State isolation (prevent cross-tenant) | No cross-tenant entitlement |
| Remote cannot unlock | Remote only confirms or reports unreachable | Fail-closed (remote cannot elevate) | No remote activation |

### How it is executed

Study the entitlement implementation in the aegis-agent repository. The entitlement file is under `AEGIS_DATA_DIR`. The system checks the file's presence, signature, expiry, and tenant binding. If any check fails, the system stays Echo-limited. The remote license status URL (`AEGIS_LICENSE_STATUS_URL`) can only confirm or report unreachable; it cannot unlock a tier when the local file is missing. This is the fail-closed guard from Chapter 4, implemented with a signed local file and a remote-confirm-only pattern. The pattern is applicable to any agent system with tiered capabilities: fail closed when the entitlement is missing or invalid, and never allow a remote service to unlock capabilities without local authorization.

## Tool Write Caging

The aegis-agent system cages tool-output writes: tool-output writes are rejected unless the resolved path is inside `AEGIS_DATA_DIR`. No write can escape into the git worktree or any other directory.

This pattern implements two reliability principles:

First, containment (Chapter 4, bulkhead). The tool write cage is a resource bulkhead: it isolates the tool's writes to a single directory, preventing the tool from writing to arbitrary locations. This prevents a specific failure mode: a tool that writes to the git worktree, potentially corrupting the source code or leaking sensitive data.

Second, safety (Chapter 2, safety failure). The tool write cage prevents a safety failure: a tool that writes to a sensitive directory (the system directory, the user's home directory, the git worktree) can cause real-world harm. The cage ensures that the tool's writes are confined to the data directory, which is the designated safe area for tool output.

The implementation resolves the path (following symlinks) and checks whether the resolved path is inside `AEGIS_DATA_DIR`. If it is not, the write is rejected. This prevents symlink attacks: a tool that writes to a symlink that points outside the data directory is rejected because the resolved path is outside.

| Pattern | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Path resolution | Resolves symlinks before checking | Integrity (prevent symlink escape) | No symlink-based writes outside cage |
| AEGIS_DATA_DIR check | Rejects writes outside data dir | Containment (bulkhead) | Tools cannot write to arbitrary paths |
| Git worktree protection | No writes to the git worktree | Safety (prevent source corruption) | Tools cannot modify source code |

### How it is executed

Study the tool write caging implementation in the aegis-agent repository. The `complete_safe` function and the tool execution layer resolve the output path and check it against `AEGIS_DATA_DIR`. Writes outside the data directory are rejected. This is the bulkhead pattern from Chapter 4, implemented at the file system layer. The pattern is applicable to any agent system that allows tools to write files: cage the writes to a designated directory, resolve symlinks before checking, and reject any write that escapes the cage.

## Reject Reason Codes as Failure Classification

The aegis-agent system uses reject reason codes: when an action is rejected, the operator provides a reason code (duplicate, stale, unsafe, other). The reason code is stored and surfaced on the next propose response as a `last_reject_reason` field.

This pattern implements two reliability principles:

First, failure classification (Chapter 2, failure mode taxonomy). The reject reason codes are a failure classification for the human layer: they categorize why a human rejected an action. The codes map to the failure modes from Chapter 2: "duplicate" maps to the idempotency failure (the action was already executed), "stale" maps to the stale execution failure (the action's payload is no longer valid), "unsafe" maps to the safety failure (the action would cause harm), and "other" is the catch-all for unclassified rejections.

Second, learning (Chapter 1, learning layer). The reason codes are stored and surfaced on the next propose response, which means the operator sees why the prior action was rejected. This creates a feedback loop: the operator learns from the rejection, and the system's proposals can be adjusted based on the rejection pattern. If an operator frequently rejects actions as "unsafe," the system's proposals may be too aggressive, and the prompt or the specialist logic should be adjusted.

The trade-off is that the reason codes are coarse: four codes cannot capture the full nuance of a human rejection. The "other" code is a catch-all that does not provide actionable information. The system could benefit from more granular codes (e.g., "wrong arguments," "wrong timing," "wrong recipient"), but the simplicity of four codes is a deliberate trade-off: it is easy for the operator to choose a code, and the system can aggregate the codes into meaningful statistics.

| Reason Code | Failure Mode | Learning Action |
|---|---|---|
| duplicate | Idempotency failure (already executed) | Check for duplicate proposals |
| stale | Stale execution (payload no longer valid) | Check for stale context |
| unsafe | Safety failure (would cause harm) | Adjust prompt or specialist logic |
| other | Unclassified | Review case-by-case |

### How it is executed

Study the reject reason code implementation in the aegis-agent repository. The reject endpoint accepts a reason code, stores it, and surfaces it on the next propose response. The `last_reject_reason` field is omitted when no reject exists. This is the failure classification pattern from Chapter 2, implemented at the human approval layer. The pattern is applicable to any agent system with a human approval gate: classify rejections with reason codes, store them, and surface them to create a feedback loop that improves the system's proposals over time.

## Propose Confidence and Conflict Detection

The aegis-agent system shows a local 0 to 100 confidence integer on each propose card. Scores below 40 ask a clarifying question and still require approval. Propose cards also surface a receipt-backed "why" line and a conflict tag when a new ask collides with a prior action for the same tenant.

These features implement two reliability principles:

First, detection (Chapter 1, detection layer). The confidence score is a detection signal: a low confidence score indicates that the specialist is uncertain about the proposal, and the operator should review it more carefully. The clarifying question is a detection mechanism: it asks the operator for additional information before the proposal is finalized, reducing the probability of a wrong approval.

Second, conflict detection (Chapter 2, inconsistent concurrent state). The conflict tag detects when a new proposal collides with a prior action for the same tenant. This is a concurrency detection: two proposals that affect the same tenant may conflict, and the operator should be aware of the conflict before approving. The "why" line is receipt-backed: it uses the prior action's receipt text to explain the conflict, not a new model call.

The trade-off is that the confidence score is a local heuristic, not a calibrated probability. A score of 70 does not mean 70% probability of success; it means the specialist's internal logic assigned a score of 70. The score is useful for relative comparison (a 70 is more confident than a 40) but not for absolute judgment (a 70 is not necessarily safe). The system is honest about this: the score is a local integer, not a calibrated probability, and the operator should not treat it as a guarantee.

| Feature | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Confidence score | 0-100 local integer | Detection (low confidence = review) | Not calibrated |
| Clarifying question | Below 40, asks operator | Prevention (reduce wrong approvals) | Requires operator input |
| Conflict tag | Receipt-backed collision detection | Concurrency detection | Limited to same tenant |
| Why line | Receipt text, not new model | Auditability (explain conflict) | May lack context |

### How it is executed

Study the propose confidence and conflict detection implementation in the aegis-agent repository. The confidence score is computed locally by the specialist logic. The conflict tag is computed by checking the new proposal against prior actions for the same tenant. The "why" line is extracted from the prior action's receipt. These are the detection and conflict detection patterns from Chapters 1 and 2, implemented at the proposal layer. The pattern is applicable to any agent system with a proposal mechanism: show a confidence score, ask clarifying questions for low-confidence proposals, and detect conflicts with prior actions.

## Engine Offline Banner as Honest Degradation

The aegis-agent system shows an "Engine offline" banner on the operator page when the local `/health` probe fails. The banner is local health, not a cloud SLA.

This pattern implements one reliability principle:

Graceful degradation (Chapter 3). The offline banner is a graceful degradation: when the engine is offline, the operator page does not pretend the engine is online. It shows an honest banner that the engine is unavailable, and the operator knows that the system is not functioning. This is the opposite of silent degradation, where the system would continue to show a UI that appears functional but is not backed by a running engine.

The trade-off is that the offline banner is binary: it shows "offline" or nothing. It does not show a degraded state (e.g., "engine is slow" or "engine is partially available"). A more granular degradation would show the engine's health status (healthy, degraded, offline) and the specific components that are degraded. The binary banner is a deliberate simplification: it is easy to understand and does not require complex health checking.

| Feature | Implementation | Reliability Principle | Trade-off |
|---|---|---|---|
| Health probe | Local /health endpoint | Detection (engine health) | Local only, not cloud |
| Offline banner | Shown when probe fails | Graceful degradation (honest) | Binary, not granular |
| Export button gated | Enabled when engine up | Prevention (no stale export) | Cannot export when offline |

### How it is executed

Study the engine offline banner implementation in the aegis-agent repository. The operator page polls the local `/health` endpoint. If the probe fails, the page shows the "Engine offline" banner and disables the export button. This is the graceful degradation pattern from Chapter 3, implemented at the UI layer. The pattern is applicable to any agent system with a user interface: show an honest health status, and disable actions that require the engine when it is offline.

## Gap Analysis

The aegis-agent system implements many of the reliability patterns from this document, but it also has gaps. Identifying these gaps is not a criticism of the system; it is an honest assessment of where the system's reliability can be improved.

### Gap 1: No Circuit Breaker on the HTTP Provider

The HTTP provider falls back to the EchoProvider on any exception, but it does not have a circuit breaker. This means that if the HTTP provider is slow (not failing), the system will wait for the timeout on every call before falling back. A circuit breaker would trip after a few timeouts and short-circuit subsequent calls, avoiding the wait.

The impact is that the system's latency degrades when the HTTP provider is slow: every call waits for the timeout before falling back. The fix is to add a circuit breaker around the HTTP provider call, configured to trip after 3 timeouts in a 30-call window and to stay open for 60 seconds before testing.

### Gap 2: No Bulkhead on Concurrent Agent Runs

The system does not have a bulkhead on concurrent agent runs. If multiple specialists propose simultaneously, they share the same process and the same resources. A slow specialist (one that calls the HTTP provider and waits for the timeout) can delay other specialists.

The impact is that the system's latency degrades under concurrent load: a slow specialist delays the response for all specialists. The fix is to add a bulkhead: assign each specialist a separate thread pool or a separate asyncio task group, so that a slow specialist does not delay others.

### Gap 3: No Chaos Testing

The system does not have chaos experiments. The reliability patterns (EchoProvider fallback, hash-bound approval, tool write caging) are not tested through failure injection. This means that the system's response to failures is unverified: the patterns may work correctly, or they may have subtle bugs that are only exposed under failure conditions.

The impact is that the system's reliability is theoretical, not tested. The fix is to add chaos experiments: inject HTTP provider failures, hash mismatches, and write cage escapes in a staging environment, and verify that the patterns handle them correctly.

### Gap 4: No SLO Definition

The system does not have defined SLOs. The reliability patterns are implemented, but the system does not measure its task success rate, groundedness rate, or safety rate. Without SLOs, the system's reliability is not measured, and regressions cannot be detected.

The impact is that the system's reliability is not tracked over time. The fix is to define SLOs: task success rate (target depends on the specialist), latency (p99 under 30s for local operations), and safety rate (100% for the approval gate). Track the SLIs over time and alert on regressions.

### Gap 5: No Error Budget

The system does not have an error budget. Without an error budget, the team has no framework for balancing reliability against innovation. The fix is to define an error budget based on the SLOs and to track the budget consumption over time.

| Gap | Pattern Missing | Impact | Fix |
|---|---|---|---|
| No circuit breaker | Chapter 4 | Latency degradation on slow provider | Add circuit breaker to HTTP provider |
| No bulkhead | Chapter 4 | Concurrent specialist delay | Add per-specialist thread pool |
| No chaos testing | Chapter 5 | Unverified reliability | Add chaos experiments |
| No SLOs | Chapter 6 | Unmeasured reliability | Define and track SLOs |
| No error budget | Chapter 6 | No reliability governance | Define and track error budget |

### How it is executed

Use the gap analysis as a roadmap for reliability improvement. The gaps are prioritized by impact: the circuit breaker and bulkhead gaps have the highest impact (they affect latency under failure conditions), followed by the SLO and error budget gaps (they affect reliability measurement and governance), and the chaos testing gap (it affects reliability verification). Implement the fixes in priority order, and re-assess the gaps after each fix.

## aegis-agent Reliability Mapping Checklist

- [ ] The EchoProvider fallback chain is understood and documented
- [ ] The hash-bound approval's idempotency guarantee is verified
- [ ] The local outbox's transactional outbox pattern is understood
- [ ] The SIGTERM graceful shutdown is tested under load
- [ ] The entitlement file's fail-closed behavior is verified for all failure modes
- [ ] The tool write caging's path resolution is tested with symlinks
- [ ] The reject reason codes are used consistently by the operator
- [ ] The propose confidence and conflict detection are monitored
- [ ] The engine offline banner is verified to show on health probe failure
- [ ] The gap analysis is reviewed and the fixes are prioritized
- [ ] The mapping is used as a reference for the team's own agent system
- [ ] The gaps are tracked to closure with owners and deadlines


## Reliability Pattern Evolution

Reliability patterns are not static. As the agent system evolves, the failure modes change, the dependencies change, and the reliability patterns must evolve with them. A circuit breaker configured for a tool that handled 100 requests per day may need reconfiguration when the tool handles 10,000 requests per day. A fallback chain with two models may need a third when a new model becomes available. A timeout set at 10 seconds may need adjustment when the model API's latency distribution shifts.

### Pattern Lifecycle

Each reliability pattern has a lifecycle: it is designed, implemented, tested, deployed, monitored, and eventually retired or evolved. The lifecycle is not linear; it is iterative, with each cycle refining the pattern based on production experience. The lifecycle stages are:

The design stage defines the pattern's parameters (circuit breaker threshold, timeout duration, retry count) based on the failure mode's characteristics and the dependency's observed behavior. The implementation stage encodes the pattern in the system's code and configuration. The testing stage verifies the pattern through chaos experiments and unit tests. The deployment stage rolls out the pattern to production, initially with a small blast radius and expanding as confidence grows. The monitoring stage tracks the pattern's effectiveness in production: is it catching failures? Is it producing false positives? Is it too aggressive or too conservative? The evolution stage adjusts the pattern's parameters based on the monitoring data.

| Stage | Activity | Owner | Duration |
|---|---|---|---|
| Design | Define parameters based on failure characteristics | Agent engineer | 1 day |
| Implement | Encode in code and configuration | Agent engineer | 1-2 days |
| Test | Verify through chaos and unit tests | SRE | 1 day |
| Deploy | Roll out to production with small blast radius | SRE | 1 day |
| Monitor | Track effectiveness, false positives, false negatives | SRE | Ongoing |
| Evolve | Adjust parameters based on monitoring data | SRE | Quarterly |

### How it is executed

Track each reliability pattern through its lifecycle. Maintain a pattern registry that records the pattern's current parameters, its lifecycle stage, its effectiveness metrics, and its last evolution date. Review the registry quarterly: are the patterns still effective? Have the dependencies changed? Do the parameters need adjustment? A pattern that has not been reviewed in over a year is likely stale: the dependency may have changed, the failure mode may have evolved, and the parameters may no longer be optimal. Evolve the patterns proactively, not reactively: do not wait for an incident to reveal that a circuit breaker threshold is too high.

### Pattern Deprecation

A reliability pattern may become unnecessary. A tool that was unreliable may become reliable after the provider fixes the underlying issue, making the circuit breaker unnecessary. A model that was volatile may become stable after the provider commits to version pinning, making the model fallback unnecessary. A state store that was inconsistent may become consistent after a migration, making the reconciliation logic unnecessary.

Deprecating a reliability pattern is as important as adding one. An unnecessary pattern adds complexity, latency, and maintenance cost without providing benefit. The deprecation process should be gradual: first, monitor the pattern's effectiveness (is it still tripping? Is the failure mode still present?). If the pattern has not tripped in a significant period (e.g., 90 days), consider deprecating it. Deprecate by disabling the pattern in staging first, running the chaos experiments without it, and verifying that the system remains reliable. If the system is reliable without the pattern, disable it in production. Keep the code in the codebase but disabled, so it can be re-enabled if the failure mode returns.

| Signal | Action | Timeline |
|---|---|---|
| Pattern has not tripped in 90 days | Review for deprecation | Immediate |
| Dependency has been replaced | Deprecate pattern for old dependency | Immediate |
| Pattern has high false positive rate | Adjust parameters or deprecate | 30 days |
| Pattern has high false negative rate | Adjust parameters or replace | 30 days |
| System is reliable without pattern in staging | Deprecate in production | After staging verification |

### How it is executed

Review the pattern registry quarterly for deprecation candidates. For each candidate, verify that the failure mode is no longer present (check the incident history, the SLI data, and the dependency's status). If the failure mode is gone, deprecate the pattern gradually: disable in staging, run chaos experiments, verify reliability, disable in production. Document the deprecation: why was the pattern added, why is it no longer needed, and what would trigger re-enablement? The documentation ensures that the pattern can be re-enabled if the failure mode returns, without re-deriving the design from scratch.


KEY: The aegis-agent repository is a living example of how the reliability patterns from this document are implemented in a production agent system. The mapping reveals both the strengths (EchoProvider fallback, hash-bound approval, tool write caging, fail-closed entitlement) and the gaps (no circuit breaker, no bulkhead, no chaos testing, no SLOs, no error budget) that every team must navigate when implementing reliability for their own agent systems.

# Checklists and Protocols {{#ch-checklists}}

OBJECTIVES: Consolidate all checklists from the preceding chapters into a single reference. || Define the protocols for pre-deployment, incident response, and post-incident review. || Provide decision tables for reliability engineering decisions. || Establish the operational procedures that turn reliability theory into daily practice.

## Why This Exists

The preceding chapters defined the theory, patterns, and practices of reliability and failure semantics for production agents. This chapter consolidates them into operational artifacts: checklists that engineers follow before deployment, protocols that on-call engineers follow during incidents, and review procedures that teams follow after incidents. Without these consolidated artifacts, the reliability knowledge is scattered across chapters and must be reassembled each time it is needed.

This chapter exists because reliability engineering is ultimately a practice, not a theory. The patterns are only useful if they are applied; the SLOs are only useful if they are tracked; the error budgets are only useful if they are governed. The checklists and protocols in this chapter are the operational layer that turns the reliability framework into daily engineering practice. They are the artifacts that an engineer can print, pin to the wall, and follow step by step.

The chapter also exists because reliability engineering requires consistency. Without checklists, each engineer applies the patterns differently, and the system's reliability varies by engineer. With checklists, every engineer follows the same steps, and the system's reliability is consistent. The checklists are the standardization layer that ensures the reliability framework is applied uniformly across the team.

### How it is executed

Print the checklists and protocols in this chapter. Post them in the team's workspace or in the team's documentation system. Follow them before every deployment, during every incident, and after every incident. Review them quarterly: are they still accurate? Are they missing steps? Are they too detailed or not detailed enough? Update them based on the team's experience. The checklists are living documents that evolve with the team's reliability practice.

## Pre-Deployment Reliability Checklist

The pre-deployment reliability checklist is run before every deployment. It verifies that the reliability patterns are in place, the SLOs are defined, the error budget is healthy, and the system is ready for production.

### Failure Mode Coverage

- [ ] Every component has a documented set of failure modes in the failure mode register
- [ ] Each failure mode has a defined detection method
- [ ] Each failure mode has a defined recovery pattern
- [ ] Each failure mode has an SLI that tracks its frequency
- [ ] Each failure mode has an SLO that defines the acceptable rate
- [ ] New failure modes discovered since the last deployment are added to the register
- [ ] The failure mode register is reviewed and up to date

### Recovery Patterns

- [ ] Every idempotent tool has a retry policy with exponential backoff and jitter
- [ ] Every non-idempotent tool has an idempotency key or a query-and-compensate path
- [ ] Every multi-step action is modeled as a saga with defined compensations
- [ ] Every compensation is idempotent (safe to run multiple times)
- [ ] Every critical tool has a fallback (secondary provider or cached result)
- [ ] The model layer has a fallback chain (primary, secondary, echo)
- [ ] Graceful degradation is designed for each failure scenario
- [ ] Escalation criteria are defined (when to escalate, to whom, with what context)
- [ ] Post-hoc review is implemented for semantic output validation

### Containment Patterns

- [ ] Every external dependency has a circuit breaker
- [ ] Every external dependency has a timeout at 2x p99 latency
- [ ] Every class of request has a bulkhead (separate thread pool or asyncio task group)
- [ ] Every external dependency has a bulkhead (separate connection pool)
- [ ] Memory-sensitive components have memory budgets
- [ ] Circuit breaker thresholds are set based on the dependency's normal failure rate
- [ ] End-to-end timeouts are longer than the sum of component timeouts plus retry budgets
- [ ] Timeouts are accompanied by explicit cancellation

### SLOs and Error Budgets

- [ ] The task success rate SLO is defined and measured
- [ ] The groundedness rate SLO is defined and measured (if applicable)
- [ ] The safety rate SLO is defined and measured (if applicable)
- [ ] The latency SLO is defined per task type
- [ ] The cost SLO is defined and tracked
- [ ] Multi-window multi-burn-rate alerting is configured
- [ ] The error budget is displayed on a team dashboard
- [ ] The error budget is healthy (more than 50% remaining)
- [ ] Budget governance rules are defined and communicated

### Chaos Readiness

- [ ] A chaos experiment catalog exists for every critical failure mode
- [ ] The critical experiments have been run and passed since the last change
- [ ] A game day has been scheduled or completed in the current quarter
- [ ] The experiment results are documented and gaps are tracked

### Observability

- [ ] Traces are captured for every agent run
- [ ] Metrics are collected for every SLI
- [ ] Logs are captured for every significant event
- [ ] The observability dashboard is accessible to the team
- [ ] Alerts are configured for every SLO violation
- [ ] The alerting is tested (alerts fire when expected)

The pre-deployment checklist is a gate, not a suggestion. Every item must be verified before the deployment is approved, and any unchecked item is a risk that must be explicitly accepted by the team lead. The checklist's value comes from its completeness: a deployment that passes the checklist is significantly more likely to be reliable than one that does not. The checklist should be reviewed and updated after every deployment: were there items that should have been on the checklist but were not? Were there items that were unnecessary or redundant? The checklist evolves with the team's experience and the system's reliability needs. A checklist that has not been updated in six months is likely stale and may be missing items that are relevant to the current system architecture.

### How it is executed

Run the pre-deployment checklist before every deployment. Each item should be verified by the engineer responsible for the deployment. If any item is not checked, the deployment should not proceed until it is resolved or the risk is explicitly accepted by the team lead. The checklist is a gate, not a suggestion: every item must be checked before the deployment is approved. Track the checklist completion rate over time: if the same items are repeatedly unchecked, the team is not investing enough in reliability, and the root cause should be addressed.

## Incident Response Protocol

The incident response protocol is followed during a reliability incident. It defines the steps from detection to resolution and ensures that the incident is handled systematically.

### Step 1: Detect

The incident is detected by an alert (SLO violation, burn rate alert, error rate spike), a user report, or a manual observation. The detection should be automated (alerting) rather than manual (user reports) whenever possible, because automated detection is faster and more reliable.

### Step 2: Classify

The incident is classified by severity based on its impact:

| Severity | Definition | Response Time | Escalation |
|---|---|---|---|
| SEV-1 | System-wide outage, safety violation | Immediate | Page on-call, notify lead |
| SEV-2 | Major degradation, multiple users affected | 15 minutes | Page on-call |
| SEV-3 | Minor degradation, single user affected | 1 hour | Notify on-call |
| SEV-4 | Cosmetic, no user impact | Next business day | Ticket |

### Step 3: Communicate

The incident is communicated to the team. The communication includes the severity, the impact, the current status, and the next update time. For SEV-1 and SEV-2, a dedicated communication channel (incident channel) is created. For SEV-3 and SEV-4, a ticket is sufficient. The communication should be concise and factual: what is happening, who is affected, what is being done, and when the next update is.

### Step 4: Mitigate

The on-call engineer takes action to mitigate the incident. Mitigation is not a fix; it is a temporary measure that reduces the impact while the root cause is investigated. Mitigation actions include: rolling back to the previous version, disabling the failing component, switching to a fallback, increasing resources, or rate-limiting traffic. The goal of mitigation is to reduce the user impact as quickly as possible, not to fix the root cause.

### Step 5: Investigate

The on-call engineer investigates the root cause. The investigation uses the observability layer: traces, metrics, and logs. The investigation should identify the fault (the underlying cause), the error (the system state), and the failure (the observed behavior). The investigation should be documented: what was checked, what was found, and what the conclusion is.

### Step 6: Resolve

The on-call engineer resolves the incident by fixing the root cause. The resolution may be a code fix, a configuration change, a model rollback, or a tool disable. The resolution should be verified: the SLIs should return to normal, the alerts should clear, and the user impact should be resolved. The resolution should be deployed using the same deployment process as any other change, not as an emergency bypass.

### Step 7: Document

The incident is documented in a post-incident review. The documentation includes the timeline, the root cause, the mitigation, the resolution, and the action items. The action items should address the root cause (prevent recurrence), the detection (improve alerting), and the response (improve the protocol). The documentation should be completed within 3 business days of the incident.

### How it is executed

Follow the protocol for every incident. Do not skip the mitigation step: trying to fix the root cause before mitigating the user impact prolongs the incident. Do not skip the documentation step: an incident without a post-incident review is a learning opportunity that is lost. Track the incident metrics: time to detect, time to mitigate, time to resolve, and time to document. If any of these is consistently long, the protocol or the team's capacity needs to be adjusted.

The incident response protocol is only as good as its execution. A protocol that is documented but not followed provides no value. A protocol that is followed but not measured cannot be improved. The tracking of incident metrics -- time to detect, time to mitigate, time to resolve, time to document -- is the feedback loop that drives improvement. Each metric reveals a different aspect of the response: time to detect measures the alerting quality, time to mitigate measures the on-call engineer's effectiveness, time to resolve measures the fix complexity, and time to document measures the team's discipline. Tracking these metrics over time reveals trends: a gradually increasing time to detect may indicate that the alerting is degrading, and a suddenly increasing time to mitigate may indicate that the on-call engineer is unfamiliar with the system.

## Post-Incident Review Protocol

The post-incident review protocol is followed after every SEV-1 and SEV-2 incident. It is a structured review that identifies the root cause, the contributing factors, and the action items. The review is blameless: it focuses on the system, not on the individuals. The goal is to learn from the incident, not to assign blame.

### Step 1: Timeline

Reconstruct the timeline of the incident. The timeline starts from the first event that contributed to the incident (not just the first alert) and ends with the resolution. The timeline includes every significant event: the fault, the error, the detection, the alert, the mitigation, the investigation, and the resolution. The timeline should be factual and time-stamped.

### Step 2: Root Cause

Identify the root cause of the incident. The root cause is the fundamental reason the incident occurred: a code bug, a configuration error, a model degradation, a tool failure, a capacity issue, or a design flaw. The root cause is not the first event in the timeline (that may be a symptom); it is the underlying cause that, if fixed, would prevent the incident from recurring.

Use the five-whys technique: ask "why did this happen?" five times, drilling down from the symptom to the root cause. Each "why" should identify a contributing factor, and the fifth "why" should identify the root cause. The technique is not rigid (the root cause may be reached in fewer or more than five whys), but it ensures that the investigation goes deep enough.

### Step 3: Contributing Factors

Identify the contributing factors. Contributing factors are conditions that made the incident more likely or more severe: a missing alert, a slow deployment, a lack of capacity, a design flaw, or a process gap. The contributing factors are not the root cause, but they contributed to the incident's impact. Addressing the contributing factors reduces the probability and severity of future incidents.

### Step 4: Action Items

Create action items for the root cause and each contributing factor. Each action item should have an owner, a deadline, and a verification method. The action items should be tracked to completion. The action items should address:

| Category | Action Item Type | Example |
|---|---|---|
| Root cause | Fix the underlying cause | Fix the code bug that caused the timeout |
| Detection | Improve alerting | Add an alert for the failing condition |
| Response | Improve the protocol | Add a runbook step for this failure type |
| Prevention | Prevent recurrence | Add a chaos experiment for this failure mode |
| Learning | Train the team | Document the failure mode in the register |

### Step 5: Follow-Up

Track the action items to completion. Review the action items in the weekly reliability review until they are all complete. If an action item is blocked, escalate to the team lead. If an action item is no longer relevant, document why and close it. The follow-up ensures that the post-incident review produces real change, not just documentation.

### How it is executed

Schedule the post-incident review within 3 business days of the incident. The review should be attended by the on-call engineer, the engineer responsible for the affected component, and the team lead. The review should be blameless: focus on the system, not on the individuals. Document the review in a shared document that the team can access. Track the action items in the team's project management system. Review the action items weekly until they are all complete.

## Reliability Review Protocol

The reliability review protocol is followed monthly. It is a structured review of the system's reliability over the past month, including SLO compliance, error budget consumption, incident count, and action item progress.

### SLO Compliance Review

Review each SLO's compliance over the past month. For each SLO, report: the SLI value, the target, whether the SLO was met, the error budget consumption, and the burn rate. If the SLO was not met, investigate the root cause and create action items.

| SLO | SLI | Target | Actual | Met? | Budget Used |
|---|---|---|---|---|---|
| Task success | Task success rate | 95% | 94.2% | No | 116% |
| Groundedness | Groundedness rate | 98% | 97.8% | No | 110% |
| Safety | Safety violation rate | 0.1% | 0.05% | Yes | 50% |
| Latency p99 | p99 latency | 10s | 8.5s | Yes | 85% |
| Cost | Cost per task | $0.10 | $0.08 | Yes | 80% |

### Error Budget Review

Review the error budget consumption over the past month. If the budget was exhausted, investigate what consumed it: was it a single incident, a gradual degradation, or a pattern of failures? If the budget was healthy, consider whether the SLO should be tightened (the system is more reliable than the SLO requires). If the budget is consistently exhausted, consider whether the SLO should be loosened (the system cannot meet the current SLO) or whether the reliability should be improved (invest in prevention, detection, containment, and recovery).

### Incident Review

Review the incidents from the past month. For each incident, report: the severity, the root cause, the time to detect, the time to mitigate, the time to resolve, and the action item status. Identify patterns: are the incidents clustered around a specific component? Are the root causes related? Are the action items being completed?

### Action Item Review

Review the action items from the past month's incidents and the previous months' unresolved action items. For each action item, report: the owner, the deadline, the status, and the blockers. Escalate blocked action items to the team lead. Close completed action items and verify their completion.

### How it is executed

Schedule the reliability review monthly. The review should be attended by the team lead, the on-call engineer, and the engineer responsible for each SLO. Prepare a report with the SLO compliance, error budget, incident, and action item data. Discuss the findings and create action items for any SLO that is not met or any budget that is exhausted. Document the review and share it with the team.

## Reliability Decision Tables

The following decision tables consolidate the key decisions in reliability engineering for quick reference.

### Recovery Pattern Selection

| Failure Type | Reversible | Idempotent | Severity | Recovery Pattern |
|---|---|---|---|---|
| Transient | Yes | Yes | Minor | Retry with backoff |
| Transient | Yes | No | Minor | Retry with idempotency key |
| Transient | No | No | Moderate | Query state, compensate |
| Persistent | Yes | Yes | Major | Fallback |
| Persistent | No | No | Major | Fallback, compensate |
| Semantic | Yes | N/A | Moderate | Rollback, re-prompt |
| Semantic | No | N/A | Major | Compensate, escalate |
| Safety | No | N/A | Catastrophic | Compensate, escalate, halt |
| Cascading | N/A | N/A | Catastrophic | Circuit breaker, halt |
| Human | No | N/A | Major | Compensate, learn |
| Human | N/A | N/A | Moderate | Timeout, escalate |

### Circuit Breaker Configuration

| Dependency | Normal Failure Rate | Threshold | Window | Cooldown | Half-Open |
|---|---|---|---|---|---|
| Model API | 1-5% | 20% | 30 calls | 60s | 3 calls |
| Web search tool | 0.5% | 10% | 20 calls | 30s | 3 calls |
| Database | 0.1% | 5% | 20 calls | 30s | 3 calls |
| Code execution | 2% | 20% | 10 calls | 60s | 2 calls |
| State store | 0.1% | 5% | 20 calls | 30s | 3 calls |

### Timeout Configuration

| Operation | p50 Latency | p99 Latency | Timeout | End-to-End |
|---|---|---|---|---|
| Model API call | 500ms | 5s | 10s | 30s |
| Web search tool | 200ms | 2s | 5s | Included in 30s |
| Database query | 10ms | 100ms | 500ms | Included in 30s |
| Code execution | 1s | 30s | 60s | 60s |
| Human approval | 30s | 5min | 15min | 15min |

### SLO Target Selection

| Agent Risk | Task Success | Groundedness | Safety | Latency p99 |
|---|---|---|---|---|
| Low (entertainment) | 90% | 90% | 99% | 30s |
| Medium (productivity) | 95% | 95% | 99.5% | 15s |
| High (decision support) | 98% | 98% | 99.9% | 10s |
| Critical (safety) | 99% | 99% | 99.99% | 5s |

### Error Budget Governance

| Budget Remaining | Tier | Governance Rule |
|---|---|---|
| over 50% | Healthy | Take risks, new features |
| 25-50% | Warning | Small changes, monitor |
| 10-25% | Critical | Freeze non-reliability work |
| under 10% | Exhausted | Halt, fix reliability |

## Operational Protocols

### Daily Reliability Protocol

1. Check the error budget dashboard: is any budget in the warning or critical tier?
2. Check the alerting dashboard: are there any active alerts?
3. Check the incident dashboard: are there any open incidents?
4. If any budget is in the critical or exhausted tier, prioritize reliability work over new features.
5. If any alerts are active, investigate and mitigate.
6. If any incidents are open, follow the incident response protocol.

### Weekly Reliability Protocol

1. Review the week's incidents: count, severity, root causes.
2. Review the action items: progress, blockers, completions.
3. Review the SLO compliance: which SLOs are met, which are not.
4. If any SLO is consistently not met, create a remediation plan.
5. Run one chaos experiment on a critical path.
6. Document the review and share it with the team.

### Monthly Reliability Protocol

1. Run the full reliability review (SLO, budget, incident, action item).
2. Assess the agent-specific risk factors: has the model provider changed? Have the tools changed?
3. Adjust the SLOs if the risk profile has changed.
4. Run or schedule a game day.
5. Review the chaos experiment catalog: are there new failure modes to test?
6. Update the failure mode register with any new failure modes discovered.

### Quarterly Reliability Protocol

1. Re-evaluate the SLO targets: are they still the right targets?
2. Re-evaluate the error budget governance: are the tiers working?
3. Re-evaluate the circuit breaker and timeout configurations: are they still appropriate?
4. Run a full game day with a multi-component scenario.
5. Review the reliability stack: are all five layers (prevention, detection, containment, recovery, learning) functioning?
6. Present the reliability review to the team and stakeholders.

## Master Reliability Checklist

- [ ] Failure mode register is complete and up to date
- [ ] Every component has documented failure modes
- [ ] Every failure mode has a detection method, SLI, and SLO
- [ ] Recovery playbook is complete for every failure mode
- [ ] Every idempotent tool has a retry policy
- [ ] Every non-idempotent tool has an idempotency key or compensate path
- [ ] Every multi-step action is modeled as a saga
- [ ] Every compensation is idempotent
- [ ] Every critical tool has a fallback
- [ ] Model layer has a fallback chain (primary, secondary, echo)
- [ ] Graceful degradation is designed for each scenario
- [ ] Escalation criteria are defined
- [ ] Every external dependency has a circuit breaker
- [ ] Every external dependency has a timeout
- [ ] Every class of request has a bulkhead
- [ ] Every dependency has a connection pool bulkhead
- [ ] Memory-sensitive components have budgets
- [ ] End-to-end timeouts are longer than component timeouts plus retries
- [ ] Timeouts have explicit cancellation
- [ ] Chaos experiment catalog exists for critical failure modes
- [ ] Chaos experiments are run regularly
- [ ] Game days are scheduled quarterly
- [ ] SLOs are defined for task success, groundedness, safety, latency, cost
- [ ] Error budgets are tracked and displayed
- [ ] Multi-window multi-burn-rate alerting is configured
- [ ] Budget governance rules are defined and enforced
- [ ] Pre-deployment checklist is run before every deployment
- [ ] Incident response protocol is documented and followed
- [ ] Post-incident reviews are blameless and documented
- [ ] Reliability reviews are run monthly
- [ ] SLOs and risk factors are re-evaluated quarterly


## Reliability Engineering Roles

Reliability engineering for production agents is not a single person's job; it is a team responsibility distributed across roles. Each role has a specific set of reliability duties, and the roles must coordinate to ensure that the reliability stack is implemented at every layer.

### Role Definitions

The agent engineer is responsible for the agent's code: the prompt, the tool integrations, the orchestration logic, and the state management. The agent engineer's reliability duties include failure mode identification (what can go wrong with the agent's code), prevention (input validation, argument checking, output validation), and recovery implementation (retry logic, compensation, fallback).

The SRE is responsible for the agent's infrastructure: the deployment, the monitoring, the alerting, and the incident response. The SRE's reliability duties include SLO definition (what targets to set), error budget governance (when to freeze and when to allow risk), containment configuration (circuit breakers, bulkheads, timeouts), and chaos engineering (what experiments to run).

The eval engineer is responsible for the agent's evaluation: the test sets, the metrics, the judges, and the regression detection. The eval engineer's reliability duties include SLI implementation (how to measure task success, groundedness, safety), regression detection (how to detect quality degradation), and test case creation (turning production failures into test cases).

The team lead is responsible for the reliability governance: the SLO review, the error budget decisions, the incident review, and the reliability investment. The team lead's reliability duties include SLO approval (are the targets right?), budget enforcement (when to freeze), and resource allocation (how much to invest in reliability vs features).

| Role | Reliability Duty | Key Artifact |
|---|---|---|
| Agent engineer | Failure modes, prevention, recovery | Failure mode register, recovery playbook |
| SRE | SLOs, containment, chaos, incident response | SLO dashboard, circuit breaker config, chaos catalog |
| Eval engineer | SLIs, regression, test cases | Evaluation pipeline, regression set |
| Team lead | Governance, investment, review | SLO review, budget decisions, incident review |

### How it is executed

Assign each reliability duty to a specific role. No duty should be unowned; if a duty is not assigned, it will not be done. Review the role assignments quarterly: as the team grows and the system evolves, the assignments may need to change. Ensure that each role has the tools and the authority to fulfill its duties: the agent engineer needs the codebase access, the SRE needs the monitoring platform, the eval engineer needs the evaluation infrastructure, and the team lead needs the decision-making authority.



## Reliability Training Protocol

Reliability engineering is a skill that must be developed. New team members do not arrive with the ability to design circuit breakers, write compensation logic, or define SLOs. The reliability training protocol is the process by which the team develops these skills in new members and maintains them in existing members.

### New Member Onboarding

A new member should be introduced to the reliability framework in their first week. The onboarding covers the failure mode register, the recovery playbook, the containment configuration, the SLO dashboard, and the incident response protocol. The new member should read this document, review the system's reliability configuration, and shadow an on-call engineer during an incident (or a game day).

The onboarding should be practical, not theoretical. The new member should run a chaos experiment, observe a circuit breaker trip, write a recovery test, and participate in a post-incident review. The practical experience builds the intuition that theoretical knowledge cannot: the new member learns what a cascading failure looks like, how a circuit breaker trip feels, and why the error budget matters.

| Training Stage | Activity | Duration | Outcome |
|---|---|---|---|
| Week 1 | Read reliability framework, review config | 2 hours | Understand the framework |
| Week 2 | Shadow on-call engineer | 1 day | Observe incident response |
| Week 3 | Run a chaos experiment | 2 hours | Hands-on failure injection |
| Week 4 | Write a recovery test | 4 hours | Hands-on recovery code |
| Month 2 | Participate in game day | 4 hours | Multi-component failure |
| Month 3 | Take first on-call shift | 1 week | Independent response |

### How it is executed

Create a reliability onboarding checklist for new members. The checklist covers the reading, the shadowing, the hands-on exercises, and the on-call preparation. Assign a mentor to each new member: the mentor is responsible for guiding the new member through the onboarding and verifying that each stage is completed. Track the onboarding completion: if new members are consistently not completing the onboarding, the process is too long or the mentor is not available. Adjust the process based on the feedback.

### Continuing Education

Reliability engineering is not a one-time skill; it requires continuing education as the system evolves, the failure modes change, and the best practices advance. The continuing education includes quarterly reliability reviews (where the team reviews the SLOs and the reliability patterns), game days (where the team practices multi-component failures), and post-incident reviews (where the team learns from real failures).

The continuing education should also include external learning: reading the reliability engineering literature (the Google SRE book, the Site Reliability Workbook, the Release It! book), attending reliability conferences (SREcon, Velocity), and studying other systems' reliability practices (the aegis-agent repository, the Netflix chaos engineering practice). The external learning exposes the team to new patterns and new failure modes that may not be present in the current system but may appear as the system evolves.

### How it is executed

Schedule quarterly reliability reviews where the team reviews the SLOs, the error budgets, the incident trends, and the reliability patterns. The review is both a learning opportunity (the team learns from the past quarter's incidents) and a planning opportunity (the team plans the next quarter's reliability investments). Encourage the team to read the reliability literature and share learnings in the review. Track the continuing education: if the team is not participating in game days, reviews, or external learning, the reliability practice is stagnating, and the root cause should be addressed.


KEY: The checklists and protocols in this chapter are the operational layer that turns the reliability framework into daily engineering practice. They ensure that every deployment is verified, every incident is handled systematically, and every learning is captured and acted upon. The master reliability checklist is the single artifact that verifies the system's reliability is engineered, not improvised.

# Glossary and References {{#ch-glossary}}

GLOSSARY: Failure | An observed deviation from expected behavior: the system produced a wrong answer, called a tool with invalid arguments, or took too long.
GLOSSARY: Fault | The underlying cause of a failure: a bug, a misconfiguration, a network outage, or a model degradation.
GLOSSARY: Error | The manifestation of a fault in the system's state: a corrupted variable, a lost message, or a stale cache entry.
GLOSSARY: Reliability | The probability that the system operates correctly for a specified period under specified conditions.
GLOSSARY: Availability | The probability that the system is operational at any given instant.
GLOSSARY: Resilience | The ability to maintain acceptable service despite component failures.
GLOSSARY: Robustness | The ability to handle unexpected inputs and conditions without failing.
GLOSSARY: Semantic failure | A failure where the agent produces a technically valid but operationally wrong output.
GLOSSARY: Behavioral failure | A failure where the agent's behavior pattern is wrong: it loops, hallucinates, or calls tools in the wrong order.
GLOSSARY: Performance failure | A failure where the agent's output is correct but its delivery is unacceptable: too slow, too expensive, or too verbose.
GLOSSARY: Safety failure | A failure where the agent causes harm: leaks sensitive data, takes an irreversible destructive action, or violates policy.
GLOSSARY: Recovery action | Any action the system takes to restore correct behavior after a failure: retry, fall back, compensate, or escalate.
GLOSSARY: Compensation | A semantically meaningful undo: a logical reversal that restores the world to its prior state without technically undoing the action.
GLOSSARY: Circuit breaker | A component that stops calling a failing dependency to prevent cascading failures, with closed, open, and half-open states.
GLOSSARY: Bulkhead | A component that isolates resources so that a failure in one part of the system does not exhaust resources needed by other parts.
GLOSSARY: Timeout | A deadline after which an operation is abandoned and a failure is declared.
GLOSSARY: Error budget | The allowance for failures within an SLO: the difference between 100% reliability and the agreed target.
GLOSSARY: Burn rate | The rate at which the error budget is consumed relative to the sustainable rate.
GLOSSARY: SLI | Service level indicator: a quantitative measure of one aspect of service quality.
GLOSSARY: SLO | Service level objective: a target value for an SLI.
GLOSSARY: Saga | A sequence of local transactions where each transaction updates a single component and publishes an event, with compensating transactions for failures.
GLOSSARY: Idempotency | The property that an operation can be called multiple times without producing different results.
GLOSSARY: Idempotency key | A unique identifier sent with a call that the recipient uses to deduplicate, making non-idempotent calls safe to retry.
GLOSSARY: Exponential backoff | The practice of increasing the wait time between retries exponentially to avoid overwhelming a recovering dependency.
GLOSSARY: Jitter | Randomness added to the backoff wait time to prevent thundering herd synchronization.
GLOSSARY: Fallback | An alternative action that the system takes when the primary action fails.
GLOSSARY: Graceful degradation | The practice of reducing service quality rather than failing completely.
GLOSSARY: Escalation | The transfer of control from the agent to a human when the agent cannot resolve the failure.
GLOSSARY: Chaos engineering | The discipline of injecting failures into a system to verify that it survives them.
GLOSSARY: Game day | A scheduled exercise where the team runs a series of chaos experiments in a coordinated manner.
GLOSSARY: Hallucination | An output where the model generates information not supported by context, tools, or known facts.
GLOSSARY: Model drift | A gradual change in the model's behavior over time, caused by provider updates without notification.
GLOSSARY: Context window overflow | A failure where the agent's context exceeds the model's context window limit, causing truncation or degradation.
GLOSSARY: Cascading failure | A failure that spreads from one component to others, turning a local failure into a system-wide outage.
GLOSSARY: Deadlock | A condition where two or more processes are each waiting for a resource held by the other, and neither can proceed.
GLOSSARY: Livelock | A condition where two or more processes are repeatedly changing state in response to each other without making progress.
GLOSSARY: Transactional outbox | A pattern where an action is recorded locally before being delivered externally, separating execution from delivery.
GLOSSARY: Fail-closed | A design where the system defaults to the safest mode when a component is unavailable or invalid.
GLOSSARY: Fail-open | A design where the system proceeds as if the component were available when it is not, potentially enabling capabilities that should not be enabled.
GLOSSARY: Post-incident review | A structured, blameless review of an incident that identifies the root cause, contributing factors, and action items.
GLOSSARY: aegis-agent | A local-first cognitive twin CLI, available at https://github.com/aminazimi42-coder/aegis-agent, used as a living example throughout this document.

REFERENCES:
1. Google SRE Team. Site Reliability Engineering. https://sre.google/sre-book/table-of-contents/
2. Beyer, B., Jones, M., Petoff, J., Murphy, N. Site Reliability Workbook. https://sre.google/workbook/table-of-contents/
3. Nygard, M. Release It!: Design and Deploy Production-Ready Software. Pragmatic Bookshelf.
4. Richardson, C. Microservices Patterns. Manning Publications.
5. aegis-agent repository. https://github.com/aminazimi42-coder/aegis-agent
6. Feitelson, D., et al. Lessons Learned from the Netflix Chaos Engineering Practice. https://netflixtechblog.com/chaos-engineering-the-lessons-learned-6c1c0c1b6c1c
7. Beyer, B., et al. Custodial Engineering: How We Do SLOs at Google. https://sre.google/resources/practices-and-processes/
8. Baron, J. et al. Twilio Magic: A Guide to Incident Management. https://magic.twilio.com/
9. OpenTelemetry. OpenTelemetry Specification. https://opentelemetry.io/docs/specs/
10. Prometheus. Monitoring Best Practices. https://prometheus.io/docs/practices/
11. Zheng, L., et al. LLM-as-a-Judge: Evaluating LLMs with LLMs. https://arxiv.org/abs/2306.05685
12. Bai, Y., et al. Benchmarking LLMs with Human Ratings. https://arxiv.org/abs/2305.15025
13. Garcia, R., et al. A Survey on Large Language Model Reliability. https://arxiv.org/abs/2402.17011
