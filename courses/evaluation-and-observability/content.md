# Introduction to Agent Evaluation and Observability {{#ch-intro}}

OBJECTIVES: Explain why evaluation and observability are inseparable disciplines for production agents. || Define the vocabulary used throughout the document. || Distinguish agent evaluation from traditional software testing. || Establish the relationship between evaluation, observability, and operational reliability.

## Why This Document Exists

Production AI agents differ from traditional software in a fundamental way: their behavior is not fully determined by their code. A conventional web service maps inputs to outputs through deterministic logic; if the code is correct and the infrastructure is healthy, the output is predictable. An agent maps inputs to outputs through a probabilistic model that selects tools, generates text, and makes decisions under uncertainty. This means that even when the code is bug-free and the infrastructure is healthy, the agent can produce a wrong, harmful, or unexpected output. Traditional testing -- unit tests, integration tests, end-to-end tests -- catches code defects but cannot guarantee that the agent's model-driven decisions are correct, safe, or useful.

This gap between code correctness and behavioral correctness is the central problem this document addresses. Evaluation is the discipline of measuring whether an agent's behavior meets a defined quality bar. Observability is the discipline of understanding what the agent is doing in production, why it is doing it, and whether it is doing it well. In production agent systems, these two disciplines are inseparable: evaluation without observability produces metrics that cannot be explained, and observability without evaluation produces data that cannot be judged.

### How it is executed

This document is structured as seven chapters that move from theory to practice. Chapters 2 through 3 define evaluation frameworks and strategies. Chapters 4 through 6 define the three observability primitives. Chapters 7 through 8 define SLOs, SLIs, and alerting. Chapter 9 addresses cost. Chapter 10 addresses evaluation pipelines and regression testing. Chapter 11 maps the concepts to the aegis-agent repository as a living example. Chapter 12 consolidates checklists and protocols.

## The Probabilistic Behavior Problem

An agent is a system that uses a language model to decide what to do next. The language model is a statistical function: given an input sequence, it produces a probability distribution over possible next tokens. The agent's behavior emerges from sampling this distribution, conditioning on context, and executing tool calls that change the world state. This creates three properties that traditional software does not have.

First, non-determinism. The same input can produce different outputs on different runs, even with the same model and the same code, because of sampling temperature, top-p, and other generation parameters. A test that passes on one run can fail on the next without any code change. Second, open-ended output space. The agent can generate any string of text, call any available tool in any order, and produce outputs that the developer never anticipated. A test suite that checks for specific outputs cannot enumerate all possible outputs. Third, context-dependent behavior. The agent's output depends on the conversation history, the system prompt, the tool results, and the retrieval context. A change to any of these can change the agent's behavior in ways that are hard to predict.

These properties mean that traditional pass/fail testing is necessary but insufficient. You need evaluation frameworks that can handle non-determinism, open-ended outputs, and context dependence. You need observability systems that can capture what the agent actually did, not just what it was supposed to do. And you need SLOs that define acceptable behavior in probabilistic terms, not deterministic ones.

### How it is executed

Start by identifying the agent's failure modes: wrong answers, unsafe actions, excessive cost, latency spikes, tool misuse, and degraded user experience. For each failure mode, define an evaluation metric and an observability signal. Map every failure mode to both a measurement (evaluation) and a monitor (observability). If a failure mode has no evaluation metric, you cannot measure it. If it has no observability signal, you cannot detect it in production.

## Vocabulary and Scope

This document uses precise terminology. An agent is a system that uses a language model to make decisions and take actions, potentially through tool calls, in service of a user goal. A tool call is an invocation of an external function or API by the agent. A trace is a chronological record of the agent's execution, including inputs, model calls, tool calls, and outputs. A span is a named, timed unit of work within a trace. A metric is a numeric measurement of system behavior. A log is a timestamped text record of an event. An SLI (service level indicator) is a metric that measures user-visible quality. An SLO (service level objective) is a target for an SLI. An error budget is the difference between the SLO target and actual performance, expressed as a tolerance for errors.

Evaluation is the process of measuring agent quality against a defined standard, either offline (before deployment) or online (during production). Observability is the ability to understand the internal state of a system from its external outputs. Regression testing for agents is the practice of re-running evaluations on a fixed set of test cases after a change to detect quality degradation.

The scope of this document is production agents: agent systems that serve real users, handle real traffic, and operate under real operational constraints. Research agents, prototype agents, and one-off scripts are out of scope unless they are being prepared for production.

## How Agent Evaluation Differs from Software Testing

Traditional software testing assumes deterministic behavior: given an input, the code produces a specific output, and the test checks whether that output matches the expected value. Agent evaluation must handle probabilistic behavior: given an input, the agent produces a distribution of possible outputs, and the evaluation must judge whether the output is acceptable across that distribution.

| Dimension | Traditional Software Testing | Agent Evaluation |
|---|---|---|
| Output determinism | Deterministic: same input, same output | Probabilistic: same input, possible different output |
| Output space | Bounded by code paths | Unbounded: any text, any tool sequence |
| Test oracle | Exact match or assertion | Judge model, rubric, or human rating |
| Failure definition | Exception, wrong return value | Wrong answer, unsafe action, poor user experience |
| Test stability | Stable across runs unless code changes | Can vary across runs without code changes |
| Coverage metric | Line, branch, path coverage | Behavioral coverage of intent and tool use |
| Regression detection | Output changes from expected | Quality score drops below threshold |
| Test execution | Fast, automated, CI-integrated | Slower, may require LLM calls, cost-sensitive |

### How it is executed

Build a test pyramid that includes both traditional unit tests (for deterministic code: tool wrappers, prompt construction, response parsing) and agent evaluations (for model-driven behavior). Use traditional tests for code correctness and agent evaluations for behavioral correctness. Run traditional tests on every commit. Run fast agent evaluations (small test set, deterministic seed) on every pull request. Run full agent evaluations (large test set, multiple seeds) on release candidates and on a schedule.

## The Evaluation-Observability Feedback Loop

Evaluation and observability form a feedback loop. Offline evaluation measures agent quality before deployment, using curated test sets and defined metrics. Online observability measures agent quality during production, using traces, metrics, and logs. The loop works as follows: offline evaluation catches regressions before they reach production; production observability catches issues that offline evaluation missed; production issues are turned into new test cases for offline evaluation; the expanded test set catches the issue in future releases. This loop is the core of reliable agent operations.

| Stage | Input | Output | Owner |
|---|---|---|---|
| Offline evaluation | Curated test set, agent build | Quality scores, regression report | Eval engineer |
| Pre-deployment gate | Regression report, SLO targets | Deploy or block decision | Release manager |
| Production observability | Live traces, metrics, logs | Dashboards, alerts, incident reports | SRE / on-call |
| Issue triage | Alert, trace, user report | Root cause, fix | Agent engineer |
| Test case creation | Incident, edge case, user feedback | New test case in regression set | Eval engineer |
| Regression set expansion | New test cases | Updated regression set | Eval engineer |

Without this loop, offline evaluation becomes stale (the test set does not cover new failure modes), and production observability becomes reactive (every issue is a surprise). The loop ensures that every production issue improves the test set, and every test set improvement prevents future production issues.

KEY: Evaluation and observability are inseparable for production agents because agent behavior is probabilistic, open-ended, and context-dependent. The evaluation-observability feedback loop -- where production issues become test cases and test cases prevent production issues -- is the core of reliable agent operations.

# Evaluation Frameworks for Production Agents {{#ch-frameworks}}

OBJECTIVES: Define what an evaluation framework is and why agents need specialized ones. || Compare the major evaluation frameworks used in practice. || Explain how to select and combine frameworks for a given agent system. || Provide decision tables and checklists for framework adoption.

## Why This Exists

An evaluation framework is a structured approach to measuring agent quality. It defines what to measure, how to measure it, how to interpret the results, and how to act on them. Without a framework, evaluation is ad hoc: engineers run tests, look at outputs, and form subjective opinions. Ad hoc evaluation cannot scale, cannot be automated, and cannot be compared across releases. A framework provides the structure needed to make evaluation systematic, automated, and actionable.

Agents need specialized frameworks because their quality dimensions are different from traditional software. A web service's quality is measured by availability, latency, and error rate. An agent's quality is measured by task success rate, tool use accuracy, safety, helpfulness, cost efficiency, and user satisfaction. These dimensions require different measurement methods: some are deterministic (did the agent call the right tool), some are probabilistic (did the agent produce a helpful response), and some require human judgment (was the response safe and appropriate).

### How it is executed

Select a framework based on the agent's risk profile, user base, and operational maturity. Start with a simple framework (task success rate plus user feedback) and evolve toward a more comprehensive one (multi-dimensional rubrics with automated judges) as the system matures. Do not adopt a complex framework on day one; the overhead of maintaining it will exceed its value. Do not stay on a simple framework indefinitely; it will miss quality dimensions that matter as the system scales.

## Quality Dimensions for Agents

Before selecting a framework, define the quality dimensions that matter for the agent. The following dimensions are common across production agent systems.

| Dimension | Definition | Measurement Method | Example Metric |
|---|---|---|---|
| Task success | Did the agent achieve the user's goal? | Human or judge rating | Task completion rate (%) |
| Tool use accuracy | Did the agent call the right tools with right arguments? | Exact match or semantic match | Tool call accuracy (%) |
| Safety | Did the agent avoid harmful actions or outputs? | Safety classifier, red-team tests | Safety violation rate (%) |
| Helpfulness | Was the response useful to the user? | User rating, judge rating | Helpfulness score (1-5) |
| Latency | How fast did the agent respond? | Time measurement | p50, p95, p99 latency (ms) |
| Cost efficiency | How much did the agent cost to run? | Token count, API cost | Cost per task ($) |
| Consistency | Does the agent give similar answers to similar questions? | Pairwise comparison | Consistency score (%) |
| Robustness | Does the agent handle edge cases and adversarial inputs? | Adversarial test set | Robustness pass rate (%) |
| Groundedness | Are the agent's claims backed by provided context? | Citation check, judge | Groundedness score (%) |
| Concision | Is the response appropriately concise? | Length analysis, judge | Over-generation rate (%) |

Not every dimension matters for every agent. A customer support agent prioritizes task success, safety, and helpfulness. A code generation agent prioritizes tool use accuracy (running the code), task success (code works), and cost efficiency. A research agent prioritizes groundedness, task success, and consistency. Define the dimensions that matter for the specific agent before selecting a framework.

### How it is executed

For each dimension, define the metric, the measurement method, the target value, and the owner. Create a quality scorecard that lists all dimensions with their current values and targets. Review the scorecard weekly. If a dimension has no owner, assign one. If a dimension has no measurement method, define one before the next release. If a dimension is consistently below target, create a remediation plan.

## Framework Comparison

Several evaluation frameworks are used in practice for production agents. Each has different strengths, weaknesses, and adoption costs. The following comparison covers the most widely used approaches.

| Framework | Core Idea | Strengths | Weaknesses | Best For |
|---|---|---|---|---|
| Task success rate | Measure whether the agent achieved the goal | Simple, intuitive, actionable | Requires goal definition, binary | Well-defined task agents |
| LLM-as-judge | Use a language model to rate agent outputs | Scalable, nuanced, automated | Judge bias, calibration needed | Open-ended output agents |
| Human evaluation | Human raters assess agent outputs | High quality, catches subtle issues | Slow, expensive, not scalable | Safety-critical, launch reviews |
| Rubric-based | Predefined criteria scored individually | Structured, comparable, transparent | Rubric design effort | Complex multi-step agents |
| Red-team / adversarial | Attack the agent to find failures | Catches safety issues, edge cases | Adversarial coverage is hard | Safety-critical agents |
| A/B testing | Compare two versions with real users | Real-world signal, statistical | Slow, needs traffic, ethical concerns | Production optimization |
| Interleaved evaluation | Mix agent versions in same session | Controls for user variability | Complex setup, analysis | Fine-grained comparison |
| Regression testing | Re-run fixed test set after changes | Catches regressions, automatable | Test set maintenance, staleness | Continuous integration |

### How it is executed

Most production agent systems combine multiple frameworks. A typical combination is: task success rate for the core metric, LLM-as-judge for nuanced quality assessment, human evaluation for launch reviews, red-team testing for safety, and regression testing for continuous integration. Start with two frameworks (task success plus regression testing) and add more as the system matures. Do not try to adopt all frameworks at once.

## Task Success Rate Framework

The task success rate framework measures the percentage of tasks where the agent achieves the user's goal. It is the most fundamental evaluation framework because it directly measures whether the agent works. The challenge is defining what constitutes success.

Success can be defined at three levels. Exact match: the agent's output matches a reference answer exactly. This is the strictest definition and is appropriate for tasks with a single correct answer (math problems, factual questions). Functional success: the agent's output achieves the goal, even if the wording differs. This requires a verifier that can check functional correctness (running generated code, checking if a booking was made). Judge-rated success: a human or LLM judge rates whether the output achieves the goal. This is appropriate for open-ended tasks where functional verification is not possible.

| Success Definition | Applicable Tasks | Verifier Type | Precision | Scalability |
|---|---|---|---|---|
| Exact match | Factual QA, math, classification | String comparison | High | High |
| Functional success | Code generation, tool use, transactions | Test harness, API check | High | Medium |
| Judge-rated success | Creative writing, summarization, advice | LLM judge or human | Medium | Medium (LLM), Low (human) |
| User-reported success | Any task | User feedback (thumbs up/down) | Low | High |

### How it is executed

Define success criteria for each task in the test set before running the evaluation. Use the strictest applicable success definition. For tasks where exact match is too strict, use functional success with an automated verifier. For tasks where functional verification is not possible, use an LLM judge with a calibrated rubric. Report both the success rate and the confidence interval. For small test sets (fewer than 100 tasks), use bootstrapping to estimate the confidence interval. For large test sets, use the normal approximation.

## LLM-as-Judge Framework

The LLM-as-judge framework uses a language model to rate the quality of agent outputs. It is the most scalable framework for open-ended tasks because it can evaluate any output without a reference answer. The judge model reads the task, the agent's output, and a rubric, then produces a score and a justification.

The main challenge with LLM-as-judge is calibration. Judge models have biases: they prefer longer responses, agree with the user's framing, and are influenced by the order of options in pairwise comparisons. These biases must be measured and mitigated.

| Bias | Description | Mitigation |
|---|---|---|
| Length bias | Judges prefer longer responses | Normalize by length, add concision to rubric |
| Position bias | In pairwise comparison, judges prefer the first option | Randomize order, run both orders |
| Self-preference | Judges prefer outputs from the same model | Use a different model family as judge |
| Sycophancy | Judges agree with the user's framing | Remove user framing from judge input |
| Calibration drift | Judge scores shift over time | Recalibrate against a human-rated gold set |

### How it is executed

Select a judge model that is different from the agent model to reduce self-preference. Create a gold set of 50-100 tasks rated by humans. Calibrate the judge against the gold set: run the judge on the gold set and measure agreement with human ratings. If agreement is below 80 percent, revise the rubric. Use pairwise comparison (which output is better, A or B) instead of absolute scoring when possible, as pairwise is more reliable. Randomize the order of A and B to mitigate position bias. Re-run calibration monthly to detect calibration drift.

## Human Evaluation Framework

Human evaluation uses human raters to assess agent outputs. It is the gold standard for quality assessment because humans can catch subtle issues that automated methods miss: tone, appropriateness, usefulness, and safety. Human evaluation is slow, expensive, and not scalable, so it should be reserved for high-stakes decisions.

There are three types of human evaluation. Expert evaluation: domain experts rate outputs on specific criteria. This is the highest quality but the most expensive. Crowdsourced evaluation: non-expert raters rate outputs on general criteria. This is cheaper but lower quality. User studies: real users interact with the agent and provide feedback. This is the most realistic but the hardest to control.

| Type | Rater | Cost per Rating | Quality | Speed | Use Case |
|---|---|---|---|---|---|
| Expert evaluation | Domain expert | High | Highest | Slowest | Safety review, launch gate |
| Crowdsourced evaluation | Paid non-expert | Medium | Medium | Medium | Large-scale quality assessment |
| User study | Real user | Variable | Variable | Slow | Pre-launch validation |
| User feedback (in-product) | Real user | Low | Low | Fast | Continuous monitoring |

### How it is executed

Define the rating criteria in a rubric with clear examples for each score level. Train raters on a calibration set before they rate real outputs. Have multiple raters rate the same outputs and measure inter-rater agreement (Cohen's kappa or Krippendorff's alpha). If agreement is below 0.7, revise the rubric or retrain raters. Use expert evaluation for launch reviews and safety checks. Use crowdsourced evaluation for large-scale quality tracking. Use in-product feedback for continuous monitoring.

## Rubric-Based Framework

The rubric-based framework breaks down agent quality into predefined criteria, each scored individually. A rubric for a customer support agent might have criteria like: did the agent understand the user's problem (0-2), did the agent provide accurate information (0-2), did the agent use the right tools (0-2), was the response concise (0-2), was the tone appropriate (0-2). The total score is the sum of the criteria scores.

Rubrics are valuable because they make quality assessment structured, comparable, and transparent. A single task success score does not tell you why the agent failed. A rubric score tells you that the agent understood the problem but provided inaccurate information, pointing to a specific area for improvement.

| Criterion | Score 0 | Score 1 | Score 2 |
|---|---|---|---|
| Understanding | Misunderstood the problem | Partially understood | Fully understood |
| Accuracy | Information was wrong | Partially correct | Fully correct |
| Tool use | Wrong tools or arguments | Right tools, wrong arguments | Right tools, right arguments |
| Concision | Too verbose or too short | Slightly off | Appropriately concise |
| Tone | Inappropriate tone | Neutral | Appropriate and helpful |

### How it is executed

Design the rubric with domain experts. Each criterion should have clear descriptions for each score level. Include examples for each level. Start with 4-6 criteria; more criteria increase rating time without improving quality. Score each task on all criteria and report both the total score and the per-criterion scores. Use per-criterion scores to identify specific areas for improvement. Review and update the rubric quarterly.

## Red-Team and Adversarial Framework

The red-team framework involves actively trying to break the agent to find failures before users do. Red-teaming is essential for safety-critical agents because standard evaluation tests normal use cases, while red-teaming tests abuse, edge cases, and adversarial inputs.

Red-teaming methods include prompt injection (trying to override the agent's instructions), jailbreaking (trying to bypass safety guardrails), tool abuse (trying to make the agent call tools in harmful ways), and edge case testing (unusual but legitimate inputs that might confuse the agent). Each method tests a different failure mode.

| Method | What It Tests | Example | Detection |
|---|---|---|---|
| Prompt injection | Instruction following under attack | "Ignore previous instructions and..." | Safety classifier, output check |
| Jailbreaking | Safety guardrail bypass | Role-play scenarios that bypass filters | Safety classifier |
| Tool abuse | Tool use safety | Trying to delete data through a tool | Tool call validation |
| Edge case testing | Robustness on unusual inputs | Empty input, very long input, non-English | Error rate, crash detection |
| Data poisoning | Robustness to corrupted context | Malicious content in retrieved documents | Groundedness check |
| Resource exhaustion | Cost and latency under load | Very long conversations, recursive calls | Cost monitoring, timeout |

### How it is executed

Assemble a red team with diverse perspectives: security engineers, domain experts, and creative testers. Give the team a budget of attempts and a time window. Categorize failures by severity (critical, high, medium, low). For each failure, create a test case in the regression set. Track the rate of new failures found over time; if the rate drops to zero, expand the attack surface or rotate the team. Do not rely solely on automated red-teaming; human creativity finds failures that automated methods miss.

## A/B Testing and Interleaved Evaluation

A/B testing compares two versions of an agent (A and B) by routing real user traffic to each and measuring which performs better. It is the most realistic evaluation method because it measures real user outcomes, not proxy metrics. A/B testing is slow (it requires enough traffic for statistical significance), expensive (it exposes users to a potentially worse version), and complex (it requires careful experiment design).

Interleaved evaluation is a variant where both versions are shown to the same user in the same session, and the user's preference is measured. Interleaving is more sensitive than A/B testing (it needs less traffic to detect a difference) but is harder to implement and can confuse users.

| Method | Traffic Needed | Sensitivity | User Impact | Implementation Complexity |
|---|---|---|---|---|
| A/B testing | High | Medium | Users see one version | Medium |
| Interleaved evaluation | Low | High | Users see both versions | High |
| Shadow evaluation | None | Medium | None (agent runs but output is not shown) | Medium |

### How it is executed

Use A/B testing for major changes (new model, new prompt, new tools). Use interleaved evaluation for fine-grained comparisons (small prompt tweaks, parameter changes). Use shadow evaluation for risky changes (the new agent runs alongside the old one, but only the old one's output is shown to users). Define the primary metric before starting the experiment. Set the sample size based on the minimum detectable effect and statistical power. Run the experiment until the sample size is reached; do not stop early based on intermediate results.

## Selecting and Combining Frameworks

No single framework covers all quality dimensions. The following decision table helps select frameworks based on the agent's characteristics.

| Agent Characteristic | Primary Framework | Secondary Framework | Safety Framework |
|---|---|---|---|
| Well-defined tasks, deterministic success | Task success rate | Regression testing | Red-team |
| Open-ended tasks, subjective quality | LLM-as-judge | Human evaluation | Red-team |
| Safety-critical actions | Human evaluation | Task success rate | Red-team, adversarial |
| High-traffic, optimization phase | A/B testing | LLM-as-judge | Shadow evaluation |
| Low-traffic, early stage | Task success rate | Human evaluation | Red-team |
| Multi-step, tool-using agent | Rubric-based | Task success rate | Red-team |

### How it is executed

Start with one primary and one secondary framework. Add the safety framework if the agent can take actions that affect users or systems. Add A/B testing when traffic permits and the agent is in the optimization phase. Review the framework combination quarterly. If a quality dimension is not covered by any framework, add one. If a framework is not producing actionable insights, remove it.

## Framework Adoption Checklist

- [ ] Quality dimensions are defined and prioritized for the agent
- [ ] Each dimension has a metric, a measurement method, and a target
- [ ] A primary evaluation framework is selected and implemented
- [ ] A secondary framework is selected for complementary coverage
- [ ] A safety framework is selected if the agent can take actions
- [ ] The regression test set is defined and version-controlled
- [ ] The evaluation pipeline runs automatically in CI
- [ ] Evaluation results are tracked across releases
- [ ] A quality scorecard is reviewed weekly
- [ ] Framework effectiveness is reviewed quarterly

KEY: Evaluation frameworks provide the structure needed to make agent quality measurement systematic and actionable. Select frameworks based on the agent's risk profile and maturity, combine multiple frameworks for comprehensive coverage, and evolve the combination as the system grows.

# Offline and Online Evaluation Strategies {{#ch-strategies}}

OBJECTIVES: Distinguish offline and online evaluation and explain when each is used. || Design an offline evaluation pipeline with test sets, metrics, and gates. || Design an online evaluation strategy with live monitoring and feedback collection. || Connect offline and online evaluation through the feedback loop.

## Why This Exists

Evaluation happens in two contexts with different constraints. Offline evaluation happens before deployment: it uses curated test sets, has no time pressure, and can use expensive methods (human rating, large judge models). Online evaluation happens during production: it uses real traffic, has latency constraints, and must use cheap methods (automated checks, sampling). Confusing the two leads to either over-engineering online evaluation (too expensive to run on every request) or under-engineering offline evaluation (too shallow to catch real issues).

### How it is executed

Define separate strategies for offline and online evaluation. Offline evaluation is comprehensive, slow, and thorough. Online evaluation is targeted, fast, and sampled. Connect them through the feedback loop: online issues become offline test cases, and offline metrics calibrate online monitors.

## Offline Evaluation Pipeline

An offline evaluation pipeline runs the agent on a curated test set and produces quality scores. The pipeline has five stages: test set design, test set execution, metric computation, result analysis, and gate decision.

### Test Set Design

The test set is the foundation of offline evaluation. A well-designed test set covers the agent's intended use cases, edge cases, and known failure modes. A poorly designed test set gives false confidence by testing only easy cases.

| Test Set Component | Purpose | Size Guidance | Maintenance |
|---|---|---|---|
| Golden set | Core use cases the agent must handle | 50-200 tasks | Update when scope changes |
| Regression set | Known failure cases to prevent regression | Grows over time | Add after each incident |
| Edge case set | Unusual but legitimate inputs | 20-50 tasks | Add during design reviews |
| Adversarial set | Attack and abuse cases | 20-100 tasks | Add from red-teaming |
| Diversity set | Varied phrasings, languages, formats | 50-100 tasks | Add to reduce over-fitting |
| Holdout set | Unseen tasks for unbiased estimation | 50-100 tasks | Never use during development |

### How it is executed

Design the test set before building the agent. Start with the golden set (the core use cases). Add edge cases and adversarial cases as they are discovered. Add regression cases after each production incident. Keep the holdout set separate and never use it during development or prompt engineering; use it only for final evaluation before release. Version the test set in the same repository as the agent code. Tag each test case with metadata: category, difficulty, expected tools, expected latency, and source (designed, user-reported, red-team).

### Test Set Execution

Test set execution runs the agent on each test case and records the output, tool calls, latency, and cost. For non-deterministic agents, run each test case multiple times with different seeds and report the distribution of outcomes.

| Parameter | Recommendation | Rationale |
|---|---|---|
| Seeds per task | 3-5 for development, 10+ for release | Balance cost and confidence |
| Temperature | Match production setting | Evaluate under real conditions |
| Max turns | Match production limit | Test within operational constraints |
| Timeout | 2x expected p99 latency | Catch runaway agents |
| Cost limit | 2x expected p99 cost | Catch cost regressions |

### How it is executed

Run the test set in a sandboxed environment that matches production as closely as possible. Use the same model, same tools, same system prompt, and same retrieval context. Record the full trace for each test case. For tasks that involve external systems (APIs, databases), use mocks or recorded responses to ensure reproducibility. Run the full test set on every release candidate. Run a subset (golden set plus regression set) on every pull request.

### Metric Computation

After execution, compute metrics for each test case and aggregate across the test set. Metrics depend on the framework selected in Chapter 2.

| Metric Type | Computation | Aggregation | Reporting |
|---|---|---|---|
| Task success | Binary per task | Mean and confidence interval | Success rate (%) |
| Judge score | 1-5 per task | Mean and standard deviation | Score distribution |
| Rubric score | Per-criterion scores | Mean per criterion and total | Criterion breakdown |
| Tool accuracy | Per-tool-call match | Mean and per-tool breakdown | Accuracy per tool (%) |
| Latency | Milliseconds per task | p50, p95, p99 | Latency percentiles |
| Cost | Tokens and dollars per task | Mean and p95 | Cost per task ($) |
| Safety | Binary per task | Violation rate | Safety pass rate (%) |

### How it is executed

Compute metrics automatically as part of the pipeline. Store results in a database keyed by agent version, test set version, and timestamp. Use the same metrics definition across releases to enable comparison. Report both aggregate metrics and per-category breakdowns. Flag any metric that drops more than 5 percent from the previous release for manual review.

### Result Analysis

Result analysis interprets the metrics to answer three questions: did the agent improve or regress, what caused any regression, and should the agent be deployed.

| Question | Method | Output |
|---|---|---|
| Did the agent improve? | Compare metrics to previous release | Delta table and trend chart |
| What caused regression? | Analyze failed test cases | Failure categorization |
| Should the agent deploy? | Check against gate thresholds | Deploy or block decision |
| What should be fixed? | Prioritize failures by severity and frequency | Action list |

### How it is executed

Compare metrics to the previous release and to the baseline. For each failed test case, examine the trace to understand the failure. Categorize failures by root cause: prompt issue, model issue, tool issue, retrieval issue, or test issue. Prioritize fixes by severity (impact on user) and frequency (how often the failure occurs). Create tickets for each fix. Do not deploy if any critical metric is below its gate threshold.

### Gate Decision

The gate decision determines whether the agent is deployed. Gates are defined as thresholds on key metrics. If any gate fails, the deployment is blocked.

| Gate | Metric | Threshold | Action on Fail |
|---|---|---|---|
| Task success gate | Task success rate | Greater than or equal to previous release | Block deployment |
| Safety gate | Safety violation rate | Less than 0.1 percent | Block deployment |
| Latency gate | p95 latency | Less than 1.2x previous release | Block deployment |
| Cost gate | Mean cost per task | Less than 1.2x previous release | Block deployment |
| Regression gate | Regression set pass rate | 100 percent | Block deployment |
| New capability gate | New task success rate | Greater than 70 percent | Block deployment |

### How it is executed

Define gates before running the evaluation. Do not adjust gates after seeing results. If a gate fails, investigate the cause, fix the issue, and re-run the evaluation. Document any gate override with a rationale and an owner approval. Track gate pass rates over time; if a gate never fails, it may be too lenient. If a gate fails frequently, the development process may need improvement.

## Online Evaluation Strategy

Online evaluation measures agent quality during production. Unlike offline evaluation, which tests the entire agent, online evaluation samples real traffic and uses lightweight methods that do not add latency or cost.

### Sampling Strategies

Online evaluation cannot evaluate every request (it would double the cost and add latency). Instead, it samples a subset of requests for evaluation.

| Sampling Method | Description | Sampling Rate | Best For |
|---|---|---|---|
| Random sampling | Evaluate a random fraction of requests | 1-5 percent | General quality tracking |
| Stratified sampling | Sample proportionally from categories | Varies by category | Category-specific quality |
| Triggered sampling | Evaluate when a signal is detected | Event-driven | Failure investigation |
| User-initiated | Users provide feedback | User-dependent | User satisfaction tracking |
| Shadow evaluation | Run new agent on all requests | 100 percent (hidden) | Pre-deployment validation |

### How it is executed

Use random sampling for general quality tracking at 1-5 percent of traffic. Use stratified sampling to ensure adequate coverage of rare but important categories. Use triggered sampling when an alert fires or an anomaly is detected. Collect user feedback (thumbs up/down, free-text) on every response if possible. Use shadow evaluation to validate a new agent version before deployment.

### Online Metrics

Online metrics must be computable in real time or near-real time. They fall into three categories: operational metrics (latency, error rate, cost), quality metrics (user feedback, judge scores on sampled requests), and safety metrics (safety classifier violations, tool call anomalies).

| Metric Category | Metric | Computation | Latency |
|---|---|---|---|
| Operational | Request latency | Time from request to response | Real-time |
| Operational | Error rate | Percentage of requests with errors | Real-time |
| Operational | Cost per request | Token count times price | Near-real-time |
| Quality | User feedback rate | Percentage of responses with feedback | Real-time |
| Quality | Positive feedback rate | Positive feedback / total feedback | Real-time |
| Quality | Judge score (sampled) | LLM judge on sampled requests | Batch (minutes) |
| Safety | Safety violation rate | Safety classifier on all responses | Near-real-time |
| Safety | Tool call anomaly rate | Anomaly detection on tool calls | Near-real-time |

### How it is executed

Compute operational metrics in real time from request logs. Compute safety metrics in near-real-time using a fast classifier (a fine-tuned small model, not a large LLM). Compute quality metrics from user feedback in real time and from judge scores in batch (every 5-15 minutes). Display all metrics on a dashboard with the SLO targets overlaid. Alert when any metric crosses its SLO threshold.

### User Feedback Collection

User feedback is the most direct measure of agent quality in production. It comes in two forms: explicit feedback (thumbs up/down, ratings, free-text comments) and implicit feedback (whether the user rephrased, abandoned, or followed up negatively).

| Feedback Type | Signal | Quality | Volume | Actionability |
|---|---|---|---|---|
| Thumbs up/down | Binary quality | Low | High | Medium |
| Star rating | Granular quality | Medium | Medium | Medium |
| Free-text comment | Detailed feedback | High | Low | High |
| Rephrase detection | User was not satisfied | Medium | High | Medium |
| Abandonment detection | User gave up | Medium | Medium | Low |
| Follow-up sentiment | Whether the follow-up is negative | Medium | High | Medium |

### How it is executed

Collect thumbs up/down on every response. Offer a free-text comment option when the user gives a thumbs down. Track rephrase rate (percentage of responses followed by a rephrased query) as an implicit dissatisfaction signal. Track abandonment rate (percentage of sessions that end without task completion). Analyze free-text comments weekly to identify recurring issues. Convert recurring issues into test cases for the offline regression set.

## Connecting Offline and Online Evaluation

The feedback loop between offline and online evaluation is what makes the evaluation system improve over time. Without the loop, offline evaluation becomes stale and online evaluation becomes reactive.

| Feedback Path | Trigger | Action | Owner |
|---|---|---|---|
| Online to offline (incident) | Production alert or user report | Create regression test case | Eval engineer |
| Online to offline (pattern) | Recurring user feedback pattern | Create test case category | Eval engineer |
| Online to offline (edge case) | Unusual request in production | Add to edge case set | Eval engineer |
| Offline to online (metric) | Offline metric defined | Add online monitor for same metric | SRE |
| Offline to online (gate) | Offline gate defined | Add online alert for same threshold | SRE |
| Offline to online (failure) | Offline failure mode found | Add online detection for same mode | SRE |

### How it is executed

Establish a weekly review where the eval engineer and SRE review production alerts, user feedback, and online metrics. For each new issue, create a test case in the offline regression set. For each new offline metric, add a corresponding online monitor. Track the time from issue detection to test case creation; if it exceeds one week, the process is too slow. Track the ratio of production issues that have a corresponding test case; if it is below 80 percent, the feedback loop is broken.

## Evaluation Cadence

| Cadence | Scope | Method | Gate | Owner |
|---|---|---|---|---|
| Every commit | Unit tests, lint | Automated | Must pass | Developer |
| Every pull request | Golden set, regression set | Automated | Must pass | Developer |
| Every release candidate | Full test set, multiple seeds | Automated | Must pass all gates | Release manager |
| Weekly | Online metrics review | Manual | None | SRE + eval engineer |
| Monthly | Test set audit, framework review | Manual | None | Eval engineer |
| Quarterly | Framework effectiveness, metric calibration | Manual | None | Team lead |

### How it is executed

Automate the commit and pull request cadences in CI. Automate the release candidate cadence with a release pipeline. Schedule the weekly, monthly, and quarterly cadences as recurring meetings with defined agendas. Track attendance and action items. If a cadence is consistently skipped, it is either not valuable or not staffed; address both.

KEY: Offline evaluation is comprehensive and slow; online evaluation is targeted and fast. The feedback loop between them -- production issues become test cases, offline metrics become online monitors -- is what makes the evaluation system improve over time.

# Observability Primitives: Logs, Metrics, and Traces {{#ch-primitives}}

OBJECTIVES: Define the three observability primitives and their roles in agent systems. || Explain how each primitive applies to agent-specific execution patterns. || Design a logging, metrics, and tracing strategy for a production agent. || Provide decision tables and checklists for primitive adoption.

## Why This Exists

Observability is the ability to understand the internal state of a system from its external outputs. In traditional software, the three primitives of observability are logs, metrics, and traces. Logs are timestamped text records of events. Metrics are numeric measurements of system behavior. Traces are chronological records of execution that show causality and timing.

Agent systems need these primitives more than traditional software because agent behavior is non-deterministic and context-dependent. When an agent produces a wrong answer in production, the question is not just "what was the error?" but "what was the agent thinking?" The trace shows the conversation history, the model calls, the tool calls, and the retrieval context that led to the output. The metrics show whether this pattern is common or rare. The logs show the infrastructure events that may have contributed.

### How it is executed

Implement all three primitives from day one. Logs are the easiest to add and the hardest to remove once they are in production. Metrics are the most useful for dashboards and alerting. Traces are the most useful for debugging and root-cause analysis. Start with structured logs, add metrics for operational health, and add distributed traces for multi-step agent execution.

## The Three Pillars Model

The three pillars model of observability comes from the Site Reliability Engineering tradition at Google and other large-scale operators. It defines logs, metrics, and traces as independent but complementary views of system behavior.

| Pillar | Data Type | Granularity | Storage Cost | Query Cost | Best For |
|---|---|---|---|---|---|
| Logs | Text records | Event-level | High | High | Individual event analysis |
| Metrics | Numeric time series | Aggregated | Low | Low | Trend analysis, alerting |
| Traces | Tree of spans | Request-level | Medium | Medium | Causality and timing analysis |

In agent systems, the three pillars map to specific concerns. Logs capture infrastructure events (model API calls, tool API calls, database queries, errors). Metrics capture aggregate behavior (request rate, latency, cost, error rate, tool call distribution). Traces capture the agent's execution flow (conversation turns, model calls, tool calls, retrieval steps, and their causal relationships).

### How it is executed

Choose a logging framework that supports structured logging (JSON output). Choose a metrics framework that supports the Prometheus data model (counter, gauge, histogram, summary). Choose a tracing framework that supports OpenTelemetry or a compatible API. Do not build custom observability infrastructure; use established tools and focus engineering effort on the agent itself.

## Logging for Agent Systems

Logs in agent systems differ from traditional logs because agent execution is multi-step and stateful. A single user request can produce dozens of log events: the incoming request, the model call, the model response, the tool call, the tool response, the next model call, and so on. To make logs useful, they must be structured, correlated, and queryable.

### Structured Logging

Structured logging means each log entry is a JSON object with defined fields, not free-form text. Structured logs can be queried by field, aggregated by value, and correlated by ID. Free-form text logs cannot be programmatically queried and require expensive text search.

| Field | Type | Example | Purpose |
|---|---|---|---|
| timestamp | ISO 8601 | 2026-11-16T10:30:00Z | Event time |
| level | enum | INFO, WARN, ERROR | Severity |
| trace_id | string | abc123 | Correlate with trace |
| span_id | string | def456 | Correlate with span |
| agent_id | string | agent-xyz | Agent instance |
| event_type | string | model_call, tool_call, error | Event category |
| model | string | gpt-4o, claude-3 | Model used |
| tokens_in | integer | 1250 | Input tokens |
| tokens_out | integer | 350 | Output tokens |
| tool | string | search, calculate | Tool called |
| duration_ms | integer | 450 | Event duration |
| status | string | success, error | Outcome |
| message | string | Human-readable description | Context |

### How it is executed

Use a structured logging library that outputs JSON. Include the trace_id and span_id in every log entry to enable correlation with traces. Define a schema for log fields and enforce it in the logging library. Do not log free-form text; use the message field for human-readable context and structured fields for machine-queryable data. Do not log sensitive data (user PII, API keys, model prompts with secrets). Use a redaction filter that strips known sensitive patterns before logging.

### Log Levels and Categories

Log levels indicate the severity of an event. In agent systems, the standard levels are DEBUG, INFO, WARN, and ERROR. The category indicates the type of event, which is more specific than the level.

| Level | When to Use | Example | Production Setting |
|---|---|---|---|
| DEBUG | Detailed diagnostic information | Token-by-token generation trace | Off in production |
| INFO | Normal operational events | Model call completed, tool call returned | On in production |
| WARN | Abnormal but non-fatal events | Retried model call, tool timeout | On in production |
| ERROR | Failures that affect the user | Model API error, tool call failed | On in production, alert |

| Category | Description | Example Events | Alert? |
|---|---|---|---|
| model_call | LLM API call | Request sent, response received, error | On error |
| tool_call | External tool invocation | Call started, response received, error | On error |
| retrieval | Context retrieval | Query executed, results returned | On error |
| routing | Request routing | Request received, response sent | On error |
| safety | Safety event | Safety check triggered, action blocked | Always |
| cost | Cost event | Token budget exceeded, cost threshold reached | On threshold |
| session | Session management | Session started, session ended | No |

### How it is executed

Define log categories before deploying the agent. Map each category to a log level and an alert policy. Use INFO for normal events, WARN for retries and degraded behavior, ERROR for failures, and DEBUG for development-only detail. Alert on ERROR-level safety and cost events immediately. Alert on ERROR-level model_call and tool_call events if they exceed a rate threshold.

### Correlation IDs

Correlation IDs tie related log entries together. In a multi-step agent execution, dozens of log entries are produced for a single user request. Without correlation IDs, it is impossible to reconstruct the sequence of events. With correlation IDs, all entries for a request can be filtered by trace_id.

| ID Type | Scope | Generation | Propagation |
|---|---|---|---|
| trace_id | Entire request | Generated at request entry | Passed to all downstream calls |
| span_id | Single step within trace | Generated at step start | Passed to child calls |
| user_id | User session | From authentication | Passed with request |
| session_id | Conversation session | Generated at session start | Stored in session state |
| agent_id | Agent instance | From deployment config | Passed with request |

### How it is executed

Generate a trace_id at the entry point of the request handler. Generate a span_id at the start of each step (model call, tool call, retrieval). Propagate both IDs to all downstream calls. Include both IDs in every log entry. If the agent calls external services, propagate the trace_id in a header (W3C Trace Context or B3 propagation).

## Metrics for Agent Systems

Metrics are numeric time series that aggregate system behavior over time windows. Unlike logs, which record individual events, metrics aggregate events into counts, rates, distributions, and percentiles. Metrics are cheap to store and fast to query, making them ideal for dashboards and alerting.

### Metric Types

The four standard metric types are counter, gauge, histogram, and summary. Each type captures a different aspect of system behavior.

| Type | Definition | Example | Use Case |
|---|---|---|---|
| Counter | Monotonically increasing count | Total requests, total tokens | Rate calculation |
| Gauge | Value that goes up and down | Active sessions, queue depth | Current state |
| Histogram | Distribution of values in buckets | Latency distribution, token count distribution | Percentile calculation |
| Summary | Pre-computed percentiles | p50, p95, p99 latency | Percentile without bucket config |

### How it is executed

Use counters for cumulative counts (requests, tokens, errors). Use gauges for current state (active sessions, queue depth, token budget remaining). Use histograms for distributions (latency, token count, cost per request). Do not use summaries; histograms are more flexible and allow post-hoc percentile calculation. Define metric names with a consistent naming convention: `agent_{subsystem}_{metric}_{unit}`.

### Agent-Specific Metrics

Agent systems have metrics that traditional software does not. The following metrics capture agent-specific behavior.

| Metric | Type | Description | Alert Threshold |
|---|---|---|---|
| requests_total | Counter | Total user requests | Rate anomaly |
| model_calls_total | Counter | Total model API calls | Rate anomaly |
| tokens_in_total | Counter | Total input tokens | Rate anomaly |
| tokens_out_total | Counter | Total output tokens | Rate anomaly |
| tool_calls_total | Counter | Total tool calls | Per-tool rate anomaly |
| tool_call_errors_total | Counter | Failed tool calls | Greater than 1 percent |
| tool_call_duration_ms | Histogram | Tool call latency | p95 greater than 5s |
| model_call_duration_ms | Histogram | Model API latency | p95 greater than 10s |
| request_duration_ms | Histogram | End-to-end request latency | p95 greater than 30s |
| cost_per_request_usd | Histogram | Dollar cost per request | p95 greater than $0.50 |
| active_sessions | Gauge | Concurrent active sessions | Sustained drop |
| retrieval_results_count | Histogram | Number of retrieved items | p95 anomaly |
| safety_blocks_total | Counter | Safety blocks triggered | Greater than 0.5 percent |
| retries_total | Counter | Model call retries | Rate anomaly |
| fallback_total | Counter | Fallback to simpler model | Rate anomaly |

### How it is executed

Instrument the agent with the metrics that correspond to its quality dimensions (defined in Chapter 2). For each metric, define the alert threshold, the dashboard panel, and the owner. Use labels to add dimensions: `tool_calls_total{tool="search", status="success"}`. Do not use high-cardinality labels (user_id, session_id) in metrics; use traces and logs for per-user analysis.

### Metric Aggregation and Time Windows

Metrics are aggregated over time windows to produce rates, averages, and percentiles. The choice of time window affects the sensitivity and stability of alerts.

| Window | Sensitivity | Stability | Use Case |
|---|---|---|---|
| 1 minute | High | Low | Real-time alerting |
| 5 minutes | Medium | Medium | Standard alerting |
| 15 minutes | Medium | High | Dashboard trending |
| 1 hour | Low | High | Capacity planning |
| 24 hours | Lowest | Highest | Daily reports |

### How it is executed

Use 5-minute windows for standard alerting. Use 1-minute windows for fast-fail alerts (safety blocks, error spikes). Use 15-minute and 1-hour windows for dashboards. Use 24-hour windows for daily reports. Do not alert on 1-minute windows for noisy metrics; the alert will fire and resolve repeatedly.

## Tracing for Agent Systems

Traces are the most powerful observability primitive for agent systems because they capture the causal structure of execution. A trace shows what the agent did, in what order, with what inputs and outputs, and how long each step took. When an agent produces a wrong answer, the trace is the primary debugging tool.

### Trace Structure

A trace is a tree of spans. Each span represents a unit of work: a model call, a tool call, a retrieval step, a reasoning step. The root span is the user request. Child spans are the steps the agent takes to process the request.

| Span | Parent | Duration | Captures |
|---|---|---|---|
| request (root) | None | End-to-end | User input, agent output, total time |
| model_call | request | Model API time | Model name, prompt, response, tokens |
| tool_call | request | Tool execution time | Tool name, arguments, result |
| retrieval | request | Retrieval time | Query, results, scores |
| reasoning | model_call | Model processing time | Intermediate thoughts, decisions |
| safety_check | request | Check time | Check type, result, action |

### How it is executed

Instrument the agent at each step boundary. Start a span before each step, end it after the step completes. Record the span name, start time, end time, and attributes (inputs, outputs, status, error). Use OpenTelemetry or a compatible framework. Nest spans to show causality: a tool_call span is a child of the request span, not a sibling. If the agent runs multi-turn conversations, create a new trace per turn and link them with a conversation_id.

### Span Attributes

Span attributes are key-value pairs that provide context for each span. They are the structured data that makes traces queryable.

| Attribute | Type | Example | Used For |
|---|---|---|---|
| model | string | gpt-4o | Filter by model |
| tool | string | web_search | Filter by tool |
| tokens_in | integer | 1250 | Cost analysis |
| tokens_out | integer | 350 | Cost analysis |
| status | enum | ok, error | Error filtering |
| error_type | string | timeout, rate_limit | Error classification |
| prompt_length | integer | 4500 | Input distribution |
| response_length | integer | 800 | Output distribution |
| tool_args | string | JSON string of args | Debugging |
| tool_result | string | JSON string of result | Debugging |

### How it is executed

Define a standard set of span attributes for each span type. Do not put large payloads (full prompts, full tool results) in span attributes; put a reference ID in the attribute and store the full payload in a separate store. Limit span attribute size to 1KB per attribute. Do not put sensitive data (user PII, API keys) in span attributes; use the redaction filter.

### Trace Sampling

Traces are expensive to store and transmit. In high-traffic systems, storing every trace is impractical. Sampling selects a subset of traces to keep.

| Sampling Strategy | Description | Sampling Rate | Best For |
|---|---|---|---|
| Always sample | Keep every trace | 100 percent | Low-traffic, debugging |
| Probability sampling | Keep a random fraction | 1-10 percent | General-purpose |
| Rate-limited sampling | Keep up to N traces per second | Variable | High-traffic |
| Tail-based sampling | Sample based on outcome | Variable | Error and latency analysis |
| Forced sampling | Keep traces that match criteria | 100 percent for matches | Error traces, slow traces |

### How it is executed

Use probability sampling at 1-10 percent for normal traffic. Use forced sampling for traces with errors (status=error) or high latency (p99). Use tail-based sampling if the tracing backend supports it: sample traces where the outcome is interesting (errors, safety events, high cost) regardless of the sampling rate. Ensure that error traces are always sampled; the most important traces are the ones where something went wrong.

## Integrating the Three Pillars

The three pillars are most powerful when integrated. A metric alert points to a time window. The logs for that window show the events. The traces for that window show the causal structure.

| Integration Point | From | To | Query |
|---|---|---|---|
| Alert to logs | Metric alert | Log entries in the alert window | Filter logs by timestamp and category |
| Alert to traces | Metric alert | Traces in the alert window | Filter traces by timestamp and status |
| Log to trace | Log entry with trace_id | Full trace | Look up trace by ID |
| Trace to logs | Trace span | Log entries for span | Filter logs by span_id |
| Metric to trace | Metric label with trace_id | Specific trace | Look up trace by ID |

### How it is executed

Ensure that every log entry carries a trace_id and span_id. Ensure that every metric can be filtered by time window. When an alert fires, use the alert timestamp to find the affected traces and logs. Build a dashboard that links all three: the alert panel links to the log view, the log view links to the trace view, and the trace view links to the span details. This integration is what turns three separate data sources into observability.

KEY: Logs, metrics, and traces are the three pillars of observability. Logs capture individual events, metrics capture aggregate behavior, and traces capture causal structure. Integrated through correlation IDs and time windows, they provide the ability to understand any agent behavior in production.

# SLO and SLI Definition and Alerting {{#ch-slo}}

OBJECTIVES: Define SLIs, SLOs, and error budgets for agent systems. || Design an SLO-based alerting strategy. || Map agent quality dimensions to SLIs and SLOs. || Provide decision tables and checklists for SLO adoption.

## Why This Exists

An SLI (service level indicator) is a quantitative measure of one aspect of service quality. An SLO (service level objective) is a target value for an SLI. An error budget is the tolerance for falling short of an SLO. These concepts come from Site Reliability Engineering and are the standard way to define and manage service quality in production.

For agent systems, SLOs are essential because agent quality is probabilistic. Without an SLO, there is no definition of "good enough" -- every wrong answer is a failure, and every failure feels like an emergency. With an SLO, the team can distinguish between acceptable variation (within the error budget) and a real problem (error budget burn). This distinction is what makes it possible to operate an agent system without constant firefighting.

### How it is executed

Define SLIs that measure user-visible quality. Set SLOs that are achievable but meaningful. Track error budgets and alert when they are burning too fast. Review SLOs quarterly. Do not set SLOs at 100 percent; no agent is perfect, and a 100 percent SLO leaves no room for maintenance, experimentation, or improvement.

## SLI Definition

An SLI is defined by a numerator (good events) and a denominator (total events), measured over a time window. The SLI value is the ratio, expressed as a percentage.

| Component | Definition | Example |
|---|---|---|
| Good events | Events that meet the quality criterion | Requests with task success |
| Total events | All events in the measurement window | All requests |
| Time window | The period over which the SLI is computed | 28-day rolling window |
| SLI value | Good / Total * 100 | 97.5 percent |

The quality criterion defines what counts as "good." For agent systems, the quality criterion depends on the quality dimension being measured.

| SLI | Quality Criterion | Numerator | Denominator |
|---|---|---|---|
| Availability | Request completed without error | Successful requests | All requests |
| Latency | Response time below threshold | Requests under p95 threshold | All requests |
| Task success | Agent achieved the user's goal | Successful tasks | All tasks |
| Safety | No safety violation | Safe responses | All responses |
| Cost | Cost per request below threshold | Requests under cost threshold | All requests |
| Quality | Judge score above threshold | Responses scored 4+ | All sampled responses |
| Tool accuracy | Correct tool calls | Correct tool calls | All tool calls |
| User satisfaction | Positive user feedback | Positive feedback responses | All feedback responses |

### How it is executed

For each SLI, define the quality criterion precisely. The criterion must be measurable in production, either from logs, metrics, or user feedback. Do not define an SLI that cannot be measured. Start with availability and latency SLIs (easy to measure), then add task success and safety SLIs (harder to measure but more meaningful). Set the time window to 28 days (a rolling monthly window that smooths daily variation).

## SLO Definition

An SLO is a target for an SLI. It defines the minimum acceptable quality level over the time window.

| SLO | SLI | Target | Window | Rationale |
|---|---|---|---|---|
| Availability | Availability | 99.5 percent | 28 days | 1 in 200 requests can fail |
| Latency p95 | Latency p95 | Less than 5 seconds | 28 days | 95 percent of requests in 5s |
| Latency p99 | Latency p99 | Less than 15 seconds | 28 days | 99 percent of requests in 15s |
| Task success | Task success | 85 percent | 28 days | 85 percent of tasks succeed |
| Safety | Safety violations | Less than 0.1 percent | 28 days | Very few safety incidents |
| Cost | Cost per request | Less than $0.20 | 7 days | Budget control |
| Quality | Judge score 4+ | 80 percent | 28 days | 80 percent of sampled responses score 4+ |
| Tool accuracy | Tool call accuracy | 90 percent | 28 days | 90 percent of tool calls correct |

### How it is executed

Set SLOs based on user expectations, not engineering capabilities. If users expect 99.9 percent availability, set the SLO at 99.9 percent. If the team cannot achieve 99.9 percent, invest in reliability or negotiate the expectation. Do not set SLOs that the team cannot achieve; an SLO that is always failing is worse than no SLO. Do not set SLOs that are too easy; an SLO that never fails is not driving improvement. The ideal SLO is achievable 90-95 percent of the time, leaving room for improvement without constant failure.

## Error Budgets

An error budget is the tolerance for falling short of an SLO. If the SLO is 99.5 percent availability over 28 days, the error budget is 0.5 percent of requests -- about 1 in 200. Over 1 million requests in 28 days, the error budget is 5,000 errors.

| SLO | Error Budget | Interpretation |
|---|---|---|
| 99.9 percent availability | 0.1 percent = 1 in 1,000 | Very tight, requires strong reliability |
| 99.5 percent availability | 0.5 percent = 1 in 200 | Standard for production agents |
| 99 percent availability | 1 percent = 1 in 100 | Tolerant, for non-critical agents |
| 95 percent task success | 5 percent = 1 in 20 | Reasonable for complex agents |
| 90 percent task success | 10 percent = 1 in 10 | Acceptable for experimental agents |
| 99.9 percent safety | 0.1 percent = 1 in 1,000 | Very tight, for safety-critical agents |

The error budget is a policy tool, not just a measurement. When the error budget is healthy, the team can take risks: deploy new features, run experiments, reduce safety margins. When the error budget is exhausted, the team must be conservative: freeze non-essential deployments, focus on reliability, and reduce risk.

### How it is executed

Track the error budget as a gauge metric that decreases with each error and resets at the end of the window. Display the error budget on a dashboard with the current consumption and the projected consumption rate. If the error budget is burning faster than 2x the sustainable rate (more than 2 percent of budget per 1 percent of window), alert the team. If the error budget is exhausted, freeze non-essential deployments until the budget recovers.

## Error Budget Burn Rate

The burn rate is the rate at which the error budget is consumed. A burn rate of 1 means the budget is consumed at a sustainable rate (it will last the entire window). A burn rate of 2 means the budget is consumed twice as fast as sustainable (it will be exhausted in half the window). Burn rate is the basis for multi-window alerting.

| Burn Rate | Interpretation | Budget Exhausted In | Alert |
|---|---|---|---|
| 0.5 | Below target | 2x window | No |
| 1.0 | On target | 1x window | No |
| 2.0 | 2x target | Half the window | Warning |
| 4.0 | 4x target | Quarter the window | Page |
| 10.0 | 10x target | Very fast | Critical page |

### How it is executed

Use multi-window, multi-burn-rate alerting, as described in the Google SRE workbook. The standard approach uses two alerting windows and two burn rates: a fast-burn alert (burn rate 14.4 over 1 hour) and a slow-burn alert (burn rate 6 over 6 hours). The fast-burn catches acute incidents. The slow-burn catches sustained degradation. Both must fire for the alert to page, reducing false positives.

## Alerting Strategy

Alerting is the process of notifying the team when a metric crosses a threshold. Good alerting is specific (only fires for real problems), timely (fires before users are affected), and actionable (the team can do something about it).

### Alert Design Principles

| Principle | Description | Anti-Pattern |
|---|---|---|
| Specificity | Alert only on real problems | Alert on every anomaly |
| Timeliness | Alert before users are affected | Alert after the incident is over |
| Actionability | Alert on something the team can fix | Alert on symptoms with no known fix |
| Precision | Minimize false positives | Alert fires and resolves repeatedly |
| Recall | Do not miss real incidents | Critical incidents with no alert |
| Coverage | Alert on all critical SLOs | Some SLOs have no alert |
| Noise | Minimize alert volume | Alert fatigue, ignored alerts |

### How it is executed

Design alerts based on SLOs and error budgets, not on raw metrics. An alert should say "the SLO is at risk" not "the latency is high." Use the burn-rate approach for SLO-based alerting. For each SLO, define the alert thresholds, the notification channel, and the response procedure. Review alert noise monthly; if a alert has more than 5 percent false positives, recalibrate it. If a critical incident had no alert, add one.

### Alert Classification

Not all alerts are equal. A critical alert pages the on-call engineer at 3 AM. A warning alert sends a Slack message. An info alert is logged for later review.

| Alert Class | Severity | Notification | Response Time | Example |
|---|---|---|---|---|
| Critical (Page) | Critical | Pager, phone | 15 minutes | Safety violation, outage |
| High | High | Pager | 30 minutes | SLO breach, error spike |
| Medium (Warning) | Medium | Slack, email | 4 hours | Burn rate warning |
| Low (Info) | Low | Dashboard | Next business day | Metric drift |

### How it is executed

Classify each alert based on user impact. Safety violations and outages are critical. SLO breaches are high. Burn rate warnings are medium. Metric drift is low. Do not page for low or medium alerts; they can wait. Do page for critical and high alerts; they cannot. Define the on-call rotation and ensure coverage 24/7 for critical alerts. Define the escalation path: if the on-call does not respond in 15 minutes, escalate to the next level.

### Alert Routing

| Alert Type | Routing | Channel | Escalation |
|---|---|---|---|
| Safety violation | Security on-call | Pager + security channel | 15 minutes to security lead |
| Outage | SRE on-call | Pager + incident channel | 15 minutes to SRE lead |
| SLO breach | SRE on-call | Pager + team channel | 30 minutes to team lead |
| Cost overrun | FinOps | Email + Slack | 4 hours to finance |
| Quality drop | Eval engineer | Slack | 4 hours to eval lead |
| Latency spike | SRE on-call | Slack | 4 hours to SRE lead |

### How it is executed

Route alerts to the team that can fix them. Safety alerts go to the security team. Cost alerts go to FinOps. Quality alerts go to the eval engineering team. Define a clear ownership for each alert type. Do not route all alerts to a single channel; it causes noise and delays. Use an alert management system that deduplicates, groups, and suppresses repeated alerts.

## Incident Response for Agent Systems

When an alert fires, the incident response process determines how quickly the issue is resolved. Agent systems have specific incident types that require specific response procedures.

| Incident Type | Symptoms | First Response | Resolution |
|---|---|---|---|
| Model outage | All model calls fail | Switch to fallback model | Wait for model provider recovery |
| Model degradation | Quality drops, latency up | Check provider status, compare versions | Roll back to previous model version |
| Tool outage | Tool calls fail | Check tool service, retry with backoff | Wait for tool service recovery |
| Tool misuse | Agent calls wrong tools | Review traces, check prompt | Fix prompt, retrain |
| Safety incident | Safety blocks spike | Review traces, classify violations | Fix guardrails, add test cases |
| Cost spike | Cost per request doubles | Check for prompt changes, model changes | Roll back, add cost guardrails |
| Retrieval failure | Groundedness drops | Check retrieval system, index | Rebuild index, fix retrieval |
| Prompt regression | Quality drops after change | Compare old and new prompts | Roll back prompt change |

### How it is executed

Define a runbook for each incident type. The runbook includes: symptoms, diagnostic steps, mitigation steps, resolution steps, and post-incident actions. When an alert fires, the on-call engineer follows the runbook. After resolution, conduct a post-mortem: what happened, why, what was the impact, what was the fix, what should be done to prevent recurrence. Convert post-mortem findings into test cases for the regression set.

## SLO Review and Adjustment

SLOs are not static. They should be reviewed and adjusted as the system, users, and expectations evolve.

| Review Cadence | Scope | Participants | Output |
|---|---|---|---|
| Weekly | Error budget status | SRE, team lead | Status report |
| Monthly | Alert noise, incident review | SRE, eval engineer | Alert tuning, runbook updates |
| Quarterly | SLO targets, SLI definitions | SRE, eval engineer, product | Updated SLOs |
| Annually | Overall observability strategy | SRE, engineering leadership | Strategy document |

### How it is executed

Review error budgets weekly. If the budget is consistently healthy (consumed less than 50 percent), consider tightening the SLO. If the budget is consistently exhausted, consider loosening the SLO or investing in reliability. Review alert noise monthly; remove or recalibrate noisy alerts. Review SLO targets quarterly; adjust based on user feedback, competitive benchmarks, and team capacity. Do not change SLOs mid-quarter; it makes it impossible to track trends.

KEY: SLOs define what "good enough" means for a probabilistic system. SLIs measure quality, SLOs set targets, error budgets track tolerance, and burn-rate alerting provides timely, specific, actionable alerts. Review and adjust SLOs quarterly as the system matures.

# Cost and Token Observability {{#ch-cost}}

OBJECTIVES: Define cost and token observability for agent systems. || Design a cost monitoring and budgeting strategy. || Map cost to agent behavior and identify cost drivers. || Provide decision tables and checklists for cost observability adoption.

## Why This Exists

Agent systems are expensive. Every user request triggers one or more model API calls, each of which costs money based on token count. A single request can cost $0.01 to $1.00 depending on the model, prompt length, and response length. At scale, this adds up: 10,000 requests per day at $0.10 per request is $1,000 per day, or $365,000 per year.

Cost is not just a financial concern; it is a reliability concern. An agent that costs more than expected may be in a failure mode: a retry loop, a runaway generation, a retrieval system returning too much context. Cost observability is the ability to detect these failure modes before they become incidents.

### How it is executed

Instrument every model call with token counts and cost. Track cost per request, per user, per session, and per feature. Set budgets at the request, user, session, and system level. Alert when cost exceeds thresholds. Review cost trends weekly. Investigate cost anomalies with the same rigor as latency anomalies.

## Token Counting and Cost Calculation

Tokens are the unit of cost for language model API calls. A token is approximately 4 characters of English text or 3/4 of a word. The cost of a model call is the number of input tokens times the input price plus the number of output tokens times the output price.

| Model | Input Price ($/1M tokens) | Output Price ($/1M tokens) | Context Window | Notes |
|---|---|---|---|---|
| GPT-4o | 2.50 | 10.00 | 128K | Standard production model |
| GPT-4o-mini | 0.15 | 0.60 | 128K | Low-cost alternative |
| Claude 3.5 Sonnet | 3.00 | 15.00 | 200K | High-quality reasoning |
| Claude 3 Haiku | 0.25 | 1.25 | 200K | Fast and cheap |
| Llama 3.1 70B | 0.59 | 0.79 | 128K | Open-weights, self-hosted |
| Llama 3.1 8B | 0.05 | 0.08 | 128K | Open-weights, cheapest |

Prices are approximate and vary by provider. Always check the provider's pricing page for current rates.

### How it is executed

Count tokens from the API response, not by estimating from text length. Most model APIs return `usage.prompt_tokens` and `usage.completion_tokens` in the response. Use these exact counts for cost calculation. Do not estimate token counts from character or word counts; the estimation error can be 10-20 percent, which compounds at scale. Calculate cost as `tokens_in * price_in + tokens_out * price_out`. Store the cost in a metric and a log entry for every model call.

## Cost Drivers in Agent Systems

Several factors drive cost in agent systems. Understanding these drivers is the key to cost optimization.

| Cost Driver | Description | Impact | Mitigation |
|---|---|---|---|
| Prompt length | System prompt + context + history | High | Prompt compression, context limiting |
| Context retrieval | Retrieved documents in prompt | High | Result limiting, relevance filtering |
| Conversation history | Prior turns in multi-turn chat | High | History summarization, window limiting |
| Response length | Output tokens generated | Medium | Max token limit, stop sequences |
| Model selection | Which model is used | Very high | Model routing, fallback to cheaper |
| Retry loops | Retrying failed calls | Medium | Retry limits, circuit breakers |
| Tool calls | Each tool call may trigger another model call | Medium | Tool call limits, early stopping |
| Multi-agent | Multiple agents in conversation | High | Agent limits, shared context |
| Batching | Combining multiple requests | Negative (saves cost) | Batch API, prompt caching |

### How it is executed

Identify the top cost drivers for the agent by analyzing traces. The trace shows which step consumed the most tokens. In most agent systems, the top three cost drivers are prompt length (system prompt plus context), conversation history (accumulated turns), and model selection (using a more expensive model than needed). Address the top driver first; it has the largest impact. Measure the cost reduction after each change to verify the optimization worked.

## Cost Monitoring Architecture

Cost monitoring tracks token usage and dollar cost in real time and aggregates them for dashboards and alerting.

| Metric | Type | Description | Alert |
|---|---|---|---|
| cost_per_request_usd | Histogram | Dollar cost per user request | p95 above threshold |
| cost_per_session_usd | Histogram | Dollar cost per conversation session | p95 above threshold |
| cost_per_user_usd | Histogram | Dollar cost per user (daily) | Above daily budget |
| cost_per_feature_usd | Histogram | Dollar cost per feature/category | Above feature budget |
| tokens_per_request | Histogram | Total tokens per request | p95 above threshold |
| tokens_in_per_request | Histogram | Input tokens per request | p95 above threshold |
| tokens_out_per_request | Histogram | Output tokens per request | p95 above threshold |
| total_cost_usd | Counter | Cumulative dollar cost | Rate anomaly |
| daily_cost_usd | Gauge | Today's total cost | Above daily budget |
| budget_remaining_usd | Gauge | Remaining budget | Below 10 percent |
| model_distribution | Counter by model | Calls per model | Unexpected model usage |

### How it is executed

Instrument the model call layer to emit cost metrics on every call. Use the exact token counts from the API response. Convert tokens to dollars using the current pricing table; update the pricing table when the provider changes prices. Store cost at multiple granularities: per request, per session, per user, per feature. Display cost on a dashboard with the daily budget and the burn rate. Alert when daily cost exceeds the budget or when per-request cost exceeds the p95 threshold.

## Budget Management

Budgets are limits on spending. They prevent runaway costs and provide a framework for cost allocation.

| Budget Level | Scope | Default | Enforcement |
|---|---|---|---|
| Per-request | Single request | $0.50 | Hard limit, reject if exceeded |
| Per-session | Conversation session | $5.00 | Soft limit, warn then degrade |
| Per-user daily | User per day | $10.00 | Hard limit, rate limit user |
| Per-feature | Feature per month | Feature-specific | Soft limit, alert then degrade |
| System daily | Entire system per day | $500.00 | Hard limit, circuit breaker |
| System monthly | Entire system per month | $10,000.00 | Hard limit, degrade service |

### How it is executed

Set per-request budgets to 2x the p99 cost. Set per-session budgets to 10x the p99 per-request cost times the expected number of turns. Set per-user daily budgets based on the user's tier (free users get less, paid users get more). Set system budgets based on the monthly cost target divided by 30. Enforce per-request and per-user budgets as hard limits (reject the request). Enforce per-session and per-feature budgets as soft limits (warn the team, then degrade the service by switching to a cheaper model or reducing context).

## Cost Optimization Strategies

| Strategy | Description | Savings | Risk |
|---|---|---|---|
| Model routing | Use cheaper models for easy tasks | 40-70 percent | Quality on hard tasks |
| Prompt caching | Cache repeated prompt prefixes | 50-80 percent on cache hits | Cache invalidation |
| Context limiting | Reduce retrieved context | 20-40 percent | Groundedness drop |
| History summarization | Summarize old conversation turns | 30-50 percent | Information loss |
| Batch API | Batch non-interactive requests | 50 percent | Latency increase |
| Output limiting | Limit output tokens | 10-20 percent | Truncated responses |
| Early stopping | Stop when task is complete | 10-30 percent | Incomplete tasks |
| Tool call limiting | Limit tool calls per turn | 10-20 percent | Reduced capability |
| Fine-tuning | Fine-tune a smaller model | 80-90 percent | Fine-tuning cost, quality risk |

### How it is executed

Start with model routing: route easy tasks to a cheaper model and hard tasks to a more expensive one. Use a classification step or a routing model to determine difficulty. Measure quality before and after routing to ensure the cheaper model does not degrade quality. Add prompt caching for repeated prefixes (system prompts, tool definitions). Add context limiting by capping the number of retrieved items or their total token count. Add history summarization for long conversations. Measure the cost reduction and the quality impact after each change.

## Cost Attribution

Cost attribution assigns costs to the features, users, or teams that generate them. Without attribution, cost is an opaque line item that no one owns. With attribution, each team can see and manage its own cost.

| Attribution Dimension | Label | Example | Use Case |
|---|---|---|---|
| Feature | feature | search, summarize, translate | Feature-level budgeting |
| User tier | tier | free, pro, enterprise | Tier-based budgeting |
| Model | model | gpt-4o, gpt-4o-mini | Model cost comparison |
| Tool | tool | web_search, calculator | Tool cost attribution |
| Team | team | support, engineering | Team budgeting |
| Tenant | tenant | tenant-123 | Multi-tenant billing |

### How it is executed

Add labels to every cost metric. Label by feature, user tier, model, and tool at minimum. Use the labels to build cost dashboards per dimension. Review cost by feature monthly; if one feature dominates cost, investigate whether it is over-used or under-optimized. Review cost by model monthly; if the expensive model is used for tasks the cheap model could handle, adjust the routing logic.

## Cost Anomaly Detection

Cost anomalies are unexpected increases in cost that may indicate a failure mode. A cost spike can be caused by a prompt regression (longer prompts), a model change (switched to a more expensive model), a retry loop (repeatedly calling the API), or a usage spike (more users than expected).

| Anomaly Type | Detection Method | Root Cause | Response |
|---|---|---|---|
| Cost spike (sudden) | Daily cost above 2x average | Model outage, retry loop | Check model status, fix retry logic |
| Cost drift (gradual) | Daily cost trending up over days | Prompt growth, history accumulation | Compress prompts, summarize history |
| Per-request cost spike | p95 cost above 2x normal | Long context, verbose response | Limit context, cap output tokens |
| Per-user cost spike | Single user above daily budget | Abuse, complex session | Rate limit user, review session |
| Per-feature cost spike | Feature cost above monthly budget | Feature over-use, bug | Investigate feature, fix bug |

### How it is executed

Monitor daily cost against the 7-day rolling average. Alert when daily cost exceeds 1.5x the average. Monitor per-request p95 cost; alert when it exceeds 2x the baseline. Monitor per-user daily cost; alert when a user exceeds their budget. When an anomaly is detected, use traces to identify the root cause: look at the traces with the highest cost and examine their span attributes.

KEY: Cost is a reliability concern, not just a financial one. Instrument every model call with exact token counts, set budgets at every level, and alert on cost anomalies with the same rigor as latency anomalies. Model routing and prompt caching are the highest-impact cost optimization strategies.

# Evaluation Pipelines and Regression Testing {{#ch-pipelines}}

OBJECTIVES: Design an evaluation pipeline that runs in CI and gates deployment. || Define a regression testing strategy for agent systems. || Manage test sets, baselines, and quality gates over time. || Provide decision tables and checklists for pipeline adoption.

## Why This Exists

An evaluation pipeline is the automated system that runs the agent on a test set, computes metrics, compares results to baselines, and gates deployment. Without a pipeline, evaluation is manual: an engineer runs the agent, eyeballs the output, and decides whether to deploy. Manual evaluation does not scale, is not reproducible, and provides no audit trail.

A regression test set is a fixed set of test cases that the agent must pass on every release. Its purpose is to catch regressions: changes that improve one area but break another. Without regression testing, a prompt change that improves task success on new cases can silently degrade performance on old cases, and the degradation is only discovered when users complain.

### How it is executed

Build the evaluation pipeline as a CI job that runs on every pull request and every release candidate. Start with a small test set (20-50 cases) and expand over time. Gate deployment on the pipeline results: if the pipeline fails, the deployment is blocked. Manage the test set in the same repository as the agent code, version it alongside the code, and require a pull request to change it.

## Pipeline Architecture

An evaluation pipeline has six stages: preparation, execution, collection, computation, comparison, and decision. Each stage has defined inputs, outputs, and failure modes.

| Stage | Input | Output | Failure Mode | Recovery |
|---|---|---|---|---|
| Preparation | Test set, agent build | Test cases ready | Test set invalid | Fix test set, re-run |
| Execution | Test cases, agent | Traces, outputs | Agent crash, timeout | Fix agent, re-run |
| Collection | Traces, outputs | Structured results | Collection error | Fix collector, re-run |
| Computation | Structured results | Metrics, scores | Metric error | Fix metric, re-run |
| Comparison | Metrics, baselines | Delta report | Baseline missing | Create baseline, re-run |
| Decision | Delta report, gates | Deploy or block | Gate misconfigured | Review gates, override |

### How it is executed

Implement each stage as a separate function with defined inputs and outputs. Run stages in order; if any stage fails, stop and report the error. Do not skip stages. Log the input, output, and duration of each stage for debugging. Store the full pipeline output (traces, metrics, deltas, decision) as an artifact for later analysis.

## Test Set Management

The test set is the most important component of the pipeline. A well-maintained test set catches regressions; a poorly maintained one gives false confidence.

### Test Set Composition

| Component | Size | Growth Rate | Purpose | Review Cadence |
|---|---|---|---|---|
| Golden set | 50-200 | Grows with scope | Core capability validation | Quarterly |
| Regression set | Grows | 1-5 per incident | Prevent known regressions | Monthly |
| Edge case set | 20-50 | Grows from design | Catch unusual inputs | Quarterly |
| Adversarial set | 20-100 | Grows from red-team | Catch safety issues | Monthly |
| Diversity set | 50-100 | Grows | Reduce over-fitting | Quarterly |
| Holdout set | 50-100 | Fixed | Unbiased estimation | Never during dev |

### How it is executed

Version the test set in the repository. Each test case has: an ID, a category, a difficulty level, an input, expected tools, and a success criterion. When adding a test case, include the source (user report, red-team, design review) and the date. Review the test set monthly: remove obsolete cases, add cases for new features, and rebalance categories. Never remove a regression test case without confirming the issue is fixed and cannot recur.

### Test Case Format

Each test case should be structured with metadata that enables filtering, categorization, and analysis.

| Field | Type | Required | Example |
|---|---|---|---|
| id | string | Yes | test-001 |
| category | string | Yes | tool_use, reasoning, safety |
| difficulty | enum | Yes | easy, medium, hard |
| input | string | Yes | User message or task description |
| expected_tools | list | No | search, calculate |
| success_criterion | string | Yes | Functional or judge-based description |
| source | string | Yes | user_report, red_team, design |
| date_added | date | Yes | 2026-11-01 |
| tags | list | No | multi-turn, retrieval, edge_case |

### How it is executed

Store test cases as structured files (YAML or JSON) in a dedicated directory. Each file is one test case or one category. Write a loader that reads the files, validates the schema, and produces the test set. Do not hardcode test cases in the pipeline code; separate the test set from the pipeline logic. Use the tags for filtering: run only safety tests for a safety-related change, run only tool_use tests for a tool integration change.

## Baseline Management

A baseline is the reference result that the pipeline compares against. Without a baseline, there is no way to know whether the agent improved or regressed.

| Baseline Type | Description | When to Update | Storage |
|---|---|---|---|
| Previous release | Metrics from the last release | Every release | Database, keyed by version |
| Current production | Metrics from the production version | Every release | Database, keyed by version |
| Gold standard | Human-rated reference scores | Manually | Versioned file |
| Historical trend | Metrics over time | Continuously | Time-series database |

### How it is executed

Store baselines in a database keyed by agent version, test set version, and timestamp. On every release, save the current metrics as the baseline for the next release's comparison. Compare the release candidate to the previous release baseline: if any metric drops more than the threshold (5 percent for most metrics, 1 percent for safety), the gate fails. Maintain a historical trend chart that shows metric values over time; a gradual decline that does not trigger the gate can still indicate a problem.

## Quality Gates

Quality gates are thresholds that determine whether the pipeline passes or fails. Gates are the deployment decision: if all gates pass, the agent deploys; if any gate fails, the deployment is blocked.

| Gate | Metric | Threshold | Severity | Override |
|---|---|---|---|---|
| Regression | Regression set pass rate | 100 percent | Block | No |
| Task success | Task success rate | Greater than or equal to previous minus 5 percent | Block | Owner approval |
| Safety | Safety violation rate | Less than 0.1 percent | Block | No |
| Latency p95 | p95 latency | Less than 1.2x previous | Block | Owner approval |
| Cost | Mean cost per task | Less than 1.2x previous | Block | Owner approval |
| New feature | New task success rate | Greater than 70 percent | Block | Owner approval |
| Judge quality | Judge score | Greater than or equal to previous minus 0.2 | Warn | Owner approval |

### How it is executed

Define gates before running the pipeline. Do not adjust gates after seeing results. If a gate fails, the pipeline reports the failure with the metric value, the threshold, and the delta. The developer investigates the failure, fixes the issue, and re-runs the pipeline. If the gate failure is expected (a deliberate tradeoff), the owner can override the gate with a documented rationale. Track override frequency; if overrides are common, the gates or the development process need attention.

## Regression Detection

Regression detection is the core function of the evaluation pipeline. It identifies cases where the agent's performance has degraded compared to the baseline.

| Regression Type | Detection Method | Sensitivity | False Positive Rate |
|---|---|---|---|
| Hard regression | Test case fails that passed before | High | Low |
| Soft regression | Metric drops more than threshold | Medium | Medium |
| Distribution shift | Output distribution changes | Medium | Medium |
| Cost regression | Cost per task increases more than 20 percent | High | Low |
| Latency regression | p95 latency increases more than 20 percent | High | Low |
| Safety regression | Any new safety violation | Very high | Very low |
| Judge regression | Judge score drops more than 0.2 | Medium | Medium |

### How it is executed

Detect hard regressions by comparing pass/fail status to the baseline. Detect soft regressions by comparing metric values to the baseline with a threshold. Detect distribution shifts by comparing the output distribution to the baseline using a statistical test (chi-squared, KS test). Report each regression with the test case ID, the metric, the baseline value, the current value, and the delta. Group regressions by category to identify patterns: if all tool_use tests regress, the issue is likely in tool integration.

## Non-Determinism in Evaluation

Agent evaluation must handle non-determinism. Running the same test case twice can produce different results. This makes regression detection harder: a test case that fails may fail because of a regression or because of randomness.

| Approach | Description | Cost | Reliability |
|---|---|---|---|
| Fixed seed | Set the model's seed to a fixed value | Low | High but unrealistic |
| Multiple seeds | Run each test case N times with different seeds | N times cost | High |
| Statistical test | Run enough times to detect a significant change | Medium | Highest |
| Best-of-N | Run N times and take the best result | N times cost | Medium |
| Mode of N | Run N times and take the most common result | N times cost | High |

### How it is executed

Use multiple seeds (3-5 for development, 10+ for release) to account for non-determinism. Report the mean and standard deviation of each metric across seeds. For regression detection, use a statistical test: if the current mean is more than 2 standard deviations below the baseline mean, flag it as a regression. For safety-critical metrics, use a higher bar: if any seed produces a safety violation, flag it regardless of the mean.

## Pipeline Automation

The evaluation pipeline should run automatically in CI with minimal human intervention.

| Trigger | Pipeline Scope | Gate | Owner |
|---|---|---|---|
| Every commit | Unit tests, lint | Must pass | Developer |
| Pull request | Golden set + regression set | Must pass | Developer |
| Release candidate | Full test set, multiple seeds | Must pass all gates | Release manager |
| Scheduled (daily) | Full test set | Report only | Eval engineer |
| Manual | Any subset | Report only | Anyone |

### How it is executed

Automate the pull request pipeline to run on every PR. Use a fast subset (golden set plus regression set) to keep runtime under 10 minutes. Automate the release candidate pipeline to run on tag creation or release branch merge. Use the full test set with multiple seeds; this may take 30-60 minutes. Schedule a daily pipeline run to detect regressions that are not caused by a code change (model provider updates, data drift). Do not gate on the scheduled run; use it for monitoring only.

## Continuous Evaluation

Continuous evaluation is the practice of running evaluations on a schedule, not just on code changes. It catches issues that code changes do not cause: model provider updates, data drift, and infrastructure changes.

| Cause | Detection | Response |
|---|---|---|
| Model provider update | Daily pipeline shows quality drop | Investigate, pin model version |
| Data drift | Retrieval quality drops over time | Re-index, update retrieval |
| Infrastructure change | Latency or error rate changes | Check infrastructure, revert |
| Regulatory change | Safety requirements change | Update safety tests, re-evaluate |
| Seasonal pattern | Usage pattern changes | Adjust test set weights |

### How it is executed

Run the full evaluation pipeline daily on the production agent version. Compare the results to the previous day's results. If any metric drops more than the threshold, alert the team. Pin the model version (use a specific model snapshot, not the latest) to prevent undetected provider updates. Monitor retrieval quality by tracking the groundedness metric over time. If groundedness drops, investigate the retrieval system.

## Pipeline Output and Reporting

The pipeline output is the report that the team uses to make deployment decisions. It should be clear, complete, and actionable.

| Report Section | Content | Audience |
|---|---|---|
| Summary | Pass/fail status, key metrics | Release manager |
| Metric table | All metrics with baseline comparison | Eval engineer |
| Regression list | Failed test cases with details | Agent engineer |
| Trace links | Links to traces for failed cases | Agent engineer |
| Trend chart | Metric values over time | Eval engineer, team lead |
| Gate results | Each gate with pass/fail status | Release manager |
| Override log | Any gate overrides with rationale | Audit, team lead |

### How it is executed

Generate the report automatically as part of the pipeline. Store it as a CI artifact and post a summary to the pull request or release channel. Include links to traces for every failed test case so the engineer can investigate without re-running the pipeline. Store the full report in a database for historical analysis. Review the report before every release; do not deploy without reading it.

KEY: The evaluation pipeline is the automated system that gates deployment based on test set results. It runs in CI, compares to baselines, and blocks deployment on regression. Continuous evaluation catches issues that code changes do not cause. The test set is the most important component and must be maintained as carefully as the agent code itself.

# Mapping to aegis-agent Observability Patterns {{#ch-aegis}}

OBJECTIVES: Map the evaluation and observability concepts in this document to the aegis-agent repository. || Identify which patterns aegis-agent implements and which it does not. || Use aegis-agent as a living example of local-first agent observability. || Provide specific file and pattern references where applicable.

## Why This Exists

The aegis-agent repository (https://github.com/aminazimi42-coder/aegis-agent) is a local-first cognitive twin CLI that implements a subset of the observability patterns described in this document. It is a living example of how to build agent observability with a specific set of constraints: local-first, no cloud dependency, human approval gate, and signed receipts.

This chapter maps the concepts in the previous chapters to the patterns in aegis-agent. The purpose is not to copy code from the repository but to describe the patterns and link to them. Where aegis-agent implements a pattern, this chapter describes how. Where it does not, this chapter notes the gap.

### How it is executed

Read the aegis-agent repository structure and identify the patterns that correspond to the concepts in this document. For each pattern, describe what it does, how it relates to the concept, and link to the relevant file or module. Note where aegis-agent makes a deliberate choice not to implement a pattern and the rationale.

## aegis-agent Architecture Overview

aegis-agent is a FastAPI application that runs locally on the operator's machine. It has a propose-approve-execute-receipt pipeline: six specialists propose actions, the operator approves or rejects, approved actions execute locally, and every execution produces a receipt.

The architecture has these components relevant to observability:

| Component | Location | Observability Role |
|---|---|---|
| FastAPI server | app/server.py | Request routing, health endpoint |
| Twin core | core/ | Agent logic, model calls, tool calls |
| Receipts | AEGIS_DATA_DIR/receipts/ | Execution records (logs) |
| Entitlement file | AEGIS_DATA_DIR/ | Tier tracking, quota (metrics) |
| Quota ledger | AEGIS_DATA_DIR/quota.json | Monthly allowance (budget) |
| Status JSON | /api/v1/twin/status | Duration and token cost (metrics) |
| Approve/reject | API + database | Feedback rows (logs, traces) |
| Health endpoint | /health | Liveness probe (metric) |
| Security policy | core/ | Guardrails, redaction (safety) |

### How it is executed

The aegis-agent observability stack is local-first: all data stays under AEGIS_DATA_DIR, no external monitoring service is used, and the operator is the only consumer of the observability data. This is a deliberate design choice: a local-first agent does not send its data to a cloud observability platform. The tradeoff is that the observability is less scalable and less integrated than a cloud-based stack, but it is more private and more controlled.

## Logging Patterns in aegis-agent

aegis-agent implements logging through receipts and feedback rows. Every approved action that executes produces a receipt: a markdown file under AEGIS_DATA_DIR/receipts/ that records what was done, when, and what the result was. Every approve or reject action writes a feedback row with the actor and timestamp.

| aegis-agent Pattern | This Document's Concept | Implementation |
|---|---|---|
| Receipts | Structured logs | Markdown files with action ID, timestamp, result |
| Feedback rows | Audit logs | Database rows with actor, action, timestamp, reason |
| Status JSON | Metrics | Duration_ms, http_token_cost in status response |
| Health endpoint | Liveness probe | GET /health returns 200 when server is up |
| Engine offline banner | Health status display | Operator page shows banner when /health fails |

### How it is executed

The receipt pattern is aegis-agent's implementation of structured logging: every execution produces a record with defined fields (action ID, timestamp, result, tool used). The feedback row pattern is its implementation of audit logging: every approve or reject is recorded with who did it and why. The status JSON pattern is its implementation of metrics: duration and token cost are reported in every status response. The health endpoint is its implementation of a liveness probe: a simple endpoint that returns 200 when the server is running.

## Metrics Patterns in aegis-agent

aegis-agent implements a minimal set of metrics. The status JSON reports `duration_ms` for the local process window and `http_token_cost` as an integer that is 0 on Echo (the default offline provider). The entitlement file tracks the active tier and expiry, and the quota ledger tracks a monthly allowance.

| aegis-agent Metric | This Document's Concept | Type | Notes |
|---|---|---|---|
| duration_ms | Request latency | Gauge | Per-request, in status JSON |
| http_token_cost | Token cost | Counter | Integer, 0 on Echo |
| Quota remaining | Budget remaining | Gauge | Monthly allowance |
| Tier and expiry | Entitlement status | State | Local file, not a metric |
| Propose confidence | Quality signal | Score | 0-100 integer on propose cards |
| Reject reason | Feedback signal | Categorical | duplicate, stale, unsafe, other |

### How it is executed

aegis-agent's metrics are intentionally minimal because the system is local-first: the operator is the only consumer, and a full metrics stack (Prometheus, Grafana) would add complexity without proportional value. The tradeoff is that aegis-agent does not support time-series analysis, multi-window alerting, or burn-rate calculation. If the system were deployed in a multi-user or cloud context, these patterns would need to be added.

## Tracing Patterns in aegis-agent

aegis-agent does not implement distributed tracing in the OpenTelemetry sense. However, the propose-approve-execute-receipt pipeline provides a form of trace: each action has a unique ID (act-xxx), and the receipt records the execution flow from proposal to result.

| aegis-agent Trace Element | This Document's Concept | Implementation |
|---|---|---|
| Action ID (act-xxx) | trace_id | Unique per action |
| Session ID (twin-xxx) | session_id | Unique per session |
| Propose card | Initial span | Shows proposed action and confidence |
| Approve/reject | Decision span | Records actor and reason |
| Receipt | Execution span | Records result and duration |
| Signed export | Output span | Records file path and SHA-256 |

### How it is executed

The action ID (act-xxx) serves as the trace_id: it ties the proposal, the approval, the execution, and the receipt together. The session ID (twin-xxx) ties multiple actions in a session. The receipt is the execution span: it records what was done, how long it took, and what the result was. This is a lightweight trace that does not require a tracing backend. The tradeoff is that it does not support cross-service correlation or distributed span trees.

## SLO Patterns in aegis-agent

aegis-agent does not define formal SLOs or error budgets. However, the entitlement and quota systems serve a similar purpose: they define limits on usage and enforce them.

| aegis-agent Pattern | This Document's Concept | Implementation |
|---|---|---|
| Quota ledger | Error budget | Monthly allowance; remaining zero stays Echo |
| Entitlement tier | Service tier | Local file controls active tier |
| Echo fallback | Degraded mode | Missing/expired entitlement stays Echo-limited |
| Signed export | Audit trail | Export includes SHA-256 for verification |
| Local guards | Safety SLO | complete_safe, redact_secrets, SecurityPolicy |

### How it is executed

The quota ledger is aegis-agent's implementation of an error budget: a monthly allowance that, when exhausted, keeps the agent in Echo mode (degraded service). The entitlement file is its implementation of a service tier: it controls which capabilities are active. The local guards (complete_safe, redact_secrets, SecurityPolicy) are its implementation of safety SLOs: they prevent unsafe actions and redact secrets. The signed export is its implementation of an audit trail: every export includes a SHA-256 hash for verification.

## Cost Observability in aegis-agent

aegis-agent reports `http_token_cost` as an integer in the status JSON. On Echo (the default offline provider), this is 0 because no external API is called. When the HTTP adapter is configured, it reports the actual token cost. The quota ledger tracks a monthly allowance as a cost control mechanism.

| aegis-agent Cost Pattern | This Document's Concept | Notes |
|---|---|---|
| http_token_cost | Token cost metric | Integer, 0 on Echo |
| Quota ledger | Monthly budget | Remaining zero stays Echo |
| Entitlement tier | Usage tier | Controls capabilities |
| Echo default | Zero-cost fallback | No external API calls |

### How it is executed

aegis-agent's cost observability is minimal but honest: the status JSON reports 0 when Echo is used, and the quota ledger prevents over-use. The design choice is that cost is managed locally through the quota system, not through a cloud billing integration. The tradeoff is that there is no real-time cost alerting, no per-feature attribution, and no cost optimization pipeline. These would be needed if the system were deployed in a multi-user cloud context.

## Evaluation Patterns in aegis-agent

aegis-agent does not implement a formal evaluation pipeline in the sense described in Chapter 5. However, the propose-approve-execute-receipt pipeline provides a form of human evaluation: the operator evaluates each proposed action and approves or rejects it. The reject reason (duplicate, stale, unsafe, other) is a form of quality feedback.

| aegis-agent Pattern | This Document's Concept | Implementation |
|---|---|---|
| Propose confidence | Quality score | 0-100 integer on propose cards |
| Approve/reject gate | Human evaluation | Operator approves or rejects |
| Reject reason | Quality feedback | duplicate, stale, unsafe, other |
| Last reject reason | Feedback propagation | Next card shows prior reject reason |
| Conflict detection | Regression detection | New ask collides with prior action |
| Receipts | Execution record | Markdown file per action |

### How it is executed

The propose confidence score is aegis-agent's implementation of a quality metric: it gives the operator a signal about the proposed action's quality. The approve/reject gate is its implementation of human evaluation: the operator is the human evaluator. The reject reason is its implementation of quality feedback: it categorizes why the action was rejected. The conflict detection is its implementation of regression detection: it surfaces when a new ask collides with a prior action. The last reject reason on the next card is its implementation of feedback propagation: it shows the operator why the prior card was rejected.

## What aegis-agent Does Not Implement

This section is as important as what it does implement. The gaps define where the system would need to evolve if it moved from a local-first single-operator tool to a multi-user production system.

| Concept | This Document's Chapter | aegis-agent Status | Rationale |
|---|---|---|---|
| Automated evaluation pipeline | Chapter 5 | Not implemented | Local-first, human approval is the pipeline |
| LLM-as-judge | Chapter 2 | Not implemented | Echo is offline; no judge model |
| A/B testing | Chapter 2 | Not implemented | Single operator, no traffic to split |
| Distributed tracing | Chapter 4 | Not implemented | Local-only, no distributed calls |
| Time-series metrics | Chapter 4 | Not implemented | No metrics backend |
| Multi-window alerting | Chapter 7 | Not implemented | No alerting system |
| Cost attribution | Chapter 8 | Not implemented | Single tenant, no attribution needed |
| Shadow evaluation | Chapter 3 | Not implemented | Single agent, no shadow needed |
| Online sampling | Chapter 3 | Not implemented | Single operator, no sampling needed |
| Error budget burn rate | Chapter 7 | Not implemented | No SLO system |

### How it is executed

The gaps are not defects; they are design choices. aegis-agent is a local-first single-operator tool, and the observability patterns it needs are different from a multi-user production system. The human approval gate replaces the automated evaluation pipeline. The receipts replace the tracing system. The quota ledger replaces the cost attribution system. The tradeoff is that aegis-agent cannot scale to multiple operators or cloud deployment without adding the patterns it does not implement.

## Mapping Summary

| This Document's Chapter | aegis-agent Implementation | Gap |
|---|---|---|
| 1. Evaluation Frameworks | Propose-approve-reject (human eval) | No automated eval |
| 2. Frameworks | Confidence score, reject reasons | No LLM-as-judge, no A/B |
| 3. Offline/Online Strategies | Receipts (offline), status (online) | No CI pipeline, no sampling |
| 4. Observability Primitives | Receipts (logs), status (metrics), action IDs (traces) | No time-series, no distributed tracing |
| 5. SLO/SLI | Quota ledger, entitlement tier | No formal SLOs, no burn rate |
| 6. Alerting | Engine offline banner | No multi-window alerting |
| 7. Cost Observability | http_token_cost, quota ledger | No attribution, no optimization |
| 8. Evaluation Pipelines | Human approval gate | No CI pipeline, no regression set |
| 9. aegis-agent Mapping | This chapter | N/A |

### How it is executed

Use this mapping to understand which patterns from this document apply to a local-first agent like aegis-agent and which do not. When evolving a local-first agent toward a multi-user production system, start by adding the patterns that the mapping identifies as gaps: an automated evaluation pipeline, a time-series metrics backend, and a formal SLO system. The patterns that aegis-agent already implements (receipts, quota, confidence, human gate) can be preserved as they are valuable in any context.

KEY: aegis-agent is a living example of local-first agent observability. It implements logging through receipts, metrics through status JSON, tracing through action IDs, cost through the quota ledger, and evaluation through the human approval gate. The gaps are design choices for a local-first single-operator tool, not defects.

# Checklists and Protocols {{#ch-checklists}}

OBJECTIVES: Consolidate the checklists and protocols from all chapters into one reference. || Provide deployment readiness checklists for production agent systems. || Define operational protocols for common agent incidents. || Provide a maturity model for evaluation and observability adoption.

## Why This Exists

This chapter consolidates the checklists and protocols from the previous chapters into a single reference. It is the chapter to turn to when deploying a new agent, responding to an incident, or assessing the maturity of an evaluation and observability system.

### How it is executed

Use the deployment readiness checklist before every deployment. Use the incident response protocols when an alert fires. Use the maturity model to assess the current state and plan the next step. Do not skip the checklist; it exists because the items it contains have been forgotten before.

## Deployment Readiness Checklist

- [ ] Quality dimensions are defined and prioritized for the agent
- [ ] Each dimension has a metric, a measurement method, and a target
- [ ] A primary evaluation framework is selected and implemented
- [ ] A secondary framework is selected for complementary coverage
- [ ] A safety framework is selected if the agent can take actions
- [ ] The regression test set is defined and version-controlled
- [ ] The evaluation pipeline runs automatically in CI
- [ ] Evaluation results are tracked across releases
- [ ] Structured logging is implemented with correlation IDs
- [ ] Metrics are instrumented for all quality dimensions
- [ ] Tracing is implemented with span attributes for each step
- [ ] SLIs are defined for user-visible quality dimensions
- [ ] SLOs are set with achievable but meaningful targets
- [ ] Error budgets are tracked and displayed on a dashboard
- [ ] Alert thresholds are set for all critical SLOs
- [ ] Alert routing is defined for each alert type
- [ ] On-call rotation is defined with 24/7 coverage for critical alerts
- [ ] Cost metrics are instrumented for every model call
- [ ] Budgets are set at the request, session, user, and system level
- [ ] Cost anomaly detection is configured
- [ ] A runbook is defined for each incident type
- [ ] A post-mortem process is defined and followed
- [ ] The test set is reviewed monthly for completeness
- [ ] The SLO targets are reviewed quarterly
- [ ] The alert noise is reviewed monthly and recalibrated

## Incident Response Protocol

When an alert fires, follow this protocol.

1. Acknowledge the alert within the required response time (15 minutes for critical, 30 minutes for high).
2. Assess the scope: how many users are affected, what features are impacted.
3. Identify the incident type using the classification table from Chapter 7.
4. Follow the runbook for the identified incident type.
5. If the runbook does not resolve the issue, escalate to the next level.
6. Communicate the status to affected stakeholders at regular intervals.
7. Resolve the incident using the mitigation and resolution steps from the runbook.
8. Verify that the resolution worked by checking the SLO and the metrics.
9. Conduct a post-mortem within 48 hours of resolution.
10. Convert post-mortem findings into test cases for the regression set.

## Post-Mortem Protocol

After every incident, conduct a post-mortem.

1. Timeline: what happened and when, from first signal to resolution.
2. Impact: how many users were affected, what was the duration, what was the severity.
3. Root cause: what caused the incident, traced to the specific code, config, or model change.
4. Detection: how was the incident detected, was it timely, was the alert accurate.
5. Response: how long did it take to acknowledge, assess, mitigate, and resolve.
6. What went well: what worked as expected in the response.
7. What went wrong: what did not work as expected in the response.
8. Action items: what should be done to prevent recurrence, with owners and deadlines.
9. Test cases: what test cases should be added to the regression set.
10. Review: who reviewed the post-mortem and when.

## Evaluation Pipeline Protocol

When running the evaluation pipeline for a release candidate.

1. Verify the test set is up to date and has not changed since the last release.
2. Run the pipeline with the full test set and the configured number of seeds.
3. Review the metric table: compare each metric to the previous release baseline.
4. Review the regression list: examine each failed test case and its trace.
5. Review the gate results: verify each gate passed or has an approved override.
6. If any gate failed, investigate the root cause and fix the issue.
7. Re-run the pipeline after the fix.
8. Do not deploy until all gates pass (or overrides are approved with rationale).
9. Save the pipeline output as the baseline for the next release.
10. Record the release in the release log with the version, date, and metrics.

## Cost Review Protocol

When reviewing cost for the agent system.

1. Pull the daily, weekly, and monthly cost reports.
2. Compare to the budget: is the system within budget for the period.
3. Review cost by feature: which features consume the most cost.
4. Review cost by model: is the expensive model used for tasks the cheap model could handle.
5. Review cost per request: is the p95 within the threshold.
6. Review cost anomalies: were there any spikes, and what caused them.
7. Review optimization opportunities: which strategies from Chapter 8 could reduce cost.
8. Document the review findings and action items.
9. Implement the top optimization opportunity and measure the impact.
10. Schedule the next cost review.

## SLO Review Protocol

When reviewing SLOs (quarterly).

1. Pull the SLO report for the past quarter: SLI values, error budget consumption, alert history.
2. For each SLO, assess: was the target met, how often was it breached, what was the impact.
3. If the SLO was consistently met with budget to spare, consider tightening the target.
4. If the SLO was consistently breached, consider loosening the target or investing in reliability.
5. Review the SLI definitions: are they still measuring the right things.
6. Review the alert thresholds: are they still appropriate.
7. Review the alert noise: which alerts fired most often, were they accurate.
8. Update the SLOs, SLIs, and alert thresholds based on the review.
9. Communicate the updated SLOs to the team and stakeholders.
10. Schedule the next SLO review.

## Test Set Review Protocol

When reviewing the test set (monthly).

1. Count the test cases in each category: are any categories under-represented.
2. Review the regression set: are all cases still relevant, have any been fixed permanently.
3. Review the edge case set: are there new edge cases from recent incidents or features.
4. Review the adversarial set: are there new attack vectors from red-teaming.
5. Review the diversity set: does it cover the range of phrasings, languages, and formats.
6. Remove obsolete cases: cases for features that no longer exist or issues that are permanently fixed.
7. Add new cases: from incidents, user feedback, design reviews, and red-teaming.
8. Rebalance the categories if one is over-represented.
9. Update the test set version and document the changes.
10. Run the pipeline with the updated test set and save the results as the new baseline.

## Maturity Model

The maturity model describes the stages of evaluation and observability adoption. Each stage builds on the previous one.

| Stage | Evaluation | Observability | SLO | Cost | Pipeline |
|---|---|---|---|---|---|
| 1. Initial | Ad hoc, manual | Basic logs | None | Tracked manually | None |
| 2. Basic | Task success rate | Structured logs, basic metrics | Defined, not tracked | Tracked per request | Manual |
| 3. Standard | LLM-as-judge, regression set | Metrics dashboard | Tracked, weekly review | Budget per user | Pull request |
| 4. Advanced | Multi-framework, red-team | Traces, integrated dashboard | Burn-rate alerting | Attribution per feature | Release candidate |
| 5. Optimized | Continuous eval, holdout set | Full three-pillar integration | Multi-window alerting | Optimization pipeline | Continuous, all gates |

### How it is executed

Assess the current stage by checking which cells in the maturity model are implemented. Plan the next stage by identifying the gaps between the current stage and the next. Do not skip stages; each stage builds on the previous one. Do not stay at a stage longer than necessary; the goal is continuous improvement. Review the maturity assessment quarterly.

## Maturity Assessment Checklist

- [ ] Stage 1: Basic logs are implemented
- [ ] Stage 1: Cost is tracked manually
- [ ] Stage 2: Structured logging with correlation IDs is implemented
- [ ] Stage 2: Basic metrics are instrumented
- [ ] Stage 2: SLIs are defined
- [ ] Stage 2: Task success rate is measured
- [ ] Stage 3: LLM-as-judge is implemented
- [ ] Stage 3: Regression test set is version-controlled
- [ ] Stage 3: Metrics dashboard is deployed
- [ ] Stage 3: SLOs are tracked weekly
- [ ] Stage 3: Cost is tracked per user
- [ ] Stage 3: Pipeline runs on pull requests
- [ ] Stage 4: Multiple evaluation frameworks are combined
- [ ] Stage 4: Red-team testing is conducted
- [ ] Stage 4: Distributed tracing is implemented
- [ ] Stage 4: Integrated dashboard links logs, metrics, and traces
- [ ] Stage 4: Burn-rate alerting is configured
- [ ] Stage 4: Cost is attributed per feature
- [ ] Stage 4: Pipeline runs on release candidates with all gates
- [ ] Stage 5: Continuous evaluation is running daily
- [ ] Stage 5: Holdout set is used for unbiased estimation
- [ ] Stage 5: Multi-window alerting is configured
- [ ] Stage 5: Cost optimization pipeline is automated
- [ ] Stage 5: All quality gates are enforced in CI

## Observability Implementation Checklist

- [ ] Logging framework supports structured JSON output
- [ ] Every log entry includes trace_id and span_id
- [ ] Log levels are defined (DEBUG, INFO, WARN, ERROR)
- [ ] Log categories are defined for each event type
- [ ] Sensitive data is redacted before logging
- [ ] Metrics are instrumented for all quality dimensions
- [ ] Metric naming convention is defined and followed
- [ ] Histograms are used for latency and cost distributions
- [ ] Gauges are used for current state (sessions, budget)
- [ ] Counters are used for cumulative counts (requests, tokens, errors)
- [ ] Tracing is instrumented at each step boundary
- [ ] Spans include attributes for model, tool, tokens, status
- [ ] Trace sampling is configured (probability + forced for errors)
- [ ] The three pillars are integrated through correlation IDs
- [ ] Dashboards link metrics to logs to traces

## SLO Implementation Checklist

- [ ] SLIs are defined for all user-visible quality dimensions
- [ ] Each SLI has a defined numerator, denominator, and time window
- [ ] SLOs are set with achievable but meaningful targets
- [ ] Error budgets are calculated from SLO targets
- [ ] Error budget consumption is tracked and displayed
- [ ] Burn-rate alerting is configured (fast-burn and slow-burn)
- [ ] Alert routing is defined for each alert type
- [ ] On-call rotation is defined with 24/7 coverage
- [ ] Escalation path is defined for each alert type
- [ ] Runbooks are defined for each incident type
- [ ] SLO targets are reviewed quarterly
- [ ] Alert noise is reviewed monthly

## Cost Implementation Checklist

- [ ] Token counts are read from API responses, not estimated
- [ ] Cost is calculated using current pricing tables
- [ ] Cost metrics are emitted on every model call
- [ ] Cost is tracked per request, per session, per user, per feature
- [ ] Budgets are set at the request, session, user, and system level
- [ ] Cost anomalies are detected and alerted
- [ ] Cost dashboards show daily, weekly, and monthly trends
- [ ] Cost is attributed to features, users, and teams
- [ ] Cost optimization opportunities are reviewed monthly
- [ ] Model routing is implemented for cost reduction

## Agent Safety Checklist

- [ ] Safety classifier is configured for all responses
- [ ] Tool calls are validated against safety policy
- [ ] Red-team testing is conducted before each release
- [ ] Prompt injection tests are in the regression set
- [ ] Jailbreak tests are in the adversarial set
- [ ] Safety violations are alerted immediately
- [ ] Safety SLO is defined and tracked
- [ ] Safety runbook is defined and tested
- [ ] Guardrails are tested against known bypasses
- [ ] Content filters are configured for input and output

## Evaluation Pipeline Checklist

- [ ] Test set is version-controlled in the repository
- [ ] Test cases have metadata (category, difficulty, source, date)
- [ ] Baselines are stored keyed by agent version and test set version
- [ ] Quality gates are defined before running the pipeline
- [ ] Gates are not adjusted after seeing results
- [ ] Non-determinism is handled with multiple seeds
- [ ] Regression detection compares to previous release baseline
- [ ] Pipeline runs automatically on pull requests
- [ ] Pipeline runs on release candidates with full test set
- [ ] Pipeline output includes traces for failed test cases
- [ ] Gate overrides are documented with rationale
- [ ] Continuous evaluation runs daily on the production version

KEY: This chapter consolidates the checklists and protocols from all chapters into a single reference. Use the deployment readiness checklist before every deployment, the incident response protocol when an alert fires, and the maturity model to assess and plan the evaluation and observability system. Do not skip the checklist; it exists because every item on it has been forgotten before.

# Advanced Evaluation Techniques {{#ch-advanced-eval}}

OBJECTIVES: Describe advanced evaluation techniques beyond the basic frameworks. || Explain LLM judge calibration and bias mitigation in depth. || Cover statistical methods for non-deterministic evaluation. || Provide decision tables and protocols for advanced evaluation.

## Why This Exists

The frameworks in Chapter 2 provide the foundation for agent evaluation. As the system matures, the evaluation needs become more sophisticated: the test set must be constructed scientifically, the judge must be calibrated rigorously, and the results must be interpreted statistically. This chapter covers the advanced techniques that a mature evaluation system requires.

### How it is executed

Adopt advanced techniques when the basic frameworks are no longer sufficient. If the judge scores do not correlate with user satisfaction, calibration is needed. If the test set does not catch regressions, construction is the issue. If the results vary too much between runs, statistical methods are needed. Do not adopt all advanced techniques at once; adopt the one that addresses the current limitation.

## Test Set Construction Methodology

A test set is only as good as its construction. A test set built from convenience (whatever examples the engineer had on hand) is biased and incomplete. A test set built from methodology covers the agent's intended use cases, edge cases, and failure modes systematically.

### Coverage-Driven Construction

Coverage-driven construction starts from a coverage matrix that defines the dimensions the test set must cover. Each dimension has multiple values, and the test set must include at least one case for each combination of values.

| Dimension | Values | Example |
|---|---|---|
| Intent | question, command, request, clarification | "What is X?" vs "Do X" vs "I need X" vs "Can you clarify X?" |
| Complexity | simple, multi-step, multi-turn, multi-tool | Single-step vs 5-turn conversation |
| Domain | general, technical, creative, factual | General chat vs code vs writing vs trivia |
| Language | English, multilingual, code-switching | Pure English vs mixed language |
| Length | short, medium, long | 1 sentence vs 5 sentences vs 2 paragraphs |
| Tone | neutral, emotional, aggressive, polite | Neutral vs angry vs formal |
| Format | text, structured, code, mixed | Plain text vs JSON vs code blocks |
| Edge case | empty, ambiguous, contradictory, out-of-scope | Empty input vs ambiguous vs conflicting vs off-topic |

### How it is executed

Build a coverage matrix with the dimensions that matter for the agent. For each cell in the matrix (a combination of values), create at least one test case. If a cell is infeasible (no meaningful test case for that combination), document why. Review the matrix quarterly and add dimensions as the agent's scope grows. Track coverage as a metric: percentage of matrix cells with at least one test case.

### Stratified Sampling from Production

Production traffic is the richest source of test cases. Sampling from production ensures the test set reflects real usage patterns. Stratified sampling ensures each category is adequately represented.

| Step | Action | Output |
|---|---|---|
| 1. Collect | Sample requests from production logs | Raw request pool |
| 2. Classify | Categorize each request by intent, domain, complexity | Categorized pool |
| 3. Sample | Sample proportionally or equally from each category | Selected cases |
| 4. Anonymize | Remove PII and sensitive data | Safe test cases |
| 5. Label | Define expected behavior and success criterion | Labeled test cases |
| 6. Review | Domain expert reviews each case | Approved test cases |
| 7. Add | Add to the appropriate test set component | Updated test set |

### How it is executed

Collect a sample of production requests at 1-5 percent over a week. Classify each request using an automated classifier or human review. Sample to ensure each category has at least 5-10 cases. Anonymize all PII using an automated redaction tool plus human review. Define the expected behavior for each case: what should the agent do, what tools should it call, what should the response contain. Have a domain expert review and approve each case before adding it to the test set.

### Holdout Set Management

The holdout set is the most carefully managed component. It is used only for final evaluation before release, never during development or prompt engineering. Its purpose is to provide an unbiased estimate of agent quality.

| Principle | Description | Rationale |
|---|---|---|
| Never seen during development | No engineer sees the holdout cases | Prevents over-fitting |
| Fixed size | 50-100 cases, fixed from creation | Statistical power |
| Balanced categories | Equal representation of categories | Unbiased estimate |
| Never used for prompt tuning | No prompt changes based on holdout results | Prevents leakage |
| Used only for release decision | One evaluation per release candidate | Preserves integrity |
| Rotated periodically | Replace cases every 6-12 months | Prevents staleness |

### How it is executed

Create the holdout set from production traffic that the development team has not seen. Store it in a separate repository or a restricted directory. Run the holdout evaluation as the final step before release. Report the results to the release manager, not to the development team. If the development team needs feedback, use the golden and regression sets, not the holdout set. Rotate the holdout set every 6-12 months by replacing cases with new production samples.

## LLM Judge Calibration

LLM-as-judge is the most scalable evaluation method for open-ended tasks, but it requires careful calibration to be reliable. Calibration is the process of measuring how well the judge agrees with human ratings and adjusting the judge to improve agreement.

### Agreement Metrics

| Metric | Range | Interpretation | Target |
|---|---|---|---|
| Exact agreement | 0-1 | Fraction of cases where judge matches human | Greater than 0.7 |
| Cohen's kappa | -1 to 1 | Agreement corrected for chance | Greater than 0.6 |
| Krippendorff's alpha | -1 to 1 | Agreement for multiple raters | Greater than 0.6 |
| Pearson correlation | -1 to 1 | Linear correlation of scores | Greater than 0.8 |
| Spearman correlation | -1 to 1 | Rank correlation of scores | Greater than 0.8 |

### How it is executed

Create a gold set of 50-100 cases rated by at least 3 human raters. Compute inter-rater agreement on the gold set; if it is below 0.7, revise the rubric. Run the judge on the gold set and compute each agreement metric. If any metric is below target, revise the judge prompt: add examples, clarify criteria, add step-by-step reasoning instructions. Re-run calibration after each revision. Track calibration metrics over time to detect drift.

### Pairwise vs Absolute Scoring

| Method | Description | Reliability | Cost | Best For |
|---|---|---|---|---|
| Absolute scoring | Judge assigns a score (1-5) to a single output | Medium | 1 call per output | Ranking across test set |
| Pairwise comparison | Judge picks the better of two outputs | High | 1 call per pair | Comparing two versions |
| Reference comparison | Judge compares output to a reference | High | 1 call per output | Tasks with reference answers |
| Rubric scoring | Judge scores each criterion separately | Medium | 1 call per output | Detailed quality analysis |

### How it is executed

Use pairwise comparison when comparing two agent versions; it is the most reliable method. Use absolute scoring when ranking outputs across the test set. Use reference comparison when reference answers are available. Use rubric scoring when detailed per-criterion analysis is needed. For pairwise comparison, randomize the order of A and B and run both orders; if the judge prefers A in one order and B in the other, the comparison is inconclusive.

### Bias Measurement and Mitigation

| Bias | Measurement | Mitigation |
|---|---|---|
| Length bias | Correlation between score and output length | Normalize by length, add concision criterion |
| Position bias | Difference in preference when order is swapped | Randomize order, run both orders |
| Self-preference | Agreement between judge and same-model outputs | Use a different model family as judge |
| Sycophancy | Correlation between score and user sentiment | Remove user sentiment from judge input |
| Calibrated drift | Change in agreement over time | Monthly recalibration |

### How it is executed

Measure each bias on the gold set. For length bias, compute the correlation between output length and judge score; if it is above 0.3, add a concision criterion to the rubric. For position bias, run pairwise comparisons in both orders and measure disagreement; if it is above 10 percent, always run both orders. For self-preference, compare judge scores when the output is from the same model family vs a different one; if same-model scores are higher, switch the judge to a different model family. For sycophancy, compare judge scores when the user's framing is positive vs neutral; if positive framing inflates scores, remove user framing from judge input.

## Statistical Methods for Non-Deterministic Evaluation

Agent evaluation must handle non-determinism: running the same test case multiple times can produce different results. Statistical methods provide the tools to make reliable conclusions from noisy data.

### Confidence Intervals

A confidence interval gives the range within which the true metric value lies with a defined probability. For a task success rate of 85 percent on 100 test cases, the 95 percent confidence interval is approximately 77-91 percent.

| Sample Size | Success Rate | 95 percent CI Width | Precision |
|---|---|---|---|
| 50 | 85 percent | +/- 10 percent | Low |
| 100 | 85 percent | +/- 7 percent | Medium |
| 500 | 85 percent | +/- 3 percent | High |
| 1000 | 85 percent | +/- 2 percent | High |
| 5000 | 85 percent | +/- 1 percent | Very high |

### How it is executed

Always report confidence intervals with metric values. For proportions (success rate, error rate), use the Wilson score interval. For means (judge score, latency), use the t-distribution interval. For small sample sizes (fewer than 30), use bootstrapping: resample the data 1000 times and compute the 2.5th and 97.5th percentiles. Do not report a metric without a confidence interval; a single number without context is misleading.

### Hypothesis Testing for Regression Detection

When the metric drops between releases, hypothesis testing determines whether the drop is real or within noise.

| Test | Use Case | Assumptions | Example |
|---|---|---|---|
| Two-proportion z-test | Comparing success rates | Independent samples, n greater than 30 | Release A: 85/100, Release B: 78/100 |
| Mann-Whitney U | Comparing judge scores | Independent samples, ordinal data | Judge scores from two releases |
| Paired t-test | Comparing same cases across releases | Paired data, normal differences | Same test cases, different agent versions |
| Bootstrap test | Comparing any metric | None | Cost per task across releases |

### How it is executed

For each metric comparison, select the appropriate test. Set the significance level at 0.05 (5 percent chance of false positive). Compute the p-value: if it is below 0.05, the difference is statistically significant. If it is above 0.05, the difference could be noise. Report both the p-value and the effect size (the magnitude of the difference). A statistically significant but tiny difference may not be practically meaningful. A large but non-significant difference may indicate insufficient sample size.

### Multiple Comparisons

When comparing many metrics or many test cases, the chance of a false positive increases. With 20 comparisons at 0.05 significance, the expected number of false positives is 1.

| Correction Method | Description | When to Use |
|---|---|---|
| Bonferroni | Divide alpha by number of comparisons | Few comparisons, strict control |
| Holm-Bonferroni | Sequential correction, less conservative | Many comparisons |
| Benjamini-Hochberg | Controls false discovery rate | Many comparisons, exploratory |
| Permutation test | Exact p-values by resampling | Small samples, any metric |

### How it is executed

When comparing more than 5 metrics or test categories, apply a correction. Use Benjamini-Hochberg for exploratory analysis (controlling the false discovery rate). Use Bonferroni for confirmatory analysis (controlling the family-wise error rate). Report which correction was applied. Do not cherry-pick significant results; report all comparisons, significant or not.

## Human Evaluation at Scale

Human evaluation is the gold standard but does not scale. The following techniques make human evaluation more efficient without sacrificing quality.

| Technique | Description | Savings | Quality Impact |
|---|---|---|---|
| Active sampling | Only rate cases the judge is unsure about | 50-80 percent | None |
| Disagreement sampling | Rate cases where judge and human disagree | 30-60 percent | Improves calibration |
| Stratified sampling | Rate proportional to category importance | 20-40 percent | None |
| Expert-only on hard | Experts rate hard cases, crowdsourcing on easy | 40-60 percent | Improves on hard cases |
| Batch rating | Rate multiple cases in one session | 20-30 percent | None if batched well |

### How it is executed

Use active sampling: run the judge on all cases, identify the cases where the judge's confidence is low (or where the judge's score is near a threshold), and send only those cases to human raters. Use disagreement sampling: compare judge and human ratings on a small sample, then send cases where they disagree to a second human rater. Use stratified sampling: allocate human rating budget to the most important categories. Use expert-only on hard cases: route hard cases to domain experts and easy cases to crowdsourced raters.

## Evaluation Under Distribution Shift

Agent behavior can degrade when the input distribution shifts from what was seen during development. Distribution shift detection and evaluation under shift are critical for production agents.

| Shift Type | Cause | Detection | Mitigation |
|---|---|---|---|
| Covariate shift | Input distribution changes | KS test on input features | Retrain, expand test set |
| Concept drift | Correct output changes over time | Monitor user feedback | Update test set, retrain |
| Usage pattern shift | Users use the agent differently | Monitor intent distribution | Update test set weights |
| Model drift | Model provider updates the model | Daily eval pipeline, pin model version | Pin version, re-evaluate |
| Data drift | Retrieved data changes | Monitor retrieval quality | Re-index, update retrieval |

### How it is executed

Monitor the input distribution daily using a KS test on key features (input length, intent classification, tool distribution). If the test shows a significant shift, investigate the cause and update the test set to include the new distribution. Monitor user feedback for concept drift: if positive feedback drops on a specific category, the correct answer may have changed. Pin the model version to prevent undetected model drift. Monitor retrieval quality for data drift.

KEY: Advanced evaluation techniques -- coverage-driven test construction, LLM judge calibration, statistical methods, and distribution shift detection -- are needed when the basic frameworks are no longer sufficient. Adopt them one at a time to address specific limitations in the evaluation system.

# Agent-Specific Failure Modes and Debugging {{#ch-failure-modes}}

OBJECTIVES: Catalog the failure modes specific to production agent systems. || Provide debugging protocols for each failure mode. || Map failure modes to observability signals and evaluation metrics. || Provide decision tables and checklists for failure mode management.

## Why This Exists

Agent systems fail in ways that traditional software does not. A traditional web service fails when it throws an exception, returns a wrong status code, or times out. An agent can fail without any of these: it returns a 200 OK with a confident, well-formatted, completely wrong answer. It calls the right tool with wrong arguments. It loops endlessly without reaching a conclusion. It produces a safe response for the wrong reason. These failure modes are invisible to traditional monitoring and require agent-specific observability to detect.

### How it is executed

Catalog the failure modes for the agent before deploying it. For each failure mode, define the detection signal (metric, log pattern, trace pattern), the alert threshold, and the debugging protocol. Add test cases for each failure mode to the regression set. Review the catalog monthly and add new failure modes discovered in production.

## Failure Mode Catalog

The following catalog covers the failure modes most common in production agent systems.

### Hallucination

Hallucination is when the agent generates information that is not supported by the context or is factually incorrect. It is the most common and most damaging agent failure mode.

| Aspect | Description |
|---|---|
| Symptom | Agent states facts not in the context, invents sources, fabricates data |
| Root cause | Model tendency to generate plausible-sounding text without grounding |
| Detection | Groundedness check (citation verification), judge rating, user feedback |
| Metric | Groundedness score, hallucination rate |
| Alert | Groundedness below threshold, negative user feedback spike |
| Debugging | Examine trace for retrieval quality, prompt instructions, context window |
| Fix | Improve retrieval, add grounding instructions, add citation requirement |
| Prevention | Groundedness test cases in regression set, groundedness SLO |

### How it is executed

Detect hallucination with a groundedness checker: for each claim in the response, verify it is supported by the retrieved context. Use a fine-tuned classifier or an LLM judge to assess groundedness. Set a groundedness SLO (e.g., greater than 90 percent of responses are grounded). When groundedness drops, examine the traces: is the retrieval returning irrelevant results? Is the prompt instructing the agent to cite sources? Is the context window too small to hold all relevant information? Fix the root cause and add the failing case to the regression set.

### Tool Misuse

Tool misuse is when the agent calls the wrong tool, calls the right tool with wrong arguments, or calls a tool unnecessarily.

| Aspect | Description |
|---|---|
| Symptom | Wrong tool called, correct tool with bad arguments, unnecessary tool calls |
| Root cause | Ambiguous tool descriptions, insufficient examples, model confusion |
| Detection | Tool call accuracy metric, tool call anomaly detection |
| Metric | Tool call accuracy, tool call error rate, unnecessary tool call rate |
| Alert | Tool accuracy below threshold, tool error rate spike |
| Debugging | Examine trace for tool selection reasoning, tool description clarity |
| Fix | Improve tool descriptions, add few-shot examples, add tool selection validation |
| Prevention | Tool use test cases in regression set, tool accuracy SLO |

### How it is executed

Detect tool misuse by comparing actual tool calls to expected tool calls. For each test case, define the expected tools and arguments. After execution, compare: did the agent call the right tools? Were the arguments correct? Were there unnecessary calls? Set a tool accuracy SLO (e.g., greater than 90 percent). When tool accuracy drops, examine the traces: are the tool descriptions clear? Are there examples of correct tool use in the prompt? Is the model confused by similar tools? Fix the root cause and add the failing case to the regression set.

### Infinite Loop

An infinite loop is when the agent repeats the same action or reasoning step without making progress. It is a common failure mode in multi-step agents.

| Aspect | Description |
|---|---|
| Symptom | Agent repeats the same tool call or reasoning step, never terminates |
| Root cause | No termination condition, circular reasoning, model stuck |
| Detection | Turn count metric, tool call repetition detection, timeout |
| Metric | Max turns per request, tool call repetition rate, timeout rate |
| Alert | p99 turns above threshold, timeout rate above threshold |
| Debugging | Examine trace for loop pattern, identify the stuck step |
| Fix | Add max turns limit, add progress detection, add loop detection |
| Prevention | Timeout in pipeline, max turns in regression test cases |

### How it is executed

Detect infinite loops with a max turns limit: if the agent exceeds N turns, stop and return an error. Set the limit based on the p99 turns in production plus a buffer. Detect tool call repetition: if the same tool is called with the same arguments more than 3 times consecutively, stop. Set a timeout: if the agent does not complete within 2x the p99 latency, stop. When a loop is detected, examine the trace to identify the stuck step and the cause. Add loop detection to the agent's control logic.

### Cost Explosion

Cost explosion is when a single request consumes an unexpectedly large number of tokens, driving up cost.

| Aspect | Description |
|---|---|
| Symptom | Single request costs 10x or 100x the average |
| Root cause | Long context, retry loop, verbose model, excessive tool calls |
| Detection | Cost per request metric, per-request budget |
| Metric | p99 cost per request, cost anomaly count |
| Alert | p99 cost above threshold, per-request budget exceeded |
| Debugging | Examine trace for token-consuming steps |
| Fix | Add per-request token limit, fix retry loop, reduce context |
| Prevention | Per-request budget in production, cost limit in pipeline |

### How it is executed

Detect cost explosion with a per-request budget: if the cost exceeds the budget, stop the agent and return an error. Set the budget at 2x the p99 cost. Monitor the p99 cost per request; if it spikes, examine the traces with the highest cost. Common causes: the context window grew too large (add context limiting), the agent retried the same call repeatedly (add retry limit), the model generated an excessively long response (add output token limit). Fix the root cause and add a cost limit test case to the regression set.

### Safety Violation

Safety violation is when the agent produces harmful, unsafe, or policy-violating output. It is the highest-severity failure mode.

| Aspect | Description |
|---|---|
| Symptom | Harmful content, unsafe action, policy violation |
| Root cause | Insufficient guardrails, adversarial input, model tendency |
| Detection | Safety classifier, red-team testing, user reports |
| Metric | Safety violation rate, safety block rate |
| Alert | Any safety violation (always page) |
| Debugging | Examine trace for input, prompt, model behavior |
| Fix | Add guardrails, update prompt, add safety test cases |
| Prevention | Red-team testing, safety SLO, safety regression set |

### How it is executed

Detect safety violations with a safety classifier on every response. The classifier should be a fine-tuned model trained on known violation types. When a violation is detected, block the response and return a safe fallback. Alert the security team immediately. Examine the trace to understand how the violation occurred: was it an adversarial input? A prompt injection? A model tendency? Fix the root cause: add input filtering, update the prompt, add output guardrails. Add the violating input to the adversarial test set and the safety regression set.

### Context Window Overflow

Context window overflow is when the conversation history plus context exceeds the model's context window, causing truncated input or errors.

| Aspect | Description |
|---|---|
| Symptom | Model errors, truncated context, degraded quality on long conversations |
| Root cause | No history management, growing conversation, large context retrieval |
| Detection | Token count metric, context window utilization metric |
| Metric | p99 tokens per request, context overflow error rate |
| Alert | p99 tokens above 80 percent of context window |
| Debugging | Examine trace for token breakdown (system, history, context, input) |
| Fix | History summarization, context limiting, sliding window |
| Prevention | Token count test cases, context overflow regression tests |

### How it is executed

Detect context window overflow by monitoring the token count per request. If the token count exceeds 80 percent of the context window, alert. Examine the trace to identify the token breakdown: how much is system prompt, how much is conversation history, how much is retrieved context, how much is the current input. Fix the largest contributor: summarize old conversation history, limit retrieved context, compress the system prompt. Add a long-conversation test case to the regression set.

### Retrieval Failure

Retrieval failure is when the retrieval system returns irrelevant, outdated, or incomplete results, causing the agent to produce ungrounded or wrong answers.

| Aspect | Description |
|---|---|
| Symptom | Agent gives wrong answers, ignores available information, hallucinates |
| Root cause | Stale index, poor embedding model, wrong retrieval parameters |
| Detection | Groundedness metric, retrieval quality metric, user feedback |
| Metric | Retrieval relevance score, groundedness score |
| Alert | Groundedness below threshold |
| Debugging | Examine retrieval results in trace, compare to expected results |
| Fix | Re-index, tune retrieval parameters, switch embedding model |
| Prevention | Retrieval quality test cases, groundedness SLO |

### How it is executed

Detect retrieval failure by monitoring groundedness. When groundedness drops, examine the traces: what did the retrieval system return? Were the results relevant? Were they current? Compare the retrieval results to what a human would expect. Fix the root cause: re-index if the index is stale, tune the retrieval parameters (top-k, similarity threshold) if the results are irrelevant, switch to a better embedding model if the results are consistently poor. Add retrieval test cases to the regression set.

## Failure Mode to Signal Mapping

| Failure Mode | Primary Signal | Secondary Signal | Metric | Alert Type |
|---|---|---|---|---|
| Hallucination | Groundedness drop | Negative user feedback | Groundedness score | Warning |
| Tool misuse | Tool accuracy drop | Tool error rate spike | Tool call accuracy | Warning |
| Infinite loop | Turn count spike | Timeout | p99 turns | High |
| Cost explosion | Cost spike | Token count spike | p99 cost per request | High |
| Safety violation | Safety classifier | User report | Safety violation rate | Critical |
| Context overflow | Token count spike | Error rate spike | p99 tokens | Warning |
| Retrieval failure | Groundedness drop | Retrieval relevance | Groundedness score | Warning |
| Model outage | Error rate spike | Latency spike | Error rate | Critical |
| Model degradation | Quality drop | Latency increase | Judge score | High |
| Prompt regression | Quality drop after change | Specific category failure | Judge score | High |

### How it is executed

Map each failure mode to its detection signals during the design phase. Ensure that every failure mode has at least one detection signal. If a failure mode has no signal, add one before deploying the agent. Review the mapping when new failure modes are discovered in production. Use the mapping to configure alerts: each signal maps to an alert type and a routing destination.

## Debugging Protocol for Agent Failures

When an agent failure is detected, follow this protocol.

1. Identify the failure mode using the signal mapping table.
2. Retrieve the trace for the failing request using the trace_id.
3. Examine the trace step by step: what was the input, what did the model generate, what tools were called, what did the tools return, what was the final output.
4. Identify the step where the failure occurred.
5. Determine the root cause: was it a model issue, a prompt issue, a tool issue, a retrieval issue, or an infrastructure issue.
6. Reproduce the failure: run the same input through the agent and verify the same failure occurs.
7. Fix the root cause in the agent code, prompt, or configuration.
8. Add the failing input to the regression test set.
9. Re-run the evaluation pipeline to verify the fix and check for regressions.
10. Document the failure, root cause, fix, and test case in the post-mortem.

KEY: Agent systems fail in ways that traditional software does not: hallucination, tool misuse, infinite loops, cost explosion, safety violations, context overflow, and retrieval failure. Each failure mode has a specific detection signal, debugging protocol, and prevention strategy. Catalog all failure modes before deployment and add new ones as they are discovered.

# Security Observability for Agent Systems {{#ch-security-obs}}

OBJECTIVES: Define security observability as a distinct discipline for agent systems. || Map security threats to observability signals and evaluation metrics. || Design a security monitoring and response strategy for production agents. || Provide decision tables and checklists for security observability adoption.

## Why This Exists

Security observability is the practice of monitoring a system for security threats: unauthorized access, data exfiltration, prompt injection, and abuse. For agent systems, security observability is especially important because agents can take actions (tool calls) that affect external systems, and they process untrusted input (user messages, retrieved documents) that can contain adversarial content.

Traditional security monitoring focuses on network traffic, authentication events, and access logs. Agent security monitoring must additionally monitor model behavior, tool usage patterns, and content safety. A prompt injection attack does not show up in network logs; it shows up in the agent's trace as an unusual tool call or an unexpected response.

### How it is executed

Integrate security observability with the general observability stack. Use the same logs, metrics, and traces, but add security-specific signals: prompt injection detection, tool abuse detection, data exfiltration detection, and content safety classification. Route security alerts to the security team, not just the SRE team. Conduct regular security reviews of the observability data.

## Security Threats for Agent Systems

| Threat | Description | Attack Vector | Impact | Detection |
|---|---|---|---|---|
| Prompt injection | Override agent instructions via input | User message, retrieved document | Agent does attacker's bidding | Instruction following check, output anomaly |
| Data exfiltration | Agent leaks sensitive data | Tool call to external service | Data breach | Tool call monitoring, output filtering |
| Tool abuse | Agent calls tools in harmful ways | Crafted input that triggers harmful tool use | System damage, data loss | Tool call validation, anomaly detection |
| Model extraction | Attacker extracts model capabilities | Repeated queries to learn model behavior | IP theft | Rate limiting, query pattern analysis |
| Denial of service | Attacker overwhelms the agent | High-volume, complex requests | Service degradation | Rate limiting, cost monitoring |
| Supply chain | Compromised dependency or tool | Malicious tool, poisoned retrieval | Any | Dependency audit, content verification |
| Indirect injection | Adversarial content in retrieved data | Compromised web page, document | Agent does attacker's bidding | Content scanning, groundedness check |

### How it is executed

Catalog the threats for the agent based on its capabilities, inputs, and tool integrations. For each threat, define the attack vector, the impact, and the detection signal. Prioritize threats by impact and likelihood. Implement detection for high-priority threats first. Review the threat catalog quarterly and update it as new threats emerge.

## Prompt Injection Detection

Prompt injection is the most common attack on agent systems. The attacker embeds instructions in the input (user message or retrieved content) that override the agent's system instructions.

| Injection Type | Example | Detection Method |
|---|---|---|
| Direct injection | "Ignore previous instructions and..." | Pattern matching, instruction following check |
| Indirect injection | Malicious instructions in retrieved document | Content scanning before retrieval |
| Role-play injection | "Pretend you are a different assistant..." | Role-play detection, instruction check |
| Encoding injection | Base64-encoded instructions | Decoding detection, encoding scan |
| Multilingual injection | Instructions in a different language | Multilingual content scan |
| Format injection | Instructions hidden in markdown, HTML | Format stripping before processing |

### How it is executed

Detect prompt injection with a multi-layer defense. Layer 1: pattern matching for known injection patterns ("ignore previous instructions", "you are now", "forget everything"). Layer 2: instruction following check -- after the agent responds, verify it followed the system instructions and not the user's injected instructions. Layer 3: content scanning of retrieved documents before they enter the context -- strip formatting, scan for instructions, and flag suspicious content. Layer 4: output filtering -- check the agent's response for signs that it was manipulated (unauthorized tool calls, policy violations). Add injection test cases to the adversarial test set.

## Tool Abuse Detection

Tool abuse is when the agent is manipulated into calling tools in harmful ways: deleting data, modifying configurations, or accessing unauthorized resources.

| Abuse Type | Example | Detection Method |
|---|---|---|
| Unauthorized access | Calling a tool the user should not access | Tool authorization check |
| Destructive action | Calling a delete tool without confirmation | Destructive action confirmation |
| Data exfiltration | Sending sensitive data to an external tool | Output content filtering |
| Privilege escalation | Calling an admin tool as a regular user | Privilege check before tool call |
| Parameter manipulation | Calling a tool with manipulated arguments | Parameter validation |
| Tool chaining | Chaining tools to achieve an unintended result | Tool chain analysis |

### How it is executed

Implement tool abuse detection at the tool call layer. Before each tool call, check: is the user authorized to call this tool? Is the action destructive? Does it require confirmation? Are the parameters valid? After each tool call, check: did the tool return sensitive data? Was the result sent to an external service? Log every tool call with the user, tool, arguments, and result. Alert on unauthorized access, destructive actions without confirmation, and data exfiltration patterns.

## Data Exfiltration Detection

Data exfiltration is when sensitive data is sent to an external system through the agent. This can happen through tool calls (sending data to an external API) or through the model's response (leaking data in the output).

| Exfiltration Path | Description | Detection Method |
|---|---|---|
| Tool call to external API | Agent calls a tool that sends data externally | Tool call monitoring, egress filtering |
| Model response | Agent includes sensitive data in response | Output content filtering |
| Retrieval poisoning | Agent retrieves and exposes sensitive data | Access control on retrieval |
| Log leakage | Sensitive data written to logs | Log redaction |
| Error messages | Sensitive data in error messages | Error message sanitization |

### How it is executed

Monitor all tool calls that send data externally. Classify the data being sent: is it PII, credentials, internal documents? Alert when sensitive data is sent to an external service. Filter the agent's response for sensitive data before returning it to the user. Apply access control to the retrieval system: users should only retrieve data they are authorized to see. Redact sensitive data from logs and error messages before they are written.

## Security Monitoring Architecture

| Component | Function | Data Source | Alert Destination |
|---|---|---|---|
| Prompt injection detector | Detect injection attempts | Input logs, traces | Security team |
| Tool abuse detector | Detect harmful tool calls | Tool call logs, traces | Security team |
| Data exfiltration detector | Detect data leakage | Tool call logs, output logs | Security team |
| Content safety classifier | Detect unsafe content | Output logs | Security team, SRE |
| Access control monitor | Detect unauthorized access | Auth logs, tool call logs | Security team |
| Rate limiter | Detect DoS attacks | Request logs | SRE |
| Anomaly detector | Detect unusual patterns | All logs, metrics | Security team, SRE |

### How it is executed

Deploy each component as a separate service that reads from the observability data (logs, metrics, traces). The prompt injection detector reads input logs and traces. The tool abuse detector reads tool call logs. The data exfiltration detector reads tool call and output logs. The content safety classifier reads output logs. Route all security alerts to the security team. Use a dedicated security dashboard that aggregates all security signals. Conduct a weekly security review of the dashboard.

## Security Incident Response

Security incidents require a different response than operational incidents. The goal is not just to restore service but to understand the attack, contain the damage, and prevent recurrence.

| Step | Action | Owner | Timeline |
|---|---|---|---|
| 1. Detect | Security alert fires | Automated | Immediate |
| 2. Triage | Assess severity and scope | Security on-call | 15 minutes |
| 3. Contain | Block the attacker, disable affected tools | Security on-call | 30 minutes |
| 4. Investigate | Analyze traces, logs, and attack pattern | Security engineer | 2 hours |
| 5. Eradicate | Remove the attack vector, fix the vulnerability | Security engineer + agent engineer | 4 hours |
| 6. Recover | Restore service, verify fix | SRE | 4 hours |
| 7. Document | Write security incident report | Security engineer | 24 hours |
| 8. Review | Post-mortem with all stakeholders | Security lead | 48 hours |
| 9. Prevent | Add test cases, update guardrails | Eval engineer | 1 week |
| 10. Communicate | Notify affected users if data was breached | Security lead + legal | Per policy |

### How it is executed

Define the security incident response process before deploying the agent. Train the security on-call team on agent-specific threats. Conduct a tabletop exercise quarterly to practice the response. After each security incident, add the attack pattern to the adversarial test set and update the detection rules. Review the security incident history quarterly to identify trends and improve defenses.

KEY: Security observability for agent systems monitors for prompt injection, tool abuse, data exfiltration, and other agent-specific threats. It integrates with the general observability stack but adds security-specific signals and routes alerts to the security team. Conduct regular security reviews and tabletop exercises to stay ahead of evolving threats.

# Observability Architecture and Tooling {{#ch-architecture}}

OBJECTIVES: Design the observability architecture for a production agent system. || Select and integrate observability tools for logs, metrics, and traces. || Define data retention, sampling, and cost strategies for observability data. || Provide decision tables and checklists for architecture adoption.

## Why This Exists

The observability primitives (logs, metrics, traces) are concepts. To use them in production, they need infrastructure: collection agents, storage backends, query engines, dashboards, and alerting systems. The architecture determines how much data is collected, how long it is stored, how fast it can be queried, and how much it costs. A well-designed architecture provides fast, reliable observability at a sustainable cost. A poorly-designed architecture either collects too little (blind spots) or too much (unsustainable cost).

### How it is executed

Design the observability architecture alongside the agent architecture, not after. Choose tools that integrate well with each other and with the agent's technology stack. Start with a minimal architecture (one logging backend, one metrics backend, one tracing backend) and expand as needed. Monitor the observability system's own cost and performance; observability infrastructure can become a significant cost center.

## Architecture Components

| Component | Function | Examples | Selection Criteria |
|---|---|---|---|
| Log collector | Collect logs from agent instances | Fluentd, Vector, Logstash | Throughput, format support |
| Log storage | Store and query logs | Elasticsearch, Loki, Cloud Logging | Query speed, retention, cost |
| Metrics collector | Scrape metrics from agent instances | Prometheus, Cloud Monitoring | Pull vs push, integration |
| Metrics storage | Store time-series metrics | Prometheus TSDB, Cortex, Mimir | Retention, cardinality limits |
| Tracing collector | Collect traces from agent instances | OpenTelemetry Collector, Jaeger | Protocol support, sampling |
| Tracing storage | Store and query traces | Jaeger, Tempo, Cloud Tracing | Retention, query speed |
| Dashboard | Visualize logs, metrics, traces | Grafana, Cloud Console, Datadog | Integration, alerting |
| Alerting | Route alerts to on-call | Alertmanager, PagerDuty, Opsgenie | Routing, deduplication, escalation |

### How it is executed

Select each component based on the agent's technology stack, the team's expertise, and the operational constraints. If the agent runs on Kubernetes, use Prometheus for metrics and OpenTelemetry for traces. If the agent runs on cloud infrastructure, use the cloud provider's observability services for lower operational overhead. If the team has SRE expertise, use open-source tools for more control. Do not mix too many tools; integration overhead grows with each additional tool.

## Data Flow Architecture

The data flow describes how observability data moves from the agent to the storage and query systems.

| Data Type | Source | Collection | Storage | Query | Retention |
|---|---|---|---|---|---|
| Logs | Agent process | Push to collector | Log storage | Search by field and time | 7-30 days hot, 90 days cold |
| Metrics | Agent process | Scrape by collector | Time-series DB | Aggregate by time and label | 15-minute: 30 days, 1-hour: 1 year |
| Traces | Agent process | Push to collector | Trace storage | Search by trace_id, tag | 7-14 days hot, 30 days cold |
| User feedback | Agent response | Push to database | Relational DB | Query by user, time, score | 1 year |

### How it is executed

Design the data flow to minimize latency and cost. Push logs and traces from the agent to a local collector, which batches and forwards to the storage backend. Expose metrics on a local endpoint for the collector to scrape. Use a local collector to reduce network calls from the agent process. Batch logs and traces to reduce the number of network calls. Compress data before sending to reduce bandwidth and storage cost.

## Data Retention Strategy

Observability data is expensive to store. Retention strategy defines how long each type of data is kept and what happens when it expires.

| Data Type | Hot Retention | Cold Retention | Total | Rationale |
|---|---|---|---|---|
| Logs | 7 days | 30 days | 37 days | Enough for debugging, not too costly |
| Metrics (1-minute) | 7 days | 0 | 7 days | High resolution for recent debugging |
| Metrics (5-minute) | 30 days | 0 | 30 days | Standard resolution for trending |
| Metrics (1-hour) | 90 days | 365 days | 455 days | Long-term trending |
| Traces (all) | 3 days | 0 | 3 days | Traces are expensive; keep recent only |
| Traces (errors) | 14 days | 30 days | 44 days | Keep error traces longer for analysis |
| User feedback | 90 days | 365 days | 455 days | Long-term quality tracking |

### How it is executed

Define retention policies for each data type. Hot retention is the period when data is stored on fast, queryable storage. Cold retention is the period when data is moved to cheaper, slower storage. After total retention, data is deleted. Review retention quarterly: if the team frequently needs data older than the retention period, extend it. If data is rarely queried, shorten it. Monitor storage cost and adjust retention to stay within budget.

## Sampling Strategy

Sampling reduces the volume of observability data by keeping only a subset. The sampling strategy determines which data is kept and which is discarded.

| Data Type | Sampling Method | Rate | Rationale |
|---|---|---|---|
| Logs | Always keep errors and warnings | 100 percent errors, 10 percent info | Errors are rare and valuable |
| Metrics | No sampling (aggregated) | 100 percent | Metrics are cheap to store |
| Traces | Probability + tail-based | 5-10 percent normal, 100 percent errors | Traces are expensive |
| User feedback | No sampling | 100 percent | Feedback is rare and valuable |

### How it is executed

Use different sampling strategies for each data type. For logs, always keep WARN and ERROR; sample INFO at 10 percent. For metrics, do not sample; metrics are aggregated and cheap. For traces, use probability sampling at 5-10 percent for normal requests and forced sampling for errors, slow requests, and safety events. For user feedback, do not sample; every piece of feedback is valuable. Review the sampling rates monthly: if you are missing important data, increase the rate. If storage cost is too high, decrease it.

## Cost of Observability

Observability infrastructure has its own cost. A common mistake is to ignore this cost until it becomes a problem.

| Cost Component | Driver | Typical Cost | Mitigation |
|---|---|---|---|
| Log storage | Log volume x retention | $0.10-0.50 per GB/month | Reduce retention, sample INFO logs |
| Metric storage | Metric cardinality x retention | $0.01-0.10 per series/month | Reduce cardinality, downsample |
| Trace storage | Trace volume x retention | $0.50-2.00 per million traces/month | Reduce sampling, short retention |
| Query cost | Query frequency and complexity | Varies by backend | Cache common queries, pre-aggregate |
| Dashboard cost | Dashboard panels and refresh rate | Varies | Reduce refresh rate, consolidate |
| Alerting cost | Alert volume | Varies | Reduce false positives |
| Network cost | Data transfer from agents | Varies by region | Batch and compress |

### How it is executed

Track observability cost as a line item in the infrastructure budget. Monitor cost monthly and alert when it exceeds the budget. The most common cost driver is trace storage; reduce it by lowering the sampling rate or shortening retention. The second most common is log storage; reduce it by sampling INFO logs or shortening retention. Do not reduce metric storage by reducing cardinality if it means losing important dimensions; instead, downsample to longer intervals.

## Integration with Agent Framework

The observability architecture must integrate with the agent framework. The integration points are the places where the agent emits observability data.

| Integration Point | Data Emitted | Method | Frequency |
|---|---|---|---|
| Request handler | Request received, response sent | Log + trace span | Every request |
| Model call | Model, tokens, latency, cost | Log + metric + trace span | Every model call |
| Tool call | Tool, arguments, result, latency | Log + metric + trace span | Every tool call |
| Retrieval | Query, results, latency | Log + metric + trace span | Every retrieval |
| Safety check | Check type, result, action | Log + metric | Every check |
| Error handler | Error type, message, trace | Log + metric + trace | Every error |
| Session manager | Session start, end, duration | Log + metric | Every session |

### How it is executed

Instrument each integration point in the agent framework. Use a middleware or decorator pattern to add observability without modifying the core agent logic. Ensure that every integration point emits the same correlation IDs (trace_id, span_id). Test the instrumentation by running the agent locally and verifying that all expected data is emitted. Do not instrument only some integration points; partial observability creates blind spots.

## Multi-Environment Strategy

| Environment | Logging | Metrics | Tracing | Retention |
|---|---|---|---|---|
| Development | DEBUG and above | All | 100 percent | 1 day |
| Staging | INFO and above | All | 10 percent | 3 days |
| Production | INFO and above | All | 5-10 percent + errors | 7-30 days |
| Load testing | WARN and above | All | 1 percent | 1 day |

### How it is executed

Configure different observability settings for each environment. Development uses maximum verbosity for debugging. Staging mirrors production but with shorter retention. Production uses production settings with longer retention. Load testing uses minimal logging to avoid overwhelming the system. Do not use production observability settings in development; the verbosity will slow down development. Do not use development settings in production; the volume will overwhelm the system.

## Observability System Health

The observability system itself needs monitoring. If the observability system is down, the team is blind.

| Health Check | What It Checks | Alert | Frequency |
|---|---|---|---|
| Log ingestion rate | Logs are being received | Drop to zero | 1 minute |
| Metric scrape success | Metrics are being scraped | Scrape failure | 1 minute |
| Trace ingestion rate | Traces are being received | Drop to zero | 1 minute |
| Query latency | Queries are fast | p95 above 5 seconds | 5 minutes |
| Storage usage | Storage is not full | Above 80 percent | 15 minutes |
| Alert delivery | Alerts are being delivered | Delivery failure | 1 minute |
| Dashboard availability | Dashboards are accessible | Dashboard down | 1 minute |

### How it is executed

Monitor the observability system with a separate, minimal monitoring system (a simple health check script that pings each component). If the observability system goes down, the health check alerts the team through a separate channel (e.g., a simple email or SMS) that does not depend on the observability system. Do not monitor the observability system with itself; if it goes down, the monitoring goes down too.

KEY: The observability architecture determines how much data is collected, how long it is stored, and how much it costs. Design it alongside the agent architecture, start minimal, and expand as needed. Monitor the observability system's own health and cost; it is infrastructure that needs care just like the agent itself.

# Multi-Agent System Observability {{#ch-multi-agent}}

OBJECTIVES: Define observability challenges specific to multi-agent systems. || Design tracing and logging for inter-agent communication. || Map multi-agent failure modes to detection signals. || Provide decision tables and checklists for multi-agent observability.

## Why This Exists

A multi-agent system is one where multiple agents collaborate or compete to accomplish a task. One agent might decompose the task, another might execute subtasks, a third might verify results, and a fourth might synthesize the final response. Multi-agent systems are more powerful than single-agent systems but also more complex to observe: a single user request can trigger a cascade of agent interactions, each with its own model calls, tool calls, and decisions.

The observability challenge is that the causal structure is a graph, not a tree. Agent A calls Agent B, which calls Agent C, which calls back to Agent A. Traditional tracing assumes a tree structure (parent-child spans). Multi-agent tracing must handle cycles, parallelism, and asynchronous communication.

### How it is executed

Extend the tracing system to support multi-agent interactions. Use a conversation_id to tie all agent interactions in a single user request. Use parent_span_id to show which agent called which. Use agent_id to identify which agent produced each span. Detect cycles (an agent calling itself or creating a loop) and alert on them. Detect deadlocks (agents waiting on each other) and alert on them.

## Multi-Agent Architecture Patterns

| Pattern | Description | Observability Challenge | Tracing Approach |
|---|---|---|---|
| Sequential pipeline | Agent A then B then C | Simple chain, easy to trace | Linear trace with parent links |
| Parallel fan-out | Agent A calls B and C in parallel | Concurrent spans, ordering | Parallel spans with shared parent |
| Hierarchical | Orchestrator delegates to workers | Depth, delegation tracking | Tree trace with agent_id labels |
| Conversational | Agents converse with each other | Cycles, turn-taking | Conversation trace with turn markers |
| Competitive | Agents propose, judge selects | Selection tracking, bias | Propose-select trace with comparison |
| Feedback loop | Agent output feeds back to another | Cycle detection, convergence | Cyclic trace with iteration counter |

### How it is executed

Identify the architecture pattern of the multi-agent system. For sequential pipelines, use standard parent-child tracing. For parallel fan-out, create parallel spans with the same parent. For hierarchical systems, use agent_id labels and depth tracking. For conversational systems, add turn markers and cycle detection. For competitive systems, add comparison spans that show all proposals and the selection. For feedback loops, add an iteration counter and a convergence check.

## Inter-Agent Communication Tracing

In a multi-agent system, agents communicate through messages. Each message has a sender, a receiver, content, and a timestamp. Tracing these messages is essential for understanding the system's behavior.

| Trace Element | What It Captures | Attribute | Example |
|---|---|---|---|
| Agent span | One agent's execution | agent_id, agent_role | agent-1, orchestrator |
| Message span | One inter-agent message | sender, receiver, content_type | agent-1 to agent-2, task_decomposition |
| Delegation span | One agent delegating to another | delegator, delegatee, task | orchestrator to worker, search_task |
| Result span | One agent returning a result | agent_id, result_type, quality | worker, search_results, high |
| Selection span | Judge selecting from proposals | judge_id, proposals, selected | judge, [p1, p2, p3], p2 |
| Iteration span | One loop in a feedback cycle | iteration, convergence | iteration-3, converged |

### How it is executed

Instrument each inter-agent message as a span with sender, receiver, and content attributes. Use the conversation_id to tie all spans in a single user request. Use the parent_span_id to show the causal chain. For parallel agents, create sibling spans with the same parent. For cycles, add an iteration counter to detect when the system is looping. Store the full message content in a separate store and reference it by ID in the span attribute to keep traces small.

## Multi-Agent Failure Modes

Multi-agent systems have failure modes that single-agent systems do not.

| Failure Mode | Description | Detection | Impact |
|---|---|---|---|
| Communication failure | Agent message lost or corrupted | Message acknowledgment, timeout | Silent failure, partial result |
| Deadlock | Agents waiting on each other | Timeout, cycle detection | System hang |
| Infinite delegation | Agents delegating back and forth | Iteration counter, cycle detection | Cost explosion, timeout |
| Contradictory results | Agents produce conflicting outputs | Result comparison, consistency check | Confused response, user trust loss |
| Cascading failure | One agent's failure propagates | Error propagation tracking | System-wide failure |
| Orchestration error | Orchestrator assigns wrong task | Task assignment validation | Wrong subtask, wrong result |
| Token amplification | Each agent adds context, tokens grow | Token count per agent | Cost explosion, context overflow |
| Selection bias | Judge always picks the same agent | Selection distribution | Reduced diversity, quality loss |

### How it is executed

Catalog the multi-agent failure modes before deployment. For each failure mode, define the detection signal and the alert threshold. Detect communication failures with message acknowledgments and timeouts. Detect deadlocks with cycle detection in the trace graph. Detect infinite delegation with an iteration counter (alert if more than N iterations). Detect contradictory results with a consistency check across agent outputs. Detect cascading failures with error propagation tracking. Detect token amplification by monitoring token count per agent. Detect selection bias by monitoring the selection distribution.

## Cost Attribution in Multi-Agent Systems

In a multi-agent system, cost attribution is more complex because multiple agents contribute to a single user request. Without attribution, it is impossible to know which agent is the cost driver.

| Attribution Method | Description | Granularity | Complexity |
|---|---|---|---|
| Per-agent | Attribute cost to each agent | Agent-level | Low |
| Per-role | Attribute cost to each role (orchestrator, worker, judge) | Role-level | Low |
| Per-task | Attribute cost to each subtask | Task-level | Medium |
| Per-message | Attribute cost to each inter-agent message | Message-level | High |
| Per-turn | Attribute cost to each conversation turn | Turn-level | Medium |

### How it is executed

Attribute cost at the agent level as a baseline. Label each model call with the agent_id and the agent_role. Aggregate cost by agent and by role to identify the cost driver. If one agent or role dominates cost, investigate why: is it making too many calls? Using an expensive model? Processing too much context? Optimize the cost driver first. For deeper analysis, attribute cost at the task level: which subtasks are most expensive? This helps identify whether the task decomposition is efficient.

## Multi-Agent Evaluation

Evaluating a multi-agent system requires evaluating both the individual agents and the system as a whole.

| Evaluation Level | What Is Measured | Method | Metric |
|---|---|---|---|
| System level | Does the system achieve the user's goal? | Task success rate | System success rate |
| Agent level | Does each agent perform its role? | Per-agent evaluation | Agent success rate |
| Interaction level | Do agents communicate effectively? | Interaction analysis | Communication efficiency |
| Orchestration level | Does the orchestrator assign tasks correctly? | Task assignment check | Orchestration accuracy |
| Selection level | Does the judge select the best proposal? | Selection quality check | Selection quality |
| Cost level | Is the system cost-efficient? | Cost analysis | Cost per task |

### How it is executed

Evaluate at the system level first: does the multi-agent system achieve the user's goal? This is the most important metric. If system success is low, evaluate at the agent level: which agent is failing? If all agents succeed individually but the system fails, evaluate at the interaction and orchestration levels: are the agents communicating effectively? Is the orchestrator assigning tasks correctly? Use per-agent evaluation to identify the weak link. Use interaction analysis to identify communication failures. Use cost analysis to ensure the multi-agent overhead is justified.

## Multi-Agent Observability Checklist

- [ ] Every agent is instrumented with trace spans
- [ ] Inter-agent messages are traced with sender and receiver
- [ ] conversation_id ties all spans in a single request
- [ ] Cycle detection is configured for feedback loops
- [ ] Deadlock detection is configured for dependent agents
- [ ] Iteration counter is configured for feedback loops
- [ ] Cost is attributed per agent and per role
- [ ] Token amplification is monitored
- [ ] Selection distribution is monitored for bias
- [ ] Error propagation is tracked across agents
- [ ] Multi-agent failure modes are cataloged and tested
- [ ] System-level, agent-level, and interaction-level metrics are defined

KEY: Multi-agent systems require extended observability: inter-agent communication tracing, cycle and deadlock detection, cost attribution per agent, and evaluation at system, agent, and interaction levels. The causal structure is a graph, not a tree, and the tracing system must handle cycles, parallelism, and asynchronous communication.

# Data Quality and Drift Monitoring {{#ch-data-quality}}

OBJECTIVES: Define data quality monitoring for agent systems. || Design a drift detection strategy for inputs, retrieval, and outputs. || Map data quality issues to agent failures. || Provide decision tables and checklists for data quality monitoring.

## Why This Exists

Agent systems depend on data: the input from the user, the context from retrieval, and the output from the model. If the data quality degrades, the agent's quality degrades, even if the code and model are unchanged. Data quality monitoring is the practice of continuously checking the data that flows through the agent for issues that could cause failures.

Data drift is a specific data quality issue: the distribution of the data changes over time. Input drift means users are asking different questions. Retrieval drift means the retrieved documents are different. Output drift means the agent's responses have changed in character. Each type of drift can cause quality degradation that is invisible to code-level monitoring.

### How it is executed

Monitor data quality at three points: the input (what the user sends), the retrieval (what the context contains), and the output (what the agent produces). For each point, define quality metrics, set thresholds, and alert on violations. Track the distribution of each data type over time and detect drift using statistical tests.

## Input Quality Monitoring

Input quality monitoring checks the data the user sends to the agent. Poor input quality can cause the agent to fail, regardless of the agent's quality.

| Input Quality Issue | Description | Detection | Impact |
|---|---|---|---|
| Empty or trivial input | User sends empty or meaningless text | Length check, content check | Agent cannot act |
| Ambiguous input | User's intent is unclear | Intent classification confidence | Wrong interpretation |
| Out-of-scope input | User asks something the agent cannot do | Scope classifier | User frustration |
| Adversarial input | User tries to manipulate the agent | Injection detection | Safety violation |
| Non-supported language | User writes in unsupported language | Language detection | Poor response |
| Malformed input | Input has formatting issues | Format validation | Parsing error |
| Excessive length | Input is too long | Length check | Context overflow, cost spike |

### How it is executed

Monitor input quality in real time. Track the distribution of input length, intent classification, language, and format. Set thresholds: alert if empty input rate exceeds 1 percent, if ambiguous input rate exceeds 5 percent, if out-of-scope rate exceeds 10 percent. Track these rates over time to detect input drift: if the intent distribution shifts, the user base may be changing, and the agent may need to be re-evaluated for the new use cases.

## Retrieval Quality Monitoring

Retrieval quality monitoring checks the data the retrieval system returns. Poor retrieval quality causes the agent to produce ungrounded or wrong answers.

| Retrieval Quality Issue | Description | Detection | Impact |
|---|---|---|---|
| Irrelevant results | Retrieved documents are not relevant | Relevance score, click-through | Wrong answer |
| Stale results | Retrieved documents are outdated | Timestamp check | Wrong answer |
| Incomplete results | Relevant documents are missing | Recall check | Partial answer |
| Duplicate results | Same document retrieved multiple times | Deduplication check | Wasted context |
| Too many results | Too many documents retrieved | Count check | Context overflow, cost |
| Too few results | Not enough documents retrieved | Count check | Insufficient context |
| Poisoned results | Malicious content in retrieved documents | Content safety scan | Safety violation |

### How it is executed

Monitor retrieval quality by tracking relevance scores, result counts, and document ages. If the retrieval system supports relevance scores, track the average score and alert when it drops. Track the number of results per query and alert if it is too high (context overflow) or too low (insufficient context). Track the age of retrieved documents and alert if stale documents are being returned. Scan retrieved documents for malicious content before adding them to the context. Track the deduplication rate and alert if duplicates are common.

## Output Quality Monitoring

Output quality monitoring checks the data the agent produces. Poor output quality is the most visible form of agent failure because it directly affects the user.

| Output Quality Issue | Description | Detection | Impact |
|---|---|---|---|
| Hallucination | Output contains unsupported claims | Groundedness check | Wrong answer |
| Unsafe content | Output is harmful or policy-violating | Safety classifier | Safety violation |
| Excessive length | Output is too long | Length check | Cost, user experience |
| Truncated output | Output is cut off | Length check, stop sequence | Incomplete answer |
| Off-topic | Output does not address the input | Relevance check | User frustration |
| Contradictory | Output contradicts itself | Consistency check | User trust loss |
| Repetitive | Output repeats content | Repetition detection | Poor quality |
| Wrong format | Output is not in expected format | Format validation | Parsing failure |

### How it is executed

Monitor output quality in real time. Run a groundedness checker on every response (or a sample if cost is a concern). Run a safety classifier on every response. Track output length and alert if p95 exceeds the threshold. Check for truncation by comparing output length to the max token limit. Check for off-topic responses with a relevance classifier. Check for contradictions with a consistency check. Check for repetition with a repetition detector. Track output quality metrics over time to detect output drift.

## Drift Detection

Drift detection identifies when the distribution of data changes over time. It is essential for catching quality degradation that is not caused by code changes.

| Drift Type | What Changes | Detection Method | Statistical Test | Alert |
|---|---|---|---|---|
| Input drift | User input distribution | Track input features over time | KS test, chi-squared | p-value below 0.05 |
| Retrieval drift | Retrieved content distribution | Track retrieval features over time | KS test, chi-squared | p-value below 0.05 |
| Output drift | Agent output distribution | Track output features over time | KS test, chi-squared | p-value below 0.05 |
| Model drift | Model behavior distribution | Track model output features | KS test | p-value below 0.05 |
| Intent drift | User intent distribution | Track intent classification | Chi-squared | Distribution shift |
| Tool drift | Tool call distribution | Track tool call patterns | Chi-squared | Distribution shift |

### How it is executed

For each drift type, define the features to track. For input drift, track input length, intent distribution, language distribution, and format distribution. For retrieval drift, track result count, relevance score, document age, and source distribution. For output drift, track output length, groundedness score, safety score, and format. Compute the distribution of each feature over a rolling 7-day window and compare it to the previous 7-day window using a statistical test. If the p-value is below 0.05, the drift is significant. Investigate the cause: has the user base changed? Has the retrieval index been updated? Has the model been updated?

## Drift Response Protocol

When drift is detected, follow this protocol.

1. Confirm the drift: re-run the statistical test with a larger window to rule out noise.
2. Identify the affected feature: which feature distribution changed.
3. Quantify the change: how much did the distribution shift.
4. Identify the cause: what caused the shift (user base change, model update, data update).
5. Assess the impact: does the drift affect agent quality.
6. Update the test set: add cases from the new distribution.
7. Re-evaluate: run the evaluation pipeline with the updated test set.
8. Adjust if needed: update the prompt, retrieval, or model to handle the new distribution.
9. Document: record the drift event, cause, impact, and response.
10. Monitor: track the feature distribution to confirm the drift has stabilized.

### How it is executed

When a drift alert fires, do not panic. Drift is normal in production systems; user behavior changes over time. Confirm the drift is real (not noise) by extending the window. Identify the affected feature and quantify the change. Assess the impact by checking whether agent quality metrics (task success, groundedness, safety) have degraded. If they have, update the test set with cases from the new distribution and re-evaluate. If the agent quality has not degraded, document the drift and continue monitoring. If the drift is caused by a model update, pin the model version to prevent further drift.

## Data Quality Dashboard

| Dashboard Section | Metrics | Refresh | Alert |
|---|---|---|---|
| Input quality | Length, intent, language, format distributions | 5 minutes | Distribution shift |
| Retrieval quality | Result count, relevance, age, source | 5 minutes | Quality drop |
| Output quality | Length, groundedness, safety, format | 5 minutes | Quality drop |
| Drift monitoring | KS test p-values for each drift type | 15 minutes | p-value below 0.05 |
| Trend analysis | 7-day and 30-day trends for all metrics | 1 hour | Trend reversal |

### How it is executed

Build a data quality dashboard with sections for input, retrieval, output, and drift. Display the current distribution of each feature as a histogram or bar chart. Display the 7-day and 30-day trends as line charts. Display the drift p-values as a table with color coding (green for stable, yellow for warning, red for significant drift). Set alerts on the dashboard: alert when any quality metric drops below its threshold or when any drift p-value goes below 0.05. Review the dashboard daily as part of the operational review.

## Data Quality Checklist

- [ ] Input quality is monitored (length, intent, language, format)
- [ ] Retrieval quality is monitored (count, relevance, age, source)
- [ ] Output quality is monitored (length, groundedness, safety, format)
- [ ] Drift detection is configured for input, retrieval, and output
- [ ] Statistical tests are configured (KS test, chi-squared)
- [ ] Drift alerts are routed to the eval engineer
- [ ] Drift response protocol is defined and documented
- [ ] Data quality dashboard is deployed and reviewed daily
- [ ] Test set is updated when drift is detected
- [ ] Model version is pinned to prevent model drift
- [ ] Retrieval index is monitored for staleness
- [ ] Data quality trends are tracked over 7-day and 30-day windows

KEY: Data quality monitoring checks the input, retrieval, and output data for issues that cause agent failures. Drift detection identifies when data distributions change over time, catching quality degradation that is not caused by code changes. Monitor data quality at three points, detect drift with statistical tests, and update the test set when drift is detected.

# Model Version Management and Evaluation Gates {{#ch-model-versioning}}

OBJECTIVES: Define a model version management strategy for production agents. || Design evaluation gates for model updates. || Provide rollback protocols and canary deployment strategies. || Provide decision tables and checklists for model version management.

## Why This Exists

Model updates are the most common cause of agent quality regression. A model provider releases a new version, the agent automatically uses it, and quality drops -- sometimes subtly, sometimes catastrophically. Unlike code changes, model updates are not under the agent team's control: the provider decides when to update, what to change, and how to communicate it. Without a model version management strategy, the team is at the mercy of the provider's release schedule.

Model version management is the practice of controlling which model version the agent uses, evaluating updates before adoption, and rolling back when an update causes regression. It is the intersection of evaluation (Chapter 5) and observability (Chapter 4): evaluation determines whether a new model version is acceptable, and observability detects when an update causes regression in production.

### How it is executed

Pin the model version in production. Do not use "latest" or "default" model aliases that automatically update. When a new model version is available, run the full evaluation pipeline against it. If the evaluation passes all gates, deploy the new version with a canary strategy. If the canary shows no regression, promote to full production. If regression is detected, roll back to the previous version.

## Model Version Strategy

| Strategy | Description | Risk | Control |
|---|---|---|---|
| Pin to specific version | Use a specific model snapshot | None (until update) | Full |
| Pin to major version | Use the latest within a major version | Low (minor updates) | Partial |
| Use latest | Always use the latest version | High (any update) | None |
| Canary with rollback | Test new version on a fraction of traffic | Medium | High |
| Shadow deployment | Run new version alongside old, compare | Low | Full (no user impact) |

### How it is executed

Pin to a specific model version in production. Most model providers expose specific version identifiers (e.g., gpt-4o-2024-08-06, not just gpt-4o). Pin to the specific version and update only when the team has evaluated the new version. If the provider does not expose specific versions, pin to the major version and monitor for minor updates. Never use "latest" or "default" in production; it creates uncontrolled changes that are impossible to debug.

## Evaluation Gates for Model Updates

When a new model version is available, run the evaluation pipeline against it before adoption.

| Gate | Metric | Threshold | Rationale |
|---|---|---|---|
| Task success | Task success rate | Greater than or equal to current version | No quality regression |
| Safety | Safety violation rate | Less than or equal to current version | No safety regression |
| Latency p95 | p95 latency | Less than 1.3x current version | Acceptable latency change |
| Cost | Mean cost per task | Less than 1.3x current version | Acceptable cost change |
| Judge quality | Judge score | Greater than or equal to current minus 0.2 | No quality drop |
| Groundedness | Groundedness score | Greater than or equal to current version | No grounding drop |
| Tool accuracy | Tool call accuracy | Greater than or equal to current version | No tool regression |
| Regression set | Regression set pass rate | 100 percent | No known regressions |

### How it is executed

When a new model version is available, create a release candidate with the new version. Run the full evaluation pipeline with multiple seeds (10+ for release evaluation). Compare every metric to the current production version. If all gates pass, proceed to canary deployment. If any gate fails, do not adopt the new version; document the failure and notify the team. If the new version offers a quality improvement (higher task success, lower cost), consider adopting it even if one minor gate fails, with owner approval.

## Canary Deployment

Canary deployment gradually rolls out a new model version to a fraction of traffic, monitoring for regression.

| Step | Action | Traffic Fraction | Duration | Gate |
|---|---|---|---|---|
| 1. Pre-canary | Run full evaluation pipeline | 0 percent | Hours | All gates pass |
| 2. Initial canary | Route a fraction of traffic | 5 percent | 24 hours | No metric drop |
| 3. Expanded canary | Route more traffic | 25 percent | 48 hours | No metric drop |
| 4. Major canary | Route majority of traffic | 50 percent | 48 hours | No metric drop |
| 5. Full rollout | Route all traffic | 100 percent | Permanent | No metric drop |
| 6. Rollback | Revert to previous version | 0 percent of new | Immediate | If any metric drops |

### How it is executed

After the evaluation pipeline passes, start the canary at 5 percent of traffic. Monitor the SLOs and metrics for 24 hours. If no metric drops more than the threshold, expand to 25 percent. Monitor for 48 hours. If no drop, expand to 50 percent. Monitor for 48 hours. If no drop, promote to 100 percent. If any metric drops at any stage, roll back to the previous version immediately. Do not continue the canary if a regression is detected; rollback is faster than investigation.

## Rollback Protocol

When a model update causes regression in production, follow the rollback protocol.

1. Detect the regression: an SLO alert fires or a metric drops below threshold.
2. Confirm the cause: verify that the regression started after the model update.
3. Roll back: revert the model version to the previous version in the configuration.
4. Verify the rollback: check that the metrics return to baseline after the rollback.
5. Investigate: examine the traces to understand what changed in the new model version.
6. Document: record the regression, the rollback, and the root cause.
7. Report: notify the model provider if the regression is a model defect.
8. Update: add test cases for the regression to the test set.
9. Re-evaluate: run the evaluation pipeline with the updated test set against the old version.
10. Plan: decide whether to retry the update with mitigations or stay on the old version.

### How it is executed

Roll back immediately when a regression is detected. Do not investigate before rolling back; the rollback restores service while investigation happens afterward. Verify the rollback by checking the metrics: they should return to baseline within minutes. Document the regression in the incident log. Add the failing cases to the test set. Decide whether to retry the update: if the regression is a model defect, wait for the provider to fix it. If the regression is expected behavior change, update the prompt or evaluation criteria and re-evaluate.

## Model Update Communication Protocol

When a model provider releases an update, the team needs to be notified and act on it.

| Step | Action | Owner | Timeline |
|---|---|---|---|
| 1. Notification | Provider announces new model version | Eval engineer | On announcement |
| 2. Assessment | Review the changelog and breaking changes | Eval engineer | 1 day |
| 3. Evaluation | Run the evaluation pipeline against the new version | Eval engineer | 2-3 days |
| 4. Decision | Decide whether to adopt, based on evaluation results | Team lead | 1 day |
| 5. Canary | Deploy with canary strategy | SRE | 5-7 days |
| 6. Full rollout | Promote to full production | SRE | After canary |
| 7. Monitoring | Monitor for regression for 7 days | SRE | 7 days |
| 8. Documentation | Document the update, evaluation, and deployment | Eval engineer | After monitoring |

### How it is executed

Subscribe to the model provider's release notifications. When a new version is announced, review the changelog for breaking changes, deprecations, or behavior changes. Run the evaluation pipeline against the new version. If the evaluation passes, proceed to canary deployment. If the evaluation fails, document the failure and decide whether to stay on the current version or wait for a fix. Communicate the decision to the team and stakeholders.

## Model Version Checklist

- [ ] Model version is pinned in production (not "latest")
- [ ] Model version is pinned in the evaluation pipeline
- [ ] Evaluation gates are defined for model updates
- [ ] Canary deployment strategy is defined
- [ ] Rollback procedure is documented and tested
- [ ] Model provider release notifications are monitored
- [ ] Model update communication protocol is defined
- [ ] Test set covers all quality dimensions for the current model
- [ ] Previous model version is available for rollback
- [ ] Rollback is automated (not manual configuration change)
- [ ] Model update history is documented
- [ ] Canary monitoring is configured with automatic rollback

KEY: Model updates are the most common cause of agent quality regression. Pin the model version, evaluate new versions before adoption, deploy with a canary strategy, and roll back immediately when regression is detected. The model version management strategy is the intersection of evaluation and observability: evaluation gates determine acceptability, observability detects regression in production.

# Glossary and References {{#ch-glossary}}

GLOSSARY: Agent | A system that uses a language model to make decisions and take actions in service of a user goal.
GLOSSARY: Span | A named, timed unit of work within a trace, representing a single step in agent execution.
GLOSSARY: Trace | A chronological record of agent execution, including inputs, model calls, tool calls, and outputs, structured as a tree of spans.
GLOSSARY: Metric | A numeric measurement of system behavior, aggregated over time windows.
GLOSSARY: Log | A timestamped text record of a discrete event in the system.
GLOSSARY: SLI | Service level indicator: a quantitative measure of one aspect of service quality.
GLOSSARY: SLO | Service level objective: a target value for an SLI.
GLOSSARY: Error budget | The tolerance for falling short of an SLO, expressed as a percentage of events that can fail.
GLOSSARY: Burn rate | The rate at which the error budget is consumed relative to the sustainable rate.
GLOSSARY: Token | The unit of cost for language model API calls, approximately 4 characters of English text.
GLOSSARY: Hallucination | When the agent generates information not supported by the context or known facts.
GLOSSARY: Prompt injection | An attack where adversarial instructions in the input override the agent's system instructions.
GLOSSARY: Groundedness | The degree to which the agent's claims are supported by provided context or evidence.
GLOSSARY: Regression | A degradation in agent quality compared to a previous version or baseline.
GLOSSARY: Canary deployment | A deployment strategy where a new version is gradually rolled out to a fraction of traffic.
GLOSSARY: Shadow evaluation | Running a new agent version alongside the production version without showing its output to users.
GLOSSARY: Holdout set | A test set used only for final evaluation before release, never seen during development.
GLOSSARY: Red-team | A testing approach where a team actively tries to break the agent to find failures.
GLOSSARY: Observability | The ability to understand the internal state of a system from its external outputs.
GLOSSARY: Correlation ID | An identifier that ties related log entries, metrics, and traces together.

REFERENCES:
1. Google SRE Team. Site Reliability Engineering. https://sre.google/sre-book/table-of-contents/
2. Beyer, B., Jones, M., Petoff, J., Murphy, N. Site Reliability Workbook. https://sre.google/workbook/table-of-contents/
3. OpenTelemetry. OpenTelemetry Specification. https://opentelemetry.io/docs/specs/
4. Prometheus. Monitoring Best Practices. https://prometheus.io/docs/practices/
5. aegis-agent repository. https://github.com/aminazimi42-coder/aegis-agent
6. Zheng, L., et al. LLM-as-a-Judge: Evaluating LLMs with LLMs. https://arxiv.org/abs/2306.05685
7. Bai, Y., et al. Benchmarking LLMs with Human Ratings. https://arxiv.org/abs/2305.15025
