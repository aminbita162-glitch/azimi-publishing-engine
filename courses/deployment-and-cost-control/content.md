# Introduction to Deployment and Cost Control {{#ch-intro}}

OBJECTIVES: Explain why deployment topology and cost control are the operational backbone of production agent systems. || Define the vocabulary of deployment topologies, cost drivers, quotas, budgets, rate limits, scaling controls, and runbooks used throughout the document. || Distinguish agent deployment from traditional application deployment. || Establish the relationship between topology decisions, cost economics, quota enforcement, and operational readiness.

## Why This Document Exists

Production AI agents are systems that act on behalf of a human operator. They call language models, invoke tools, write files, send messages, and manage state. Unlike a traditional web application, where the deployment topology is a function of traffic volume and the cost model is a function of compute resources, an agent's deployment topology is determined by where its actions take effect and its cost model is dominated by the stochastic, bursty, and often unpredictable consumption of language model tokens. A deployment that works for a CRUD web service -- a stateless container behind a load balancer, scaled by CPU utilization -- fails for an agent because the dominant cost is not CPU cycles but token completions, the dominant constraint is not concurrent connections but concurrent approvals, and the dominant failure mode is not a crashed process but a runaway cost spiral caused by a feedback loop between an agent and its tools.

This document exists because the deployment and cost literature for distributed systems, while deeply relevant, was written for systems whose cost is proportional to traffic, whose scaling is horizontal and stateless, and whose operational concerns are uptime and latency. Agents are different in five ways. First, the dominant cost -- token consumption -- is not proportional to traffic but to the complexity of the tasks the agent attempts, and that complexity is determined by the language model, not by the user. Second, the dominant scaling constraint is not request concurrency but approval throughput: a human gate limits the rate at which actions can execute, and no amount of horizontal scaling can bypass it. Third, the dominant failure mode is not a crash but a cost runaway: a single agent session that enters a retry loop, or a tool that returns verbose output that inflates the context window, can consume a day's budget in minutes. Fourth, the topology decision -- local-first versus cloud versus hybrid -- is not a performance question but a trust, data residency, and cost predictability question, and the wrong choice can make the system unusable for its intended audience. Fifth, the operational concerns extend beyond uptime to include cost monitoring, budget exhaustion handling, quota enforcement, entitlement management, and the honest reporting of cost metrics to the operator.

Deployment and cost control are inseparable. Deployment topology determines where state lives, where credentials are stored, where the language model runs, and where the network boundary is drawn. Cost control determines whether the system can sustain that topology: a cloud deployment with an unbounded token budget is a financial liability; a local-first deployment with no quota enforcement is a reliability liability when the local model overflows its context window. Without deployment discipline, cost control is a meter on a system whose architecture makes costs unpredictable. Without cost control, deployment discipline is a well-structured system that can bankrupt its operator in a single runaway session. This document integrates both into a single engineering practice.

### How it is executed

This document is structured as seven chapters that follow the lifecycle of a production agent from topology selection to operational readiness. Chapter 1 models the deployment topologies available to production agents: local-first, cloud-hosted, hybrid, edge-deployed, and the tradeoffs of each. Chapter 2 addresses the cost drivers specific to agents: token economics, context window dynamics, model selection costs, tool call overhead, and the hidden costs of retries and feedback loops. Chapter 3 covers quotas, budgets, and rate limits: how to set them, how to enforce them, how to degrade gracefully when they are exhausted, and how to report them honestly to the operator. Chapter 4 defines the local-first versus cloud tradeoff: data residency, trust boundaries, cost predictability, offline capability, and the economics of self-hosted versus managed models. Chapter 5 specifies the operational runbooks and scaling controls: what happens when the system grows, when the budget is exhausted, when the model provider is down, when the approval queue backs up, and when a runaway session is detected. Chapter 6 maps the abstract patterns to the public aegis-agent repository as a living reference implementation. Chapter 7 consolidates the checklists, decision tables, and protocols from every chapter into a single operational reference.

The vocabulary used throughout this document is defined in the glossary at the end. Key terms are introduced in bold when they first appear and are cross-referenced where they recur.

## The Deployment Posture of an Agent

An agent's deployment posture is defined by five properties that must hold simultaneously:

1. **Topology fit**: the deployment topology matches the trust, data residency, and cost requirements of the intended use case. A local-first topology for a system that must not send data to a cloud provider; a cloud topology for a system that must be reachable from multiple clients; a hybrid topology for a system that processes sensitive data locally but calls a cloud model for non-sensitive completions.

2. **Cost predictability**: the system's cost is bounded and observable. A budget cap prevents any single session from consuming more than a defined amount. A cost monitor reports consumption in real time. A quota ledger tracks usage against a periodic allowance. A system whose cost is unbounded is not production-ready, regardless of its functional correctness.

3. **Quota enforcement**: the system enforces its quotas at the point of consumption, not after the fact. A quota that is checked after the token is consumed is a report, not a control. A quota that is checked before the request is sent is a control. The difference is whether the system can prevent the cost or only observe it.

4. **Scaling honesty**: the system's scaling behavior is documented and tested. A system that scales horizontally but does not document its approval-throughput bottleneck is dishonest about its scaling limits. A system that claims to scale but whose human approval gate limits throughput to one action per minute is not scalable in the sense that matters.

5. **Operational readiness**: the system has runbooks for the failure modes that agents experience: budget exhaustion, model provider outage, approval queue overflow, runaway sessions, and quota drift. A system without runbooks is not operationally ready, regardless of its uptime.

These five properties form the backbone of this document. Each chapter addresses one or more of them, and the final checklists map every control back to these properties.

## What Makes Agent Deployment Different

Traditional application deployment assumes a stateless or stateful-but-well-understood service behind a load balancer, scaled by request volume, with costs proportional to compute time. Agents break this model in five ways:

**Stochastic cost.** The cost of an agent session is not determined by the request but by the agent's behavior: how many tool calls it makes, how many tokens it consumes per call, how many retries it attempts, and how large the context window grows. Two identical requests can produce costs that differ by an order of magnitude because the language model's output is probabilistic. A deployment that prices per-request is mispricing the system; a deployment that budgets per-session must account for the variance.

**Approval-bound throughput.** The throughput of a production agent is not limited by CPU or memory but by the rate at which a human operator can approve actions. A system with one operator and a five-second approval cycle has a maximum throughput of 12 actions per minute, regardless of how many containers are running. Horizontal scaling that adds compute capacity without adding approval capacity is wasted infrastructure.

**State locality.** An agent's state -- its session history, its tenant profile, its action receipts, its quota ledger -- is not a cache that can be rebuilt from a database. It is the authoritative record of what the agent did and why. A deployment that stores state on ephemeral container storage and loses it on restart is not a deployment; it is a demo. The state directory must be durable, and its location is a deployment decision, not an implementation detail.

**Model provider dependency.** A cloud-deployed agent that calls a cloud language model has a single point of failure: the model provider's API. A local-first agent that runs a local model has a different single point of failure: the local hardware. A hybrid agent that can fall back from cloud to local has two failure modes but also two cost profiles. The model provider is not a commodity; it is a dependency whose availability, latency, and pricing structure determine the deployment's cost and reliability profile.

**Runaway cost risk.** A traditional web application that enters a retry loop consumes CPU cycles, which are cheap and bounded. An agent that enters a retry loop consumes token completions, which are expensive and unbounded. A single session that retries a failing tool call 100 times, each time sending the full context window to the model, can consume a month's token budget in minutes. The deployment must detect and stop runaway sessions before they exhaust the budget, and this control must be built into the deployment, not bolted on after the fact.

These five differences are not academic. Each has been observed in production agent systems, and each is addressed by the controls in this document. The aegis-agent project (https://github.com/aminazimi42-coder/aegis-agent) implements several of these controls -- a local-first topology with data under a home directory, a local quota ledger, an Echo provider that costs zero tokens by default, an optional HTTP adapter that falls back to Echo when unreachable, and a signed entitlement file that controls the active tier -- and is referenced throughout as a concrete example of the patterns described.

## Document Conventions

This document uses the following conventions throughout:

- **Why this exists**: every major section begins with a "Why this exists" subsection that explains the operational rationale and what problem the section's controls solve.
- **How it is executed**: every major section includes a "How it is executed" subsection that describes the concrete implementation of the controls.
- **Examples**: realistic scenarios are used throughout, drawn from production agent deployments and from the aegis-agent reference implementation.
- **Checklists**: each chapter ends with a checklist that can be used as a pre-deployment operational review.
- **Decision tables**: where a control has multiple options or trade-offs, a decision table is provided.
- **Protocols**: where a process must be followed (budget exhaustion, runaway session detection, model provider failover), a numbered protocol is specified.

The aegis-agent repository (https://github.com/aminazimi42-coder/aegis-agent) is referenced as a living example throughout. Aegis is a local-first cognitive twin CLI with six proposing specialists and a human approval gate. Its deployment patterns -- a local FastAPI server bound to 127.0.0.1:8741, data under a home directory, an Echo provider that costs zero tokens by default, an optional HTTP adapter that falls back to Echo when unreachable, a local quota ledger that tracks a monthly allowance, and a signed entitlement file that controls the active tier -- are concrete implementations of the abstract patterns described here. Where a pattern is implemented in aegis, the reference notes the specific mechanism; where a pattern is not implemented, the reference notes the gap.

NOTE: This document does not copy source code from aegis-agent. It describes the patterns and links to the repository. The reader is expected to consult the repository for implementation details where a pattern is referenced.

## Chapter Roadmap

| Chapter | Focus | Primary Deployment Property |
|---|---|---|
| 1 | Deployment Topologies for Production Agents | Topology fit |
| 2 | Cost Drivers and Token Economics | Cost predictability |
| 3 | Quotas, Budgets, and Rate Limits | Quota enforcement |
| 4 | Local-First vs Cloud Deployment Tradeoffs | Topology fit |
| 5 | Operational Runbooks and Scaling Controls | Operational readiness |
| 6 | Mapping to aegis-agent Deployment Patterns | All five |
| 7 | Checklists and Protocols | All five |

KEY: Chapter summary -- the seven chapters address topology fit, cost predictability, quota enforcement, scaling honesty, and operational readiness as the five properties that define an agent's deployment posture, with aegis-agent as the concrete reference implementation.


# Deployment Topologies for Production Agents {{#ch-topology}}

OBJECTIVES: Model the deployment topologies available to production agent systems and their tradeoffs. || Explain how topology decisions affect cost, trust, data residency, and operational complexity. || Provide decision tables for selecting a topology based on use case constraints. || Describe the topology-specific failure modes and their mitigations.

## Why Topology Selection Matters

The deployment topology of a production agent determines five things that no other design decision can override: where the agent's state lives, where the agent's credentials are stored, where the language model runs, where the network boundary is drawn, and what the cost structure looks like. Every other engineering decision -- the choice of model, the design of tools, the structure of the approval gate, the format of the audit trail -- is constrained by the topology. A team that selects a topology without considering all five dimensions will discover the mismatch in production, when the cost is already incurred and the architecture is already committed.

The topology decision is also the most expensive to reverse. Changing a model provider is a configuration update. Changing a tool is a code change. Changing an approval gate is a policy change. Changing a deployment topology from local-first to cloud-hosted, or from cloud to hybrid, is a re-architecture: it moves state, moves credentials, moves the network boundary, and changes the cost structure. A team that gets the topology wrong will pay the cost of the re-architecture on top of the cost of the original deployment, and the re-architecture will be more expensive than the original because the system has accumulated state that must be migrated.

### How it is executed

This chapter models five topology archetypes, their properties, their failure modes, and their mitigations. For each topology, the chapter provides a decision table that maps use-case constraints to topology recommendations, a diagram that shows the component layout, and a checklist that verifies the topology is correctly deployed. The archetypes are: local-first single-operator, cloud-hosted multi-tenant, hybrid local-compute with cloud-model, edge-deployed for disconnected environments, and single-binary portable deployments.

## The Five Topology Archetypes

### 1. Local-First Single-Operator

The local-first topology runs the entire agent -- the engine, the tools, the state, the language model adapter, the approval gate, and the audit trail -- on the operator's local machine. The agent binds to a loopback address (127.0.0.1), stores data in a directory under the operator's home folder, and makes no network calls unless the operator explicitly configures an external model adapter. The language model defaults to an offline echo provider that costs zero tokens; a cloud model is an opt-in configuration that requires the operator to set an API key in the environment.

~~~diagram
type: flow
id: fig-local-first
caption: Local-first single-operator topology
node operator: Operator | actor
node engine: Agent Engine | process
node gate: Approval Gate | decision
node state: State Directory | store
node echo: Echo Provider | process
node http: HTTP Adapter | process
edge operator -> engine: prompt on loopback
edge engine -> echo: default completion
edge engine -> http: optional completion
edge echo -> engine: zero-cost response
edge http -> engine: paid response
edge engine -> gate: proposed action
edge gate -> operator: approve or reject
edge gate -> state: caged write
~~~

**Why this exists.** The local-first topology exists because the operator's data -- the tenant profile, the action history, the tool outputs, the receipts -- is the operator's property, and the operator should not have to send it to a cloud provider to use the agent. It also exists because the operator's credentials -- the API keys, the SSH keys, the OAuth tokens -- are the operator's secrets, and storing them in a cloud service that the operator does not control is a security risk that the operator should not be forced to accept. Finally, it exists because the cost of a local-first deployment is bounded: the default provider costs zero tokens, the local machine is already paid for, and the only variable cost is the optional cloud model calls that the operator explicitly configures.

**How it is executed.** The local-first topology is executed by running the agent as a local process that binds to a loopback address and stores data in a home-directory subfolder. The aegis-agent project implements this topology: the engine is a FastAPI application that runs on 127.0.0.1:8741, data is stored under `$HOME/.aegis` (configured via `AEGIS_DATA_DIR`), the default language model provider is an `EchoProvider` that returns a deterministic response without consuming tokens, and the optional HTTP adapter is env-gated -- it is active only when the operator sets `AGENT_LLM_BACKEND` or an equivalent environment variable with a base URL and key. The agent is started by a local shell script (`scripts/start_operator.sh`) that exports the data directory, binds the port, and prints a status block. There is no second engine launcher; the shell script is the sole start path.

The local-first topology has specific operational properties that must be verified at deployment time:

| Property | Local-first value | Verification |
|---|---|---|
| Bind address | 127.0.0.1 (loopback only) | Check the server bind configuration |
| Data location | Home directory subfolder | Check `AEGIS_DATA_DIR` or equivalent |
| Default model | Echo (zero tokens) | Check the default provider configuration |
| Network calls | None unless explicitly configured | Check for env-gated HTTP adapter |
| Credential storage | Local environment or data directory | Check that no secrets are in the git tree |
| State durability | Filesystem under home directory | Check that state survives process restart |
| Cost ceiling | Zero tokens by default | Check the Echo provider is the default |

**Failure modes and mitigations.** The local-first topology has three failure modes that are specific to it:

1. **Local hardware failure.** If the operator's machine fails, the agent is unavailable and the state is on the failed machine. Mitigation: the operator must back up the state directory to an external drive or a cloud backup service. The state directory is a single folder that can be copied wholesale; a backup is a file copy, not a database export.

2. **Local model unavailability.** If the operator relies on a local model (e.g., an Ollama instance) and the local model process is down, the agent cannot complete tasks. Mitigation: the aegis-agent HTTP adapter falls back to Echo when the model is unreachable, so the agent degrades to zero-cost echo mode rather than crashing. This is an honest degradation: the operator sees an "Engine offline" or "Echo-limited" banner, not a silent failure.

3. **Operator account confusion.** If the operator shares the machine with another user, the agent's state and credentials could be accessible to the other user. Mitigation: the state directory is under the operator's home folder, which is user-private on Unix systems. The agent binds to a loopback address, so a remote caller cannot reach the agent. The entitlement file is tenant-bound, so a foreign tenant's entitlement never applies.

EXAMPLE: The aegis-agent project deploys as a local-first single-operator system. The operator runs `scripts/start_operator.sh`, which starts the FastAPI server on 127.0.0.1:8741 with `AEGIS_DATA_DIR=$HOME/.aegis`. The server is reachable only from the local machine. The default provider is Echo, which costs zero tokens. The operator can optionally set `AGENT_LLM_BACKEND=ollama` to use a local Ollama instance, or set an HTTP adapter with a base URL and key to use a cloud model. The entitlement file at `$HOME/.aegis/entitlement.json` controls the active tier; a missing, expired, or mutated file keeps the agent in Echo-limited mode. The quota ledger at `$HOME/.aegis/quota.json` tracks a monthly allowance; when the remaining quota is zero, the agent stays on Echo. No data leaves the local machine unless the operator explicitly configures a cloud model.

### 2. Cloud-Hosted Multi-Tenant

The cloud-hosted topology runs the agent on a cloud platform -- a managed container service, a serverless function, or a virtual machine -- and serves multiple tenants from a single deployment. The agent's state is stored in a cloud database or a persistent volume, the language model is a cloud API, and the network boundary is the cloud provider's edge. Each tenant's data is partitioned by tenant ID, and the agent enforces tenant isolation: a tenant cannot access another tenant's state, credentials, or action history.

~~~diagram
type: flow
id: fig-cloud-hosted
caption: Cloud-hosted multi-tenant topology
node client: Client Browser | actor
node edge: Cloud Edge | process
node agent: Agent Service | process
node gate: Approval Gate | decision
node db: Tenant Database | store
node model: Cloud LLM API | process
edge client -> edge: HTTPS request
edge edge -> agent: authenticated request
edge agent -> model: completion request
edge model -> agent: completion response
edge agent -> gate: proposed action
edge gate -> client: approve or reject
edge gate -> db: tenant-scoped write
~~~

**Why this exists.** The cloud-hosted topology exists because some agent use cases require reachability from multiple clients, multiple operators, or multiple geographic locations. A team that needs to share an agent across a distributed workforce, or that needs the agent to be reachable from a web browser without local installation, must deploy in the cloud. It also exists because some use cases require a cloud model's capabilities that are not available locally: a model that is too large to run on commodity hardware, or a model that requires specialized infrastructure (GPUs, high-memory instances) that is not cost-effective to provision locally.

**How it is executed.** The cloud-hosted topology is executed by deploying the agent as a containerized application on a managed platform. The aegis-agent project includes a `render.yaml` deployment manifest for the Render platform and a `Dockerfile` for containerized deployment. The live demo is hosted at `https://aegis-agent-haka.onrender.com` with an instance class of `0.5c-512mb` (a paid plan, not the free tier). The demo is a demonstration, not the product; local data stays under `$HOME/.aegis` on the operator's machine, not on the Render disk. The demo rejects raw GitHub PAT ingestion on the public endpoint, and the operator twin is the local page at 127.0.0.1:8741.

The cloud-hosted topology has specific operational properties:

| Property | Cloud-hosted value | Verification |
|---|---|---|
| Bind address | 0.0.0.0 with TLS termination at edge | Check the platform's edge configuration |
| Data location | Cloud database or persistent volume | Check the database connection string |
| Default model | Cloud LLM API | Check the model provider configuration |
| Network calls | All completions traverse the network | Check the API key and rate limit |
| Credential storage | Cloud secrets manager or env vars | Check the secrets management configuration |
| State durability | Cloud-managed database with backups | Check the backup schedule |
| Cost ceiling | Per-tenant budget cap | Check the quota enforcement logic |

**Failure modes and mitigations.** The cloud-hosted topology has four failure modes:

1. **Model provider outage.** If the cloud LLM API is down, the agent cannot complete tasks. Mitigation: configure a fallback provider (a different model, a local model, or an echo provider) and implement circuit-breaker logic that trips after N consecutive failures. The aegis-agent HTTP adapter falls back to Echo when the provider is unreachable, which is an honest degradation.

2. **Cost runaway.** If a tenant's session enters a retry loop, the token consumption can exceed the tenant's budget in minutes. Mitigation: enforce a per-session token cap, a per-tenant monthly budget, and a per-request token limit. The aegis-agent quota ledger tracks a monthly allowance and keeps the agent on Echo when the remaining quota is zero.

3. **Cross-tenant data leakage.** If the tenant isolation logic has a bug, one tenant could read another tenant's state. Mitigation: test tenant isolation with adversarial test cases, enforce tenant scoping at the database query level, and audit cross-tenant access attempts.

4. **Cold-start latency.** If the agent is deployed on a serverless platform with cold starts, the first request after idle time may take seconds to respond. Mitigation: use a persistent container (not serverless) for agents with strict latency requirements, or keep the container warm with a health-check ping.

### 3. Hybrid Local-Compute with Cloud-Model

The hybrid topology runs the agent engine, tools, state, and approval gate locally but calls a cloud language model for completions. The agent's state and credentials stay on the operator's machine; only the completion request and response traverse the network. The operator pays for the cloud model's token consumption but retains control over the agent's state, tools, and actions.

~~~diagram
type: flow
id: fig-hybrid
caption: Hybrid topology with local state and cloud model
node operator: Operator | actor
node engine: Local Engine | process
node gate: Approval Gate | decision
node state: Local State | store
node model: Cloud LLM | process
edge operator -> engine: local prompt
edge engine -> model: completion request over network
edge model -> engine: completion response
edge engine -> gate: proposed action
edge gate -> operator: approve or reject
edge gate -> state: caged local write
~~~

**Why this exists.** The hybrid topology exists because some operators need the reasoning capability of a large cloud model but cannot send their full state to the cloud. A medical agent that processes patient data locally but calls a cloud model for diagnostic reasoning; a legal agent that stores case files locally but calls a cloud model for legal analysis; a financial agent that holds portfolio data locally but calls a cloud model for market analysis. In each case, the state and the reasoning are separated: the state stays local, the reasoning happens in the cloud, and only the prompt and the response traverse the network.

**How it is executed.** The hybrid topology is executed by running the agent locally with a cloud model adapter configured. The aegis-agent project supports this topology through its optional HTTP adapter: the operator sets an environment variable with the cloud model's base URL and API key, and the agent sends completion requests to the cloud provider while keeping all state, tools, and receipts under `$HOME/.aegis`. The adapter is labeled (the operator knows which provider they are using), keys live in the environment or the data directory (never in the git tree), and the adapter falls back to Echo when the cloud model is unreachable. The cost of this topology is the cloud model's token price plus zero infrastructure cost (the local machine is already owned).

The hybrid topology has specific operational properties:

| Property | Hybrid value | Verification |
|---|---|---|
| Bind address | 127.0.0.1 (local) | Check the server bind |
| Data location | Local home directory | Check `AEGIS_DATA_DIR` |
| Default model | Cloud LLM via HTTP adapter | Check the adapter configuration |
| Network calls | Completion requests only | Check that only the model endpoint is called |
| Credential storage | Local environment or data directory | Check that the API key is not in git |
| State durability | Local filesystem | Check that state survives process restart |
| Cost ceiling | Token budget cap + quota ledger | Check the quota enforcement |

**Failure modes and mitigations.** The hybrid topology inherits the local-first failure modes (local hardware failure, operator account confusion) and adds two cloud-related ones:

1. **Cloud model cost runaway.** The same runaway risk as the cloud-hosted topology, but mitigated by the local quota ledger. The aegis-agent quota ledger tracks a monthly allowance and keeps the agent on Echo when the remaining quota is zero, so a runaway session cannot exceed the budget.

2. **Data exposure in the prompt.** If the agent includes sensitive state in the completion request, that state traverses the network to the cloud model. Mitigation: implement a redaction layer that strips secrets from the prompt before sending it to the cloud model. The aegis-agent project implements `redact_secrets` which removes bearer tokens, webhook secrets, and PEM blocks from tool outputs; the same pattern can be applied to the prompt before it is sent to a cloud model.

### 4. Edge-Deployed for Disconnected Environments

The edge-deployed topology runs the agent on a device that is intermittently or never connected to the internet. The agent carries its own model (a small local model), its own state, and its own tools, and it operates without any network dependency. This topology is used in air-gapped environments, field deployments with unreliable connectivity, and regulated environments where network access is prohibited.

**Why this exists.** The edge topology exists because some environments cannot tolerate a network dependency. A field agent that operates in a remote location without connectivity; a regulated agent that operates in an air-gapped facility; a manufacturing agent that operates on a factory floor where network access is restricted for security reasons. In each case, the agent must function without calling a cloud model, without reaching a cloud database, and without any external dependency.

**How it is executed.** The edge-deployed topology is executed by packaging the agent with a local model (e.g., a quantized model running under Ollama or llama.cpp), a local state directory, and all tools bundled locally. The aegis-agent project supports this topology through its Ollama adapter (`AGENT_LLM_BACKEND=ollama`), which runs a local model on the same machine. When the local model is unreachable, the adapter falls back to Echo, so the agent degrades gracefully even in an edge environment where the model process crashes. The state directory is self-contained and portable: copy the folder to the edge device, run the start script, and the agent is operational.

The edge-deployed topology has specific operational properties:

| Property | Edge value | Verification |
|---|---|---|
| Bind address | Loopback or local network | Check the bind configuration |
| Data location | Local filesystem on the device | Check the data directory |
| Default model | Local quantized model | Check the model path and configuration |
| Network calls | None | Check for the absence of network adapters |
| Credential storage | Local filesystem | Check that no cloud secrets are configured |
| State durability | Local filesystem | Check that state survives device restart |
| Cost ceiling | Zero tokens (local model) | Check the model is local |

### 5. Single-Binary Portable Deployment

The single-binary topology packages the agent as a self-contained artifact that can be copied to a machine and run without installation. The package includes the engine, the tools, the default model adapter, and the start script, but not the model weights (which are too large to bundle) or the state (which is created on first run). This topology is used for distributing an agent to operators who do not have a development environment or who need a turnkey deployment.

**Why this exists.** The single-binary topology exists because some operators are not developers and should not be expected to set up a Python environment, install dependencies, and configure a venv. An operator who receives the agent on a USB drive or a shared folder should be able to run it by double-clicking or running a single command. This topology reduces the deployment friction to zero for the operator while preserving the local-first properties of the agent.

**How it is executed.** The aegis-agent project implements this topology through its pack and installer scripts. `scripts/pack_local_operator.sh` builds a self-contained `dist/aegis-local-operator/` folder that starts without git, Hermes, or VS Code; it contains `start_operator.sh`, `INSTALL.md`, and no `_directive.txt` or `.git`. The packed folder starts with `./start_operator.sh` at the pack root; copy the folder into the operator home, not Shared, if Shared is not writable. The Layer-3 installer folder (`dist/AegisOperator-mac`) is built by `scripts/build_mac_installer.sh`; it is unsigned, and `Install.command` copies `aegis-local-operator` into `$HOME` and creates the venv when missing. The unsigned installer is not one-click; Terminal venv is still required, but the operator does not need a git repo on their account.

## Topology Decision Matrix

The following decision matrix maps use-case constraints to topology recommendations. Each row is a constraint; each column is a topology. The cell value is the fit: **good** (the topology is well-suited), **conditional** (the topology works with additional controls), or **poor** (the topology is not recommended).

| Constraint | Local-first | Cloud-hosted | Hybrid | Edge | Single-binary |
|---|---|---|---|---|---|
| Data must not leave the machine | good | poor | conditional | good | good |
| Multiple operators | poor | good | poor | poor | conditional |
| Remote reachability | poor | good | conditional | poor | poor |
| Zero ongoing cost | good | poor | poor | good | good |
| Large model required | conditional | good | good | poor | poor |
| Air-gapped environment | good | poor | poor | good | good |
| Non-developer operator | conditional | good | conditional | conditional | good |
| Strict latency SLA | good | conditional | conditional | good | good |
| Multi-tenant isolation | poor | good | poor | poor | poor |
| Horizontal scaling | poor | good | poor | poor | poor |

The matrix shows that no single topology is good for all constraints. The local-first topology is good for data residency, zero cost, and latency but poor for multiple operators and scaling. The cloud-hosted topology is good for multiple operators and scaling but poor for data residency and cost. The hybrid topology is a compromise that is conditional for most constraints. The edge and single-binary topologies are specialized for disconnected and non-developer deployments.

## Topology-Specific Cost Profiles

Each topology has a distinct cost profile that determines the total cost of ownership:

| Topology | Fixed cost | Variable cost | Hidden cost | Cost ceiling |
|---|---|---|---|---|
| Local-first | Zero (existing machine) | Optional cloud model tokens | Local model electricity | Zero by default |
| Cloud-hosted | Cloud platform fee | Token consumption per tenant | Egress, storage, backup | Per-tenant budget cap |
| Hybrid | Zero (existing machine) | Cloud model tokens | Network egress | Token budget cap |
| Edge | Device hardware | Zero (local model) | Device maintenance | Zero |
| Single-binary | Zero (existing machine) | Optional cloud model tokens | Pack and distribution cost | Zero by default |

The cost ceiling column is the most important: it describes whether the topology has a built-in bound on cost. The local-first, edge, and single-binary topologies have a zero cost ceiling by default (the Echo provider costs nothing). The cloud-hosted and hybrid topologies have a token budget cap that must be enforced by the quota system. A topology without a cost ceiling is not production-ready.

## Topology Selection Protocol

PROTOCOL 1.1: Topology selection for a new production agent system.

1. Enumerate the constraints: data residency, operator count, reachability, cost sensitivity, model size, air-gap, operator skill level, latency, multi-tenancy, scaling.
2. Score each constraint as hard (must satisfy) or soft (nice to have).
3. Consult the topology decision matrix and eliminate topologies that fail a hard constraint.
4. Among the remaining topologies, select the one with the lowest total cost of ownership that satisfies all hard constraints.
5. Document the topology decision, the constraints that drove it, and the topologies that were eliminated.
6. Verify the selected topology against the topology-specific checklist (see Chapter 7).
7. Deploy and verify the topology-specific operational properties.

## Topology Verification Checklist

- [ ] The bind address is correct for the topology (loopback for local-first, 0.0.0.0 with TLS for cloud-hosted).
- [ ] The data directory is in the correct location and is durable (survives process restart).
- [ ] The default model provider matches the topology's cost ceiling (Echo for local-first, cloud API for cloud-hosted).
- [ ] Network calls are restricted to the topology's requirements (none for local-first and edge; completion requests only for hybrid).
- [ ] Credentials are stored in the topology-appropriate location (local for local-first, secrets manager for cloud-hosted).
- [ ] The cost ceiling is enforced by the quota system.
- [ ] The failure modes for the selected topology are documented and mitigated.
- [ ] The topology decision is recorded and the eliminated alternatives are noted.

KEY: Chapter summary -- the five topology archetypes (local-first, cloud-hosted, hybrid, edge, single-binary) each have distinct properties, failure modes, and cost profiles, and the topology decision is the most expensive architectural decision to reverse, so it must be made with all five dimensions -- state, credentials, model, network, cost -- considered simultaneously.


# Cost Drivers and Token Economics {{#ch-cost}}

OBJECTIVES: Model the cost drivers specific to production agent systems. || Explain how token economics differ from traditional compute economics. || Provide frameworks for estimating, bounding, and reporting agent costs. || Describe the hidden costs that dominate real-world agent deployments.

## Why Cost Modeling for Agents Is Different

The cost of a traditional application is proportional to its compute footprint: the number of CPU-hours, the amount of memory, the gigabytes of egress, and the number of stored objects. These costs are predictable because the application's behavior is deterministic: the same request produces the same compute cost, and the cost can be bounded by the request rate. An agent's cost is different because the dominant cost driver -- token consumption -- is stochastic, bursty, and determined by the language model's behavior, not by the request.

A single agent session that processes a simple question might consume 500 tokens. The same session, given a slightly different question, might consume 50,000 tokens because the model decides to call a tool that returns verbose output, which inflates the context window, which causes the next completion to cost ten times more, which triggers a retry because the model's response was malformed, which sends the full context window again. This feedback loop -- where the cost of each step depends on the output of the previous step -- is the defining characteristic of agent cost economics, and it means that traditional cost models (cost per request, cost per hour, cost per gigabyte) are structurally inadequate for agents.

### How it is executed

This chapter models six cost drivers, their mechanisms, their measurement, and their mitigation. For each driver, the chapter provides a formula for estimating the cost, a table of realistic values, and a mitigation strategy. The six drivers are: token consumption, context window growth, tool call overhead, retry amplification, model selection costs, and idle costs.

## The Six Cost Drivers

### 1. Token Consumption

Token consumption is the dominant cost driver for any agent that calls a language model. Each completion request sends a prompt (input tokens) and receives a response (output tokens), and the provider charges per token. The cost of a single completion is:

~~~text
cost = (input_tokens * input_price) + (output_tokens * output_price)
~~~

For a multi-turn session, the total token cost is the sum of all completions:

~~~text
total_cost = sum over all completions of:
    (input_tokens_i * input_price) + (output_tokens_i * output_price)
~~~

The critical property is that `input_tokens_i` includes the full conversation history up to turn `i`. This means the input token count grows with each turn, and the cost of turn `i` is proportional to `i`, not constant. A session with N turns has a total input token cost that is O(N^2) in the conversation length, not O(N).

**Why this exists.** Token consumption exists as a cost driver because the language model is stateless: each completion request must include the full context that the model needs to generate a relevant response. Unlike a traditional API call where the server maintains state between requests, the model provider does not maintain state between completions. The agent must resend the full conversation history each time, and the provider charges for every token in that history.

**How it is executed.** The token cost is measured by counting the input and output tokens for each completion and multiplying by the provider's price. The aegis-agent project reports `http_token_cost` as an integer in its status JSON; this value is 0 on Echo (the default provider costs zero tokens) and a positive integer when the HTTP adapter is active. The token cost is reported per-status, not per-session, so the operator can observe the cost of each interaction. The quota ledger at `$HOME/.aegis/quota.json` tracks a monthly allowance and decrements it by the token cost of each completion; when the remaining quota is zero, the agent stays on Echo, preventing further cost accumulation.

The following table shows realistic token costs for a single session with different model providers and session lengths. Prices are illustrative and reflect publicly listed rates as of 2026; the actual price depends on the provider and model.

| Model class | Input price (per 1M tokens) | Output price (per 1M tokens) | 10-turn session cost | 50-turn session cost |
|---|---|---|---|---|
| Echo (local) | 0 | 0 | 0 | 0 |
| Small local model | 0 | 0 | 0 | 0 |
| Mid-tier cloud | 0.50 | 1.50 | 0.02 | 0.50 |
| Large cloud | 3.00 | 15.00 | 0.15 | 3.75 |
| Premium cloud | 10.00 | 30.00 | 0.50 | 12.50 |

The table shows that a 50-turn session with a premium model costs 625 times more than a 10-turn session with the same model, because the input token count grows quadratically. A session that enters a retry loop and reaches 200 turns costs 25 times more than a 50-turn session, not 4 times more, because the quadratic growth compounds.

**Mitigation.** The mitigation for token consumption cost is a combination of budget enforcement and context management:

- **Budget enforcement**: set a per-session token cap, a per-tenant monthly budget, and a per-request token limit. The aegis-agent quota ledger implements the monthly budget; a per-session cap can be implemented by counting tokens per session and refusing to send completions when the session cap is exceeded.
- **Context window truncation**: when the conversation history exceeds a threshold, truncate or summarize the oldest turns rather than sending the full history. This reduces the input token count from O(N) to O(1) for the summarized portion.
- **Model selection**: use a smaller model for simple tasks and a larger model only when the task requires it. The aegis-agent Echo provider is the zero-cost default; the HTTP adapter can be configured to use a smaller model for most tasks and a larger model for complex ones.
- **Caching**: cache completion responses for identical prompts to avoid recomputing the same completion. This is effective when the agent retries the same prompt after a transient failure.

### 2. Context Window Growth

Context window growth is the mechanism by which token consumption compounds across turns. Each turn adds to the context, and each subsequent completion must include the full context. The context window grows linearly with the number of turns but the cost grows quadratically because each turn re-sends all previous context.

The context window also grows through tool calls: each tool call adds the tool's input and output to the context, and the output can be large. A tool that returns a 10-page document adds 10,000 tokens to the context, and every subsequent completion for the rest of the session includes those 10,000 tokens. A session that calls five such tools has 50,000 tokens of tool output in its context, and every subsequent completion costs 50,000 input tokens plus the new tokens.

**Why this exists.** Context window growth exists because the model needs the full context to generate a relevant response, and the context includes not only the conversation turns but also the tool inputs and outputs. A tool that returns verbose output inflates the context, and the inflated context increases the cost of every subsequent completion for the rest of the session.

**How it is executed.** The context window is managed by the agent engine, which assembles the conversation history before each completion request. The aegis-agent project manages the context through its engine, which sends the conversation history to the model provider via the HTTP adapter. The `http_token_cost` field in the status JSON reports the token cost of each completion, allowing the operator to observe how the context grows over the session.

The following table shows how context window growth affects cost over a session:

| Turn | New tokens | Cumulative context | Input tokens | Output tokens | Cost this turn |
|---|---|---|---|---|---|
| 1 | 500 | 500 | 500 | 500 | 1.0x |
| 2 | 500 | 1000 | 1000 | 500 | 1.5x |
| 5 | 500 | 2500 | 2500 | 500 | 3.0x |
| 10 | 500 | 5000 | 5000 | 500 | 5.5x |
| 20 | 500 | 10000 | 10000 | 500 | 10.5x |
| 50 | 500 | 25000 | 25000 | 500 | 25.5x |

The "Cost this turn" column shows the cost relative to the first turn. Turn 50 costs 25.5 times more than turn 1, not 50 times more, because the output is constant but the input grows. The total cost of the session is the sum of all turns, which is O(N^2) in the number of turns.

**Mitigation.** The mitigation for context window growth is context management:

- **Summarization**: when the context exceeds a threshold, summarize the oldest turns into a compact representation. The summary replaces the full turns in the context, reducing the input token count from O(N) to O(1) for the summarized portion.
- **Tool output truncation**: truncate tool outputs to a maximum length before adding them to the context. The aegis-agent project implements `complete_safe` which checks tool outputs; a truncation layer can limit the output to the first N tokens and append a note that the output was truncated.
- **Session splitting**: split long sessions into sub-sessions, each with a fresh context. This resets the context to zero at each split, preventing the quadratic growth from compounding across the entire session.
- **Context budgeting**: set a maximum context size per session and refuse to add new turns or tool outputs when the context is full. The agent degrades gracefully by summarizing or refusing new input.

### 3. Tool Call Overhead

Each tool call adds overhead to the agent's cost in three ways. First, the tool's input and output are added to the context, increasing the input token count for all subsequent completions (see Context Window Growth above). Second, the tool call itself may consume tokens: some providers charge for the tool definition in the prompt, and the tool call format (XML, JSON, function calling) adds tokens to both the input and output. Third, the tool may have its own cost: an API call to a paid service, a database query that consumes compute, or a file read that consumes I/O.

**Why this exists.** Tool call overhead exists because tools are the agent's primary means of acting on the world, and every tool call leaves a footprint in the context. An agent that calls ten tools per session has ten tool inputs and ten tool outputs in its context, and each adds to the cost of every subsequent completion. The overhead is not visible to the operator unless the agent reports it, which is why the `http_token_cost` field in the aegis-agent status JSON is important: it makes the cost of each interaction observable.

**How it is executed.** The tool call overhead is measured by counting the tokens in each tool's input and output and adding them to the context. The aegis-agent project's tool layer writes outputs to the state directory under path caging; the output is also added to the context for the model to process. The `complete_safe` guard checks tool outputs for safety before they are added to the context, which serves double duty as a safety control and a cost control: an output that is too large can be truncated before it inflates the context.

The following table shows the token overhead of common tool call patterns:

| Tool call pattern | Input overhead | Output overhead | Per-call cost | 10-call cumulative |
|---|---|---|---|---|
| File read (1KB) | 250 tokens | 250 tokens | 250 tokens | 2,500 tokens |
| Web search (5 results) | 500 tokens | 2,000 tokens | 2,000 tokens | 20,000 tokens |
| Database query (100 rows) | 200 tokens | 5,000 tokens | 5,000 tokens | 50,000 tokens |
| Code execution (stdout) | 300 tokens | 1,000 tokens | 1,000 tokens | 10,000 tokens |
| API call (JSON response) | 100 tokens | 3,000 tokens | 3,000 tokens | 30,000 tokens |

The cumulative column shows the total output tokens added to the context by 10 calls of each tool type. These tokens persist in the context for the rest of the session and increase the input token count of every subsequent completion.

**Mitigation.** The mitigation for tool call overhead is output management:

- **Output truncation**: truncate tool outputs to a maximum length before adding them to the context.
- **Output summarization**: summarize tool outputs before adding them to the context, keeping only the relevant portion.
- **Tool call batching**: batch multiple tool calls into a single call where possible, reducing the number of round-trips and the number of outputs added to the context.
- **Tool call budgeting**: set a maximum number of tool calls per session and refuse to call tools when the budget is exceeded.

### 4. Retry Amplification

Retry amplification is the cost driver that turns a transient failure into a budget-exhausting event. When a tool call fails, the agent retries it. Each retry sends the full context window to the model (to get a new completion that decides how to retry), and the model generates a new response (which adds to the context). If the tool keeps failing, the agent keeps retrying, and each retry costs the full context window plus the new output. A session with a 20,000-token context that retries a failing tool 50 times consumes 50 * 20,000 = 1,000,000 input tokens plus 50 * 500 = 25,000 output tokens, which is the equivalent of a 500-turn session in terms of input token cost.

**Why this exists.** Retry amplification exists because the agent's retry logic is part of the conversation: the agent tells the model that the tool failed, the model decides to retry, and the retry is a new turn in the conversation. Each retry adds to the context, and the cost of each retry is the full context plus the new turn. A transient failure that persists for 50 retries is not a hypothetical; it is a real pattern observed when a tool depends on a flaky external service, when a rate limit is hit, or when a configuration error causes every call to fail in the same way.

**How it is executed.** The retry amplification cost is measured by counting the retries and the context size at each retry. The aegis-agent project's `complete_safe` guard checks tool outputs and can detect repeated failures; a retry-limit policy can be implemented by tracking the number of consecutive failures and refusing to retry after a threshold. The `http_token_cost` field in the status JSON makes the cost of each retry observable, so the operator can see when a session is consuming disproportionate tokens.

The following table shows the cost of retry amplification at different context sizes and retry counts:

| Context size (tokens) | Retries | Input tokens consumed | Output tokens consumed | Total tokens |
|---|---|---|---|---|
| 5,000 | 10 | 50,000 | 5,000 | 55,000 |
| 10,000 | 10 | 100,000 | 5,000 | 105,000 |
| 20,000 | 50 | 1,000,000 | 25,000 | 1,025,000 |
| 50,000 | 100 | 5,000,000 | 50,000 | 5,050,000 |

The last row -- 50,000-token context, 100 retries -- consumes over 5 million tokens, which at a mid-tier price of 0.50 per 1M input tokens costs 2.50 in input alone. At a premium price of 10.00 per 1M, the same session costs 50.00 in a single session.

**Mitigation.** The mitigation for retry amplification is retry limiting and circuit-breaking:

- **Retry limit**: set a maximum number of retries per tool call (e.g., 3) and refuse to retry after the limit is exceeded. The agent reports the failure to the operator instead of retrying silently.
- **Circuit breaker**: after N consecutive failures of the same tool, trip a circuit breaker that disables the tool for a cooldown period. The agent degrades by using a different tool or reporting the unavailability.
- **Exponential backoff**: increase the delay between retries to reduce the rate of retry attempts. This does not reduce the per-retry cost but limits the rate of cost accumulation.
- **Context reset on retry**: when retrying, reset the context to the state before the failed tool call rather than adding the failure to the context. This prevents the context from growing with each retry.
- **Session-level cost cap**: enforce a per-session token cap that stops the session when the cap is exceeded, regardless of the retry count. The aegis-agent quota ledger can be extended to a per-session cap.

### 5. Model Selection Costs

The choice of model is the single largest cost lever in an agent deployment. A large model may cost 60 times more per token than a small model, and the difference is not always justified by the task. An agent that uses a premium model for a simple classification task is overpaying by 60x; an agent that uses a small model for a complex reasoning task is underperforming and may retry more, which increases the total cost through retry amplification.

**Why this exists.** Model selection costs exist because the agent's behavior -- the quality of its completions, the accuracy of its tool calls, the relevance of its responses -- depends on the model's capability, and capability is priced proportionally. A model that is 10x more capable costs 10x more per token, and the agent's task complexity determines whether the extra capability is needed. A simple extraction task does not need a premium model; a complex multi-step reasoning task may. The cost-optimal strategy is to use the smallest model that can complete the task reliably, but this requires knowing the task complexity in advance, which is not always possible.

**How it is executed.** The model selection is controlled by the agent's configuration. The aegis-agent project defaults to the Echo provider (zero cost) and allows the operator to configure an HTTP adapter with a specific model. The operator can switch between models by changing the adapter configuration, but the agent does not dynamically select the model per task. A more advanced deployment could implement dynamic model selection: the agent uses a small model for simple tasks and a large model for complex tasks, based on a complexity classifier. The cost savings from dynamic model selection can be substantial: if 80 percent of tasks are simple and 20 percent are complex, using a small model for the simple tasks and a large model for the complex tasks reduces the average cost by 80 percent compared to using the large model for all tasks.

The following table shows the cost ratio between model classes for a typical session:

| Model class | Cost per 1M tokens | 50-turn session cost | Cost ratio vs Echo |
|---|---|---|---|
| Echo | 0 | 0 | 1x |
| Small local | 0 | 0 | 1x |
| Mid-tier cloud | 1.00 | 0.50 | 50x |
| Large cloud | 9.00 | 3.75 | 375x |
| Premium cloud | 20.00 | 12.50 | 1,250x |

**Mitigation.** The mitigation for model selection costs is tiered model usage:

- **Default to the cheapest model**: the aegis-agent project defaults to Echo, which costs zero tokens. The operator opts in to a paid model by configuring the HTTP adapter.
- **Task-based model routing**: route simple tasks to a small model and complex tasks to a large model. This requires a complexity classifier, which can be a simple heuristic (e.g., number of tools needed, context length) or a small model that classifies the task.
- **Model fallback on budget exhaustion**: when the budget for a premium model is exhausted, fall back to a cheaper model rather than stopping the agent. The aegis-agent quota ledger keeps the agent on Echo when the quota is zero; a more advanced system could fall back to a mid-tier model instead.
- **Cost visibility**: report the cost of each completion to the operator so they can observe when the model is consuming disproportionate tokens. The aegis-agent `http_token_cost` field serves this purpose.

### 6. Idle Costs

Idle costs are the costs that accumulate when the agent is not actively processing a request. In a cloud-hosted deployment, the idle cost is the container or serverless instance's running cost. In a hybrid deployment with a cloud model, the idle cost is zero (the model is not called when idle). In a local-first deployment, the idle cost is the local machine's electricity, which is negligible. The idle cost matters when the deployment uses a cloud platform that charges for uptime rather than usage.

**Why this exists.** Idle costs exist because cloud platforms charge for provisioned resources, not for used resources. A container that runs 24/7 but processes one request per hour costs 24 hours of container time, not one hour. A serverless function that cold-starts on every request costs nothing when idle but adds latency to the first request after idle. The tradeoff between container (always-on, fixed cost, low latency) and serverless (on-demand, variable cost, cold-start latency) is a deployment decision that depends on the traffic pattern.

**How it is executed.** The idle cost is measured by the cloud platform's billing system. The aegis-agent project's cloud demo runs on a Render instance with a class of `0.5c-512mb` (a paid plan), which has a fixed monthly cost regardless of usage. The local-first deployment has zero idle cost because the local machine is already running. The cost of the cloud demo is the instance cost plus the token cost; the token cost is zero because the demo uses Echo (the default provider), and the instance cost is the `0.5c-512mb` plan's monthly fee.

The following table shows the idle cost for different deployment patterns:

| Deployment pattern | Idle cost | Active cost | Total monthly cost (low traffic) | Total monthly cost (high traffic) |
|---|---|---|---|---|
| Local-first | 0 | 0 (Echo) or tokens (HTTP) | 0 or token cost | 0 or token cost |
| Cloud container (0.5c) | Instance fee | Token cost | Instance fee | Instance fee + tokens |
| Serverless | 0 | Token cost + invocations | Token cost | Token cost + invocations |
| Hybrid | 0 | Token cost | Token cost | Token cost |

**Mitigation.** The mitigation for idle costs is right-sizing the deployment:

- **Local-first for low traffic**: if the agent is used by one operator, the local-first topology has zero idle cost. The cloud demo is for visibility, not for production.
- **Serverless for intermittent traffic**: if the agent is used intermittently, serverless eliminates idle cost but adds cold-start latency.
- **Container for constant traffic**: if the agent is used continuously, a container has lower cost than serverless because the per-invocation overhead is eliminated.
- **Auto-scaling for variable traffic**: if the agent's traffic varies, auto-scaling adjusts the instance count to match demand, reducing idle cost during low-traffic periods.

## Cost Estimation Framework

The total cost of an agent deployment is the sum of fixed and variable costs:

~~~text
total_cost = fixed_cost + variable_cost

fixed_cost = platform_fee + storage_cost + backup_cost

variable_cost = sum over all sessions of:
    (session_token_cost) + (session_tool_cost) + (session_retry_cost)

session_token_cost = sum over all completions in session of:
    (input_tokens * input_price) + (output_tokens * output_price)

session_tool_cost = sum over all tool calls in session of:
    tool_call_cost

session_retry_cost = sum over all retries in session of:
    (retry_context_tokens * input_price) + (retry_output_tokens * output_price)
~~~

The framework shows that the variable cost has three components: the token cost of normal completions, the tool cost of tool calls, and the retry cost of failed calls. The retry cost is the most volatile because it depends on the failure rate and the retry count, both of which are unpredictable. The framework also shows that the fixed cost is independent of usage, so the cost-optimal strategy for low-usage deployments is to minimize the fixed cost (local-first with zero platform fee) and for high-usage deployments to minimize the variable cost (efficient model selection, context management, and retry limiting).

## Cost Reporting Protocol

PROTOCOL 2.1: Cost reporting for a production agent system.

1. Record the token cost of every completion in the status JSON (e.g., `http_token_cost`).
2. Record the tool cost of every tool call in the action receipt.
3. Aggregate the per-completion and per-tool costs into a per-session total.
4. Aggregate the per-session totals into a per-tenant monthly total.
5. Compare the per-tenant monthly total against the tenant's budget cap.
6. Report the remaining budget to the operator on every interaction.
7. When the remaining budget reaches zero, degrade to the zero-cost provider (Echo) and inform the operator.
8. Log the cost data to an audit trail for compliance and billing reconciliation.
9. Generate a monthly cost report that breaks down the cost by tenant, session, model, and tool.

## Cost Driver Decision Table

The following decision table maps cost drivers to mitigation strategies and their implementation complexity:

| Cost driver | Impact | Mitigation | Complexity | aegis-agent reference |
|---|---|---|---|---|
| Token consumption | High | Budget enforcement, context management | Medium | Quota ledger, `http_token_cost` |
| Context window growth | High | Summarization, truncation | High | `complete_safe` output check |
| Tool call overhead | Medium | Output truncation, call batching | Medium | Path-caged tool writes |
| Retry amplification | Very high | Retry limit, circuit breaker | Medium | `complete_safe` failure detection |
| Model selection | High | Tiered model usage, fallback | Low | Echo default, HTTP adapter |
| Idle costs | Low (local) / Medium (cloud) | Right-sizing, auto-scaling | Low | Local-first zero idle cost |

## Cost Control Checklist

- [ ] The default model provider costs zero tokens (Echo or equivalent).
- [ ] A quota ledger tracks the monthly token allowance and decrements it per completion.
- [ ] When the quota reaches zero, the agent degrades to the zero-cost provider.
- [ ] The token cost of each completion is reported in the status JSON.
- [ ] A per-session token cap prevents any single session from exceeding a defined cost.
- [ ] Retry limits prevent retry amplification from consuming the budget.
- [ ] Tool outputs are truncated before being added to the context.
- [ ] The cost model is documented and the cost drivers are enumerated.
- [ ] The cost estimation framework is used to project the monthly cost.
- [ ] The cost reporting protocol is implemented and the operator can see the remaining budget.

KEY: Chapter summary -- the six cost drivers (token consumption, context window growth, tool call overhead, retry amplification, model selection, idle costs) each have distinct mechanisms and mitigations, and the quadratic growth of context window cost is the dominant risk that makes budget enforcement and context management mandatory for any production agent that calls a paid model.

# Quotas, Budgets, and Rate Limits {{#ch-quotas}}

OBJECTIVES: Define the quota, budget, and rate-limit model for production agent systems. || Explain how quota enforcement at the point of consumption differs from after-the-fact cost reporting. || Provide decision tables for selecting quota strategies. || Specify protocols for budget exhaustion, quota drift, and rate-limit handling.

## Why Quotas Are Not Optional

A quota is a bound on resource consumption that is enforced before the resource is consumed, not after. A budget is a quota denominated in cost. A rate limit is a quota denominated in frequency. Without quotas, an agent's cost is unbounded; without budgets, the cost is unbounded in money; without rate limits, the cost is unbounded in time. A production agent without all three is a financial liability: a single runaway session can consume a month's budget in minutes, a single tool that hits a rate limit can stall the agent indefinitely, and a single tenant that exceeds its budget can cost the operator money they did not authorize.

The distinction between a quota and a report is the distinction between a control and a meter. A meter measures consumption after the fact: "you used 50,000 tokens today." A control prevents consumption before the fact: "you cannot use more than 50,000 tokens today." A system that reports cost but does not enforce quotas is a system with a meter but no control: the operator can see the cost spiral but cannot stop it. A system that enforces quotas is a system with a control: the operator can set a budget and trust that the system will not exceed it.

### How it is executed

This chapter defines four quota types, their enforcement mechanisms, their exhaustion behaviors, and their monitoring. For each quota type, the chapter provides a decision table for selecting the quota strategy, a protocol for exhaustion handling, and a checklist for quota deployment. The four quota types are: token quotas, request rate limits, tool call quotas, and session concurrency limits.

## The Four Quota Types

### 1. Token Quotas

A token quota is a bound on the number of tokens the agent can consume in a given period. The period can be per-request, per-session, per-day, per-month, or per-tenant. The quota is enforced by counting the tokens consumed and refusing to send new completion requests when the quota is exhausted.

**Why this exists.** Token quotas exist because the token is the atomic unit of cost for any agent that calls a language model. A token quota translates the abstract cost driver (token consumption) into a concrete, enforceable bound. Without a token quota, the agent's cost is limited only by the operator's vigilance; with a token quota, the cost is limited by the quota itself, regardless of the agent's behavior.

**How it is executed.** The aegis-agent project implements a token quota through its local quota ledger. A `quota.json` file under `AEGIS_DATA_DIR` tracks a monthly allowance. The ledger decrements the remaining quota by the `http_token_cost` of each completion. When the remaining quota reaches zero, the agent stays on the Echo provider (zero tokens) rather than sending completions to the paid model. The quota is enforced before the completion is sent: the agent checks the remaining quota, and if it is zero or insufficient, it does not send the request. This is a control, not a meter.

The quota ledger has specific properties that must be verified:

| Property | Quota ledger value | Verification |
|---|---|---|
| Storage | Local file under `AEGIS_DATA_DIR` | Check `quota.json` exists |
| Unit | Tokens (integer) | Check the ledger format |
| Period | Monthly | Check the reset logic |
| Enforcement | Before completion | Check the pre-send guard |
| Exhaustion behavior | Degrade to Echo | Check the fallback logic |
| Visibility | Status JSON reports remaining | Check `quota_remaining` in status |
| Reset | Monthly reset to allowance | Check the reset mechanism |

**Exhaustion behavior.** When the token quota is exhausted, the agent must degrade gracefully, not crash. The aegis-agent project degrades to the Echo provider, which returns a deterministic response without consuming tokens. The operator sees an "Echo-limited" indicator on the operator page, which is an honest report of the degradation. The agent does not refuse to operate; it operates in a degraded mode that costs zero tokens. This is the correct behavior for a local-first system: the operator can continue to use the agent, but without the cloud model's capability.

The following table shows the exhaustion behaviors available to a token quota system:

| Exhaustion behavior | Operator experience | Cost impact | Complexity |
|---|---|---|---|
| Degrade to Echo (zero-cost) | Agent continues, reduced capability | Zero | Low |
| Degrade to smaller model | Agent continues, slightly reduced capability | Reduced | Medium |
| Refuse new completions | Agent stops, operator sees error | Zero | Low |
| Refuse new sessions | Existing sessions continue, new ones blocked | Zero for new | Medium |
| Hard stop | Agent shuts down | Zero | Low |

The aegis-agent project uses the first behavior (degrade to Echo), which is the most operator-friendly: the agent continues to function, the cost drops to zero, and the operator is informed of the degradation. The hard-stop behavior is too aggressive for a local-first system where the operator may need the agent even in degraded mode.

**Quota drift.** Quota drift is the gradual divergence between the quota ledger's record of consumption and the actual consumption. Drift occurs when a completion is sent but the ledger is not updated (e.g., a crash between the completion and the ledger write), or when the ledger is updated but the completion is not sent (e.g., a network failure after the ledger write). Over time, drift accumulates and the ledger's remaining quota diverges from the actual remaining budget.

The mitigation for quota drift is a reconciliation mechanism: at the start of each period, compare the ledger's recorded consumption against the model provider's usage report and correct any discrepancy. If the provider does not offer a usage API, the reconciliation is manual: the operator checks the provider's billing dashboard and compares it to the ledger. The aegis-agent project does not implement reconciliation because the Echo provider costs zero tokens, but a production system with a paid model must reconcile periodically.

### 2. Request Rate Limits

A request rate limit is a bound on the frequency of completion requests. The rate limit can be per-second, per-minute, or per-hour, and it is enforced by a rate limiter that delays or refuses requests that exceed the limit. Rate limits serve two purposes: they prevent the agent from exceeding the model provider's rate limit (which would cause 429 errors and retries), and they prevent a runaway session from consuming the budget too quickly.

**Why this exists.** Request rate limits exist because the model provider has its own rate limits, and exceeding them causes errors that the agent may interpret as transient failures and retry, which increases the load and causes more errors. This feedback loop -- rate limit, retry, rate limit, retry -- is the request-level equivalent of retry amplification. A rate limiter that caps the request frequency below the provider's limit prevents the feedback loop from starting.

**How it is executed.** The rate limiter is implemented as a token bucket or a sliding window counter. The aegis-agent project does not implement a rate limiter because the Echo provider does not have a rate limit and the HTTP adapter is a single-operator deployment where the rate is naturally bounded by the operator's interaction speed. A cloud-hosted multi-tenant deployment must implement a rate limiter per tenant to prevent one tenant's traffic from exceeding the provider's rate limit and affecting other tenants.

The following table shows rate limit strategies and their tradeoffs:

| Strategy | Mechanism | Strength | Weakness | Use case |
|---|---|---|---|---|
| Token bucket | Tokens replenished at fixed rate | Allows bursts up to bucket size | Can exceed provider limit during burst | Normal traffic |
| Sliding window | Count requests in recent window | Strict limit, no bursts | Higher memory overhead | Strict compliance |
| Fixed window | Count requests per calendar window | Simple | Burst at window boundaries | Simple deployments |
| Leaky bucket | Requests processed at fixed rate | Smooth output rate | Adds latency to every request | Queue-based systems |

**Exhaustion behavior.** When the rate limit is exceeded, the agent must handle the excess request gracefully. The options are:

- **Queue**: queue the excess request and process it when the rate allows. This adds latency but preserves the request.
- **Delay**: delay the request by a calculated backoff and retry. This is the token bucket's natural behavior.
- **Refuse**: refuse the request and return an error. The agent must handle the error without retrying (which would re-trigger the rate limit).
- **Degrade**: fall back to a local model that does not have the rate limit. This is the aegis-agent pattern: the HTTP adapter falls back to Echo when the provider is unreachable, which includes rate-limited responses.

### 3. Tool Call Quotas

A tool call quota is a bound on the number of tool calls the agent can make in a given period. The quota can be per-session, per-day, or per-tenant. The quota is enforced by counting the tool calls and refusing to call tools when the quota is exhausted.

**Why this exists.** Tool call quotas exist because each tool call has a cost -- the context window overhead, the tool's own cost, and the retry risk -- and an agent that calls tools without bound can consume disproportionate resources even without exceeding the token quota. An agent that calls a web search tool 100 times in a session, each time adding 2,000 tokens of search results to the context, has added 200,000 tokens to the context through tool calls alone, even if the token quota was not exceeded by the completions themselves.

**How it is executed.** The tool call quota is enforced by counting the tool calls per session and per tenant. The aegis-agent project does not implement a tool call quota because the six specialists propose only (no tool calls are executed without approval), and the operator's approval rate naturally limits the tool call rate. A cloud-hosted deployment with automated tool execution must implement a tool call quota to prevent runaway tool usage.

The following table shows tool call quota strategies:

| Strategy | Scope | Enforcement | Exhaustion behavior |
|---|---|---|---|
| Per-session count | Session | Counter incremented per call | Refuse new calls, allow existing |
| Per-tenant daily count | Tenant, daily | Counter in tenant state | Refuse new calls for the day |
| Per-tool quota | Per tool type | Counter per tool type | Disable the specific tool |
| Per-session cost cap | Session | Sum of tool costs | Refuse calls when cap exceeded |
| Approval-gated (aegis) | Per action | Human approval required | Operator controls the rate |

The aegis-agent project uses the approval-gated strategy: every tool call (action) requires human approval, so the operator's approval rate is the natural limit on tool call frequency. This is the most conservative quota because it cannot be exceeded without the operator's explicit approval.

### 4. Session Concurrency Limits

A session concurrency limit is a bound on the number of concurrent agent sessions. The limit is enforced by counting the active sessions and refusing new sessions when the limit is reached. Concurrency limits serve two purposes: they prevent the system from running out of resources (memory, CPU, database connections), and they prevent the approval queue from overflowing.

**Why this exists.** Session concurrency limits exist because each agent session consumes resources: the session's context window (in memory), the session's state (in storage), and the operator's attention (in the approval queue). A system that allows unlimited concurrent sessions can exhaust its resources, degrade its performance, and overwhelm the operator with pending approvals. A concurrency limit bounds the resource consumption and the approval load.

**How it is executed.** The concurrency limit is enforced by a session manager that tracks active sessions and refuses new sessions when the limit is reached. The aegis-agent project implements a single-instance lock: a lock file that prevents two agent sessions from running on the same port simultaneously. The `Quit engine` button on the operator page POSTs `/api/v1/twin/quit`, which sends SIGTERM to the process bound on 127.0.0.1:8741. This is a single-operator concurrency limit: one session at a time, enforced by the lock file and the port binding.

The following table shows concurrency limit strategies:

| Strategy | Scope | Limit | Exhaustion behavior |
|---|---|---|---|
| Single instance (aegis) | Process | 1 session | Refuse new, existing continues |
| Fixed pool | Process pool | N sessions | Queue new, process when slot free |
| Auto-scaled | Cloud autoscaler | Dynamic | Scale up, queue if max reached |
| Per-tenant cap | Tenant | M per tenant | Refuse per-tenant excess |
| Approval-bounded | Approval queue | Queue depth | Refuse when queue full |

## Budget Enforcement Architecture

The budget enforcement architecture defines how the quota system is structured, where the quota state is stored, how it is checked, and what happens when it is exhausted. The architecture has three components: the quota store, the enforcement point, and the exhaustion handler.

~~~diagram
type: flow
id: fig-quota-arch
caption: Budget enforcement architecture
node request: Completion Request | process
node enforce: Enforcement Point | decision
node store: Quota Store | store
node model: Model Provider | process
node exhaust: Exhaustion Handler | process
edge request -> enforce: check quota
edge enforce -> store: read remaining
edge store -> enforce: remaining quota
edge enforce -> model: sufficient, send request
edge model -> enforce: completion response
edge enforce -> store: decrement quota
edge enforce -> exhaust: insufficient, degrade
edge exhaust -> request: degraded response
~~~

**The quota store** is the authoritative record of the remaining quota. It must be durable (survive process restart), atomic (updates are all-or-nothing), and local (no network dependency for quota checks). The aegis-agent project stores the quota in `quota.json` under `AEGIS_DATA_DIR`, which is a local file that survives restarts. A cloud-hosted deployment must store the quota in a database with transactional updates to prevent concurrent sessions from over-consuming.

**The enforcement point** is the code that checks the quota before the resource is consumed. It must be in the critical path of every completion request, not in a sidecar or a monitoring system. A quota that is checked after the completion is sent is a meter, not a control. The aegis-agent project checks the quota before sending the completion to the HTTP adapter; if the quota is zero, the agent uses Echo instead.

**The exhaustion handler** is the code that executes when the quota is exhausted. It must degrade gracefully (continue operating in a reduced mode), inform the operator (report the degradation), and prevent further consumption (stop sending completions to the paid model). The aegis-agent project's exhaustion handler switches to Echo and reports "Echo-limited" on the operator page.

## Quota Setting Protocol

PROTOCOL 3.1: Setting quotas for a production agent system.

1. Determine the monthly token budget based on the operator's or tenant's expected usage and cost tolerance.
2. Set the per-session token cap at 10-20 percent of the monthly budget to prevent any single session from consuming more than a fraction of the budget.
3. Set the per-request token limit at the model provider's maximum context size or lower.
4. Set the rate limit at 80 percent of the model provider's rate limit to allow headroom for retries.
5. Set the tool call quota at the maximum number of tool calls expected in a normal session plus 50 percent headroom.
6. Set the concurrency limit based on the system's resource capacity and the operator's approval throughput.
7. Configure the exhaustion behavior for each quota (degrade, refuse, or hard stop).
8. Test each quota by simulating exhaustion and verifying the degradation behavior.
9. Document the quota values, the rationale for each, and the exhaustion behavior.
10. Review and adjust the quotas monthly based on observed usage and cost data.

## Quota Monitoring Protocol

PROTOCOL 3.2: Monitoring quota consumption for a production agent system.

1. Record the token cost of every completion in the status JSON (`http_token_cost`).
2. Decrement the quota ledger after every completion.
3. Report the remaining quota on the operator page or dashboard.
4. Alert the operator when the remaining quota drops below 20 percent of the monthly budget.
5. Alert the operator when the remaining quota drops below 5 percent (critical threshold).
6. Log the quota consumption to an audit trail for compliance and reconciliation.
7. Reconcile the quota ledger against the model provider's usage report at the start of each period.
8. Investigate any discrepancy greater than 5 percent between the ledger and the provider report.
9. Reset the quota ledger at the start of each period (monthly) and archive the previous period's data.
10. Generate a monthly quota report that shows consumption, remaining, drift, and reconciliation results.

## Rate Limit Configuration Decision Table

| Use case | Rate limit type | Limit value | Overflow behavior | aegis-agent reference |
|---|---|---|---|---|
| Single operator, local | None needed | N/A | N/A | Echo default, no rate limit |
| Single operator, cloud model | Per-minute | 80% of provider limit | Delay and retry | HTTP adapter with fallback |
| Multi-tenant, shared provider | Per-tenant per-minute | Provider limit / N tenants | Queue per tenant | Not implemented in aegis |
| Multi-tenant, dedicated providers | Per-tenant per-minute | Per-tenant provider limit | Refuse and report | Not implemented in aegis |
| Batch processing | Per-hour | Budget-based | Queue and process | Not implemented in aegis |

## Quota and Budget Checklist

- [ ] A token quota is enforced before every completion request (not after).
- [ ] The quota store is durable and survives process restart.
- [ ] The quota store is local (no network dependency for quota checks).
- [ ] When the quota is exhausted, the agent degrades gracefully (to Echo or a smaller model).
- [ ] The remaining quota is visible to the operator on every interaction.
- [ ] A per-session token cap prevents any single session from exceeding a fraction of the budget.
- [ ] A rate limit prevents the agent from exceeding the model provider's rate limit.
- [ ] A tool call quota prevents runaway tool usage.
- [ ] A concurrency limit prevents resource exhaustion.
- [ ] The quota values are documented with their rationale.
- [ ] The quota ledger is reconciled against the provider's usage report periodically.
- [ ] The exhaustion behavior is tested by simulating quota exhaustion.

KEY: Chapter summary -- the four quota types (token, rate, tool call, concurrency) each enforce a bound on a different resource dimension, and the enforcement must happen at the point of consumption (before the resource is used), not after the fact, to be a control rather than a meter.


# Local-First vs Cloud Deployment Tradeoffs {{#ch-local-cloud}}

OBJECTIVES: Define the tradeoff space between local-first and cloud deployment for production agents. || Explain how data residency, trust boundaries, cost predictability, offline capability, and operational complexity differ between the two approaches. || Provide decision frameworks for selecting between local-first, cloud, and hybrid. || Describe the economic, security, and operational implications of each choice.

## The Fundamental Tradeoff

The local-first versus cloud deployment tradeoff is the single most consequential architectural decision for a production agent. It determines where the agent's state lives, where its credentials are stored, where its language model runs, what its cost structure looks like, who can reach it, and what happens when the network fails. Every other deployment decision -- model selection, tool configuration, scaling strategy, cost control -- is constrained by this choice.

The tradeoff is not a binary. It is a spectrum with five points: pure local-first, local-first with optional cloud model, hybrid (local state with cloud model), cloud-hosted with local fallback, and pure cloud-hosted. Each point on the spectrum has different properties, and the optimal choice depends on the use case's constraints.

### How it is executed

This chapter defines the tradeoff space along five dimensions, provides a decision framework for each dimension, and maps the aegis-agent project's position on the spectrum. The five dimensions are: data residency, trust boundary, cost predictability, offline capability, and operational complexity.

## Dimension 1: Data Residency

Data residency is the question of where the agent's state -- the tenant profile, the action history, the tool outputs, the receipts, the quota ledger -- is stored. In a local-first deployment, the state is on the operator's machine. In a cloud deployment, the state is in a cloud database. In a hybrid deployment, the state is local but the model completions are in the cloud.

**Why this exists.** Data residency exists as a tradeoff because some data cannot leave the operator's machine. Medical records, legal case files, financial portfolio data, and proprietary source code are all subject to data residency constraints: they cannot be sent to a cloud provider without explicit authorization, and in some cases they cannot be sent to any external service at all. A local-first deployment keeps this data on the operator's machine; a cloud deployment sends it to a cloud provider; a hybrid deployment sends only the completion request (which may contain sensitive data from the context) to the cloud model.

**How it is executed.** The aegis-agent project implements local-first data residency: all state is stored under `$HOME/.aegis` (configured via `AEGIS_DATA_DIR`), which is on the operator's machine. No state is sent to any external service unless the operator explicitly configures a cloud model adapter. The data directory contains the tenant profile, the action receipts, the quota ledger, the entitlement file, and the exported briefs. The directory is a single folder that can be backed up by copying it to an external drive.

The following table shows the data residency properties of each deployment approach:

| Approach | State location | Model data sent to cloud | Credential location | Backup mechanism |
|---|---|---|---|---|
| Pure local-first | Local filesystem | No (Echo) | Local env or file | Copy the data directory |
| Local + optional cloud | Local filesystem | Only if adapter configured | Local env or file | Copy the data directory |
| Hybrid | Local filesystem | Yes (completion requests) | Local env or file | Copy the data directory |
| Cloud + local fallback | Cloud database | Yes | Cloud secrets manager | Cloud backup |
| Pure cloud | Cloud database | Yes | Cloud secrets manager | Cloud backup |

The table shows that the first three approaches keep state local, while the last two store state in the cloud. The hybrid approach is a compromise: state is local, but the completion request (which may include state data in the prompt) is sent to the cloud model. This means the hybrid approach does not fully solve the data residency problem -- the prompt may contain sensitive data from the state.

### Data Residency Decision Framework

The data residency decision depends on three questions:

1. **Can the state leave the operator's machine?** If no, the deployment must be local-first (approaches 1-3). If yes, proceed to question 2.
2. **Can the prompt contain sensitive state data?** If no, the hybrid approach is safe (state stays local, prompts are sanitized). If yes, proceed to question 3.
3. **Can the state be stored in a cloud database?** If no, the deployment must be local-first with a sanitized prompt (approach 2 with redaction). If yes, the cloud approach is acceptable.

The aegis-agent project answers all three questions with "no" for its intended use case: the state is the operator's personal data, the prompt may contain sensitive state data, and the state should not be in a cloud database. This is why aegis is local-first.

## Dimension 2: Trust Boundary

The trust boundary is the perimeter within which the operator trusts the system to handle their data. In a local-first deployment, the trust boundary is the operator's machine: the agent runs locally, the data is stored locally, and no external service is trusted. In a cloud deployment, the trust boundary extends to the cloud provider: the operator must trust the provider with their data, their credentials, and their agent's behavior.

**Why this exists.** The trust boundary exists as a tradeoff because trust is not binary -- it is graduated. An operator may trust their local machine (which they control), not trust a cloud provider (which they do not control), and partially trust a hybrid model (where the state is local but the model is in the cloud). The trust boundary determines what the operator must trust, and trust is a cost: trusting a cloud provider with sensitive data is a security risk; trusting a local machine with no backup is a reliability risk.

**How it is executed.** The aegis-agent project implements a local trust boundary: the agent binds to 127.0.0.1 (loopback only), the data is under `$HOME/.aegis`, and no external service is called unless the operator explicitly configures it. The entitlement file is tenant-bound, so a foreign tenant's entitlement never applies. The tool writes are caged to `AEGIS_DATA_DIR`, so no tool can write outside the data directory. The `SecurityPolicy` guards check every action before execution. These controls together define the trust boundary: the operator trusts the local machine, and the agent does not extend the trust boundary to any external service by default.

The following table shows the trust boundary properties of each approach:

| Approach | Trust boundary | Operator must trust | Risk |
|---|---|---|---|
| Pure local-first | Local machine | The local machine's security | Local hardware failure |
| Local + optional cloud | Local machine + optional cloud model | The local machine + the cloud model provider | Cloud model data exposure |
| Hybrid | Local machine + cloud model | The local machine + the cloud model provider | Prompt data exposure |
| Cloud + local fallback | Cloud provider | The cloud provider | Provider outage, data breach |
| Pure cloud | Cloud provider | The cloud provider | Provider outage, data breach |

## Dimension 3: Cost Predictability

Cost predictability is the degree to which the operator can forecast the system's cost. A local-first deployment with an Echo provider has perfect cost predictability: the cost is zero. A cloud deployment with a paid model has poor cost predictability: the cost depends on the agent's behavior, which is stochastic. A hybrid deployment has moderate cost predictability: the fixed cost is zero (local machine), but the variable cost depends on the model usage.

**Why this exists.** Cost predictability exists as a tradeoff because the operator's budgeting depends on it. An operator who can forecast the monthly cost can budget for it; an operator who cannot forecast the cost must maintain a reserve for unexpected spikes. A local-first deployment with Echo has zero cost and perfect predictability; a cloud deployment with a large model has high cost and poor predictability. The tradeoff is between capability (the cloud model is more capable) and predictability (the local model is more predictable).

**How it is executed.** The aegis-agent project implements high cost predictability through the Echo provider (zero cost) and the quota ledger (bounded cost). The Echo provider is the default, and the operator opts in to a paid model by configuring the HTTP adapter. When the HTTP adapter is active, the quota ledger bounds the monthly cost; when the remaining quota reaches zero, the agent falls back to Echo. This means the cost is either zero (Echo) or bounded by the quota (HTTP adapter), and the operator can forecast the monthly cost as either zero or the quota amount.

The following table shows the cost predictability of each approach:

| Approach | Fixed cost | Variable cost | Predictability | Worst-case monthly cost |
|---|---|---|---|---|
| Pure local-first (Echo) | 0 | 0 | Perfect | 0 |
| Local + optional cloud | 0 | Quota-bounded | High | Quota amount |
| Hybrid | 0 | Quota-bounded | High | Quota amount |
| Cloud container | Instance fee | Unbounded without quota | Low | Instance fee + unbounded tokens |
| Cloud serverless | 0 | Per-invocation + tokens | Medium | Invocation cost + tokens |

## Dimension 4: Offline Capability

Offline capability is the ability to operate without a network connection. A local-first deployment with a local model has full offline capability. A cloud deployment has no offline capability. A hybrid deployment has partial offline capability: it can operate without a network if the model adapter falls back to a local model or Echo.

**Why this exists.** Offline capability exists as a tradeoff because some operators need the agent to function without network access. A field operator in a remote location, a regulated operator in an air-gapped facility, or a traveling operator on a plane without Wi-Fi all need offline capability. A local-first deployment with Echo or a local model provides this; a cloud deployment does not.

**How it is executed.** The aegis-agent project implements full offline capability through the Echo provider, which runs locally and does not require a network connection. The optional HTTP adapter falls back to Echo when the cloud model is unreachable, which includes the case where there is no network. The Ollama adapter (`AGENT_LLM_BACKEND=ollama`) runs a local model that also does not require a network connection. This means the aegis-agent can operate fully offline: the operator runs `start_operator.sh`, the agent starts, the Echo provider is active, and the operator can interact with the agent without any network dependency.

The following table shows the offline capability of each approach:

| Approach | Offline capability | Degradation when offline | Recovery when online |
|---|---|---|---|
| Pure local-first (Echo) | Full | None needed | None needed |
| Local + Ollama | Full | None needed | None needed |
| Local + optional cloud | Partial (Echo fallback) | Degrade to Echo | Switch back to cloud model |
| Hybrid | Partial (Echo or local fallback) | Degrade to local model | Switch back to cloud model |
| Pure cloud | None | Agent stops | Agent restarts |

## Dimension 5: Operational Complexity

Operational complexity is the effort required to deploy, maintain, and operate the system. A local-first deployment has low operational complexity: the operator runs a script, and the agent starts. A cloud deployment has high operational complexity: the operator must provision a cloud resource, configure TLS, manage secrets, set up a database, and monitor the deployment. A hybrid deployment has moderate operational complexity: the local deployment is simple, but the optional cloud model adds configuration complexity.

**Why this exists.** Operational complexity exists as a tradeoff because complexity is a cost. Every additional component -- a cloud database, a secrets manager, a load balancer, a CDN -- adds deployment, maintenance, and troubleshooting overhead. A local-first deployment with one script has the minimum complexity; a cloud deployment with a database, a secrets manager, and a load balancer has significantly more. The tradeoff is between capability (the cloud deployment is more capable) and complexity (the local deployment is simpler).

**How it is executed.** The aegis-agent project implements low operational complexity through its single start path. `scripts/start_operator.sh` is the sole start path: it exports `AEGIS_DATA_DIR`, binds the port to 127.0.0.1:8741, and prints a status block. There is no second engine launcher. The packed folder starts without git, Hermes, or VS Code; it contains `start_operator.sh`, `INSTALL.md`, and no `_directive.txt` or `.git`. The Layer-3 installer copies the folder into `$HOME` and creates the venv when missing. This is the minimum operational complexity for a local-first deployment.

The following table shows the operational complexity of each approach:

| Approach | Components | Deployment steps | Maintenance | Troubleshooting |
|---|---|---|---|---|
| Pure local-first (Echo) | 1 (local process) | 1 (run script) | None | Read the error message |
| Local + Ollama | 2 (process + Ollama) | 2 (run script + start Ollama) | Update Ollama | Check Ollama logs |
| Local + cloud model | 2 (process + HTTP adapter) | 2 (run script + set env vars) | None | Check adapter config |
| Cloud container | 4+ (container, DB, secrets, TLS) | 10+ | Monitor and update | Check cloud logs |
| Cloud serverless | 3+ (function, DB, API gateway) | 8+ | Monitor and update | Check cloud logs |

## The aegis-agent Position on the Spectrum

The aegis-agent project is positioned at the "local-first with optional cloud model" point on the spectrum. This means:

1. **State is local**: all data is under `$HOME/.aegis`, not on any cloud disk.
2. **Model is local by default**: Echo is the default provider, costing zero tokens.
3. **Cloud model is optional**: the operator can configure an HTTP adapter to use a cloud model, but it is not the default.
4. **Fallback is built-in**: when the cloud model is unreachable, the agent falls back to Echo.
5. **Cost is bounded**: the quota ledger bounds the monthly token cost; when the quota is zero, the agent stays on Echo.
6. **Offline capability is full**: the agent operates fully with Echo, without any network dependency.
7. **Operational complexity is minimal**: one script starts the agent; no cloud infrastructure is required.

The following diagram shows the aegis-agent position on the local-first vs cloud spectrum:

~~~diagram
type: flow
id: fig-spectrum
caption: aegis-agent on the local-first to cloud spectrum
node local: Pure Local | process
node optcloud: Local + Optional Cloud | process
node hybrid: Hybrid | process
node cloudfb: Cloud + Local Fallback | process
node cloud: Pure Cloud | process
edge local -> optcloud: add HTTP adapter
edge optcloud -> hybrid: always use cloud model
edge hybrid -> cloudfb: move state to cloud
edge cloudfb -> cloud: remove local fallback
~~~

The diagram shows that aegis-agent is at the second point from the left (local + optional cloud), which is the optimal position for a single-operator system that values data residency, cost predictability, offline capability, and low operational complexity. Moving to the right (hybrid, cloud) adds capability but reduces residency, predictability, offline capability, and simplicity.

## Tradeoff Decision Matrix

The following decision matrix maps use-case constraints to deployment approaches. Each row is a constraint; each column is an approach. The cell value is the fit: good, conditional, or poor.

| Constraint | Pure local | Local + optional cloud | Hybrid | Cloud + fallback | Pure cloud |
|---|---|---|---|---|---|
| Data must stay local | good | good | conditional | poor | poor |
| Zero cost required | good | good | poor | poor | poor |
| Offline required | good | good | conditional | poor | poor |
| Large model needed | poor | conditional | good | good | good |
| Multi-operator | poor | poor | poor | good | good |
| Multi-tenant | poor | poor | poor | good | good |
| Minimal complexity | good | good | good | poor | poor |
| Strict latency | good | good | conditional | conditional | conditional |
| High availability | conditional | conditional | conditional | good | good |

## Local-First vs Cloud Protocol

PROTOCOL 4.1: Selecting between local-first and cloud deployment for a production agent system.

1. Enumerate the constraints: data residency, cost sensitivity, offline requirement, model size, operator count, tenancy, complexity tolerance, latency SLA, availability SLA.
2. Score each constraint as hard (must satisfy) or soft (nice to have).
3. Consult the tradeoff decision matrix and eliminate approaches that fail a hard constraint.
4. Among the remaining approaches, select the one with the lowest total cost of ownership that satisfies all hard constraints.
5. Document the approach decision, the constraints that drove it, and the approaches that were eliminated.
6. Verify the selected approach against the tradeoff-specific checklist (see Chapter 7).
7. Deploy and verify the approach-specific operational properties.
8. If the approach is local-first, verify the Echo default, the data directory, and the loopback binding.
9. If the approach is cloud, verify the TLS, the secrets management, the database, and the quota enforcement.
10. If the approach is hybrid, verify the data residency, the prompt redaction, and the fallback behavior.

## Local-First Deployment Checklist

- [ ] The agent binds to 127.0.0.1 (loopback only).
- [ ] The data directory is under the operator's home folder.
- [ ] The default model provider is Echo (zero tokens).
- [ ] No network calls are made unless the operator explicitly configures an adapter.
- [ ] The optional cloud model adapter falls back to Echo when unreachable.
- [ ] The quota ledger bounds the monthly token cost.
- [ ] The entitlement file is tenant-bound and controls the active tier.
- [ ] The start script is the sole start path.
- [ ] The packed folder starts without git, Hermes, or VS Code.
- [ ] The offline capability is tested by disconnecting the network and verifying the agent continues to operate.

## Cloud Deployment Checklist

- [ ] The agent binds to 0.0.0.0 with TLS termination at the edge.
- [ ] The data is stored in a cloud database with backups.
- [ ] The model provider is configured with an API key from a secrets manager.
- [ ] A per-tenant quota enforces the monthly token budget.
- [ ] A rate limiter prevents the agent from exceeding the model provider's rate limit.
- [ ] A circuit breaker trips after consecutive model failures and degrades gracefully.
- [ ] The deployment is monitored for cost, latency, and error rates.
- [ ] The cold-start behavior is tested and documented.
- [ ] The multi-tenant isolation is tested with adversarial test cases.
- [ ] The cloud provider's outage behavior is tested and documented.

KEY: Chapter summary -- the local-first vs cloud tradeoff is defined by five dimensions (data residency, trust boundary, cost predictability, offline capability, operational complexity), and the aegis-agent project is positioned at the local-first with optional cloud model point, which is optimal for single-operator systems that value residency, predictability, offline capability, and simplicity, while the cloud approach is optimal for multi-tenant systems that require reachability and scaling.

# Operational Runbooks and Scaling Controls {{#ch-runbooks}}

OBJECTIVES: Define the operational runbooks for production agent systems. || Explain how scaling controls differ for agents versus traditional applications. || Provide protocols for budget exhaustion, model provider outage, approval queue overflow, runaway session detection, and quota drift. || Describe the scaling dimensions that matter for agents and their control mechanisms.

## Why Runbooks Are Not Optional for Agents

A runbook is a documented procedure for handling a specific operational event. For traditional applications, runbooks cover server crashes, database failovers, and traffic spikes. For agents, runbooks must cover a different set of events: budget exhaustion, model provider outages, approval queue overflow, runaway sessions, quota drift, context window overflow, and entitlement expiry. Each of these events is specific to agents and has no analog in traditional application operations.

The absence of a runbook for a specific event means that when the event occurs, the operator must improvise. Improvisation in operations is error-prone: the operator may not know the correct procedure, may execute steps in the wrong order, or may miss a critical step. A runbook transforms improvisation into execution: the operator follows a documented procedure, verifies each step, and records the outcome. The aegis-agent project's operator page is a form of runbook: it shows the engine status, the entitlement state, the quota state, and the approved actions, so the operator can diagnose the system's state at a glance.

### How it is executed

This chapter defines six runbooks, their trigger conditions, their procedures, and their verification steps. For each runbook, the chapter provides a protocol that can be followed step by step. The six runbooks are: budget exhaustion, model provider outage, approval queue overflow, runaway session detection, quota drift reconciliation, and entitlement expiry.

## Runbook 1: Budget Exhaustion

**Trigger.** The budget exhaustion runbook is triggered when the remaining quota in the quota ledger drops below the critical threshold (5 percent of the monthly budget) or reaches zero.

**Symptoms.** The operator sees the "Echo-limited" indicator on the operator page. The agent refuses to send completions to the paid model and uses Echo instead. The status JSON reports `quota_remaining: 0` or a value below the critical threshold. The operator's interactions produce lower-quality responses because Echo is a deterministic echo, not a reasoning model.

**Procedure.**

PROTOCOL 5.1: Budget exhaustion response.

1. Confirm the exhaustion: check the status JSON for `quota_remaining` and verify it is at or below the critical threshold.
2. Verify the quota ledger: read `quota.json` under `AEGIS_DATA_DIR` and confirm the remaining quota.
3. Check for quota drift: compare the ledger's recorded consumption against the model provider's usage report. If the discrepancy is greater than 5 percent, proceed to Runbook 5 (Quota Drift Reconciliation).
4. If the exhaustion is legitimate (the operator consumed the monthly budget), choose one of three options: wait for the next monthly reset (the quota resets automatically at the start of the next period); increase the monthly allowance (if the operator is authorized to do so) by updating `quota.json`; or switch to a cheaper model that costs fewer tokens per completion.
5. If the exhaustion is caused by a runaway session, proceed to Runbook 4 (Runaway Session Detection) to identify and stop the runaway.
6. If the exhaustion is caused by quota drift (the ledger reports less remaining than the actual usage), proceed to Runbook 5.
7. Document the exhaustion event, the cause, and the resolution in the audit trail.
8. Verify the system is operating correctly after resolution: the agent is either on Echo (zero cost) or on a paid model with a positive remaining quota.

**Verification.** After the runbook is complete, verify:

- The quota ledger reflects the correct remaining quota.
- The agent is operating in the expected mode (Echo or paid model).
- The operator can see the remaining quota on the operator page.
- The audit trail records the exhaustion event and its resolution.

## Runbook 2: Model Provider Outage

**Trigger.** The model provider outage runbook is triggered when the HTTP adapter reports that the model provider is unreachable. The adapter falls back to Echo, and the operator sees an "Echo-limited" or "Engine offline" banner.

**Symptoms.** The agent produces echo responses instead of reasoning responses. The status JSON reports `http_token_cost: 0` (Echo was used) even though the operator expected a paid model. The operator page shows the "Engine offline" banner when the local `/health` probe fails.

**Procedure.**

PROTOCOL 5.2: Model provider outage response.

1. Confirm the outage: check the status JSON for the adapter state and verify the provider is unreachable.
2. Check the provider's status page or API for known outages.
3. If the provider has a known outage, wait for the provider to recover and monitor the adapter's reconnection.
4. If the provider does not have a known outage, check the local network connectivity and the adapter configuration.
5. Verify the API key is valid and not expired.
6. If the API key is invalid, update the key in the environment or the data directory.
7. If the network is the issue, resolve the network connectivity and verify the adapter reconnects.
8. While the outage is active, the agent operates on Echo (zero-cost, deterministic). The operator can continue to use the agent in degraded mode.
9. When the provider recovers, verify the adapter reconnects automatically and the agent resumes paid completions.
10. Document the outage event, its duration, and its resolution in the audit trail.

**Verification.** After the runbook is complete, verify:

- The HTTP adapter is reconnecting to the model provider.
- The `http_token_cost` in the status JSON is non-zero (paid completions are being sent).
- The operator page no longer shows the "Engine offline" or "Echo-limited" banner (unless the quota is also exhausted).
- The audit trail records the outage event and its resolution.

## Runbook 3: Approval Queue Overflow

**Trigger.** The approval queue overflow runbook is triggered when the number of pending approvals exceeds the operator's capacity to review them. In the aegis-agent project, this is triggered when the operator has more pending proposed actions than they can review in a reasonable time.

**Symptoms.** The operator page shows a long list of pending proposed actions. The operator feels overwhelmed by the volume of approvals. The time between proposal and approval increases, reducing the system's throughput.

**Procedure.**

PROTOCOL 5.3: Approval queue overflow response.

1. Assess the queue: count the pending proposed actions and estimate the review time.
2. If the queue is manageable (fewer than 10 pending), review and approve or reject each action.
3. If the queue is too long (more than 10 pending), prioritize by action type: approve or reject high-priority actions first (actions that block other work); batch-approve similar actions (e.g., multiple file reads from the same project); and reject stale actions (actions proposed more than 1 hour ago that are no longer relevant).

4. If the queue is chronically too long, consider reducing the agent's autonomy (require approval for fewer action types), increasing the operator's approval capacity (add a second operator), or implementing auto-approval for low-risk actions (e.g., read-only tool calls).
5. Document the overflow event, its cause, and the resolution in the audit trail.

**Verification.** After the runbook is complete, verify:

- The approval queue is reduced to a manageable level.
- The operator can review each pending action without time pressure.
- The system's throughput has returned to normal.
- The audit trail records the overflow event and its resolution.

## Runbook 4: Runaway Session Detection

**Trigger.** The runaway session detection runbook is triggered when a single session consumes disproportionate tokens. The trigger can be a threshold on the per-session token cost (e.g., more than 20 percent of the monthly budget in a single session) or a threshold on the retry count (e.g., more than 50 retries in a single session).

**Symptoms.** The status JSON reports a high `http_token_cost` for a single session. The quota ledger's remaining quota drops rapidly. The operator notices that a single interaction is taking much longer than expected. The agent's responses are repetitive (retrying the same tool call).

**Procedure.**

PROTOCOL 5.4: Runaway session detection and response.

1. Detect the runaway: monitor the per-session token cost and the retry count. When either exceeds the threshold, trigger the runbook.
2. Identify the session: find the session ID that is consuming disproportionate tokens.
3. Identify the cause: examine the session's conversation history to find the failing tool call or the feedback loop.
4. Stop the session: terminate the session or pause it to prevent further token consumption.
5. If the cause is a failing tool call, fix the tool or disable it. The aegis-agent `complete_safe` guard can detect repeated failures and refuse to continue.
6. If the cause is a feedback loop (the agent retries the same action), implement a retry limit or a circuit breaker for the specific tool.
7. If the cause is a context window overflow (the context is too large), implement context truncation or summarization.
8. Reset the quota ledger if the runaway consumed a significant portion of the budget: deduct the runaway's cost from the ledger and mark it as a documented event.
9. Document the runaway event, its cause, its cost, and its resolution in the audit trail.
10. Implement a preventive control: add a per-session token cap or a retry limit to prevent the same runaway from recurring.

**Verification.** After the runbook is complete, verify:

- The runaway session is stopped.
- The quota ledger reflects the corrected remaining quota.
- The preventive control (per-session cap or retry limit) is in place.
- The audit trail records the runaway event, its cost, and its resolution.

## Runbook 5: Quota Drift Reconciliation

**Trigger.** The quota drift reconciliation runbook is triggered when the quota ledger's recorded consumption diverges from the model provider's actual usage by more than 5 percent.

**Symptoms.** The quota ledger reports a remaining quota that does not match the provider's usage dashboard. The operator notices that the ledger's remaining quota is higher or lower than expected based on the observed usage.

**Procedure.**

PROTOCOL 5.5: Quota drift reconciliation.

1. Download the provider's usage report for the current period.
2. Compare the provider's total token consumption against the quota ledger's recorded consumption.
3. Calculate the discrepancy: `drift = abs(provider_reported - ledger_recorded)`.
4. If the drift is less than 5 percent, no action is needed (minor drift is expected due to timing differences).
5. If the drift is greater than 5 percent, investigate the cause by checking for missed ledger updates (completions sent without updating the ledger due to a crash), counting errors (the token counting logic may count prompt tokens but not completion tokens), or provider billing differences (the provider's counting method may differ from the agent's for tool calls).
6. Correct the ledger: update `quota.json` to match the provider's reported usage.
7. Document the drift event, its cause, and the correction in the audit trail.
8. Implement a preventive control: add a reconciliation check at the start of each period to detect drift early.

**Verification.** After the runbook is complete, verify:

- The quota ledger matches the provider's usage report within 5 percent.
- The reconciliation check is scheduled for the next period.
- The audit trail records the drift event and its correction.

## Runbook 6: Entitlement Expiry

**Trigger.** The entitlement expiry runbook is triggered when the entitlement file's expiry date passes or is approaching.

**Symptoms.** The operator page shows the "Echo-limited" indicator with the reason "expired" or "missing_file". The agent operates in Echo-limited mode because the entitlement file is no longer valid.

**Procedure.**

PROTOCOL 5.6: Entitlement expiry response.

1. Check the entitlement file: read `entitlement.json` under `AEGIS_DATA_DIR` and check the expiry date.
2. If the entitlement is expired, renew it by using the `scripts/issue_entitlement.py` script to write a new signed entitlement file, then verify the new entitlement file is valid and tenant-bound.
3. If the entitlement is missing, restore it from backup or issue a new one.
4. If the entitlement is mutated (the file was modified outside the issuer), reissue it from the authorized source.
5. If the entitlement is bound to another tenant, issue a new entitlement for the current tenant.
6. Verify the operator page shows the correct tier and expiry after renewal.
7. Document the expiry event, the renewal, and the new expiry date in the audit trail.
8. Set a reminder for the next expiry date to renew proactively.

**Verification.** After the runbook is complete, verify:

- The entitlement file is valid, not expired, and tenant-bound.
- The operator page shows the correct tier and expiry.
- The agent is operating in the expected mode (not Echo-limited due to entitlement).
- The audit trail records the expiry event and the renewal.

## Scaling Controls for Production Agents

Scaling is the practice of adjusting the system's capacity to match its load. For traditional applications, scaling is horizontal (add more containers) or vertical (add more CPU or memory). For agents, scaling is more complex because the dominant constraints are not CPU or memory but token consumption, approval throughput, and state locality.

### Scaling Dimension 1: Token Throughput

Token throughput is the rate at which the agent consumes tokens. Scaling token throughput means increasing the rate at which completions can be processed without exceeding the budget or the provider's rate limit. The control mechanisms are:

- **Model selection**: use a smaller model for simple tasks to reduce the per-completion token cost.
- **Context management**: truncate or summarize the context to reduce the input token count per completion.
- **Batching**: batch multiple completions into a single request where the provider supports it.
- **Caching**: cache completions for identical prompts to avoid recomputing.

**Why this exists.** Token throughput scaling exists because the agent's token consumption grows with usage, and the budget and the provider's rate limit are fixed. A system that does not scale its token throughput will either exceed the budget or hit the rate limit as usage grows.

**How it is executed.** The aegis-agent project scales token throughput through the Echo provider (zero tokens, unlimited throughput) and the quota ledger (bounded tokens, limited throughput). The Echo provider has no rate limit and no cost, so it scales to any throughput. The HTTP adapter is limited by the provider's rate limit and the quota. When the quota is exhausted, the agent falls back to Echo, which is the ultimate scaling control: unlimited throughput at zero cost.

### Scaling Dimension 2: Approval Throughput

Approval throughput is the rate at which the operator can approve actions. Scaling approval throughput means increasing the rate at which actions can be approved without overwhelming the operator. The control mechanisms are:

- **Auto-approval for low-risk actions**: automatically approve read-only tool calls or actions within a defined safe set.
- **Batch approval**: approve multiple similar actions in a single operation.
- **Multiple operators**: add a second operator to share the approval load.
- **Delegation**: delegate approval authority to a trusted deputy for specific action types.

**Why this exists.** Approval throughput scaling exists because the human approval gate is the bottleneck in any production agent system. A single operator with a five-second approval cycle has a maximum throughput of 12 actions per minute. No amount of horizontal scaling can increase this throughput; only changes to the approval process can.

**How it is executed.** The aegis-agent project uses the human approval gate as the throughput limiter. Every action requires approval, so the operator's approval rate is the maximum throughput. The aegis-agent project does not implement auto-approval or batch approval; each action is approved individually. This is the most conservative approach and is appropriate for a local-first single-operator system. A cloud-hosted multi-tenant system would need auto-approval or delegation to scale beyond a single operator's capacity.

### Scaling Dimension 3: State Locality

State locality scaling is the practice of keeping the agent's state close to the computation that uses it. In a local-first deployment, state locality is perfect: the state is on the same machine as the agent. In a cloud deployment, state locality depends on the database's location and the network latency between the agent and the database.

**Why this exists.** State locality scaling exists because the agent's state -- the session history, the tenant profile, the action receipts -- is accessed on every interaction, and the access latency affects the agent's responsiveness. A state that is local (filesystem) has sub-millisecond latency; a state that is in a cloud database has 1-10 millisecond latency; a state that is in a remote region has 50-100 millisecond latency. The difference is perceptible to the operator and affects the agent's usability.

**How it is executed.** The aegis-agent project has perfect state locality: the state is under `$HOME/.aegis` on the local filesystem, and the agent accesses it directly. A cloud deployment must use a database with low latency (e.g., a managed database in the same region as the agent) and cache frequently accessed state in memory to reduce the database round-trips.

### Scaling Dimension 4: Concurrent Sessions

Concurrent session scaling is the practice of managing multiple simultaneous agent sessions. In a local-first deployment, concurrency is limited to one session (the single-instance lock). In a cloud deployment, concurrency is limited by the system's resources and the database's connection pool.

**Why this exists.** Concurrent session scaling exists because each session consumes resources: memory for the context window, storage for the session state, and attention from the approval gate. A system that allows unlimited concurrent sessions can exhaust its resources, degrade its performance, and overwhelm the approval gate.

**How it is executed.** The aegis-agent project limits concurrency to one session through its single-instance lock. The lock prevents two agent sessions from running on the same port simultaneously. A cloud deployment must implement a session manager that tracks active sessions, enforces a per-tenant concurrency limit, and queues or refuses excess sessions.

### Scaling Dimension 5: Cost Scaling

Cost scaling is the practice of managing the system's cost as usage grows. In a local-first deployment with Echo, cost scaling is trivial: the cost is zero regardless of usage. In a cloud deployment with a paid model, cost scaling requires the quota system to bound the cost per tenant and per session.

**Why this exists.** Cost scaling exists because the cost of a cloud deployment grows with usage, and without a bound, the cost can exceed the operator's budget. The quota system is the cost scaling control: it bounds the per-tenant monthly cost, the per-session cost, and the per-completion cost.

**How it is executed.** The aegis-agent project implements cost scaling through the quota ledger. The ledger bounds the monthly token cost; when the remaining quota reaches zero, the agent falls back to Echo (zero cost). This means the cost scaling is bounded: the maximum monthly cost is the quota amount, regardless of usage. A cloud deployment must implement the same bounding through per-tenant quotas and per-session caps.

## Scaling Decision Table

| Scaling dimension | Local-first control | Cloud control | aegis-agent reference |
|---|---|---|---|
| Token throughput | Echo (unlimited, zero cost) | Model selection, caching, batching | Echo default, quota ledger |
| Approval throughput | Human gate (12/min max) | Auto-approval, delegation | Human gate, no auto-approval |
| State locality | Local filesystem (sub-ms) | Same-region database | `$HOME/.aegis` filesystem |
| Concurrent sessions | Single-instance lock (1) | Session manager, per-tenant limit | Single-instance lock on port 8741 |
| Cost scaling | Zero (Echo) | Per-tenant quota, per-session cap | Quota ledger, Echo fallback |

## Scaling Readiness Checklist

- [ ] The token throughput scaling strategy is documented and tested.
- [ ] The approval throughput bottleneck is documented and mitigated.
- [ ] The state locality is appropriate for the deployment topology.
- [ ] The concurrent session limit is enforced and tested.
- [ ] The cost scaling is bounded by the quota system.
- [ ] The scaling decision table is completed for each dimension.
- [ ] The scaling controls are tested under load.
- [ ] The runbooks for scaling-related events (budget exhaustion, approval overflow) are documented.
- [ ] The operator can observe the system's scaling state (remaining quota, pending approvals, active sessions).
- [ ] The scaling strategy is reviewed and adjusted based on observed usage.

KEY: Chapter summary -- the six runbooks (budget exhaustion, model provider outage, approval queue overflow, runaway session detection, quota drift reconciliation, entitlement expiry) and the five scaling dimensions (token throughput, approval throughput, state locality, concurrent sessions, cost scaling) together define the operational readiness of a production agent system, and the human approval gate is the throughput bottleneck that no amount of horizontal scaling can bypass.


# Mapping to aegis-agent Deployment Patterns {{#ch-aegis-mapping}}

OBJECTIVES: Map the abstract deployment and cost control patterns to the concrete implementation in the aegis-agent repository. || Identify which patterns are implemented, which are partially implemented, and which are gaps. || Provide a reference table that links each pattern to its implementation location. || Describe the deployment topology, cost model, quota system, and scaling controls as implemented in aegis-agent.

## Why Mapping to a Reference Implementation Matters

Abstract patterns are necessary but insufficient. A pattern that is described in prose but not implemented in code is a specification that may or may not be feasible. A pattern that is implemented in code is a proof that the pattern is realizable, and the implementation provides a concrete reference for other engineers to follow. The aegis-agent repository (https://github.com/aminazimi42-coder/aegis-agent) is a public, living reference implementation of the local-first deployment pattern, the zero-cost default model, the quota ledger, the entitlement system, and the human approval gate. Mapping the abstract patterns in this document to the concrete implementation in aegis-agent grounds the patterns in reality and gives the reader a working system to study.

### How it is executed

This chapter maps each pattern from the preceding chapters to its implementation in aegis-agent. For each pattern, the chapter identifies the implementation location (file or module), the implementation mechanism, the verification method, and any gaps between the pattern and the implementation. The mapping is organized by chapter: topology (Chapter 1), cost drivers (Chapter 2), quotas (Chapter 3), local-first vs cloud (Chapter 4), and runbooks and scaling (Chapter 5).

## Topology Mapping (Chapter 1)

The aegis-agent project implements the local-first single-operator topology (Topology 1 from Chapter 1). The following table maps the topology properties to the aegis-agent implementation:

| Topology property | Pattern (Chapter 1) | aegis-agent implementation | Verification |
|---|---|---|---|
| Bind address | 127.0.0.1 (loopback) | FastAPI server on 127.0.0.1:8741 | Check `start_operator.sh` |
| Data location | Home directory subfolder | `$HOME/.aegis` via `AEGIS_DATA_DIR` | Check env var export |
| Default model | Echo (zero tokens) | `EchoProvider` class | Check default provider config |
| Network calls | None by default | No HTTP adapter unless configured | Check for env-gated adapter |
| Credential storage | Local env or data dir | Env vars, not in git tree | Check `.gitignore` and env |
| State durability | Local filesystem | Files under `AEGIS_DATA_DIR` | Check file persistence |
| Cost ceiling | Zero by default | Echo costs zero tokens | Check `http_token_cost: 0` |

The aegis-agent project also implements a cloud-hosted demo on Render, but the demo is explicitly a demonstration, not the product. The demo is hosted at `https://aegis-agent-haka.onrender.com` with an instance class of `0.5c-512mb` (a paid plan). The demo uses Echo as the default provider; no cloud LLM is wired unless the operator sets an HTTP adapter. The demo rejects raw GitHub PAT ingestion on the public endpoint. This means the cloud demo is a visibility tool, not a production deployment -- the production deployment is the local-first operator running on the operator's machine.

### Topology Diagram in aegis-agent

The following diagram shows the aegis-agent topology as implemented:

~~~diagram
type: flow
id: fig-aegis-topology-1
caption: aegis-agent topology part 1 -- operators and model providers
node operator: Operator | actor
node start: start_operator.sh | process
node engine: FastAPI Engine | process
node echo: EchoProvider | process
node http: HTTP Adapter | process
node ollama: Ollama Adapter | process
edge operator -> start: run script
edge start -> engine: bind 127.0.0.1:8741
edge engine -> echo: default
edge engine -> http: optional
edge engine -> ollama: optional
edge echo -> engine: zero-cost response
edge http -> engine: paid response
edge ollama -> engine: local response
~~~

~~~diagram
type: flow
id: fig-aegis-topology-2
caption: aegis-agent topology part 2 -- engine and local state stores
node engine: FastAPI Engine | process
node state: AEGIS_DATA_DIR | store
node quota: Quota Ledger | store
node entitlement: Entitlement File | store
edge engine -> state: read and write
edge engine -> quota: check and decrement
edge engine -> entitlement: check tier
~~~

The diagram shows the three model providers (Echo, HTTP, Ollama) and the two state stores (quota ledger, entitlement file) that together define the aegis-agent deployment topology. The operator starts the engine through `start_operator.sh`, which binds to 127.0.0.1:8741 and exports `AEGIS_DATA_DIR`. The engine uses Echo by default, falls back to Echo when the HTTP or Ollama adapter is unreachable, and checks the quota and entitlement before each interaction.

## Cost Driver Mapping (Chapter 2)

The aegis-agent project implements controls for several of the six cost drivers defined in Chapter 2. The following table maps each cost driver to the aegis-agent implementation:

| Cost driver | Pattern (Chapter 2) | aegis-agent implementation | Gap |
|---|---|---|---|
| Token consumption | Budget enforcement, `http_token_cost` | `http_token_cost` in status JSON, quota ledger | No per-session cap |
| Context window growth | Summarization, truncation | `complete_safe` output check | No summarization |
| Tool call overhead | Output truncation, call batching | Path-caged tool writes | No truncation by size |
| Retry amplification | Retry limit, circuit breaker | `complete_safe` failure detection | No explicit retry limit |
| Model selection | Tiered model usage, fallback | Echo default, HTTP adapter, Ollama | No dynamic routing |
| Idle costs | Right-sizing, auto-scaling | Local-first zero idle cost | N/A (no cloud cost) |

The table shows that aegis-agent implements the core controls (Echo default, quota ledger, `http_token_cost` reporting, `complete_safe` guard) but does not implement some advanced controls (per-session cap, context summarization, dynamic model routing). These gaps are documented and represent opportunities for future development.

### Cost Reporting in aegis-agent

The aegis-agent project reports cost through the status JSON, which includes:

- `http_token_cost`: an integer representing the token cost of the last completion. This is 0 on Echo and a positive integer when the HTTP adapter is active.
- `duration_ms`: the duration of the local process window, which indirectly reflects the computation cost.
- `quota_remaining`: the remaining quota in the monthly ledger, which reflects the budget state.

These fields make the cost observable to the operator on every interaction, which is the first step in cost control. The operator can see when the cost is accumulating and take action (reduce usage, switch to Echo, investigate a runaway) before the budget is exhausted.

## Quota Mapping (Chapter 3)

The aegis-agent project implements a local quota ledger that tracks a monthly token allowance. The following table maps the quota properties to the aegis-agent implementation:

| Quota property | Pattern (Chapter 3) | aegis-agent implementation | Verification |
|---|---|---|---|
| Storage | Local file under data dir | `quota.json` under `AEGIS_DATA_DIR` | Check file exists |
| Unit | Tokens (integer) | Integer token count | Check ledger format |
| Period | Monthly | Monthly reset | Check reset logic |
| Enforcement | Before completion | Pre-send check | Check guard before adapter |
| Exhaustion behavior | Degrade to Echo | Stay on Echo when quota is zero | Check fallback |
| Visibility | Status JSON reports remaining | `quota_remaining` in status | Check status JSON |
| Reset | Monthly reset | Automatic at period start | Check reset mechanism |

The quota ledger is the primary cost control in aegis-agent. When the remaining quota reaches zero, the agent stays on Echo, which costs zero tokens. This means the agent cannot exceed the monthly budget -- the quota is a hard cap, not a soft limit. The operator sees the remaining quota on the operator page and can plan their usage accordingly.

### Quota Ledger Example

The quota ledger at `$HOME/.aegis/quota.json` tracks a monthly allowance. The following example shows the ledger structure:

~~~text
{
  "monthly_allowance": 1000000,
  "period_start": "2026-11-01",
  "consumed": 450000,
  "remaining": 550000
}
~~~

The ledger shows a monthly allowance of 1,000,000 tokens, a period starting on 2026-11-01, 450,000 tokens consumed, and 550,000 remaining. When `remaining` reaches zero, the agent stays on Echo for the rest of the period. At the start of the next period, `consumed` resets to zero and `remaining` resets to `monthly_allowance`.

## Entitlement System Mapping

The aegis-agent project implements a local entitlement system that controls the agent's active tier. The entitlement file is a signed local file under `AEGIS_DATA_DIR` that specifies the tier and expiry. A missing, expired, mutated, or tenant-mismatched file keeps the agent in Echo-limited mode. The `scripts/issue_entitlement.py` script writes a signed `entitlement.json` under `AEGIS_DATA_DIR`; the default remains Echo-limited when the file is missing.

The entitlement system has specific properties that map to the deployment posture:

| Entitlement property | Pattern | aegis-agent implementation | Verification |
|---|---|---|---|
| File location | Under data directory | `$HOME/.aegis/entitlement.json` | Check file exists |
| Signing | Signed local file | `issue_entitlement.py` script | Check signature |
| Tenant binding | Bound to current tenant | Tenant ID in file | Check tenant match |
| Expiry | Expiry date in file | Expiry field | Check not expired |
| Mutation detection | Detect tampering | Hash check on file | Check hash |
| Missing behavior | Echo-limited | Degrade to Echo | Check fallback |
| Remote check | Optional, labeled | `AEGIS_LICENSE_STATUS_URL` | Check env var |
| Remote cannot unlock | Remote cannot override local | Remote confirms only | Check remote logic |

The entitlement system is the access control layer for the deployment. It determines whether the agent operates in the full tier (with the configured model) or the Echo-limited tier (zero-cost, reduced capability). The remote license status check (`AEGIS_LICENSE_STATUS_URL`) is a labeled GET that defaults to off; when unset, the local file is the only source. When set, the remote host can only confirm or report unreachable -- it never unlocks a tier when the local file is missing, expired, mutated, or bound to another tenant. No payments live in core.

## Local-First vs Cloud Mapping (Chapter 4)

The aegis-agent project is positioned at the "local-first with optional cloud model" point on the spectrum defined in Chapter 4. The following table maps the five dimensions to the aegis-agent implementation:

| Dimension | Pattern (Chapter 4) | aegis-agent implementation | Verification |
|---|---|---|---|
| Data residency | State local, no cloud | `$HOME/.aegis`, no external storage | Check data dir |
| Trust boundary | Local machine only | Loopback bind, path caging, `SecurityPolicy` | Check bind address |
| Cost predictability | Zero or quota-bounded | Echo (zero) or quota (bounded) | Check quota ledger |
| Offline capability | Full offline with Echo | Echo needs no network | Disconnect and test |
| Operational complexity | Minimal (one script) | `start_operator.sh` sole start path | Check for second launcher |

The aegis-agent project also includes a cloud demo on Render, but the demo is explicitly a demonstration. The demo host is `https://aegis-agent-haka.onrender.com` with health 200 observed 2026-09-15; the dashboard instance class is `0.5c-512mb` (paid), not the old free plan. It is a demo, not the product; local data stays under `$HOME/.aegis`, not on the Render disk. The public demo rejects raw GitHub PAT ingest on the `/api/v1/twin/observe/github` endpoint; the operator twin is the local page at `127.0.0.1:8741`.

## Runbook and Scaling Mapping (Chapter 5)

The aegis-agent project implements several of the runbooks and scaling controls defined in Chapter 5. The following table maps the runbooks and scaling dimensions to the aegis-agent implementation:

| Runbook or scaling dimension | Pattern (Chapter 5) | aegis-agent implementation | Gap |
|---|---|---|---|
| Budget exhaustion | Degrade to Echo | Quota ledger + Echo fallback | No alerting |
| Model provider outage | Fallback to Echo | HTTP adapter fallback | No circuit breaker |
| Approval queue overflow | Prioritize, batch, auto-approve | Human gate, no auto-approval | No batch approval |
| Runaway session detection | Per-session cap, retry limit | `complete_safe` detection | No per-session cap |
| Quota drift reconciliation | Periodic reconciliation | Not implemented (Echo only) | Full gap |
| Entitlement expiry | Renew via script | `issue_entitlement.py` | No auto-renewal |
| Token throughput scaling | Echo unlimited | Echo default | No dynamic routing |
| Approval throughput scaling | Auto-approval, delegation | Human gate only | No delegation |
| State locality scaling | Local filesystem | `$HOME/.aegis` | Perfect |
| Concurrent session scaling | Single-instance lock | Lock on port 8741 | No multi-session |
| Cost scaling | Quota bounded | Quota ledger | Implemented |

The table shows that aegis-agent implements the core runbooks (budget exhaustion, model provider outage, entitlement expiry) and the core scaling controls (state locality, concurrent sessions, cost scaling) but does not implement the advanced runbooks (quota drift reconciliation) or the advanced scaling controls (auto-approval, dynamic model routing). These gaps are appropriate for a local-first single-operator system where the operator's vigilance substitutes for automated controls.

## aegis-agent Deployment Evidence

The aegis-agent project provides specific evidence of its deployment patterns through documented trials and smoke tests. The following examples are drawn from the aegis-agent documentation:

EXAMPLE: 2026-09-13 hermesdev laptop smoke. `start_operator.sh` with `AEGIS_DATA_DIR=$HOME/.aegis` on port 8741; session `twin-d6587b37304f`; Echo-limited `missing_file`; six distinct proposes; Approve Alina `act-ba2c8b6e1d3f` stayed on the Approved strip; signed export `$HOME/.aegis/export/local_20260913T122824Z.md` sha256 `51c0e5085d82`; Reveal in Finder showed that file. This trial demonstrates the local-first topology, the Echo-limited entitlement state, the human approval gate, the signed export, and the local state directory -- all in a single session.

EXAMPLE: 2026-09-13 amin Mac installer-path trial. On 2026-09-13 the amin Mac account copied unsigned `dist/AegisOperator-mac` from Shared after `chmod a+rX`, ran `Install.command --replace`, then created a local `python3.11` venv and `pip install -e .` because `Install.command` does not create `.venv`. `start_operator.sh` bound `AEGIS_DATA_DIR=/Users/amin/.aegis` on `127.0.0.1:8741` and did not open Safari. Session `twin-1ca1a06ea177` prefills Sara Novak / Operator / Europe/Berlin from that account data dir. Approved Alina `act-7142b446680f` and Bita `act-c1c6e615c0bc` persisted from 2026-09-11. `POST /api/v1/twin/brief/signed-export` returned 200 and wrote `/Users/amin/.aegis/export/local_20260912T224141Z.md` sha256 `5007b9cd47d9`; Reveal in Finder opened that file next to the 2026-09-11 exports. Entitlement stayed Echo-limited (`missing_file`). This trial demonstrates the single-binary portable deployment, the Layer-3 installer, the local state directory on a second machine, and the signed export with SHA-256 verification.

## aegis-agent Gap Analysis

The following gaps are identified in the aegis-agent implementation relative to the patterns in this document:

| Gap | Pattern | Impact | Priority |
|---|---|---|---|
| No per-session token cap | Cost driver: retry amplification | A runaway session can consume the monthly budget | Medium |
| No context summarization | Cost driver: context growth | Long sessions accumulate large contexts | Low (Echo has no context) |
| No circuit breaker | Runbook: provider outage | Repeated failures may not be detected | Low (Echo fallback) |
| No quota drift reconciliation | Runbook: quota drift | Ledger may diverge from provider | Low (Echo only) |
| No auto-approval | Scaling: approval throughput | Single operator is the bottleneck | By design |
| No multi-session support | Scaling: concurrent sessions | Single session only | By design |
| No dynamic model routing | Cost driver: model selection | All tasks use the same model | Low |
| No remote alerting | Runbook: budget exhaustion | Operator must check manually | Low |

The gaps marked "By design" are intentional limitations of the local-first single-operator architecture. The gaps marked "Low" are acceptable for the current use case (Echo default, single operator) but would need to be addressed if the system were deployed in a cloud-hosted multi-tenant configuration.

## aegis-agent Reference Table

The following table provides a quick reference for locating each pattern's implementation in the aegis-agent repository:

| Pattern | File or module | Mechanism |
|---|---|---|
| Local-first topology | `scripts/start_operator.sh` | Bind to 127.0.0.1:8741, export `AEGIS_DATA_DIR` |
| Echo provider (zero cost) | `app/` or `core/` | `EchoProvider` class, default provider |
| HTTP adapter (optional cloud) | `app/` or `core/` | Env-gated, falls back to Echo |
| Ollama adapter (local model) | `app/` or `core/` | `AGENT_LLM_BACKEND=ollama` |
| Quota ledger | `AEGIS_DATA_DIR/quota.json` | Monthly allowance, Echo when zero |
| Entitlement file | `AEGIS_DATA_DIR/entitlement.json` | Signed, tenant-bound, expiry-checked |
| Entitlement issuer | `scripts/issue_entitlement.py` | Writes signed entitlement file |
| Human approval gate | `core/twin_actions.py` | Six specialists propose only |
| Hash-bound approval | Approval logic | Bind to SHA-256 of action payload |
| Path caging | `complete_safe` guard | Reject writes outside `AEGIS_DATA_DIR` |
| Secret redaction | `redact_secrets` function | Remove bearer tokens, PEM blocks |
| Signed export | `/api/v1/twin/brief/signed-export` | Returns path + sha256 |
| Token cost reporting | Status JSON | `http_token_cost` integer, 0 on Echo |
| Security policy | `SecurityPolicy` class | Guards on every action |
| Single-instance lock | Port binding | Lock on 127.0.0.1:8741 |
| Quit engine | `/api/v1/twin/quit` | SIGTERM to process on 8741 |
| Pack script | `scripts/pack_local_operator.sh` | Builds `dist/aegis-local-operator/` |
| Installer script | `scripts/build_mac_installer.sh` | Builds `dist/AegisOperator-mac` |
| Codesign script | `scripts/codesign_operator.sh` | Developer ID signing + notary |
| CI workflow | `.github/workflows/ci.yml` | ruff check + pytest on 3.11 |
| Render deployment | `render.yaml` | Cloud demo configuration |
| Dockerfile | `Dockerfile` | Container build |

KEY: Chapter summary -- the aegis-agent repository implements the local-first topology, the zero-cost Echo default, the quota ledger, the entitlement system, the human approval gate, the path caging, the signed export, and the token cost reporting, with documented gaps in per-session caps, context summarization, circuit breakers, and quota drift reconciliation that are appropriate for a local-first single-operator system and would need to be addressed for a cloud-hosted multi-tenant deployment.

# Checklists and Protocols {{#ch-checklists}}

OBJECTIVES: Consolidate the checklists, decision tables, and protocols from every chapter into a single operational reference. || Provide a pre-deployment review checklist that covers all five deployment properties. || Provide a post-deployment verification protocol. || Provide a cost audit protocol and a scaling review protocol.

## Purpose of This Chapter

This chapter is the operational reference: it collects every checklist, decision table, and protocol from the preceding chapters into a single location that can be used as a pre-deployment review, a post-deployment verification, and an ongoing operational audit. The chapter does not introduce new content; it consolidates and cross-references the content from Chapters 1 through 6.

### How it is executed

This chapter provides five consolidated checklists, three consolidated protocols, and a master decision table. Each item in a checklist references the chapter where the underlying pattern is defined. The protocols are numbered consecutively from 7.1 to 7.3 to continue the numbering from the preceding chapters.

## Consolidated Pre-Deployment Checklist

The pre-deployment checklist is the comprehensive review that must be completed before a production agent system is deployed. It covers all five deployment properties (topology fit, cost predictability, quota enforcement, scaling honesty, operational readiness) and maps each item to the chapter where the pattern is defined.

### Topology Fit (Chapter 1)

- [ ] The deployment topology is selected based on the topology decision matrix.
- [ ] The topology constraints (data residency, operator count, reachability, cost, model size, air-gap, operator skill, latency, tenancy, scaling) are enumerated and scored as hard or soft.
- [ ] The topology-specific operational properties are verified (bind address, data location, default model, network calls, credential storage, state durability, cost ceiling).
- [ ] The topology-specific failure modes are documented and mitigated.
- [ ] The topology decision is recorded and the eliminated alternatives are noted.

### Cost Predictability (Chapter 2)

- [ ] The default model provider costs zero tokens (Echo or equivalent).
- [ ] The six cost drivers (token consumption, context window growth, tool call overhead, retry amplification, model selection, idle costs) are enumerated and their mitigations are implemented.
- [ ] The cost estimation framework is used to project the monthly cost.
- [ ] The token cost of each completion is reported in the status JSON.
- [ ] A per-session token cap prevents any single session from exceeding a defined cost.
- [ ] Retry limits prevent retry amplification from consuming the budget.
- [ ] Tool outputs are truncated before being added to the context.
- [ ] The cost model is documented and the cost drivers are enumerated.
- [ ] The cost reporting protocol is implemented and the operator can see the remaining budget.

### Quota Enforcement (Chapter 3)

- [ ] A token quota is enforced before every completion request (not after).
- [ ] The quota store is durable and survives process restart.
- [ ] The quota store is local (no network dependency for quota checks).
- [ ] When the quota is exhausted, the agent degrades gracefully (to Echo or a smaller model).
- [ ] The remaining quota is visible to the operator on every interaction.
- [ ] A rate limit prevents the agent from exceeding the model provider's rate limit.
- [ ] A tool call quota prevents runaway tool usage.
- [ ] A concurrency limit prevents resource exhaustion.
- [ ] The quota values are documented with their rationale.
- [ ] The quota ledger is reconciled against the provider's usage report periodically.
- [ ] The exhaustion behavior is tested by simulating quota exhaustion.

### Scaling Honesty (Chapter 5)

- [ ] The token throughput scaling strategy is documented and tested.
- [ ] The approval throughput bottleneck is documented and mitigated.
- [ ] The state locality is appropriate for the deployment topology.
- [ ] The concurrent session limit is enforced and tested.
- [ ] The cost scaling is bounded by the quota system.
- [ ] The scaling decision table is completed for each dimension.
- [ ] The scaling controls are tested under load.
- [ ] The operator can observe the system's scaling state (remaining quota, pending approvals, active sessions).

### Operational Readiness (Chapter 5)

- [ ] The budget exhaustion runbook is documented and tested.
- [ ] The model provider outage runbook is documented and tested.
- [ ] The approval queue overflow runbook is documented and tested.
- [ ] The runaway session detection runbook is documented and tested.
- [ ] The quota drift reconciliation runbook is documented and tested.
- [ ] The entitlement expiry runbook is documented and tested.
- [ ] The runbooks are accessible to the operator during operations.
- [ ] The runbooks are tested by simulating each event.

## Consolidated Post-Deployment Verification Protocol

PROTOCOL 7.1: Post-deployment verification for a production agent system.

1. Verify the topology: check the bind address, data directory, default model, and network calls against the topology-specific properties table (Chapter 1).
2. Verify the cost model: check that the default provider costs zero tokens, that the quota ledger is active, and that the `http_token_cost` field is present in the status JSON (Chapter 2).
3. Verify the quota enforcement: trigger a completion, check that the quota ledger is decremented, and verify that the remaining quota is reported (Chapter 3).
4. Verify the exhaustion behavior: set the quota to zero (or a test value), trigger a completion, and verify that the agent degrades to Echo (Chapter 3).
5. Verify the rate limit: send completions at a rate above the rate limit and verify that the agent delays or refuses excess requests (Chapter 3).
6. Verify the tool call quota: call tools above the quota and verify that the agent refuses excess calls (Chapter 3).
7. Verify the concurrency limit: start a second session and verify that it is refused or queued (Chapter 3).
8. Verify the offline capability: disconnect the network and verify that the agent continues to operate on Echo (Chapter 4).
9. Verify the entitlement: check that the entitlement file is valid, not expired, and tenant-bound (Chapter 6).
10. Verify the runbooks: simulate each runbook event and verify that the procedure resolves it (Chapter 5).
11. Verify the audit trail: check that every action, approval, rejection, and tool call is recorded (Chapter 6).
12. Verify the scaling controls: test under load and verify that the scaling limits are enforced (Chapter 5).
13. Document the verification results, including any failures and their resolutions.
14. Sign off on the deployment: the system is verified and ready for production use.

## Consolidated Cost Audit Protocol

PROTOCOL 7.2: Cost audit for a production agent system.

1. Download the model provider's usage report for the audit period.
2. Compare the provider's total token consumption against the quota ledger's recorded consumption.
3. Calculate the discrepancy: `drift = abs(provider_reported - ledger_recorded)`.
4. If the drift is greater than 5 percent, investigate the cause (missed ledger updates, counting errors, or provider billing differences).
5. Review the per-session token costs: identify any session that consumed more than 20 percent of the monthly budget.
6. For each high-cost session, examine the conversation history to identify the cost driver (retry amplification, context growth, or tool call overhead).
7. Review the model selection: verify that the default model is Echo (zero cost) and that the paid model is used only when explicitly configured.
8. Review the rate limit: verify that no requests were rejected due to rate limit violations (which would indicate the rate limit is too low).
9. Review the idle cost: verify that the idle cost is within budget (zero for local-first, instance fee for cloud).
10. Generate a cost audit report that includes: total cost, cost by driver, cost by session, drift, and recommendations.
11. Implement any recommendations from the audit (adjust quotas, add retry limits, implement context truncation).
12. Document the audit results and the implemented recommendations.

## Consolidated Scaling Review Protocol

PROTOCOL 7.3: Scaling review for a production agent system.

1. Review the token throughput: measure the peak token consumption rate and compare it to the budget and the provider's rate limit.
2. Review the approval throughput: measure the peak approval rate and compare it to the operator's capacity.
3. Review the state locality: measure the state access latency and verify it is within the deployment's latency SLA.
4. Review the concurrent sessions: measure the peak concurrent session count and verify it is within the concurrency limit.
5. Review the cost scaling: measure the monthly cost trend and verify it is bounded by the quota.
6. If any scaling dimension is approaching its limit, implement the corresponding scaling control (model selection, auto-approval, state caching, session queuing, or quota adjustment).
7. Document the scaling review results, including the peak measurements, the implemented controls, and the recommended quota adjustments.
8. Schedule the next scaling review (monthly for high-traffic systems, quarterly for low-traffic systems).

## Master Decision Table

The following master decision table consolidates the key decisions from all chapters into a single reference. Each row is a decision; the columns show the options, the decision criteria, and the chapter where the decision is defined.

| Decision | Options | Criteria | Chapter |
|---|---|---|---|
| Topology | Local-first, cloud, hybrid, edge, single-binary | Data residency, operator count, cost, offline, model size | 1 |
| Default model | Echo (zero), small local, mid cloud, large cloud, premium | Cost ceiling, capability, offline requirement | 2 |
| Quota type | Token, rate, tool call, concurrency | Resource dimension, enforcement point, exhaustion behavior | 3 |
| Exhaustion behavior | Degrade to Echo, degrade to smaller model, refuse, hard stop | Operator experience, cost impact, complexity | 3 |
| Rate limit strategy | Token bucket, sliding window, fixed window, leaky bucket | Traffic pattern, provider limit, burst tolerance | 3 |
| Deployment approach | Pure local, local + optional cloud, hybrid, cloud + fallback, pure cloud | Data residency, cost, offline, complexity, multi-tenant | 4 |
| Scaling dimension | Token throughput, approval throughput, state locality, concurrent sessions, cost scaling | Usage pattern, operator count, resource capacity | 5 |
| Runbook trigger | Budget exhaustion, provider outage, approval overflow, runaway session, quota drift, entitlement expiry | Operational event, monitoring threshold, manual detection | 5 |

## aegis-agent Quick Reference

The following table provides a quick reference for the aegis-agent deployment and cost control features:

| Feature | aegis-agent implementation | Status |
|---|---|---|
| Local-first topology | `start_operator.sh` binds 127.0.0.1:8741 | Shipped |
| Echo provider (zero cost) | `EchoProvider` default | Shipped |
| Optional HTTP adapter | Env-gated, falls back to Echo | Shipped |
| Optional Ollama adapter | `AGENT_LLM_BACKEND=ollama` | Shipped |
| Quota ledger | `quota.json` under `AEGIS_DATA_DIR` | Shipped |
| Entitlement file | Signed, tenant-bound, expiry-checked | Shipped |
| Entitlement issuer | `scripts/issue_entitlement.py` | Shipped |
| Token cost reporting | `http_token_cost` in status JSON | Shipped |
| Human approval gate | Six specialists propose only | Shipped |
| Hash-bound approval | SHA-256 of action payload | Shipped |
| Path caging | `complete_safe` guard | Shipped |
| Secret redaction | `redact_secrets` function | Shipped |
| Signed export | `/api/v1/twin/brief/signed-export` | Shipped |
| Single-instance lock | Port 8741 binding | Shipped |
| Pack script | `scripts/pack_local_operator.sh` | Shipped |
| Installer script | `scripts/build_mac_installer.sh` | Shipped |
| Codesign script | `scripts/codesign_operator.sh` | Shipped |
| CI workflow | `.github/workflows/ci.yml` | Shipped |
| Cloud demo | `render.yaml` on Render | Shipped (demo) |
| Per-session token cap | Not implemented | Gap |
| Context summarization | Not implemented | Gap |
| Circuit breaker | Not implemented | Gap |
| Quota drift reconciliation | Not implemented | Gap |
| Auto-approval | Not implemented | By design |
| Multi-session support | Not implemented | By design |
| Dynamic model routing | Not implemented | Gap |

## Deployment and Cost Control Glossary

GLOSSARY: Topology fit | The property that the deployment topology matches the trust, data residency, and cost requirements of the intended use case.

GLOSSARY: Cost predictability | The property that the system's cost is bounded and observable, with a budget cap that prevents any single session from consuming more than a defined amount.

GLOSSARY: Quota enforcement | The property that the system enforces its quotas at the point of consumption, before the resource is consumed, not after the fact.

GLOSSARY: Scaling honesty | The property that the system's scaling behavior is documented and tested, including its approval-throughput bottleneck and concurrent session limits.

GLOSSARY: Operational readiness | The property that the system has runbooks for the failure modes that agents experience: budget exhaustion, model provider outage, approval queue overflow, runaway sessions, and quota drift.

GLOSSARY: Token consumption | The dominant cost driver for any agent that calls a language model, measured in input and output tokens per completion.

GLOSSARY: Context window growth | The mechanism by which token consumption compounds across turns because each turn re-sends the full conversation history.

GLOSSARY: Tool call overhead | The token and resource overhead added by each tool call, including the tool's input and output in the context and the tool's own cost.

GLOSSARY: Retry amplification | The cost driver that turns a transient failure into a budget-exhausting event by re-sending the full context window on each retry.

GLOSSARY: Model selection cost | The cost difference between model classes, where a large model may cost 60 times more per token than a small model.

GLOSSARY: Idle cost | The cost that accumulates when the agent is not actively processing a request, primarily relevant for cloud deployments with per-hour instance fees.

GLOSSARY: Quota ledger | A local file that tracks a monthly token allowance and decrements it per completion, keeping the agent on Echo when the remaining quota is zero.

GLOSSARY: Entitlement | A signed local file that controls the agent's active tier; a missing, expired, mutated, or tenant-mismatched file keeps the agent in Echo-limited mode.

GLOSSARY: Echo provider | A zero-cost default language model provider that returns a deterministic response without consuming tokens or making network calls.

GLOSSARY: HTTP adapter | An optional, env-gated language model adapter that sends completion requests to a cloud model and falls back to Echo when the model is unreachable.

GLOSSARY: Ollama adapter | An optional local model adapter that runs a model under Ollama and falls back to Echo when the model is unreachable.

GLOSSARY: Local-first | A deployment topology where the entire agent runs on the operator's local machine, with data under a home directory and no network calls by default.

GLOSSARY: Cloud-hosted | A deployment topology where the agent runs on a cloud platform and serves multiple tenants from a single deployment.

GLOSSARY: Hybrid | A deployment topology where the agent engine, tools, state, and approval gate run locally but call a cloud language model for completions.

GLOSSARY: Edge-deployed | A deployment topology where the agent runs on a device that is intermittently or never connected to the internet, with a local model and no network dependency.

GLOSSARY: Single-binary | A deployment topology where the agent is packaged as a self-contained artifact that can be copied to a machine and run without installation.

GLOSSARY: Runaway session | A single agent session that consumes disproportionate tokens due to a retry loop, context window overflow, or feedback loop between the agent and its tools.

GLOSSARY: Quota drift | The gradual divergence between the quota ledger's record of consumption and the actual consumption, caused by missed ledger updates or counting errors.

GLOSSARY: Approval throughput | The rate at which a human operator can approve actions, which is the throughput bottleneck in any production agent system.

GLOSSARY: State locality | The proximity of the agent's state to the computation that uses it, affecting the access latency and the agent's responsiveness.

GLOSSARY: Concurrency limit | A bound on the number of concurrent agent sessions, enforced to prevent resource exhaustion and approval queue overflow.

GLOSSARY: Cost ceiling | The maximum cost that a deployment can incur, determined by the topology (zero for local-first with Echo) or the quota system (bounded for cloud with paid models).

GLOSSARY: Data residency | The question of where the agent's state is stored, which determines whether sensitive data leaves the operator's machine.

GLOSSARY: Trust boundary | The perimeter within which the operator trusts the system to handle their data, extending from the local machine to the cloud provider as the deployment moves from local-first to cloud.

GLOSSARY: Offline capability | The ability to operate without a network connection, which is full for local-first with Echo and absent for pure cloud deployments.

GLOSSARY: Operational complexity | The effort required to deploy, maintain, and operate the system, which is minimal for local-first and high for cloud.

GLOSSARY: Tenant isolation | The practice of partitioning each tenant's state and credentials so that cross-tenant access is denied by default, primarily relevant for cloud-hosted multi-tenant deployments.

GLOSSARY: Circuit breaker | A control that trips after N consecutive failures of the same component and disables it for a cooldown period to prevent retry amplification.

GLOSSARY: Rate limiter | A control that caps the frequency of completion requests to prevent exceeding the model provider's rate limit and to prevent runaway sessions from consuming the budget too quickly.

GLOSSARY: Per-session token cap | A bound on the number of tokens a single session can consume, preventing any single session from exceeding a fraction of the monthly budget.

GLOSSARY: Budget exhaustion | The operational event where the remaining quota in the quota ledger drops below the critical threshold or reaches zero, triggering degradation to Echo.

GLOSSARY: Model provider outage | The operational event where the cloud language model API is unreachable, triggering fallback to Echo or a local model.

GLOSSARY: Entitlement expiry | The operational event where the entitlement file's expiry date passes, triggering Echo-limited mode until the entitlement is renewed.

GLOSSARY: Signed export | A local file export that includes a SHA-256 hash of the exported content, providing evidence of the export's integrity.

GLOSSARY: Path caging | The practice of constraining tool writes to a designated directory, rejecting any write whose resolved path is outside the cage.

GLOSSARY: Hash-bound approval | An approval that is bound to the SHA-256 hash of the action payload, preventing the agent from swapping the payload after approval.

GLOSSARY: Complete_safe | A guard that checks tool outputs for safety before they are added to the context, serving as both a safety control and a cost control.

GLOSSARY: Redact_secrets | A function that removes known secret shapes (bearer tokens, webhook secrets, PEM blocks) from tool outputs before the agent processes them.

GLOSSARY: SecurityPolicy | A guard class that checks every action before execution, enforcing the security properties of confinement, credential isolation, and approval gating.

GLOSSARY: AEGIS_DATA_DIR | The environment variable that specifies the agent's data directory, typically set to `$HOME/.aegis` by `start_operator.sh`.

GLOSSARY: Start_operator.sh | The sole start path for the aegis-agent engine, which exports `AEGIS_DATA_DIR`, binds the port to 127.0.0.1:8741, and prints a status block.

## References

1. aegis-agent repository, https://github.com/aminazimi42-coder/aegis-agent -- local-first cognitive twin CLI with six proposing specialists and a human approval gate.
2. aegis-agent live demo, https://aegis-agent-haka.onrender.com -- Render-hosted demo with Echo default and `0.5c-512mb` instance class.
3. Render platform documentation, https://render.com/docs -- cloud deployment platform for containerized applications.
4. ReportLab documentation, https://www.reportlab.com/docs -- PDF generation library for Python.
5. FastAPI documentation, https://fastapi.tiangolo.com -- web framework for building APIs with Python.
6. Ollama documentation, https://ollama.com -- local model runner for large language models.
7. CycloneDX specification, https://cyclonedx.org -- SBOM standard for software bill of materials.
8. OpenAI API pricing, https://openai.com/api/pricing -- token pricing for cloud language models (accessed 2026).

KEY: Chapter summary -- the consolidated checklists, protocols, and decision tables provide a single operational reference that covers all five deployment properties (topology fit, cost predictability, quota enforcement, scaling honesty, operational readiness) and maps every item to the chapter where the underlying pattern is defined, with the aegis-agent quick reference table showing which features are shipped and which are gaps.


# Advanced Topology Patterns {{#ch-advanced-topology}}

OBJECTIVES: Model advanced deployment topology patterns that arise in real production agent systems. || Explain multi-region deployment, blue-green deployment, canary deployment, and rolling updates for agents. || Describe the topology implications of model fine-tuning, RAG pipelines, and multi-agent orchestration. || Provide decision tables and protocols for each advanced pattern.

## Why Advanced Topology Patterns Matter

The five topology archetypes in Chapter 1 cover the fundamental deployment shapes, but production agent systems often require more nuanced topologies that combine elements of multiple archetypes or address specialized constraints. A multi-region deployment that serves operators in different geographic regions with different data residency requirements; a blue-green deployment that switches between two versions of the agent without downtime; a canary deployment that routes a fraction of traffic to a new model to test its cost and quality before full rollout; a rolling update that updates the agent's tools without interrupting active sessions -- each of these is an advanced topology pattern that builds on the fundamental archetypes.

### How it is executed

This chapter defines six advanced topology patterns, their properties, their tradeoffs, and their implementation. For each pattern, the chapter provides a decision table and a protocol. The six patterns are: multi-region deployment, blue-green deployment, canary deployment, rolling updates, model fine-tuning deployment, and RAG pipeline deployment.

## Multi-Region Deployment

A multi-region deployment runs the agent in multiple geographic regions to reduce latency, comply with data residency requirements, and provide regional failover. Each region has its own agent instance, its own state store, and its own model provider endpoint. The regions are independent: a failure in one region does not affect the others, and the operator can failover from one region to another.

**Why this exists.** Multi-region deployment exists because the agent's latency is affected by the network distance between the operator and the agent, and by the distance between the agent and the model provider. An operator in Europe who connects to an agent in the United States experiences 100-150ms of network latency on every interaction, which is perceptible and degrades the user experience. An operator in a regulated region who connects to an agent that stores data in a different region may violate data residency regulations. Multi-region deployment solves both by running the agent close to the operator.

**How it is executed.** In a cloud-hosted deployment, multi-region is implemented by deploying the agent in multiple regions and using a global load balancer to route the operator to the nearest region. Each region has its own database (for state locality) and its own model provider endpoint (for low-latency completions). The regions are not synchronized: each region's state is independent, and cross-region data transfer is minimized or eliminated. The aegis-agent project does not implement multi-region because it is local-first (the agent runs on the operator's machine, so latency is zero and data residency is guaranteed). A cloud-hosted aegis deployment would need multi-region for global reachability.

The following table shows the multi-region decision factors:

| Factor | Single-region | Multi-region | Impact |
|---|---|---|---|
| Latency | 100-150ms cross-region | sub-50ms local | User experience |
| Data residency | May violate regulations | Compliant per region | Legal compliance |
| Failover | Single point of failure | Regional failover | Availability |
| Cost | One deployment | Multiple deployments | Infrastructure cost |
| Complexity | Low | High (sync, routing) | Operational overhead |
| State consistency | Single source of truth | Regional independence | Consistency vs availability |

## Blue-Green Deployment

A blue-green deployment runs two identical environments (blue and green) and switches the operator's traffic between them. The blue environment runs the current version; the green environment runs the new version. When the new version is verified, the traffic is switched from blue to green, and blue becomes the standby for rollback.

**Why this exists.** Blue-green deployment exists because agents are stateful systems where a mid-session version change could corrupt the session state or invalidate the session's assumptions. A blue-green deployment ensures that the switch happens between sessions, not within a session: active sessions continue on the blue environment until they complete, and new sessions start on the green environment. This prevents the session corruption that would occur if the agent's tools or model were changed mid-session.

**How it is executed.** In a cloud-hosted deployment, blue-green is implemented by running two instances of the agent behind a load balancer that routes all traffic to one instance. When the new version is ready, the load balancer is reconfigured to route all new sessions to the green instance while existing sessions drain on the blue instance. Once all blue sessions have completed, the blue instance is decommissioned or kept as a standby. The aegis-agent project does not implement blue-green because it is local-first (the operator runs one instance, and version changes are done by restarting the script). A cloud-hosted deployment would need blue-green for zero-downtime updates.

The following table shows the blue-green deployment tradeoffs:

| Property | Blue-green | Rolling | Canary |
|---|---|---|---|
| Downtime | Zero | Minimal | Zero |
| Rollback speed | Instant (switch back) | Slow (re-roll) | Instant (stop canary) |
| Resource cost | 2x (two environments) | 1x + margin | 1x + canary |
| Session continuity | New sessions on new, old drain | Gradual migration | Fraction on new |
| Complexity | Medium | Medium | High |

## Canary Deployment

A canary deployment routes a fraction of the operator's traffic to a new version of the agent while the majority of traffic continues on the current version. The fraction is gradually increased if the canary's performance and cost are within acceptable bounds, and the canary is aborted if it exceeds cost or error thresholds.

**Why this exists.** Canary deployment exists because a new model or tool may have different cost characteristics than the current one, and a full rollout without testing could cause a cost runaway. A canary deployment tests the new version on a small fraction of traffic, monitors its cost and error rate, and rolls back if the cost exceeds a threshold. This is the deployment equivalent of the quota system: it bounds the risk of the new version by limiting its exposure.

**How it is executed.** In a cloud-hosted deployment, canary is implemented by routing a percentage of new sessions to the canary instance and the rest to the stable instance. The canary's cost, error rate, and latency are monitored, and if any metric exceeds a threshold, the canary is aborted (all traffic returns to the stable instance). The canary's cost is bounded by the quota system: even if the canary's model is more expensive, the canary's token consumption is bounded by its fraction of traffic and its per-session cap. The aegis-agent project does not implement canary because it is local-first (the operator runs one version at a time). A cloud-hosted deployment would use canary for model upgrades.

## Rolling Updates

A rolling update updates the agent's components (tools, model adapter, engine) one at a time, without taking the system offline. Each component is updated in sequence, and the system continues to operate with a mix of old and new components until all components are updated.

**Why this exists.** Rolling updates exist because some updates (tool changes, configuration changes) can be applied without restarting the agent, and a rolling update applies them incrementally to minimize the disruption. For a local-first agent, a rolling update is the natural mode: the operator updates the tool, restarts the agent, and the new tool is active. For a cloud-hosted agent, a rolling update updates one container at a time, and the load balancer routes traffic to the updated containers as they become ready.

**How it is executed.** In a local-first deployment, a rolling update is as simple as updating the tool's code and restarting the agent. The aegis-agent project supports this: the operator updates the tool code, restarts `start_operator.sh`, and the new tool is active. The state directory is not affected by the restart, so the session history and receipts are preserved. In a cloud-hosted deployment, a rolling update updates one container at a time, and the load balancer drains the old container before routing traffic to the new one.

## Model Fine-Tuning Deployment

A model fine-tuning deployment uses a fine-tuned model that has been trained on domain-specific data to improve the agent's performance on specific tasks. The fine-tuned model is deployed as a custom model endpoint, and the agent is configured to use it through the HTTP adapter.

**Why this exists.** Model fine-tuning deployment exists because a general-purpose model may not perform well on domain-specific tasks, and fine-tuning on domain data can improve the accuracy, reduce the token count (a fine-tuned model may produce shorter, more relevant responses), and reduce the cost (a smaller fine-tuned model may outperform a larger general-purpose model on specific tasks). The tradeoff is the fine-tuning cost (training compute), the deployment cost (hosting the fine-tuned model), and the maintenance cost (retraining when the domain data changes).

**How it is executed.** In a local-first deployment, fine-tuning is not practical because the local machine may not have the compute to fine-tune a model. The aegis-agent project does not implement fine-tuning. In a cloud-hosted deployment, fine-tuning is implemented by training a model on a cloud GPU, deploying the fine-tuned model as a custom endpoint, and configuring the agent's HTTP adapter to use the custom endpoint. The cost of the fine-tuned model includes the training cost (one-time), the hosting cost (per-hour for the GPU), and the inference cost (per-token for completions).

The following table shows the fine-tuning deployment tradeoffs:

| Factor | General-purpose model | Fine-tuned model | Impact |
|---|---|---|---|
| Task accuracy | Good | Better (domain-specific) | Quality |
| Token count | Higher | Lower (more relevant) | Cost |
| Model size | Large | Smaller (equivalent accuracy) | Cost, latency |
| Training cost | Zero | One-time GPU cost | Capital cost |
| Hosting cost | API per-token | GPU per-hour + per-token | Operating cost |
| Maintenance | None | Retrain on data change | Operational overhead |
| Time to deploy | Immediate | Days to weeks | Deployment speed |

## RAG Pipeline Deployment

A RAG (Retrieval-Augmented Generation) pipeline deployment augments the agent's completions with retrieved context from a knowledge base. The agent retrieves relevant documents from the knowledge base before each completion and includes them in the prompt, which increases the input token count but improves the response's relevance.

**Why this exists.** RAG pipeline deployment exists because the agent's knowledge is limited to its training data and its conversation history, and some tasks require knowledge from external sources (documents, databases, APIs). RAG retrieves the relevant knowledge and includes it in the prompt, which improves the response's accuracy and relevance. The tradeoff is the increased token count (the retrieved documents add to the context) and the retrieval latency (the retrieval step adds time before the completion).

**How it is executed.** In a local-first deployment, RAG is implemented by storing the knowledge base locally and retrieving from it before each completion. The aegis-agent project does not implement RAG, but its tool layer could be extended to include a retrieval tool that searches a local knowledge base. The retrieval adds the retrieved documents to the context, which increases the input token count for the current and all subsequent completions in the session. The cost impact is the same as tool call overhead (Chapter 2): the retrieved documents persist in the context and increase the cost of every subsequent completion. The mitigation is the same: truncate or summarize the retrieved documents before adding them to the context.

The following table shows the RAG deployment cost impact:

| RAG configuration | Retrieved tokens per query | Additional cost per turn | 10-turn additional cost |
|---|---|---|---|
| Top-1 document (short) | 500 | 500 tokens | 5,000 tokens |
| Top-3 documents (short) | 1,500 | 1,500 tokens | 15,000 tokens |
| Top-5 documents (medium) | 5,000 | 5,000 tokens | 50,000 tokens |
| Top-10 documents (long) | 20,000 | 20,000 tokens | 200,000 tokens |

The table shows that RAG can add substantial cost through context window growth. A top-10 RAG configuration that retrieves 20,000 tokens per query adds 200,000 tokens to the context over 10 turns, which at a mid-tier price of 0.50 per 1M input tokens costs 0.10 in additional input cost alone. The mitigation is to limit the number of retrieved documents and truncate or summarize each document before adding it to the context.

## Advanced Topology Decision Table

| Advanced pattern | Use case | Cost impact | Complexity | aegis-agent reference |
|---|---|---|---|---|
| Multi-region | Global reachability, data residency | High (multiple deployments) | High | Not implemented (local-first) |
| Blue-green | Zero-downtime updates | Medium (2x resources) | Medium | Not implemented (local restart) |
| Canary | Safe model rollout | Low (fraction of traffic) | High | Not implemented (single model) |
| Rolling updates | Component updates | Low | Low | Local restart preserves state |
| Fine-tuning | Domain-specific accuracy | High (training + hosting) | High | Not implemented |
| RAG | External knowledge | Medium (context growth) | Medium | Not implemented |

## Advanced Topology Checklist

- [ ] The advanced topology pattern is selected based on the use case's specific constraints.
- [ ] The cost impact of the advanced pattern is estimated and bounded.
- [ ] The complexity of the advanced pattern is justified by the benefit.
- [ ] The advanced pattern is tested before deployment.
- [ ] The rollback plan for the advanced pattern is documented.
- [ ] The advanced pattern's interaction with the quota system is verified.
- [ ] The advanced pattern's interaction with the approval gate is verified.
- [ ] The advanced pattern's interaction with the state locality is verified.

KEY: Chapter summary -- the six advanced topology patterns (multi-region, blue-green, canary, rolling updates, fine-tuning, RAG) each address specific deployment constraints that arise in production but are not covered by the five fundamental archetypes, and each adds cost and complexity that must be justified by the benefit it provides.


# Cost Optimization Strategies {{#ch-cost-optimization}}

OBJECTIVES: Define cost optimization strategies that reduce the total cost of ownership without compromising the agent's capability. || Explain how to identify the dominant cost driver in a deployment and target it. || Provide a cost optimization protocol and a decision table for selecting strategies. || Describe the tradeoffs between cost optimization and capability, latency, and reliability.

## Why Cost Optimization Is a Discipline

Cost optimization is not a one-time activity; it is a continuous discipline that monitors the system's cost, identifies the dominant cost driver, targets it with a specific strategy, and measures the result. A system that is optimized once and never re-optimized will drift as usage patterns change, as models are updated, and as new tools are added. The cost optimization discipline is the practice of continuously reducing the cost while maintaining the capability, latency, and reliability that the operator requires.

### How it is executed

This chapter defines eight cost optimization strategies, their mechanisms, their applicability, and their tradeoffs. For each strategy, the chapter provides a decision table and an implementation guide. The eight strategies are: model downgrading, context truncation, tool call batching, output caching, retry limiting, session splitting, usage-based model routing, and quota tuning.

## Strategy 1: Model Downgrading

Model downgrading is the strategy of using a smaller or cheaper model for tasks that do not require the full capability of the current model. The agent uses the current model for complex tasks and a smaller model for simple tasks, reducing the average token cost.

**Mechanism.** The agent classifies each task by complexity (simple, medium, complex) and routes it to the appropriate model. A simple task (e.g., text classification, entity extraction) uses a small model; a medium task (e.g., summarization, rewriting) uses a mid-tier model; a complex task (e.g., multi-step reasoning, code generation) uses a large model. The classification can be heuristic-based (e.g., number of tools needed, context length) or model-based (a small model classifies the task).

**Applicability.** Model downgrading is applicable when the agent's tasks have varying complexity and the cost difference between model classes is significant. It is not applicable when all tasks have the same complexity or when the cost difference between models is negligible.

**Tradeoffs.** Model downgrading reduces the cost but may reduce the quality of simple tasks if the small model is not capable enough. The tradeoff is between cost and quality: a small model that produces lower-quality responses on simple tasks may cause the operator to retry, which increases the total cost through retry amplification.

**aegis-agent reference.** The aegis-agent project defaults to Echo (the zero-cost model) and allows the operator to configure an HTTP adapter with a paid model. The operator can downgrade by switching from the HTTP adapter to Echo, which is the ultimate model downgrade: zero cost, zero capability. The quota system enforces this downgrade automatically when the quota is exhausted.

## Strategy 2: Context Truncation

Context truncation is the strategy of limiting the context window to a maximum size by truncating or summarizing the oldest turns. The agent keeps only the most recent N turns in the context and truncates or summarizes the rest, reducing the input token count for subsequent completions.

**Mechanism.** The agent maintains a sliding window of the most recent N turns and truncates or summarizes the oldest turns. Truncation removes the oldest turns entirely; summarization replaces them with a compact summary. The sliding window size N is a tunable parameter that trades context completeness for cost.

**Applicability.** Context truncation is applicable when the oldest turns are less relevant to the current task and the agent's performance does not depend on the full conversation history. It is not applicable when the full conversation history is needed (e.g., a long-running task that references earlier turns).

**Tradeoffs.** Context truncation reduces the cost but may reduce the agent's performance if the truncated context was needed for the current task. The tradeoff is between cost and context completeness: a smaller window reduces the cost but may cause the agent to lose track of earlier context.

## Strategy 3: Tool Call Batching

Tool call batching is the strategy of combining multiple tool calls into a single call where the tool supports batch operations. The agent batches N tool calls into one, reducing the number of round-trips and the number of tool outputs added to the context.

**Mechanism.** The agent identifies tool calls that can be batched (e.g., multiple file reads, multiple database queries) and combines them into a single batch call. The batch call returns all results in one response, which is added to the context as one output rather than N outputs.

**Applicability.** Tool call batching is applicable when the agent's tools support batch operations and the agent makes multiple calls of the same type in a session. It is not applicable when the tools do not support batching or when the calls are dependent (each call depends on the previous call's result).

**Tradeoffs.** Tool call batching reduces the number of round-trips and the context overhead but may increase the latency of each batch call (the batch waits for all calls to complete). The tradeoff is between cost and latency: a larger batch reduces the cost but increases the latency.

## Strategy 4: Output Caching

Output caching is the strategy of caching the model's completion responses for identical prompts to avoid recomputing the same completion. The agent checks the cache before sending a completion request and returns the cached response if the prompt matches.

**Mechanism.** The agent maintains a cache of prompt-to-response mappings. Before sending a completion, the agent hashes the prompt and checks the cache. If the cache has a response for the prompt, the agent returns it without sending a completion request. If not, the agent sends the request, caches the response, and returns it.

**Applicability.** Output caching is applicable when the agent retries the same prompt (e.g., after a transient failure) or when multiple sessions use the same prompt. It is not applicable when the prompts are always unique (e.g., each prompt includes a session-specific context that changes every time).

**Tradeoffs.** Output caching reduces the cost of repeated completions but may return stale responses if the model's behavior has changed (e.g., after a model update). The tradeoff is between cost and freshness: a longer cache TTL reduces the cost but may return stale responses.

## Strategy 5: Retry Limiting

Retry limiting is the strategy of capping the number of retries per tool call to prevent retry amplification from consuming the budget. The agent retries a failed tool call up to N times and then reports the failure to the operator instead of retrying indefinitely.

**Mechanism.** The agent maintains a retry counter per tool call and increments it on each retry. When the counter reaches the limit (e.g., 3), the agent stops retrying and reports the failure. The retry limit prevents the retry amplification cost driver (Chapter 2) from turning a transient failure into a budget-exhausting event.

**Applicability.** Retry limiting is applicable in all deployments where the agent retries failed tool calls. It is especially important for deployments with paid models, where retry amplification can consume the budget in minutes.

**Tradeoffs.** Retry limiting reduces the cost but may cause the agent to give up on a task that would have succeeded with more retries. The tradeoff is between cost and resilience: a lower retry limit reduces the cost but may cause the agent to fail on tasks that would have succeeded with more retries.

**aegis-agent reference.** The aegis-agent project's `complete_safe` guard detects repeated failures and can refuse to continue, which is a form of retry limiting. A more explicit retry limit can be implemented by tracking the number of consecutive failures and refusing to retry after a threshold.

## Strategy 6: Session Splitting

Session splitting is the strategy of splitting long sessions into sub-sessions, each with a fresh context. The agent starts a new sub-session when the context exceeds a threshold or when the task changes, resetting the context to zero and preventing the quadratic cost growth.

**Mechanism.** The agent monitors the context size and splits the session when it exceeds a threshold. The split creates a new sub-session with a fresh context and a reference to the previous sub-session (for continuity). The previous sub-session's context is summarized or discarded, and the new sub-session starts with the summary or an empty context.

**Applicability.** Session splitting is applicable when the agent's sessions are long (50+ turns) and the context window growth is the dominant cost driver. It is not applicable when the sessions are short (10-20 turns) or when the full context is needed throughout the session.

**Tradeoffs.** Session splitting reduces the cost of long sessions but may lose context at the split boundary, causing the agent to forget earlier information. The tradeoff is between cost and context continuity: more frequent splits reduce the cost but increase the context loss.

## Strategy 7: Usage-Based Model Routing

Usage-based model routing is the strategy of dynamically selecting the model based on the operator's remaining budget. When the remaining budget is high, the agent uses a premium model; when the remaining budget is low, the agent uses a cheaper model; when the budget is exhausted, the agent uses Echo.

**Mechanism.** The agent checks the remaining quota before each completion and selects the model based on the remaining quota. A high remaining quota uses the premium model; a medium remaining quota uses the mid-tier model; a low remaining quota uses the small model; a zero remaining quota uses Echo. This is a dynamic version of the quota exhaustion behavior (Chapter 3): instead of a binary switch (paid model to Echo), the agent gradually downgrades as the budget is consumed.

**Applicability.** Usage-based model routing is applicable when the agent has access to multiple models of varying cost and the operator's budget is tight. It is not applicable when the agent has only one model or when the budget is large enough to use the premium model for all tasks.

**Tradeoffs.** Usage-based model routing reduces the cost by using cheaper models when the budget is low but may reduce the quality of later tasks in the period. The tradeoff is between cost and quality: the agent uses the premium model early in the period (when the budget is high) and cheaper models later (when the budget is low), which front-loads the quality and back-loads the cost savings.

## Strategy 8: Quota Tuning

Quota tuning is the strategy of adjusting the quota values based on observed usage to optimize the cost-quality tradeoff. The operator reviews the monthly usage data and adjusts the quota, the per-session cap, the retry limit, and the rate limit to match the observed usage pattern.

**Mechanism.** The operator reviews the monthly cost report (Protocol 7.2) and adjusts the quota values. If the monthly cost is below the budget, the operator can increase the quota to allow more usage. If the monthly cost is above the budget, the operator can decrease the quota to enforce the budget. If the per-session cap is too low (causing session interruptions), the operator can raise it. If the retry limit is too high (causing retry amplification), the operator can lower it.

**Applicability.** Quota tuning is applicable in all deployments with a quota system. It is especially important for deployments where the usage pattern varies over time (e.g., seasonal traffic) or where the cost drivers change (e.g., a new tool is added that increases the tool call overhead).

**Tradeoffs.** Quota tuning reduces the cost by matching the quota to the observed usage but requires the operator to review the cost data and adjust the values. The tradeoff is between cost optimization and operational overhead: more frequent tuning reduces the cost but increases the operator's workload.

**aegis-agent reference.** The aegis-agent project's quota ledger at `quota.json` can be tuned by the operator: the `monthly_allowance` can be adjusted, and the ledger can be reset manually if needed. The `issue_entitlement.py` script can issue a new entitlement with a different tier, which affects the quota.

## Cost Optimization Decision Table

| Strategy | Cost reduction | Quality impact | Latency impact | Complexity | aegis-agent reference |
|---|---|---|---|---|---|
| Model downgrading | High | Medium (simple tasks) | Low | Low | Echo default, HTTP adapter |
| Context truncation | High | Medium (context loss) | Low | Medium | Not implemented |
| Tool call batching | Medium | None | Medium (batch latency) | Medium | Not implemented |
| Output caching | Medium | None (if prompts repeat) | Positive (cache hit) | Medium | Not implemented |
| Retry limiting | High (prevents runaway) | Low (fewer retries) | Low | Low | `complete_safe` detection |
| Session splitting | High (long sessions) | Medium (context loss) | Low | Medium | Not implemented |
| Usage-based routing | High | Medium (budget-dependent) | None | Medium | Echo fallback at zero |
| Quota tuning | Medium | None | None | Low | Quota ledger adjustable |

## Cost Optimization Protocol

PROTOCOL 8.1: Cost optimization for a production agent system.

1. Download the monthly cost report (Protocol 7.2) and identify the dominant cost driver.
2. If the dominant cost driver is token consumption, apply model downgrading (Strategy 1) and context truncation (Strategy 2).
3. If the dominant cost driver is retry amplification, apply retry limiting (Strategy 5) and check for the failing tool that triggers the retries.
4. If the dominant cost driver is tool call overhead, apply tool call batching (Strategy 3) and output truncation.
5. If the dominant cost driver is context window growth, apply context truncation (Strategy 2) and session splitting (Strategy 6).
6. If the dominant cost driver is model selection, apply usage-based model routing (Strategy 7) and model downgrading (Strategy 1).
7. If the dominant cost driver is idle costs, apply right-sizing (reduce the instance size or use serverless).
8. After applying the strategies, measure the cost for the next month and compare to the previous month.
9. If the cost reduction is insufficient, apply additional strategies or increase the aggressiveness of the existing strategies.
10. Document the optimization, the strategies applied, the cost reduction, and the quality impact.
11. Schedule the next cost optimization review (monthly for high-cost systems, quarterly for low-cost systems).

## Cost Optimization Checklist

- [ ] The dominant cost driver is identified from the monthly cost report.
- [ ] The appropriate cost optimization strategy is selected based on the dominant cost driver.
- [ ] The strategy is applied and the cost is measured for the next period.
- [ ] The quality impact of the strategy is assessed and is acceptable.
- [ ] The latency impact of the strategy is assessed and is acceptable.
- [ ] The cost optimization is documented with the strategies applied and the results.
- [ ] The quota values are tuned based on the observed usage.
- [ ] The cost optimization is reviewed and adjusted periodically.

KEY: Chapter summary -- the eight cost optimization strategies (model downgrading, context truncation, tool call batching, output caching, retry limiting, session splitting, usage-based routing, quota tuning) each target a specific cost driver and must be applied iteratively with measurement to verify the cost reduction without unacceptable quality or latency impact.


# Monitoring and Observability for Deployment and Cost {{#ch-monitoring}}

OBJECTIVES: Define the monitoring and observability model for deployment and cost control in production agent systems. || Explain what metrics must be monitored, how they are collected, and how they are reported. || Provide protocols for cost alerting, drift detection, and capacity planning. || Describe the observability dashboard and its key indicators.

## Why Monitoring Is the Foundation of Cost Control

Cost control without monitoring is a blind budget: the operator sets a quota, the system enforces it, but nobody knows whether the quota is too high, too low, or just right. Monitoring closes the loop by making the cost visible, comparable, and actionable. A system that enforces quotas but does not report consumption is a system with a control but no feedback: the operator cannot tune the quota because they cannot see the consumption pattern. Monitoring is the feedback mechanism that makes the quota system adaptive rather than static.

### How it is executed

This chapter defines four monitoring categories, their metrics, their collection methods, and their reporting formats. For each category, the chapter provides a decision table for selecting the monitoring strategy and a protocol for responding to alerts. The four categories are: cost metrics, quota metrics, performance metrics, and health metrics.

## Cost Metrics

Cost metrics measure the system's token consumption and its financial impact. The primary cost metrics are:

| Metric | Description | Collection method | Reporting frequency |
|---|---|---|---|
| Tokens consumed (total) | Total tokens consumed in the period | Sum of `http_token_cost` per completion | Per interaction |
| Tokens consumed (per session) | Tokens consumed by each session | Session-level sum | Per session |
| Tokens consumed (per tenant) | Tokens consumed by each tenant | Tenant-level sum | Per interaction |
| Token cost (monetary) | Monetary cost of tokens consumed | Token count multiplied by price | Per interaction |
| Remaining budget | Remaining quota in the ledger | Read from `quota.json` | Per interaction |
| Budget utilization | Percentage of budget consumed | `consumed / monthly_allowance * 100` | Per interaction |
| Cost per interaction | Token cost of the last interaction | `http_token_cost` in status JSON | Per interaction |
| Cost per session | Total token cost of a session | Session-level sum | Per session end |
| Cost per day | Total token cost per day | Daily sum of completions | Daily |
| Cost per month | Total token cost per month | Monthly sum of completions | Monthly |

**Why this exists.** Cost metrics exist because the operator needs to know how much the system is costing, how fast the cost is accumulating, and when the budget will be exhausted. Without cost metrics, the operator cannot budget, cannot optimize, and cannot detect a runaway session before it exhausts the budget.

**How it is executed.** The aegis-agent project reports `http_token_cost` in the status JSON, which is the per-interaction token cost. The quota ledger at `quota.json` tracks the monthly allowance and the consumed amount, which provides the remaining budget and the budget utilization. A more comprehensive monitoring system would aggregate these per-interaction metrics into per-session, per-day, and per-month totals and display them on a dashboard.

## Quota Metrics

Quota metrics measure the quota system's state and its enforcement. The primary quota metrics are:

| Metric | Description | Collection method | Alert threshold |
|---|---|---|---|
| Remaining quota | Remaining tokens in the monthly ledger | Read from `quota.json` | Below 20% (warning), below 5% (critical) |
| Quota consumption rate | Rate of quota consumption (tokens per hour) | Rolling average of `http_token_cost` | Above 10% of monthly per hour |
| Quota exhaustion events | Number of times the quota reached zero | Count of Echo fallback events | More than 1 per month |
| Quota drift | Discrepancy between ledger and provider | Periodic reconciliation | Above 5% |
| Quota reset events | Number of monthly resets | Count of resets | N/A (informational) |

**Why this exists.** Quota metrics exist because the quota system is the primary cost control, and its state determines whether the system is operating within budget or has degraded to Echo. Without quota metrics, the operator cannot know whether the quota is appropriately sized, whether the consumption rate is sustainable, or whether the quota is drifting from the actual usage.

**How it is executed.** The aegis-agent project reports the remaining quota through the quota ledger and the operator page. The quota consumption rate can be computed by tracking the rate of `http_token_cost` accumulation over a rolling window. The quota exhaustion events are counted by monitoring the Echo fallback events. The quota drift is detected by the periodic reconciliation protocol (Protocol 5.5).

## Performance Metrics

Performance metrics measure the system's responsiveness and its effect on the operator's experience. The primary performance metrics are:

| Metric | Description | Collection method | Target |
|---|---|---|---|
| Completion latency | Time from request to response | Timer around completion call | Sub-5s (local), sub-10s (cloud) |
| Tool call latency | Time from tool call to tool response | Timer around tool call | Sub-2s |
| Approval latency | Time from proposal to approval | Timestamp diff | Sub-30s (operator-dependent) |
| Session duration | Time from session start to end | Timestamp diff | Use-case-dependent |
| Context size | Current context window size | Token count of context | Below model max |
| Retries per session | Number of retries in a session | Retry counter | Below 3 |

**Why this exists.** Performance metrics exist because the operator's experience depends on the system's responsiveness, and a slow system is a system that the operator will avoid using. A system that takes 30 seconds per completion may be functionally correct but operationally unusable. Performance metrics make the responsiveness visible and allow the operator to identify the bottleneck (model latency, tool latency, or approval latency).

**How it is executed.** The aegis-agent project reports `duration_ms` in the status JSON, which measures the local process window's duration. This is a proxy for the completion latency: a long `duration_ms` indicates that the completion took longer than expected. A more comprehensive monitoring system would measure the completion latency, tool call latency, and approval latency separately and display them on a dashboard.

## Health Metrics

Health metrics measure the system's operational state and its availability. The primary health metrics are:

| Metric | Description | Collection method | Alert threshold |
|---|---|---|---|
| Engine status | Running or stopped | Health probe to `/health` | Not running |
| Provider status | Reachable or unreachable | HTTP adapter health check | Unreachable |
| Entitlement status | Valid, expired, or missing | Entitlement file check | Expired or missing |
| Echo-limited status | Whether the agent is on Echo | Check active provider | Echo-limited with paid adapter configured |
| Error rate | Percentage of failed completions | Count of errors / total | Above 5% |
| Single-instance lock | Whether the lock is held | Lock file check | Lock not held when expected |

**Why this exists.** Health metrics exist because the operator needs to know whether the system is operating correctly, and a system that appears to be working but is silently degraded (e.g., running on Echo when the operator expects a paid model) is a system that needs health monitoring. The aegis-agent project's operator page shows the engine status, the entitlement state, and the Echo-limited state, which are the key health indicators.

**How it is executed.** The aegis-agent project implements a `/health` endpoint that the operator page probes to determine the engine status. If the probe fails, the operator page shows an "Engine offline" banner, which is an honest report of the local health state. The entitlement status is checked by reading the entitlement file and verifying its signature, expiry, and tenant binding. The Echo-limited status is shown on the operator page when the agent is on Echo due to a missing, expired, or mutated entitlement, or due to quota exhaustion.

## The Observability Dashboard

An observability dashboard for a production agent system should display the following indicators at a minimum:

1. **Cost indicators**: remaining budget, budget utilization, tokens consumed today, tokens consumed this month, cost per interaction.
2. **Quota indicators**: remaining quota, quota consumption rate, last exhaustion event, last drift reconciliation.
3. **Performance indicators**: average completion latency, average tool call latency, average approval latency, current context size.
4. **Health indicators**: engine status, provider status, entitlement status, Echo-limited status, error rate.
5. **Scaling indicators**: active sessions, pending approvals, concurrent sessions, scaling state.

The aegis-agent project's operator page is a minimal observability dashboard: it shows the engine status, the entitlement state, the approved actions, and the Echo-limited state. A production deployment should extend this with the cost, quota, performance, and scaling indicators listed above.

## Monitoring Protocol

PROTOCOL 9.1: Monitoring and alerting for a production agent system.

1. Collect the cost metrics (tokens consumed, remaining budget, budget utilization) on every interaction.
2. Collect the quota metrics (remaining quota, consumption rate) on every interaction and at periodic intervals.
3. Collect the performance metrics (completion latency, tool call latency, approval latency) on every interaction.
4. Collect the health metrics (engine status, provider status, entitlement status) at periodic intervals (e.g., every 60 seconds).
5. Display the metrics on an observability dashboard that is accessible to the operator.
6. Set alert thresholds for each metric category: for cost, alert when remaining budget is below 20 percent (warning) or below 5 percent (critical); for quota, alert when the consumption rate exceeds 10 percent of the monthly allowance per hour (warning); for performance, alert when completion latency exceeds 10 seconds (warning) or 30 seconds (critical); for health, alert when the engine is offline, the provider is unreachable, or the entitlement is expired (critical).
7. When an alert fires, follow the corresponding runbook (Chapter 5).
8. Log all metrics to an audit trail for trend analysis and capacity planning.
9. Review the metrics monthly to identify trends, bottlenecks, and optimization opportunities.
10. Adjust the alert thresholds based on the observed patterns to reduce false positives and false negatives.

## Capacity Planning Protocol

PROTOCOL 9.2: Capacity planning for a production agent system.

1. Collect the monthly cost data for the past 3-6 months.
2. Identify the trend: is the cost increasing, decreasing, or stable?
3. If the cost is increasing, identify the driver: more sessions, longer sessions, more tool calls, or more expensive model.
4. Project the cost for the next 3 months based on the trend.
5. If the projected cost exceeds the budget, implement cost optimization strategies (Chapter 8) or increase the budget.
6. Collect the performance data for the past 3-6 months.
7. Identify the trend: is the latency increasing, decreasing, or stable?
8. If the latency is increasing, identify the bottleneck: model latency, tool latency, or approval latency.
9. If the model latency is increasing, consider model downgrading (smaller model, faster response) or model provider switching.
10. If the tool latency is increasing, consider tool call batching or tool optimization.
11. If the approval latency is increasing, consider auto-approval for low-risk actions or adding a second operator.
12. Document the capacity plan, including the projected cost, the projected performance, and the planned actions.

## Monitoring Checklist

- [ ] Cost metrics are collected on every interaction.
- [ ] Quota metrics are collected on every interaction and at periodic intervals.
- [ ] Performance metrics are collected on every interaction.
- [ ] Health metrics are collected at periodic intervals.
- [ ] An observability dashboard displays the key indicators.
- [ ] Alert thresholds are set for each metric category.
- [ ] Alerts trigger the corresponding runbook.
- [ ] Metrics are logged to an audit trail.
- [ ] Capacity planning is performed periodically (monthly or quarterly).
- [ ] Alert thresholds are adjusted based on observed patterns.

KEY: Chapter summary -- the four monitoring categories (cost, quota, performance, health) together with the observability dashboard and the capacity planning protocol form the feedback loop that makes the quota system adaptive, the cost optimization data-driven, and the operational readiness verifiable, with the aegis-agent operator page as the minimal observability dashboard that shows the engine status, entitlement state, and Echo-limited state.


# Provider Economics and Model Selection {{#ch-provider-economics}}

OBJECTIVES: Compare the economic profiles of different language model providers for production agent deployment. || Explain how provider pricing models affect the total cost of ownership. || Provide decision frameworks for selecting a provider based on cost, capability, and reliability. || Describe the provider-specific deployment patterns and their cost implications.

## Why Provider Economics Matter

The language model provider is the single largest variable cost in most agent deployments. The provider's pricing model -- per-token, per-request, per-hour, or subscription -- determines how the cost scales with usage, and the provider's capability profile -- model size, context window, fine-tuning support, tool calling -- determines what the agent can do. A deployment that selects a provider without considering both the pricing model and the capability profile will either overpay (by using a premium provider for tasks that a cheaper provider can handle) or underperform (by using a cheap provider for tasks that require a premium provider).

### How it is executed

This chapter compares four provider economic profiles, their pricing models, their capability profiles, and their deployment patterns. For each profile, the chapter provides a decision table and a cost projection. The four profiles are: per-token providers, per-request providers, per-hour providers (dedicated instances), and subscription providers.

## Per-Token Provider Economics

A per-token provider charges for each token consumed: input tokens at one price and output tokens at another. This is the most common pricing model for cloud language model APIs. The cost scales linearly with the token count, which means the cost is proportional to the agent's behavior (how many tokens it consumes per session).

**Pricing model.** The cost per completion is `(input_tokens * input_price) + (output_tokens * output_price)`. The cost per session is the sum of all completions. The cost per month is the sum of all sessions. The cost is unbounded without a quota: a runaway session can consume an arbitrary number of tokens.

**Capability profile.** Per-token providers typically offer a range of model sizes (small, medium, large, premium) with varying capability and price. The operator selects the model size that matches the task's complexity and the budget's tolerance.

**Deployment pattern.** The per-token provider is accessed through an HTTP adapter that sends completion requests with the API key. The aegis-agent project's HTTP adapter is an example: it is env-gated, uses a base URL and key from the environment, and falls back to Echo when the provider is unreachable. The keys live in the environment or `AEGIS_DATA_DIR`, never in the git tree.

The following table shows the cost projection for a per-token provider at different usage levels:

| Usage level | Sessions per month | Turns per session | Tokens per turn | Monthly tokens | Cost at 1.00/1M | Cost at 10.00/1M |
|---|---|---|---|---|---|---|
| Light | 10 | 10 | 1,000 | 100,000 | 0.10 | 1.00 |
| Moderate | 100 | 20 | 2,000 | 4,000,000 | 4.00 | 40.00 |
| Heavy | 1,000 | 50 | 5,000 | 250,000,000 | 250.00 | 2,500.00 |
| Runaway | 1 | 200 | 50,000 | 10,000,000 | 10.00 | 100.00 |

The runaway row shows a single session with 200 turns and 50,000 tokens per turn (a context window that grew through tool calls and retries). At a premium price of 10.00 per 1M tokens, this single session costs 100.00, which is more than the moderate usage level's entire monthly cost.

## Per-Request Provider Economics

A per-request provider charges a fixed amount per completion request, regardless of the token count. This pricing model is less common but is used by some providers for simple tasks (e.g., classification, entity extraction) where the token count is small and predictable.

**Pricing model.** The cost per completion is a fixed amount (e.g., 0.001 per request). The cost per session is the number of completions multiplied by the per-request cost. The cost per month is the total number of completions across all sessions.

**Capability profile.** Per-request providers typically offer a single model with a fixed capability. The operator cannot select a smaller or larger model; the provider's model is fixed.

**Deployment pattern.** The per-request provider is accessed through an HTTP adapter similar to the per-token provider, but the adapter does not track the token count (it tracks the request count instead). The quota system for a per-request provider would track the request count rather than the token count.

The following table shows the cost projection for a per-request provider:

| Usage level | Requests per month | Cost at 0.001/request | Cost at 0.01/request |
|---|---|---|---|
| Light | 100 | 0.10 | 1.00 |
| Moderate | 10,000 | 10.00 | 100.00 |
| Heavy | 100,000 | 100.00 | 1,000.00 |
| Runaway | 10,000 | 10.00 | 100.00 |

The runaway row shows that a per-request provider is less vulnerable to context window growth (the cost is per-request, not per-token) but is still vulnerable to retry amplification (each retry is a new request).

## Per-Hour Provider Economics (Dedicated Instances)

A per-hour provider charges a fixed amount per hour for a dedicated model instance. This pricing model is used for dedicated GPU instances where the operator rents a GPU by the hour and runs a model on it. The cost is independent of the token count but is dependent on the instance's uptime.

**Pricing model.** The cost per hour is a fixed amount (e.g., 1.00 per hour for a GPU instance). The cost per month is the instance's uptime in hours multiplied by the per-hour cost. The cost is independent of the token count, which means the cost is predictable but not usage-proportional: a lightly used instance costs the same as a heavily used one.

**Capability profile.** Per-hour providers offer the operator's choice of model (the operator runs whatever model fits on the GPU). The capability is limited by the GPU's memory and compute, which determines the maximum model size.

**Deployment pattern.** The per-hour provider is accessed through a local model adapter (e.g., Ollama) that runs the model on the dedicated GPU. The aegis-agent project's Ollama adapter (`AGENT_LLM_BACKEND=ollama`) is an example: it runs a local model on the same machine, and the cost is the machine's electricity plus the GPU's amortized cost. The Ollama adapter falls back to Echo when the model is unreachable.

The following table shows the cost projection for a per-hour provider:

| Usage level | Hours per month | Cost at 1.00/hour | Cost at 5.00/hour |
|---|---|---|---|
| Always-on | 720 | 720.00 | 3,600.00 |
| Business hours | 200 | 200.00 | 1,000.00 |
| On-demand | 40 | 40.00 | 200.00 |

The table shows that the per-hour provider is cost-effective for high usage (the cost is independent of the token count) but expensive for low usage (the cost is incurred even when the instance is idle). The on-demand configuration (40 hours per month) is the most cost-effective for intermittent usage.

## Subscription Provider Economics

A subscription provider charges a fixed monthly fee for access to the model, with a usage cap (e.g., 100,000 tokens per month). This pricing model is used by some providers for individual users or small teams.

**Pricing model.** The cost per month is a fixed fee (e.g., 20.00 per month). The usage is capped at the subscription's allowance; exceeding the cap requires upgrading to a higher tier or paying overage charges. The cost is predictable (the monthly fee is fixed) but the usage is bounded (the cap limits the token count).

**Capability profile.** Subscription providers typically offer a single model with a fixed capability, similar to per-request providers. The capability may vary by tier (higher tiers may offer larger models or longer context windows).

**Deployment pattern.** The subscription provider is accessed through an HTTP adapter similar to the per-token provider, but the quota system is replaced by the subscription's usage cap. The aegis-agent project's quota ledger can be configured to match the subscription's cap: the monthly allowance is set to the subscription's token cap, and the ledger enforces it.

## Provider Selection Decision Framework

The provider selection depends on three factors: the usage pattern, the capability requirement, and the cost tolerance. The following decision framework maps these factors to provider types:

1. **Usage pattern**: if the usage is light and intermittent, a per-token or subscription provider is cost-effective. If the usage is heavy and constant, a per-hour provider is cost-effective. If the usage is moderate, a per-token provider with a quota is cost-effective.
2. **Capability requirement**: if the task requires a large model, a per-token or per-hour provider is needed (subscription providers may not offer large models). If the task is simple, any provider type is sufficient.
3. **Cost tolerance**: if the cost must be predictable, a subscription or per-hour provider is best (the cost is fixed). If the cost can vary with usage, a per-token provider is best (the cost is proportional to usage).

The following table summarizes the provider selection:

| Factor | Per-token | Per-request | Per-hour | Subscription | Local (Echo/Ollama) |
|---|---|---|---|---|---|
| Cost predictability | Low | Medium | High | High | Perfect (zero) |
| Usage proportionality | High | Medium | None | None | None |
| Capability range | Wide (multiple models) | Narrow (one model) | Wide (operator's choice) | Narrow (tiered) | Wide (any local model) |
| Runaway risk | High (unbounded tokens) | Medium (bounded by requests) | Low (fixed cost) | Low (capped) | None (zero cost) |
| Offline capability | None | None | Full (local GPU) | None | Full |
| aegis-agent support | Yes (HTTP adapter) | Yes (HTTP adapter) | Yes (Ollama) | Yes (HTTP adapter) | Yes (Echo default) |

## Provider-Specific Cost Control

Each provider type requires a different cost control strategy:

| Provider type | Cost control | aegis-agent reference |
|---|---|---|
| Per-token | Quota ledger (token count), per-session cap, retry limit | Quota ledger, `http_token_cost` |
| Per-request | Request counter, rate limit | Not implemented (Echo has no requests) |
| Per-hour | Idle detection (shut down when idle), auto-scaling | Not implemented (local-first) |
| Subscription | Usage tracking against cap, overage alert | Quota ledger (monthly allowance) |
| Local (Echo) | None needed (zero cost) | Echo default |
| Local (Ollama) | None needed (zero marginal cost) | Ollama adapter, fallback to Echo |

## Provider Failover Protocol

PROTOCOL 10.1: Provider failover for a production agent system.

1. Monitor the primary provider's health (reachability, error rate, latency).
2. When the primary provider's health degrades (error rate above 5% or latency above 30s), trigger the failover.
3. Switch the HTTP adapter to the secondary provider (if configured) or to the local model (Ollama) or to Echo.
4. If switching to a secondary provider, verify the secondary provider's health before routing traffic to it.
5. If switching to Ollama, verify the local model is running and responsive.
6. If switching to Echo, inform the operator that the system is in degraded mode (zero-cost, reduced capability).
7. Continue operating on the failover provider until the primary provider recovers.
8. Monitor the primary provider's health for recovery (error rate below 1%, latency below 10s).
9. When the primary provider recovers, switch back to the primary provider.
10. Document the failover event, its duration, its cause, and its resolution in the audit trail.

## Provider Selection Checklist

- [ ] The usage pattern is analyzed (light, moderate, heavy, constant, intermittent).
- [ ] The capability requirement is identified (model size, context window, tool calling).
- [ ] The cost tolerance is determined (fixed budget, variable budget, zero cost).
- [ ] The provider type is selected based on the decision framework.
- [ ] The provider's pricing model is documented and the monthly cost is projected.
- [ ] The cost control strategy for the selected provider type is implemented.
- [ ] The provider failover protocol is documented and tested.
- [ ] The provider's rate limits are documented and the rate limiter is configured.
- [ ] The provider's API key is stored in the environment or the data directory, not in the git tree.
- [ ] The provider's capability is tested with the agent's actual tasks before deployment.

KEY: Chapter summary -- the four provider economic profiles (per-token, per-request, per-hour, subscription) each have distinct cost scaling, capability ranges, and runaway risks, and the provider selection depends on the usage pattern, capability requirement, and cost tolerance, with the aegis-agent project supporting per-token (HTTP adapter), per-hour (Ollama adapter), and zero-cost (Echo default) providers and the quota ledger providing the cost control for all paid providers.


# Deployment Lifecycle and Signing {{#ch-lifecycle}}

OBJECTIVES: Define the deployment lifecycle for a production agent system from development to distribution. || Explain how code signing, notarization, and packaging affect deployment trust. || Provide protocols for each lifecycle stage. || Describe the aegis-agent deployment lifecycle as a reference implementation.

## Why the Deployment Lifecycle Matters

The deployment lifecycle is the sequence of stages that a production agent system passes through from development to distribution: development, testing, packaging, signing, distribution, installation, and operation. Each stage has its own controls, its own verification, and its own failure modes. A system that skips a stage (e.g., signing) ships without the trust guarantee that the stage provides, and a system that fails a stage's verification (e.g., a failed audit) must not proceed to the next stage.

### How it is executed

This chapter defines seven lifecycle stages, their controls, their verification, and their failure modes. For each stage, the chapter provides a protocol and a checklist. The stages are: development, testing, packaging, signing, distribution, installation, and operation.

## Stage 1: Development

The development stage is where the agent's code is written, reviewed, and committed. The controls for this stage are: linting, type checking, and code review. The verification is: the code passes the linter, the type checker, and the reviewer's scrutiny.

**Why this exists.** The development stage exists because the agent's behavior is determined by its code, and code that is not linted, not type-checked, and not reviewed is code that may contain bugs that manifest as deployment failures, cost runaways, or security vulnerabilities.

**How it is executed.** The aegis-agent project uses ruff for linting and pytest for testing. The CI workflow (`.github/workflows/ci.yml`) runs `ruff check` and `pytest -q` on Python 3.11 for every push and pull request to main. The development stage's verification is: the CI workflow passes.

## Stage 2: Testing

The testing stage is where the agent's behavior is verified against its specification. The controls for this stage are: unit tests, integration tests, and end-to-end tests. The verification is: all tests pass.

**Why this exists.** The testing stage exists because the agent's behavior is probabilistic and its cost is stochastic, and a test suite that does not cover the cost and quota paths is a test suite that cannot verify the system's cost control.

**How it is executed.** The aegis-agent project's test suite covers the agent's behavior, the quota system, the entitlement system, the approval gate, the path caging, and the secret redaction. The tests are run with `pytest -q` and the CI workflow enforces them on every push and pull request.

## Stage 3: Packaging

The packaging stage is where the agent's code is assembled into a distributable artifact. The controls for this stage are: the pack script, the manifest, and the SBOM. The verification is: the artifact is self-contained, starts without external dependencies, and the SBOM is present.

**Why this exists.** The packaging stage exists because the operator should not need a development environment to run the agent. A packaged artifact that starts with a single script and contains all dependencies is an artifact that can be deployed to any machine, not just a developer's machine.

**How it is executed.** The aegis-agent project packages the agent through `scripts/pack_local_operator.sh`, which builds a self-contained `dist/aegis-local-operator/` folder. The packed folder starts without git, Hermes, or VS Code; it contains `start_operator.sh`, `INSTALL.md`, and no `_directive.txt` or `.git`. The pack root start path is `./start_operator.sh` at the pack root; copy the folder into the operator home, not Shared, if Shared is not writable. The SBOM (CycloneDX JSON) is generated on every successful build when `requirements.lock` is present and lists every Python package and bundled font with SHA-256 hashes.

## Stage 4: Signing

The signing stage is where the packaged artifact is cryptographically signed to establish its provenance. The controls for this stage are: code signing with a Developer ID, notarization with Apple's notary service, and stapling the notary ticket. The verification is: the signature is valid, the notary ticket is stapled, and the staple is validated.

**Why this exists.** The signing stage exists because the operator needs to trust that the artifact they are installing is the artifact that the developer produced, not a modified version. A signature establishes provenance: the artifact was signed by the developer's key, and any modification invalidates the signature. Without signing, the operator cannot distinguish the authentic artifact from a tampered one.

**How it is executed.** The aegis-agent project signs the artifact through `scripts/codesign_operator.sh`, which signs only when a Developer ID Application identity is present in the keychain. Without the identity, the script prints `UNSIGNED` and exits 0. After signing, it runs `codesign --verify --deep --strict` and prints `SIGNED: identity` only if verify exits 0. When `AEGIS_NOTARY_PROFILE` is set, the script submits to notarytool with that keychain profile, waits for Apple to report Accepted, and runs `stapler staple` then `stapler validate`. It prints `NOTARY_SKIPPED` and exits 0 when the profile is absent. Without a staple ticket, the shipped tree is not claimed as Apple-accepted.

The following table shows the signing states and their implications:

| State | Signature | Notary ticket | Operator trust | Implication |
|---|---|---|---|---|
| UNSIGNED | No | No | None | Operator must verify manually |
| SIGNED | Yes | No | Partial (identity but not notary) | Gatekeeper may warn |
| SIGNED + NOTARY | Yes | Yes | Full (Apple-verified) | Gatekeeper accepts |
| SIGNED + NOTARY + STAPLE | Yes | Yes (stapled) | Full + offline-verified | Gatekeeper accepts offline |

## Stage 5: Distribution

The distribution stage is where the signed artifact is delivered to the operator. The controls for this stage are: the distribution channel, the integrity check, and the delivery verification. The verification is: the operator receives the artifact, verifies its integrity, and installs it.

**Why this exists.** The distribution stage exists because the artifact must reach the operator without modification, and a distribution channel that does not guarantee integrity (e.g., an unencrypted download) is a channel that can be intercepted and tampered with.

**How it is executed.** The aegis-agent project distributes the artifact through direct file copy (the operator copies the packed folder from a shared location or a USB drive). The integrity is verified by the code signature (the operator's macOS verifies the signature on launch). A cloud-distributed artifact would use a signed download URL with a checksum verification.

## Stage 6: Installation

The installation stage is where the operator installs the artifact on their machine. The controls for this stage are: the installer script, the venv creation, and the start script. The verification is: the agent starts and the operator page is accessible.

**Why this exists.** The installation stage exists because the operator needs a simple, repeatable procedure to install the agent, and an installation that requires manual steps (e.g., creating a venv, installing dependencies) is an installation that is prone to user error.

**How it is executed.** The aegis-agent project installs through the Layer-3 installer folder (`dist/AegisOperator-mac`), built by `scripts/build_mac_installer.sh`. The `Install.command` copies `aegis-local-operator` into `$HOME` and creates the venv when missing. The installer is unsigned; Terminal still starts the engine; no git repo is required on the operator account. The uninstall script leaves `$HOME/.aegis` in place, preserving the operator's data across reinstalls.

The 2026-09-13 amin Mac installer-path trial documented in the aegis-agent README provides a concrete example: the amin Mac account copied unsigned `dist/AegisOperator-mac` from Shared after `chmod a+rX`, ran `Install.command --replace`, then created a local `python3.11` venv and `pip install -e .` because `Install.command` does not create `.venv`. `start_operator.sh` bound `AEGIS_DATA_DIR=/Users/amin/.aegis` on `127.0.0.1:8741` and did not open Safari. The unsigned installer is not one-click; Terminal venv is still required.

## Stage 7: Operation

The operation stage is where the agent is running and the operator is using it. The controls for this stage are: the monitoring system (Chapter 9), the runbooks (Chapter 5), the quota system (Chapter 3), and the cost optimization (Chapter 8). The verification is: the system is operating within its cost, performance, and health targets.

**Why this exists.** The operation stage exists because the deployment does not end at installation; it continues through the system's operational life, and the operational controls (monitoring, runbooks, quotas, optimization) are what keep the system within its targets over time.

**How it is executed.** The aegis-agent project operates through the `start_operator.sh` script, which starts the engine on 127.0.0.1:8741 with `AEGIS_DATA_DIR=$HOME/.aegis`. The operator interacts with the agent through the operator page, which shows the engine status, the entitlement state, the approved actions, and the Echo-limited state. The `Quit engine` button POSTs `/api/v1/twin/quit`, which sends SIGTERM to the process on 8741. A non-local caller is a typed deny; `start_operator.sh` remains the sole start path.

## Deployment Lifecycle Protocol

PROTOCOL 11.1: Deployment lifecycle for a production agent system.

1. **Develop**: write the code, run the linter (`ruff check`), run the type checker.
2. **Test**: run the test suite (`pytest -q`), verify all tests pass.
3. **Package**: run the pack script (`pack_local_operator.sh`), verify the artifact is self-contained.
4. **Sign**: run the codesign script (`codesign_operator.sh`), verify the signature and notary ticket.
5. **Distribute**: copy the signed artifact to the distribution channel, verify the integrity.
6. **Install**: run the installer (`Install.command`), verify the agent starts and the operator page is accessible.
7. **Operate**: start the agent (`start_operator.sh`), monitor the cost, quota, performance, and health.
8. **Verify**: at each stage, run the stage-specific verification and do not proceed if the verification fails.
9. **Document**: record the lifecycle stage, the verification result, and any issues encountered.
10. **Rollback**: if any stage fails, rollback to the previous stage and do not proceed until the issue is resolved.

## Deployment Lifecycle Checklist

- [ ] The development stage's linter and type checker pass.
- [ ] The testing stage's test suite passes.
- [ ] The packaging stage's artifact is self-contained and starts without external dependencies.
- [ ] The signing stage's signature is valid and the notary ticket is stapled (if applicable).
- [ ] The distribution stage's integrity is verified.
- [ ] The installation stage's agent starts and the operator page is accessible.
- [ ] The operation stage's monitoring, runbooks, quotas, and cost optimization are in place.
- [ ] Each stage's verification is run and the result is documented.
- [ ] The lifecycle is documented from development through operation.
- [ ] The rollback plan is documented for each stage.

## The aegis-agent Deployment Lifecycle as Reference

The following table maps the aegis-agent deployment lifecycle to the seven stages:

| Stage | aegis-agent implementation | Verification |
|---|---|---|
| Development | `ruff check` + `pytest -q` on Python 3.11 | CI workflow passes |
| Testing | `pytest -q` with `tests/` directory | All tests pass |
| Packaging | `scripts/pack_local_operator.sh` | Artifact starts without git/Hermes/VS Code |
| Signing | `scripts/codesign_operator.sh` | `SIGNED: identity` or `UNSIGNED` |
| Distribution | Direct file copy | Code signature verified on launch |
| Installation | `dist/AegisOperator-mac/Install.command` | Agent starts on 127.0.0.1:8741 |
| Operation | `scripts/start_operator.sh` | Operator page accessible, engine health 200 |

The aegis-agent deployment lifecycle is a concrete reference for each stage: the CI workflow enforces development and testing, the pack script enforces packaging, the codesign script enforces signing, the installer enforces installation, and the start script enforces operation. Each stage has a script that can be run independently, and each stage's verification is a concrete check (CI pass, artifact start, signature valid, agent health 200).

## Entitlement Lifecycle

The entitlement lifecycle is a specialized sub-lifecycle within the deployment lifecycle that manages the agent's tier and quota. The entitlement file controls whether the agent operates in the full tier (with the configured model) or the Echo-limited tier (zero-cost, reduced capability). The entitlement lifecycle has four stages: issuance, verification, operation, and renewal.

**Issuance.** The entitlement is issued by `scripts/issue_entitlement.py`, which writes a signed `entitlement.json` under `AEGIS_DATA_DIR`. The entitlement specifies the tier, the expiry date, and the tenant binding. The signature prevents tampering: a modified entitlement file is detected by the signature check and the agent stays in Echo-limited mode.

**Verification.** The entitlement is verified on every interaction: the agent reads the file, checks the signature, checks the expiry, and checks the tenant binding. If any check fails, the agent stays in Echo-limited mode. The operator page shows the entitlement state: the tier and expiry if valid, or the Echo-limited phrase if the file is missing, expired, mutated, or bound to another tenant.

**Operation.** During operation, the entitlement determines the agent's tier: the full tier (with the configured model and quota) or the Echo-limited tier (zero-cost, reduced capability). The quota ledger at `quota.json` tracks the monthly allowance and decrements it per completion. When the remaining quota reaches zero, the agent stays on Echo regardless of the entitlement tier.

**Renewal.** When the entitlement expires, the operator renews it by running `scripts/issue_entitlement.py` again to write a new signed file with a new expiry date. The `AEGIS_LICENSE_STATUS_URL` is a labeled GET (default off) that allows a remote host to confirm the entitlement status or report unreachable; it never unlocks a tier when the local file is missing, expired, mutated, or bound to another tenant. No payments live in core; no license host is deployed.

The following table shows the entitlement states and their effects:

| Entitlement state | Cause | Agent behavior | Operator page |
|---|---|---|---|
| Valid | File present, signed, not expired, tenant-matched | Full tier with configured model | Shows tier and expiry |
| Missing | File not found | Echo-limited | "Echo-limited (missing_file)" |
| Expired | Expiry date passed | Echo-limited | "Echo-limited (expired)" |
| Mutated | Signature mismatch | Echo-limited | "Echo-limited (mutated)" |
| Wrong tenant | Tenant ID mismatch | Echo-limited | "Echo-limited (wrong_tenant)" |

## Entitlement Protocol

PROTOCOL 11.2: Entitlement management for a production agent system.

1. Issue the entitlement with `scripts/issue_entitlement.py`, specifying the tier, the expiry date, and the tenant.
2. Verify the entitlement is valid: check the signature, the expiry, and the tenant binding.
3. Verify the operator page shows the correct tier and expiry.
4. Set a reminder for the expiry date to renew proactively.
5. When the entitlement expires, renew it by running `issue_entitlement.py` again.
6. If the `AEGIS_LICENSE_STATUS_URL` is set, verify the remote status check confirms the local entitlement.
7. If the remote reports unreachable, verify the local entitlement is still valid (the remote cannot unlock a tier).
8. Document the entitlement issuance, renewal, and any expiry events in the audit trail.
9. Verify the quota ledger is consistent with the entitlement tier (the quota should match the tier's allowance).
10. Test the entitlement expiry behavior by setting the expiry to a past date and verifying the agent degrades to Echo-limited.

KEY: Chapter summary -- the seven deployment lifecycle stages (development, testing, packaging, signing, distribution, installation, operation) and the four entitlement lifecycle stages (issuance, verification, operation, renewal) together define the end-to-end deployment process for a production agent system, with the aegis-agent project providing concrete scripts and verification for each stage and the entitlement system providing the access control that ties the deployment to the operator's tier and quota.


# Cloud Deployment Patterns for Local-First Agents {{#ch-cloud-local-first}}

OBJECTIVES: Describe how a local-first agent like aegis-agent can be deployed in a cloud environment without abandoning its local-first principles. || Explain the separation between the local product and the cloud demo. || Provide protocols for maintaining the local-first invariant in a cloud context. || Describe the cloud demo as a visibility tool, not a production deployment.

## Why Local-First Agents Need a Cloud Strategy

A local-first agent is designed to run on the operator's machine, with data under a home directory and no network calls by default. But a local-first agent may also need a cloud presence: a demo for visibility, a documentation site, or a health-check endpoint that confirms the system is operational. The cloud strategy for a local-first agent is not to deploy the agent in the cloud; it is to deploy a representation of the agent in the cloud that does not compromise the local-first principles.

The key principle is the separation between the product and the demo. The product is the local-first agent running on the operator's machine. The demo is a cloud-hosted representation that shows the agent's capabilities without carrying the operator's data. The demo uses Echo (zero-cost), not the operator's paid model. The demo stores no persistent state on the cloud disk. The demo rejects sensitive inputs (e.g., raw GitHub PATs). The demo is a visibility tool, not a production deployment.

### How it is executed

This chapter defines the cloud deployment patterns for a local-first agent, the separation between product and demo, and the protocols for maintaining the local-first invariant. The patterns are: cloud demo with Echo, cloud demo with health check, cloud demo with input rejection, and cloud documentation site.

## Pattern 1: Cloud Demo with Echo

The cloud demo with Echo is a cloud-hosted instance of the agent that uses the Echo provider (zero-cost, zero-network) as the default model. The demo shows the agent's UI, its approval gate, its specialist proposals, and its receipts, but it does not call a paid model and does not store the operator's data on the cloud disk.

**Why this exists.** The cloud demo with Echo exists because the operator (or a potential operator) needs to see the agent's capabilities without installing it locally. A demo that runs on the cloud and uses Echo shows the agent's UI and workflow without incurring token costs or requiring a local installation. The demo is a sales tool, not a production deployment.

**How it is executed.** The aegis-agent project deploys a cloud demo on Render at `https://aegis-agent-haka.onrender.com` with an instance class of `0.5c-512mb` (a paid plan, not the old free plan). The demo uses Echo as the default provider; no cloud LLM is wired unless the operator sets an HTTP adapter. The demo's data stays under `$HOME/.aegis` on the operator's machine, not on the Render disk. The demo is accessible from a web browser, but it does not carry the operator's state or credentials.

The following table shows the cloud demo properties:

| Property | Cloud demo value | Local product value |
|---|---|---|
| Model provider | Echo (zero-cost) | Echo or paid (operator's choice) |
| Data storage | Ephemeral (Render disk) | Durable (`$HOME/.aegis`) |
| Credentials | None (no API keys) | Local env or data dir |
| Network calls | None (Echo only) | Optional (HTTP adapter) |
| Cost | Instance fee only | Zero (Echo) or quota-bounded |
| Reachability | Public URL | Local (127.0.0.1:8741) |

## Pattern 2: Cloud Demo with Health Check

The cloud demo with health check is a cloud-hosted endpoint that reports the agent's health status. The health check is a simple HTTP endpoint that returns 200 if the agent is running and 503 if it is not. The health check does not expose any data; it only reports the operational state.

**Why this exists.** The health check exists because the operator (or a monitoring system) needs to know whether the cloud demo is operational. A health check that returns 200 confirms the demo is running; a health check that returns 503 or times out indicates the demo is down. The health check is a visibility tool, not a data endpoint.

**How it is executed.** The aegis-agent project implements a `/health` endpoint that the operator page probes to determine the engine status. The live demo at `https://aegis-agent-haka.onrender.com` has health 200 observed 2026-09-15. The operator page shows an "Engine offline" banner when the local `/health` probe fails, which is local health, not a cloud SLA.

## Pattern 3: Cloud Demo with Input Rejection

The cloud demo with input rejection is a cloud-hosted instance that rejects sensitive inputs to prevent the operator from inadvertently sending credentials to the cloud. The demo rejects raw GitHub PATs, API keys, and other sensitive inputs on its public endpoints.

**Why this exists.** The input rejection exists because the cloud demo is public, and a public endpoint that accepts sensitive inputs is a security risk. An operator who enters their GitHub PAT on the public demo is sending their credential to the cloud, which is exactly the data residency violation that the local-first topology is designed to prevent. The input rejection makes the demo safe: it refuses the sensitive input and informs the operator that the local instance (127.0.0.1:8741) is the correct endpoint for sensitive operations.

**How it is executed.** The aegis-agent project's public Render demo rejects raw GitHub PAT ingestion on `/api/v1/twin/observe/github`. The operator twin is the local page at 127.0.0.1:8741, not the public demo. This means the public demo is safe to share (it does not accept credentials) and the local instance is the authoritative endpoint (it does).

## Pattern 4: Cloud Documentation Site

The cloud documentation site is a cloud-hosted website that hosts the agent's documentation, README, and API docs. The documentation site does not run the agent; it only serves static documentation. The documentation site is a visibility tool that helps potential operators learn about the agent before installing it.

**Why this exists.** The documentation site exists because the agent's documentation needs to be publicly accessible for potential operators to evaluate the agent, and hosting the documentation on a cloud site (e.g., GitHub Pages) is the standard approach for open-source projects.

**How it is executed.** The aegis-agent project hosts its documentation on GitHub at `https://github.com/aminazimi42-coder/aegis-agent`. The README, the API docs, and the interactive API docs (at `http://127.0.0.1:8000/docs` when the server is running) are all documentation, not the agent itself. The documentation site is a reference, not a deployment.

## Maintaining the Local-First Invariant in the Cloud

The local-first invariant is the property that the operator's data stays on the operator's machine and is not sent to any external service. The cloud deployment patterns above maintain this invariant by ensuring that the cloud presence (demo, health check, documentation) does not carry the operator's data:

1. **Echo default**: the cloud demo uses Echo, which does not send data to a model provider.
2. **No persistent state**: the cloud demo's state is ephemeral and is not the operator's state.
3. **Input rejection**: the cloud demo rejects sensitive inputs to prevent data leakage.
4. **Local authority**: the local instance (127.0.0.1:8741) is the authoritative endpoint, not the cloud demo.
5. **Documentation only**: the documentation site serves static content and does not run the agent.

The following table shows how each pattern maintains the local-first invariant:

| Pattern | Data sent to cloud | Operator's credentials | Operator's state | Local-first invariant |
|---|---|---|---|---|
| Cloud demo with Echo | No (Echo is local) | No | No (ephemeral) | Maintained |
| Health check | No (status only) | No | No | Maintained |
| Input rejection | No (rejected) | No (rejected) | No | Maintained |
| Documentation site | No (static content) | No | No | Maintained |

## Cloud Deployment Protocol for Local-First Agents

PROTOCOL 12.1: Cloud deployment for a local-first agent system.

1. Deploy the cloud demo with Echo as the default provider (zero-cost, zero-network).
2. Configure the instance class to match the demo's resource needs (e.g., `0.5c-512mb`).
3. Deploy the health check endpoint (`/health`) and verify it returns 200 when the demo is running.
4. Configure input rejection for sensitive inputs (GitHub PATs, API keys) on all public endpoints.
5. Verify the cloud demo does not store persistent state on the cloud disk.
6. Verify the cloud demo does not call a paid model (Echo only).
7. Verify the cloud demo does not expose the operator's credentials or state.
8. Document the separation between the cloud demo (visibility) and the local product (production).
9. Document the local instance as the authoritative endpoint (127.0.0.1:8741).
10. Monitor the cloud demo's health and cost (instance fee only, no token cost).

## Cloud Deployment Checklist for Local-First Agents

- [ ] The cloud demo uses Echo as the default provider (zero-cost).
- [ ] The cloud demo does not store persistent state on the cloud disk.
- [ ] The cloud demo rejects sensitive inputs (GitHub PATs, API keys).
- [ ] The health check endpoint returns 200 when the demo is running.
- [ ] The local instance (127.0.0.1:8741) is documented as the authoritative endpoint.
- [ ] The cloud demo's instance class is appropriate (not the free plan if it causes cold starts).
- [ ] The cloud demo does not call a paid model unless explicitly configured by the operator.
- [ ] The cloud demo's cost is the instance fee only (no token cost).
- [ ] The separation between cloud demo (visibility) and local product (production) is documented.
- [ ] The cloud demo is monitored for health and availability.

KEY: Chapter summary -- the four cloud deployment patterns for local-first agents (cloud demo with Echo, health check, input rejection, documentation site) each maintain the local-first invariant by ensuring that the cloud presence does not carry the operator's data, credentials, or state, and the aegis-agent project's Render demo is a concrete reference that uses Echo, rejects GitHub PATs, stores no persistent state, and documents the local instance as the authoritative endpoint.
