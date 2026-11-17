#!/usr/bin/env python3
"""Generate content.md with exactly 1000 senior-engineer AI prompts."""
import os

OUT = os.path.join(os.path.dirname(__file__), "content.md")

# ── structure: (chapter_title, [(section_title, count), ...])
CHAPTERS = [
    ("Architecture-Level System Design and Distributed Systems", [
        ("Distributed Systems Architecture", 30),
        ("Microservices and Service Decomposition", 30),
        ("Data Architecture and Storage Strategy", 30),
        ("API Design and Contract Engineering", 30),
        ("Event-Driven Architecture Patterns", 30),
        ("System Integration and Boundary Design", 30),
    ]),
    ("Security, Governance, and Prompt-Injection Defense", [
        ("Prompt Injection Defense Mechanisms", 30),
        ("Authentication and Authorization for AI APIs", 30),
        ("Data Privacy and Regulatory Compliance", 30),
        ("Audit Logging and Governance Frameworks", 30),
        ("Threat Modeling for AI Systems", 25),
        ("Secure Deployment and Supply Chain", 25),
    ]),
    ("Production Code Generation, Review, and Refactoring", [
        ("Code Generation Patterns and Scaffolding", 30),
        ("Code Review and Quality Assurance", 30),
        ("Refactoring Strategies for Legacy Systems", 30),
        ("Testing and Validation Approaches", 30),
        ("Technical Debt Management", 25),
        ("Code Migration and Modernization", 25),
    ]),
    ("Agentic Multi-Step Workflows and Tool-Use Loops", [
        ("Agent Design and Orchestration Patterns", 30),
        ("Tool Selection and Integration Strategy", 30),
        ("Multi-Agent Coordination Protocols", 30),
        ("Human-in-the-Loop System Design", 30),
        ("State Management and Persistence", 25),
        ("Agent Evaluation and Debugging", 25),
    ]),
    ("Performance, Cost Optimization, and Observability", [
        ("Inference Performance Tuning", 30),
        ("Cost Optimization Strategies", 30),
        ("Monitoring and Observability Design", 30),
        ("Token Efficiency and Context Management", 30),
        ("Caching and Latency Reduction", 20),
        ("Telemetry and Alerting Systems", 20),
    ]),
    ("Reliability, Failure Modes, and Scaling", [
        ("Failure Analysis and Resilience Patterns", 30),
        ("Scaling Strategies for AI Workloads", 30),
        ("Error Handling and Recovery Procedures", 30),
        ("Disaster Recovery and Business Continuity", 30),
        ("Incident Response for AI Systems", 30),
    ]),
]

# We'll inline the generation in main().


# ── Prompt generators per section ──
# Each returns a list of (title, body) tuples.

def _p(idx, title, body):
    return (title, body)

def gen_1_1(n):
    prompts = []
    contexts = [
        ("Design a consensus protocol", "Raft variant", "geo-replicated cluster", "network partition tolerance"),
        ("Specify a leader election strategy", "Bully algorithm variant", "distributed cache", "split-brain prevention"),
        ("Design a quorum system", "read-repair protocol", "Cassandra-style ring", "tunable consistency levels"),
        ("Architect a vector-clock scheme", "conflict resolution policy", "multi-region database", "causal consistency guarantees"),
        ("Design a gossip protocol", "membership detection", "peer-to-peer node discovery", "failure detection latency"),
        ("Specify a hybrid logical clock", "event ordering guarantee", "geo-distributed event log", "wall-clock skew bounds"),
        ("Design a CRDT for a counter", "merge semantics", "eventually consistent store", "concurrent update safety"),
        ("Architect a sharding strategy", "consistent hashing ring", "hot-shard mitigation", "rebalancing under load"),
        ("Design a distributed lock service", "fencing token strategy", "resource coordination cluster", "deadlock prevention"),
        ("Specify a write-ahead log protocol", "replication pipeline", "transactional key-value store", "durability under crash"),
        ("Design a split-brain resolution procedure", "witness quorum", "storage cluster", "automatic merge policy"),
        ("Architect a multi-leader replication topology", "conflict-free merge", "global database", "write latency targets"),
        ("Design a heartbeat protocol", "failure detector sensitivity", "service mesh", "Phi-Accrual tuning"),
        ("Specify a distributed snapshot algorithm", "consistent cut", "stream processing pipeline", "exactly-once semantics"),
        ("Design a circuit breaker pattern", "half-open probing", "microservice mesh", "cascading failure prevention"),
        ("Architect a bulkhead isolation strategy", "thread pool partitioning", "payment processing service", "resource exhaustion prevention"),
        ("Design a leader-follower replication scheme", "log shipping mechanism", "PostgreSQL cluster", "zero-data-loss failover"),
        ("Specify a CAP tradeoff decision framework", "partition tolerance priority", "financial transaction system", "regulatory compliance impact"),
        ("Design a gossip-based membership protocol", "suspicion level tuning", "service discovery layer", "false positive minimization"),
        ("Architect a two-phase commit coordinator", "participant timeout strategy", "inventory reservation service", "blocking failure recovery"),
        ("Design a saga orchestration pattern", "compensating transaction design", "order fulfillment pipeline", "eventual consistency boundary"),
        ("Specify a distributed semaphore", "fairness guarantee", "rate-limited API gateway", "priority inversion handling"),
        ("Design a partitioning key selector", "hotspot avoidance", "time-series database", "write amplification reduction"),
        ("Architect a read-replica routing layer", "staleness bound", "globally distributed cache", "read-your-writes consistency"),
        ("Design a distributed trace propagation scheme", "context header format", "microservice request chain", "sampling strategy"),
        ("Specify a backpressure mechanism", "queue depth threshold", "event ingestion pipeline", "memory pressure prevention"),
        ("Design a lease-based coordination protocol", "renewal strategy", "distributed task scheduler", "clock drift tolerance"),
        ("Architect a multi-region active-active deployment", "conflict resolution window", "global document store", "RPO and RTO targets"),
        ("Design a consistent hashing migration plan", "virtual node count", "KV store resharding", "minimized key movement"),
        ("Specify a distributed counter with CAS", "optimistic concurrency window", "shared counter service", "retry storm prevention"),
    ]
    for i, (action, variant, system, concern) in enumerate(contexts[:n], 1):
        prompts.append(_p(i,
            f"Distributed Coordination {i}",
            f"You are a principal distributed systems architect. {action} using a {variant} for a {system}. Address {concern}, failure mode handling, and operational runbook entries. Produce a design document with sequence diagrams described in text and a tradeoff matrix."
        ))
    return prompts

def gen_1_2(n):
    prompts = []
    items = [
        ("Decompose a monolithic application", "service boundary criteria", "order management platform", "data ownership separation"),
        ("Design a service mesh integration", "sidecar proxy configuration", "polyglot microservice fleet", "cross-cutting concern delegation"),
        ("Specify an anti-corruption layer", "domain translation mapping", "legacy ERP integration", "bounded context enforcement"),
        ("Design a strangler fig migration", "routing rule increments", "enterprise billing system", "rollback capability"),
        ("Architect a CQRS read model", "materialized view projection", "high-read product catalog", "eventual consistency window"),
        ("Design a service template", "boilerplate elimination", "standardized microservice scaffold", "onboarding acceleration"),
        ("Specify a domain event taxonomy", "event naming convention", "e-commerce platform", "downstream consumer clarity"),
        ("Design a saga-based distributed transaction", "compensation sequence", "travel booking workflow", "partial failure recovery"),
        ("Architect a service dependency map", "circular dependency detection", "payment orchestration layer", "deployment ordering"),
        ("Design an API gateway aggregation", "request batching strategy", "mobile backend", "latency reduction target"),
        ("Specify a service ownership contract", "team boundary alignment", "platform engineering org", "on-call responsibility clarity"),
        ("Design a backend-for-frontend pattern", "data shaping per client", "multi-channel retail API", "over-fetching elimination"),
        ("Architect a choreography workflow", "event-driven orchestration", "insurance claims pipeline", "no central coordinator"),
        ("Design a service versioning scheme", "backward compatibility window", "public REST API", "deprecation timeline"),
        ("Specify a shared library extraction", "cross-service utility", "common authentication module", "versioning strategy"),
        ("Design a feature flag rollout plan", "percentage-based canary", "recommendation service", "instant rollback capability"),
        ("Architect a service mesh observability layer", "distributed tracing injection", "gRPC microservice cluster", "latency percentile tracking"),
        ("Design a database-per-service strategy", "schema ownership boundary", "user profile service", "join elimination tradeoff"),
        ("Specify an event sourcing pattern", "event store schema", "banking ledger service", "audit trail completeness"),
        ("Design a service degradation strategy", "graceful feature shedding", "social media feed service", "partial outage survival"),
        ("Architect a bulkhead thread pool", "isolation per tenant", "multi-tenant email service", "noisy neighbor prevention"),
        ("Design a contract testing pipeline", "Pact-style verification", "consumer-driven microservices", "breaking change detection"),
        ("Specify a service mesh traffic control", "canary routing weights", "progressive delivery pipeline", "automated promotion gate"),
        ("Design a distributed transaction outbox", "reliable event publishing", "order service database", "dual-write elimination"),
        ("Architect a service template repository", "cookiecutter scaffold", "Go microservice stack", "CI pipeline inclusion"),
        ("Design a domain-driven bounded context", "aggregate root boundary", "shipping logistics platform", "invariant protection"),
        ("Specify an idempotency key scheme", "duplicate request detection", "payment processing endpoint", "retry safety guarantee"),
        ("Design a service-level agreement monitor", "latency budget enforcement", "API platform", "error budget burn rate"),
        ("Architect a multi-protocol gateway", "REST to gRPC translation", "legacy SOAP migration", "protocol adapter pattern"),
        ("Design a service mesh mTLS rollout", "phased certificate distribution", "zero-downtime migration", "mixed-mode coexistence"),
    ]
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        prompts.append(_p(i,
            f"Microservice Decomposition {i}",
            f"You are a senior platform architect. {action} with {variant} for a {system}. Consider {concern}, team autonomy boundaries, and deployment independence. Deliver a decision record with pros, cons, and a migration timeline."
        ))
    return prompts

def gen_1_3(n):
    prompts = []
    items = [
        ("Design a polyglot persistence strategy", "data store selection matrix", "enterprise analytics platform", "query pattern alignment"),
        ("Specify a data partitioning scheme", "range versus hash partitioning", "time-series telemetry store", "query locality optimization"),
        ("Design a read replica topology", "geo-distributed read path", "global user profile service", "read latency minimization"),
        ("Architect a data warehouse schema", "star schema modeling", "retail analytics reporting", "slow-changing dimension handling"),
        ("Design a cache-aside layer", "invalidation strategy", "product catalog service", "cache stampede prevention"),
        ("Specify a data lifecycle policy", "hot-warm-cold tiering", "IoT sensor data lake", "storage cost reduction"),
        ("Design an event store schema", "append-only log optimization", "audit trail system", "replay capability guarantee"),
        ("Architect a CQRS projection", "read model synchronization", "search index population", "eventual consistency tolerance"),
        ("Design a database connection pool", "tenant-aware allocation", "multi-tenant SaaS platform", "connection exhaustion prevention"),
        ("Specify a data consistency model", "eventual versus strong", "financial transaction ledger", "anomaly detection tolerance"),
        ("Design a materialized view strategy", "refresh frequency tradeoff", "reporting dashboard service", "staleness versus cost"),
        ("Architect a data sharding migration", "dual-write phase", "user-generated content platform", "zero-downtime resharding"),
        ("Design a write-behind cache", "write coalescing strategy", "high-throughput counter service", "durability window tradeoff"),
        ("Specify a data archiving procedure", "cold storage transition", "compliance document repository", "retention policy enforcement"),
        ("Design a database indexing plan", "composite index selection", "search-heavy query workload", "write amplification balance"),
        ("Architect a data replication topology", "multi-master conflict resolution", "collaborative document editor", "operational transform design"),
        ("Design a change data capture pipeline", "log-based replication", "OLTP to analytics warehouse", "transformation orchestration"),
        ("Specify a data quality monitoring suite", "anomaly detection rules", "machine learning feature store", "drift alert threshold"),
        ("Design a storage cost optimization plan", "compression strategy", "blob storage platform", "access frequency tiering"),
        ("Architect a graph database query layer", "traversal optimization", "social network relationship engine", "depth-limited path finding"),
        ("Design a database failover procedure", "automatic primary promotion", "critical transaction database", "RPO of zero guarantee"),
        ("Specify a data versioning scheme", "immutable snapshot strategy", "ML training dataset registry", "reproducibility guarantee"),
        ("Design a columnar storage layout", "sort key selection", "analytics query engine", "scan reduction target"),
        ("Architect a data lake catalog", "metadata management layer", "multi-source ingestion pipeline", "schema evolution handling"),
        ("Design a database migration runner", "forward and rollback scripts", "zero-downtime schema change", "shadow table pattern"),
        ("Specify a data governance framework", "lineage tracking requirement", "regulated financial data platform", "access audit completeness"),
        ("Design a read-through cache layer", "population strategy", "content delivery API", "origin protection target"),
        ("Architect a multi-tenant storage isolation", "row-level security policy", "SaaS application database", "query performance impact"),
        ("Design a data pipeline orchestration", "DAG dependency resolution", "ETL batch processing system", "failure retry semantics"),
        ("Specify a database capacity plan", "growth projection model", "user activity log store", "vertical versus horizontal scaling decision"),
    ]
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        prompts.append(_p(i,
            f"Data Architecture Design {i}",
            f"You are a principal data architect. {action} using {variant} for a {system}. Address {concern}, query performance targets, and operational overhead. Produce a schema diagram described in text plus a capacity model."
        ))
    return prompts

def gen_1_4(n):
    prompts = []
    items = [
        ("Design an API versioning strategy", "semantic versioning for REST", "public developer platform", "breaking change detection"),
        ("Specify a gRPC service contract", "proto3 schema definition", "internal microservice API", "backward compatibility rules"),
        ("Design a rate limiting strategy", "token bucket per tenant", "API gateway layer", "fair usage enforcement"),
        ("Architect a GraphQL schema", "N+1 query prevention", "federated data graph", "depth limiting protection"),
        ("Design an API pagination scheme", "cursor-based traversal", "large result set endpoint", "offset versus cursor tradeoff"),
        ("Specify an OpenAPI specification", "schema validation strictness", "RESTful product API", "client generation pipeline"),
        ("Design a webhook delivery system", "retry with exponential backoff", "event notification service", "at-least-once delivery guarantee"),
        ("Architect an API gateway routing layer", "path-based routing rules", "multi-service API platform", "latency budget enforcement"),
        ("Design an idempotency contract", "idempotency-key header", "payment creation endpoint", "duplicate submission prevention"),
        ("Specify a content negotiation strategy", "media type selection", "polyglot API consumers", "versioned representation support"),
        ("Design an API documentation pipeline", "auto-generated reference", "internal service catalog", "code sample freshness guarantee"),
        ("Architect a request validation layer", "schema-first validation", "JSON API ingress", "malformed payload rejection"),
        ("Design a long-polling endpoint", "connection timeout strategy", "real-time notification API", "resource cleanup guarantee"),
        ("Specify a batch API contract", "bulk operation semantics", "CRM integration endpoint", "partial success handling"),
        ("Design an API deprecation policy", "sunset header timeline", "legacy v1 REST endpoint", "migration assistance documentation"),
        ("Architect a server-sent events stream", "reconnection strategy", "live update notification channel", "event replay buffer design"),
        ("Design a field masking strategy", "sensitive field redaction", "PII-containing response body", "role-based field visibility"),
        ("Specify an error response taxonomy", "problem-details format", "RESTful error handling", "machine-readable error codes"),
        ("Design an API authentication flow", "OAuth 2.1 client credentials", "machine-to-machine service API", "token rotation strategy"),
        ("Architect a schema evolution plan", "additive change default", "protobuf service definition", "wire compatibility guarantee"),
        ("Design a request signing scheme", "HMAC payload verification", "internal API authentication", "replay attack prevention"),
        ("Specify a response compression strategy", "content encoding negotiation", "large JSON payload API", "bandwidth versus CPU tradeoff"),
        ("Design an API observability layer", "structured access logging", "REST service fleet", "latency percentile tracking"),
        ("Architect a protocol buffer migration", "field number reservation", "evolving gRPC contract", "unknown field handling"),
        ("Design a REST resource model", "hypermedia link relations", "discoverable API surface", "HATEOAS constraint enforcement"),
        ("Specify an API rate tier structure", "quota allocation per plan", "freemium developer API", "overage handling strategy"),
        ("Design a request correlation strategy", "trace context propagation", "distributed API call chain", "cross-service log joining"),
        ("Architect a WebSocket gateway", "connection lifecycle management", "bidirectional streaming API", "heartbeat and reconnection"),
        ("Design an API mock server", "contract-driven response generation", "consumer-driven development pipeline", "test data scenario support"),
        ("Specify a circuit breaker for API calls", "failure rate threshold", "downstream service dependency", "fallback response design"),
    ]
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        prompts.append(_p(i,
            f"API Contract Design {i}",
            f"You are a senior API architect. {action} with {variant} for a {system}. Consider {concern}, developer experience, and contract testing integration. Deliver a contract specification with examples and a testing checklist."
        ))
    return prompts

def gen_1_5(n):
    prompts = []
    items = [
        ("Design an event-driven architecture", "Kafka topic topology", "order processing pipeline", "event schema evolution"),
        ("Specify an event schema registry", "Avro compatibility rules", "streaming data platform", "backward read guarantee"),
        ("Design a saga event choreography", "compensation event design", "travel reservation system", "partial failure rollback"),
        ("Architect a CQRS event projection", "read model rebuild strategy", "search indexing service", "projection catch-up mechanism"),
        ("Design an event sourcing system", "snapshot frequency tradeoff", "banking account ledger", "event replay performance"),
        ("Specify a dead-letter queue strategy", "poison message handling", "message processing pipeline", "maximum retry boundary"),
        ("Design an event backbone", "topic partitioning strategy", "global event bus", "ordering guarantee scope"),
        ("Architect a stream processing topology", "windowing semantics", "real-time analytics engine", "late event handling"),
        ("Design an event notification service", "fan-out delivery pattern", "multi-subscriber notification hub", "delivery ordering guarantee"),
        ("Specify a compacted topic strategy", "key-based log compaction", "current-state lookup topic", "retention versus storage tradeoff"),
        ("Design an event replay mechanism", "time-travel query capability", "audit debug pipeline", "throughput isolation guarantee"),
        ("Architect an event storming model", "domain event discovery", "conference registration platform", "bounded context identification"),
        ("Design a watermarks strategy", "idle source detection", "streaming join operation", "latency versus completeness tradeoff"),
        ("Specify an event versioning policy", "upcast pattern for old events", "evolving event schema", "consumer migration timeline"),
        ("Design a consumer group strategy", "partition assignment rebalance", "parallel event processor", "exactly-once processing target"),
        ("Architect a change data capture stream", "debezium connector configuration", "OLTP to warehouse pipeline", "transaction boundary preservation"),
        ("Design a stream-table join", "materialized view enrichment", "real-time fraud detection", "state store sizing estimate"),
        ("Specify an event ordering guarantee", "single-partition ordering", "financial event log", "global versus partition order"),
        ("Design a backpressure relay", "queue depth monitoring", "event ingestion gateway", "slow consumer isolation"),
        ("Architect a multi-region event bus", "geo-replication topology", "global notification platform", "conflict resolution for concurrent events"),
        ("Design an event store snapshot", "command-sourced snapshot point", "aggregate state restoration", "rebuild time minimization"),
        ("Specify a topic naming convention", "domain-driven topic naming", "enterprise event mesh", "discoverability improvement"),
        ("Design an event-driven microservice", "pub-sub integration pattern", "inventory update propagation", "eventual consistency tolerance"),
        ("Architect a stream processing pipeline", "exactly-once semantics", "payment reconciliation engine", "state checkpoint strategy"),
        ("Design an event correlation strategy", "correlation ID propagation", "distributed workflow tracker", "causal chain reconstruction"),
        ("Specify a schema evolution guardrail", "compatibility check in CI", "Avro-based event platform", "breaking change prevention"),
        ("Design a projection lag monitor", "read model freshness tracking", "CQRS query service", "stale read alert threshold"),
        ("Architect an event replay tool", "filtered replay by time range", "debugging production incidents", "downstream side-effect safety"),
        ("Design a stream processing window", "tumbling versus sliding", "aggregation analytics pipeline", "window size tuning"),
        ("Specify an event delivery contract", "at-least-once with idempotency", "notification dispatch service", "consumer deduplication requirement"),
    ]
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        prompts.append(_p(i,
            f"Event-Driven Architecture {i}",
            f"You are a principal event-driven systems designer. {action} using {variant} for a {system}. Address {concern}, event schema governance, and operational monitoring. Produce a topology diagram in text and a failure scenario catalog."
        ))
    return prompts

def gen_1_6(n):
    prompts = []
    items = [
        ("Design a system integration boundary", "anti-corruption layer pattern", "legacy billing integration", "domain model translation"),
        ("Specify a data mapping contract", "field transformation rules", "ERP to CRM synchronization", "null handling strategy"),
        ("Design a batch integration pipeline", "file transfer scheduling", "nightly data exchange", "error notification procedure"),
        ("Architect a real-time integration bridge", "message queue relay", "warehouse to cache sync", "latency budget enforcement"),
        ("Design an integration adapter pattern", "protocol translation layer", "SOAP to REST migration", "backward compatibility window"),
        ("Specify a data consistency boundary", "saga versus two-phase commit", "cross-system transaction", "compensation design"),
        ("Design an integration test suite", "contract verification per endpoint", "third-party API dependency", "mock versus record-replay"),
        ("Architect a federation layer", "virtual data source abstraction", "multi-database query layer", "query pushdown optimization"),
        ("Design a change propagation system", "delta sync strategy", "master data management platform", "conflict resolution priority"),
        ("Specify an integration monitoring plan", "end-to-end trace correlation", "multi-hop integration chain", "bottleneck identification"),
        ("Design a data quality gate", "pre-integration validation rules", "ETL ingestion checkpoint", "reject versus quarantine decision"),
        ("Architect a system boundary inventory", "interface catalog maintenance", "enterprise architecture review", "orphaned dependency detection"),
        ("Design an integration error catalog", "error code mapping across systems", "multi-vendor platform", "root cause attribution"),
        ("Specify a data exchange format", "JSON versus protobuf tradeoff", "high-volume data feed", "schema enforcement strategy"),
        ("Design a webhook receiver pipeline", "signature verification and retry", "inbound event integration", "duplicate event handling"),
        ("Architect a service mesh federation", "cross-cluster trust domain", "multi-cluster microservice deployment", "mTLS certificate bridging"),
        ("Design a data lineage tracker", "upstream-downstream mapping", "regulated data pipeline", "impact analysis for schema changes"),
        ("Specify an integration rollback plan", "backward-compatible migration", "database cutover procedure", "dual-run verification period"),
        ("Design a point-to-point integration audit", "spaghetti dependency detection", "enterprise service landscape", "service inventory rationalization"),
        ("Architect a data synchronization layer", "bi-directional conflict detection", "multi-master integration scenario", "last-writer-wins versus merge"),
        ("Design an integration contract registry", "versioned interface storage", "API management platform", "consumer discovery support"),
        ("Specify a cross-system idempotency scheme", "global transaction correlation", "distributed workflow engine", "duplicate execution prevention"),
        ("Design a bulk data transfer strategy", "chunked file processing", "large dataset migration", "resumable transfer guarantee"),
        ("Architect an integration health check", "synthetic probe per dependency", "critical path service", "synthetic transaction scheduling"),
        ("Design a data masking layer", "field-level redaction at boundary", "PII flowing to external system", "regulatory compliance guarantee"),
        ("Specify an integration SLA template", "latency and throughput bounds", "third-party API contract", "penalty clause for violation"),
        ("Design a circuit breaker per integration", "per-dependency failure isolation", "multi-vendor API consumer", "cascade failure prevention"),
        ("Architect a feature flag integration boundary", "remote config evaluation at edge", "gradual rollout across systems", "instant kill switch capability"),
        ("Design a data contract test harness", "schema and semantic validation", "cross-team data pipeline", "breaking change early warning"),
        ("Specify a system migration cutback plan", "traffic shifting increments", "blue-green deployment boundary", "session draining procedure"),
    ]
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        prompts.append(_p(i,
            f"System Boundary Design {i}",
            f"You are a senior integration architect. {action} using {variant} for a {system}. Consider {concern}, coupling minimization, and long-term maintainability. Deliver an integration specification with data flow diagrams in text."
        ))
    return prompts

# Chapter 2 generators
def gen_2_1(n):
    items = [
        ("Design a prompt injection defense layer", "input sanitization filter", "customer-facing chatbot", "malicious payload detection"),
        ("Specify a system prompt boundary", "role separation enforcement", "LLM-powered assistant API", "instruction leakage prevention"),
        ("Design a jailbreak detection mechanism", "anomaly-based pattern matching", "conversational AI gateway", "adversarial input rejection"),
        ("Architect a prompt isolation boundary", "user input sandboxing", "multi-tenant LLM service", "cross-tenant injection prevention"),
        ("Design a tool-use authorization gate", "human approval for destructive actions", "agentic AI workflow engine", "unauthorized action prevention"),
        ("Specify an output validation filter", "structured response verification", "AI-generated code pipeline", "hallucinated API call prevention"),
        ("Design a prompt template hardening strategy", "variable injection prevention", "template-based LLM application", "context boundary enforcement"),
        ("Architect a defense-in-depth stack", "layered validation pipeline", "enterprise AI platform", "single-layer bypass prevention"),
        ("Design a system prompt redaction test", "leakage detection automation", "production LLM deployment", "system prompt extraction defense"),
        ("Specify an indirect injection guard", "untrusted content isolation", "web-browsing AI agent", "embedded instruction neutralization"),
        ("Design a prompt fuzzing test suite", "mutation-based adversarial generation", "LLM application security audit", "edge case discovery coverage"),
        ("Architect a token-level content filter", "sensitive data pattern blocking", "PII-containing input stream", "data exfiltration prevention"),
        ("Design a multi-turn injection defense", "conversation context sanitization", "stateful chat application", "context poisoning prevention"),
        ("Specify a tool call validation layer", "parameter schema enforcement", "function-calling LLM pipeline", "out-of-bounds argument rejection"),
        ("Design a prompt firewall", "request inspection pipeline", "high-traffic AI API gateway", "throughput versus security tradeoff"),
        ("Architect a model output sanitizer", "response content moderation", "user-facing content generation", "toxic content blocking"),
        ("Design a rate limit for prompt abuse", "per-user request throttling", "AI service platform", "resource exhaustion prevention"),
        ("Specify a canary prompt strategy", "known-safe baseline injection", "LLM behavior monitoring pipeline", "drift detection alert"),
        ("Design an adversarial robustness test", "red-team prompt suite", "pre-deployment security gate", "bypass rate threshold"),
        ("Architect a retrieval injection defense", "untrusted document isolation", "RAG-based knowledge assistant", "poisoned context prevention"),
        ("Design a system prompt versioning strategy", "immutable prompt storage", "production LLM system", "change audit trail"),
        ("Specify a conversation hijack detector", "intent drift monitoring", "multi-turn dialogue system", "topic manipulation detection"),
        ("Design a multi-model defense comparison", "ensemble output validation", "high-stakes AI decision pipeline", "consensus-based filtering"),
        ("Architect a prompt leakage response plan", "incident containment procedure", "compromised system prompt scenario", "rotation and patch timeline"),
        ("Design a permission scope limiter", "least-privilege tool access", "AI agent with file system access", "lateral movement prevention"),
        ("Specify an embedding poisoning defense", "vector store integrity check", "RAG retrieval pipeline", "manipulated embedding detection"),
        ("Design a prompt audit log", "immutable request recording", "regulated AI deployment", "compliance evidence trail"),
        ("Architect a cross-tenant prompt boundary", "tenant isolation enforcement", "multi-tenant LLM platform", "context bleed prevention"),
        ("Design a model behavior monitor", "output distribution tracking", "production inference endpoint", "behavioral drift alert"),
        ("Specify a defense layer effectiveness metric", "bypass rate per layer", "stacked defense pipeline", "weakest link identification"),
    ]
    return _build_prompts(n, items, "Prompt Injection Defense", "AI security architect")

def gen_2_2(n):
    items = [
        ("Design an API authentication flow", "OAuth 2.1 with PKCE", "AI model serving endpoint", "token scope minimization"),
        ("Specify a key rotation procedure", "automated key cycling", "encryption key management service", "zero-downtime rotation guarantee"),
        ("Design a role-based access control matrix", "permission granularity", "ML platform admin panel", "principle of least privilege"),
        ("Architect a mutual TLS deployment", "certificate authority pipeline", "service-to-service authentication", "certificate renewal automation"),
        ("Design a token validation pipeline", "JWT claim verification", "API gateway auth layer", "expired token rejection"),
        ("Specify a service account strategy", "per-service identity", "microservice authentication mesh", "credential isolation guarantee"),
        ("Design a secrets management vault", "dynamic secret generation", "cloud-native application platform", "secret rotation automation"),
        ("Architect an attribute-based access control model", "policy evaluation engine", "multi-tenant data platform", "fine-grained permission enforcement"),
        ("Design a credential vault integration", "sidecar secret injection", "containerized microservice fleet", "environment variable elimination"),
        ("Specify a session management strategy", "stateless JWT with refresh", "distributed web application", "session fixation prevention"),
        ("Design an API key lifecycle", "provisioning and revocation workflow", "developer API platform", "key abuse detection"),
        ("Architect a zero-trust network model", "per-request verification", "internal service mesh", "implicit trust elimination"),
        ("Design a federation identity bridge", "SAML to OAuth translation", "enterprise SSO integration", "claim mapping strategy"),
        ("Specify a workload identity strategy", "SPIFFE-based service identity", "cloud-native platform", "cryptographic identity verification"),
        ("Design a multi-factor enforcement layer", "risk-based step-up authentication", "admin access portal", "phishing-resistant guarantee"),
        ("Architect a token introspection endpoint", "opaque token validation", "resource server auth layer", "caching for performance"),
        ("Design a permission boundary audit", "access review automation", "enterprise data warehouse", "over-privilege detection"),
        ("Specify a credential rotation runbook", "step-by-step rotation procedure", "database password management", "application continuity guarantee"),
        ("Design a service mesh authorization policy", "L7 path-based access", "gRPC microservice cluster", "default-deny enforcement"),
        ("Architect a just-in-time access model", "time-boxed privilege grant", "production infrastructure access", "standing privilege elimination"),
        ("Design a break-glass procedure", "emergency access protocol", "critical production system", "audit trail and alert"),
        ("Specify a tenant isolation policy", "resource namespace per tenant", "multi-tenant AI platform", "no cross-tenant access"),
        ("Design an auth token refresh strategy", "sliding window expiration", "long-lived client session", "transparent refresh guarantee"),
        ("Architect a certificate transparency monitor", "rogue certificate detection", "internal PKI infrastructure", "unauthorized issuance alert"),
        ("Design a delegation protocol", "scoped token forwarding", "service-to-service call chain", "privilege narrowing enforcement"),
        ("Specify a permission model for AI tools", "tool-call authorization matrix", "AI agent with tool access", "destructive action gate"),
        ("Design an access key revocation pipeline", "instant key invalidation", "compromised credential response", "propagation delay minimization"),
        ("Architect a conditional access policy", "device posture evaluation", "enterprise access control", "compliance state enforcement"),
        ("Design a cryptographic nonce strategy", "replay attack prevention", "sensitive API endpoint", "single-use token guarantee"),
        ("Specify an identity provider migration plan", "phased SSO transition", "enterprise identity platform", "cutback capability guarantee"),
    ]
    return _build_prompts(n, items, "AI Authentication Design", "identity and access architect")

def gen_2_3(n):
    items = [
        ("Design a data classification scheme", "sensitivity tier assignment", "enterprise data governance platform", "label propagation policy"),
        ("Specify a PII detection pipeline", "named entity recognition scan", "customer data ingestion stream", "redaction at ingestion"),
        ("Design a data retention policy", "per-category retention schedule", "regulated financial data store", "automatic purge enforcement"),
        ("Architect a consent management platform", "preference center integration", "GDPR-compliant application", "consent withdrawal propagation"),
        ("Design a data residency enforcement layer", "geo-fenced storage routing", "multi-region cloud deployment", "cross-border transfer prevention"),
        ("Specify a right-to-be-forgotten workflow", "cascading deletion procedure", "user data platform", "downstream system propagation"),
        ("Design a data access audit trail", "immutable access logging", "healthcare records database", "HIPAA compliance evidence"),
        ("Architect a data minimization strategy", "purpose-based field collection", "customer onboarding form", "over-collection prevention"),
        ("Design a privacy impact assessment template", "risk-scoring rubric", "new feature launch gate", "mandatory review before deployment"),
        ("Specify a data anonymization pipeline", "k-anonymity guarantee", "analytics dataset preparation", "re-identification risk reduction"),
        ("Design a differential privacy layer", "noise injection budget", "aggregate statistics API", "privacy budget tracking"),
        ("Architect a data subject request portal", "automated DSR fulfillment", "consumer-facing platform", "30-day response guarantee"),
        ("Design a cross-border data transfer mechanism", "standard contractual clauses", "global analytics pipeline", "adequacy decision compliance"),
        ("Specify a data processing register", "lawful basis documentation", "enterprise AI training pipeline", "purpose limitation enforcement"),
        ("Design a sensitive data discovery scanner", "pattern-based classification", "cloud storage audit", "misconfigured bucket detection"),
        ("Architect a data lineage platform", "end-to-end provenance tracking", "ML feature engineering pipeline", "bias source tracing capability"),
        ("Design a privacy-preserving ML training pipeline", "federated learning approach", "cross-device model training", "raw data non-collection guarantee"),
        ("Specify a data breach notification plan", "72-hour reporting procedure", "regulated data platform", "stakeholder communication tree"),
        ("Design a synthetic data generation pipeline", "statistical fidelity preservation", "test environment data provisioning", "production data elimination"),
        ("Architect a homomorphic encryption strategy", "computation on encrypted data", " outsensitive analytics workload", "performance overhead tradeoff"),
        ("Design a secure data sharing framework", "data clean room architecture", "B2B analytics collaboration", "no raw data exchange guarantee"),
        ("Specify a data masking strategy", "format-preserving tokenization", "non-production environment data", "production-equivalent testing"),
        ("Design a privacy-by-design checklist", "seven-principle verification", "new product development process", "default privacy configuration"),
        ("Architect a data flow mapping tool", "automated data discovery", "enterprise application portfolio", "shadow data detection"),
        ("Design a consent receipt system", "immutable consent record", "regulatory compliance platform", "audit-ready documentation"),
        ("Specify a data quality scoring rubric", "completeness and accuracy metrics", "governed data lake", "trust tier assignment"),
        ("Design a privacy training curriculum", "role-based compliance modules", "engineering organization", "annual recertification requirement"),
        ("Architect a data de-identification pipeline", "reversible versus irreversible masking", "medical records dataset", "research-safe output guarantee"),
        ("Design a secure multi-party computation protocol", "threshold-based secret sharing", "collaborative fraud detection", "no data leakage guarantee"),
        ("Specify a data governance operating model", "stewardship role definitions", "enterprise data office", "escalation and decision rights"),
    ]
    return _build_prompts(n, items, "Privacy and Compliance", "data governance architect")

def gen_2_4(n):
    items = [
        ("Design an audit logging architecture", "append-only event log", "regulated financial platform", "tamper evidence guarantee"),
        ("Specify a governance policy framework", "policy-as-code enforcement", "cloud infrastructure deployment", "violations blocking pipeline"),
        ("Design a model governance registry", "model card standardization", "enterprise ML model catalog", "approval gate for production"),
        ("Architect a compliance monitoring dashboard", "real-time control status", "SOC 2 compliance program", "exception alert and remediation"),
        ("Design a change management workflow", "approval gate with rollback", "production AI system update", "audit trail completeness"),
        ("Specify a risk assessment template", "likelihood and impact matrix", "AI model deployment review", "residual risk acceptance sign-off"),
        ("Design an evidence collection pipeline", "automated compliance artifact gathering", "SOC 2 audit preparation", "control mapping to evidence"),
        ("Architect a policy enforcement engine", "OPA-based rule evaluation", "microservice authorization layer", "policy version management"),
        ("Design a model risk tiering scheme", "impact-based classification", "AI-powered decision system", "tier-appropriate review depth"),
        ("Specify an AI ethics review board charter", "membership and scope definition", "enterprise AI governance", "escalation pathway for concerns"),
        ("Design a data usage policy enforcement", "purpose limitation check", "data warehouse access layer", "unauthorized use prevention"),
        ("Architect a compliance reporting pipeline", "control effectiveness metrics", "continuous compliance monitoring", "board-level reporting format"),
        ("Design a regulatory change tracker", "impact analysis workflow", "financial services AI platform", "implementation timeline tracking"),
        ("Specify a model documentation standard", "minimum required content", "production ML deployment", "reproducibility guarantee"),
        ("Design an incident review process", "blameless postmortem template", "production AI incident response", "action item tracking and closure"),
        ("Architect a vendor risk assessment process", "third-party model evaluation", "external AI service procurement", "due diligence checklist"),
        ("Design a data stewardship framework", "accountability matrix", "enterprise data governance", "steward appointment and training"),
        ("Specify a policy exception workflow", "time-boxed deviation approval", "governed infrastructure platform", "expiration and review enforcement"),
        ("Design a model inventory audit", "production model discovery", "enterprise AI portfolio", "shadow model detection"),
        ("Architect a lineage visualization platform", "graph-based dependency mapping", "ML feature pipeline", "root cause tracing for bias"),
        ("Design a compliance gap analysis", "control versus framework mapping", "ISO 27001 certification effort", "remediation prioritization"),
        ("Specify a data retention enforcement engine", "scheduled deletion pipeline", "regulated data stores", "litigation hold override"),
        ("Design a model performance drift monitor", "statistical significance threshold", "production ML inference endpoint", "champion versus challenger comparison"),
        ("Architect an AI fairness audit", "demographic parity testing", "lending decision model", "disparate impact measurement"),
        ("Design a model retirement plan", "sunset and migration procedure", "legacy ML model", "downstream consumer notification"),
        ("Specify a governance metadata schema", "model lineage and approval fields", "ML model registry", "searchable governance catalog"),
        ("Design a policy compliance scanner", "infrastructure-as-code analysis", "cloud deployment pipeline", "misconfiguration detection"),
        ("Architect a data subject rights automation", "DSAR fulfillment pipeline", "consumer privacy platform", "end-to-end workflow automation"),
        ("Design a model approval gate", "production deployment checklist", "ML platform release process", "staged approval with sign-off"),
        ("Specify a data sovereignty compliance plan", "jurisdiction-aware storage routing", "global cloud deployment", "local law adherence guarantee"),
    ]
    return _build_prompts(n, items, "Audit and Governance", "governance and compliance architect")

def gen_2_5(n):
    items = [
        ("Design a threat model for an LLM API", "STRIDE-based analysis", "customer-facing AI service", "prompt injection attack surface"),
        ("Specify an attack tree for model exfiltration", "weighted risk paths", "proprietary model serving platform", "model weight theft prevention"),
        ("Design a data poisoning threat model", "training data integrity analysis", "crowdsourced ML training pipeline", "adversarial sample injection"),
        ("Architect a red team exercise plan", "purple team engagement scope", "production AI system", "realistic adversarial simulation"),
        ("Design an adversarial robustness assessment", "perturbation-based testing", "image classification model", "evasion attack defense verification"),
        ("Specify a supply chain threat model", "dependency analysis for ML libraries", "production ML pipeline", "compromised library detection"),
        ("Design a model inversion threat model", "output-to-input reconstruction", "privacy-sensitive prediction API", "membership inference defense"),
        ("Architect a multi-vector attack scenario", "combined injection and exfiltration", "enterprise AI platform", "cascading failure containment"),
        ("Design a model stealing attack defense", "API rate limiting and watermarking", "valuable proprietary model", "distillation attack prevention"),
        ("Specify a threat modeling session template", "structured per-component analysis", "new AI service design review", "systematic coverage guarantee"),
        ("Design a prompt-level threat catalog", "categorized attack pattern library", "LLM application security review", "known attack coverage checklist"),
        ("Architect a data exfiltration detection layer", "output content monitoring", "AI-powered analytics assistant", "sensitive data leakage alert"),
        ("Design a side-channel attack analysis", "timing-based inference", "ML inference serving infrastructure", "response time normalization"),
        ("Specify a model tampering threat model", "integrity verification for deployed models", "edge ML deployment", "model hash verification"),
        ("Design an adversarial input detection layer", "statistical outlier identification", "real-time prediction API", "distribution shift alert"),
        ("Architect a denial-of-service threat model", "resource exhaustion via prompt", "AI API gateway", "cost amplification prevention"),
        ("Design a trust boundary diagram for AI", "component-level trust zones", "agentic AI workflow system", "privilege escalation prevention"),
        ("Specify a threat hunting playbook for AI", "anomaly-based investigation steps", "production LLM monitoring", "behavioral indicator detection"),
        ("Design a model supply chain integrity check", "SBOM verification for ML", "production model deployment", "transitive dependency audit"),
        ("Architect a multi-tenant attack isolation model", "noisy neighbor via prompt", "shared AI inference platform", "tenant resource partitioning"),
        ("Design a social engineering threat model", "prompt manipulation via user content", "AI-powered content moderation", "attacker-influenced moderation bypass"),
        ("Specify a feedback loop poisoning threat model", "reinforcement learning reward hack", "user-feedback-trained model", "reward signal integrity"),
        ("Design an evasion attack defense strategy", "adversarial training integration", "production security classifier", "robustness improvement plan"),
        ("Architect a model output integrity monitor", "hallucination detection pipeline", "auto-completion code assistant", "fabricated API call blocking"),
        ("Design a threat model for RAG systems", "knowledge base injection surface", "document-grounded AI assistant", "poisoned retrieval defense"),
    ]
    return _build_prompts(n, items, "AI Threat Modeling", "security threat modeler")

def gen_2_6(n):
    items = [
        ("Design a secure CI pipeline for AI", "model artifact signing", "production ML deployment", "unsigned model rejection"),
        ("Specify a supply chain security policy", "dependency pinning and scanning", "Python ML package ecosystem", "vulnerable dependency blocking"),
        ("Design a secure model deployment pipeline", "container image hardening", "GPU-enabled inference server", "base image vulnerability scanning"),
        ("Architect a secrets-in-code scanner", "pre-commit hook integration", "AI application codebase", "credential leak prevention"),
        ("Design a secure model storage strategy", "encrypted model registry", "proprietary ML model vault", "access-logged retrieval"),
        ("Specify a build provenance attestation", "SLSA level compliance", "ML artifact build pipeline", "tamper-resistant provenance"),
        ("Design a runtime security monitor", "eBPF-based syscall tracing", "production inference container", "anomalous behavior detection"),
        ("Architect a network segmentation plan", "zero-trust microsegmentation", "AI inference cluster", "lateral movement prevention"),
        ("Design a container security baseline", "CIS benchmark compliance", "Kubernetes AI workload", "privileged container elimination"),
        ("Specify a dependency vulnerability SLA", "time-to-patch by severity", "production AI application", "critical CVE 24-hour target"),
        ("Design a model artifact verification pipeline", "SHA-256 hash attestation", "model deployment gate", "tampered model detection"),
        ("Architect a secure multi-tenant inference platform", "per-tenant namespace isolation", "shared GPU cluster", "no cross-tenant model access"),
        ("Design a secure API key distribution", "short-lived token issuance", "AI platform developer API", "key rotation automation"),
        ("Specify a disk encryption strategy", "LUKS for data-at-rest", "ML training data storage", "volume snapshot encryption"),
        ("Design a secure model serving configuration", "TLS termination at gateway", "inference API endpoint", "end-to-end encryption guarantee"),
        ("Architect a vulnerability management program", "risk-scored remediation queue", "AI platform security operations", "SLA enforcement per severity"),
        ("Design a secure inference sandbox", "gVisor-based isolation", "untrusted model execution", "host filesystem protection"),
        ("Specify a supply chain SBOM requirement", "CycloneDX generation per build", "AI platform release pipeline", "license compliance verification"),
        ("Design a runtime exploit mitigation strategy", "ASLR and stack canaries", "compiled ML inference binary", "memory corruption defense"),
        ("Architect a cloud security posture manager", "CSPM with auto-remediation", "multi-cloud AI infrastructure", "misconfiguration detection and fix"),
        ("Design a penetration test plan for AI", "scoped engagement per component", "production AI platform", "finding remediation timeline"),
        ("Specify a secure defaults policy", "encrypt-everything baseline", "new AI service bootstrap", "security-by-default guarantee"),
        ("Design a model version pinning policy", "immutable model digest reference", "production inference endpoint", "accidental upgrade prevention"),
        ("Architect a key management integration", "HSM-backed signing keys", "model artifact signing pipeline", "key extraction prevention"),
        ("Design a security incident response playbook", "AI-specific incident classification", "enterprise AI platform", "containment and recovery steps"),
    ]
    return _build_prompts(n, items, "Secure Deployment", "DevSecOps architect")

# Chapter 3 generators
def gen_3_1(n):
    items = [
        ("Design a code generation prompt for a REST handler", "typed error contract inclusion", "Go HTTP service scaffold", "consistent error response shape"),
        ("Specify a code scaffold for a gRPC service", "proto3 to Go generation", "internal microservice API", "generated versus handwritten boundary"),
        ("Design a code generation template for CRUD", "ORM-agnostic data layer", "Python FastAPI resource", "boilerplate elimination target"),
        ("Architect a prompt for generating database migrations", "reversible change scripts", "PostgreSQL schema evolution", "up and down migration guarantee"),
        ("Design a code prompt for input validation", "schema-driven validator generation", "TypeScript API handler", "compile-time type safety"),
        ("Specify a code generation prompt for tests", "property-based test scaffold", "Rust crate public API", "edge case coverage baseline"),
        ("Design a prompt for generating retry logic", "exponential backoff with jitter", "HTTP client wrapper", "thundering herd prevention"),
        ("Architect a code generation pipeline for SDKs", "OpenAPI to multi-language SDK", "developer platform API", "consistent client interface guarantee"),
        ("Design a prompt for circuit breaker code", "failure-count-based tripping", "service-to-service call wrapper", "cascade failure prevention"),
        ("Specify a code generation prompt for middleware", "chained handler composition", "Express.js application", "consistent ordering guarantee"),
        ("Design a prompt for generating observability code", "structured logging scaffold", "Go microservice template", "log field standardization"),
        ("Architect a code generation strategy for config", "typed configuration loader", "Python application settings", "environment-specific override"),
        ("Design a prompt for generating Dockerfile", "multi-stage build optimization", "Python ML inference service", "image size minimization"),
        ("Specify a code generation prompt for health checks", "liveness and readiness probes", "Kubernetes deployment manifest", "dependency-aware readiness"),
        ("Design a prompt for generating rate limiter code", "sliding window counter", "API gateway middleware", "per-endpoint throttle guarantee"),
        ("Architect a code generation prompt for serializers", "Protocol Buffers schema to Python", "high-throughput data pipeline", "zero-copy deserialization"),
        ("Design a prompt for generating API client retries", "idempotency-aware retry", "Python HTTP client library", "safe retry on 5xx only"),
        ("Specify a code generation prompt for feature flags", "flag evaluation scaffold", "React frontend component", "default value safety guarantee"),
        ("Design a prompt for generating batch processors", "chunked file handler", "CSV ingestion pipeline", "memory-bounded processing"),
        ("Architect a code generation prompt for auth middleware", "JWT verification scaffold", "Express.js API layer", "claim-based authorization"),
        ("Design a prompt for generating queue consumers", "dead-letter queue integration", "RabbitMQ worker service", "poison message handling"),
        ("Specify a code generation prompt for caching", "cache-aside with TTL", "Redis-backed lookup service", "cache stampede prevention"),
        ("Design a prompt for generating schema validators", "JSON Schema enforcement", "API request validation layer", "strict mode rejection"),
        ("Architect a code generation prompt for background jobs", "cron-based scheduler scaffold", "Python APSintegration", "overlap prevention guarantee"),
        ("Design a prompt for generating database indexes", "query-pattern-driven index hints", "PostgreSQL slow query log", "unused index detection"),
        ("Specify a code generation prompt for error handling", "typed error hierarchy", "Rust application error types", "no panics in production guarantee"),
        ("Design a prompt for generating API documentation", "OpenAPI from code annotations", "FastAPI auto-docs enhancement", "example response inclusion"),
        ("Architect a code generation prompt for pagination", "cursor-based page response", "GraphQL resolver layer", "N+1 query prevention"),
        ("Design a prompt for generating WebSocket handlers", "connection lifecycle management", "Go real-time service", "graceful disconnection handling"),
        ("Specify a code generation prompt for logging", "structured JSON log format", "Python service scaffold", "correlation ID propagation"),
    ]
    return _build_prompts(n, items, "Code Generation", "staff software engineer")

def gen_3_2(n):
    items = [
        ("Design a code review checklist for concurrency", "race condition detection criteria", "Go channel-based service", "data race elimination"),
        ("Specify a review standard for error handling", "no silent swallowing of errors", "Python service codebase", "explicit error propagation"),
        ("Design a review criterion for API stability", "backward compatibility verification", "public REST API change", "breaking change detection"),
        ("Architect a code review rubric for security", "input validation completeness", "web-facing API handler", "OWASP top ten coverage"),
        ("Design a review standard for testability", "dependency injection verification", "Java enterprise service", "seams for mock injection"),
        ("Specify a review checklist for performance", "N+1 query detection criteria", "ORM-based data access layer", "eager loading enforcement"),
        ("Design a code review criterion for naming", "domain language consistency", "bounded context module", "ubiquitous language adherence"),
        ("Architect a review standard for logging", "no sensitive data in logs", "regulated platform service", "PII redaction verification"),
        ("Design a review checklist for resource cleanup", "deferred close guarantee", "Go file handler code", "no leaked descriptors"),
        ("Specify a review criterion for null safety", "nullability annotation enforcement", "Kotlin API model", "platform type elimination"),
        ("Design a code review rubric for complexity", "cyclomatic complexity threshold", "legacy Java module", "refactoring priority flag"),
        ("Architect a review standard for idempotency", "retry safety verification", "payment processing endpoint", "duplicate request elimination"),
        ("Design a review checklist for thread safety", "shared mutable state audit", "Java concurrent service", "synchronization correctness"),
        ("Specify a review criterion for API contracts", "schema match with implementation", "gRPC service definition", "proto-to-code consistency"),
        ("Design a code review standard for observability", "metric label cardinality check", "Prometheus instrumentation", "label explosion prevention"),
        ("Architect a review rubric for dependency management", "no unnecessary new deps", "Python microservice", "vendored versus pip decision"),
        ("Design a review checklist for configuration", "no hardcoded values", "Kubernetes deployment manifest", "ConfigMap separation"),
        ("Specify a review criterion for transaction boundaries", "ACID compliance verification", "database access layer", "isolation level adequacy"),
        ("Design a code review standard for input validation", "boundary check completeness", "REST API parameter handling", "type and range enforcement"),
        ("Architect a review checklist for graceful degradation", "partial failure handling", "microservice aggregator endpoint", "circuit breaker verification"),
        ("Design a review criterion for time handling", "timezone-aware operations", "scheduling service code", "UTC normalization guarantee"),
        ("Specify a review standard for string handling", "encoding safety verification", "Go text processing module", "UTF-8 correctness"),
        ("Design a code review rubric for state management", "stateless where possible", "web application session handler", "server-side session elimination"),
        ("Architect a review checklist for rate limiting", "per-endpoint throttle verification", "API gateway configuration", "burst tolerance evaluation"),
        ("Design a review criterion for error messages", "no internal detail leakage", "user-facing API error response", "generic message guarantee"),
        ("Specify a review standard for immutability", "immutable value object preference", "Kotlin data model", "copy-on-write pattern"),
        ("Design a code review checklist for caching", "invalidation correctness", "Redis-backed cache layer", "stale read prevention"),
        ("Architect a review rubric for connection pools", "pool size adequacy", "database connection manager", "exhaustion prevention"),
        ("Design a review criterion for async correctness", "await completeness guarantee", "Python async service", "no fire-and-forget coroutines"),
        ("Specify a review standard for type safety", "no any-type escapes", "TypeScript codebase", "strict mode compliance"),
    ]
    return _build_prompts(n, items, "Code Review Quality", "principal engineer reviewer")

def gen_3_3(n):
    items = [
        ("Design a refactoring plan for a god class", "extract class decomposition", "legacy Java service monolith", "step-by-step extraction order"),
        ("Specify a refactoring strategy for callback hell", "async or await migration", "JavaScript API handler module", "linear control flow restoration"),
        ("Design a refactoring for global state", "dependency injection introduction", "Python singleton-heavy module", "testability improvement target"),
        ("Architect a refactoring for primitive obsession", "value object extraction", "Go function with 12 parameters", "parameter object introduction"),
        ("Design a refactoring plan for long methods", "extract method chain", "legacy C++ calculation engine", "single-responsibility per method"),
        ("Specify a refactoring strategy for deep inheritance", "composition over inheritance", "Java class hierarchy", "strategy pattern introduction"),
        ("Design a refactoring for feature envy", "move method to data owner", "service that manipulates DTO", "behavior co-location with data"),
        ("Architect a refactoring for shotgun surgery", "inline closely coupled changes", "scattered configuration updates", "single source of truth"),
        ("Design a refactoring plan for data clumps", "parameter object grouping", "API handler with repeated param sets", "cohesive data bundle extraction"),
        ("Specify a refactoring for divergent change", "split module by responsibility", "mixed-concern service class", "one responsibility per module"),
        ("Design a refactoring strategy for speculative generality", "remove unused abstraction", "over-engineered framework code", "simplification guarantee"),
        ("Architect a refactoring for temporary field", "extract class for optional state", "object with null-check heavy fields", "null object pattern introduction"),
        ("Design a refactoring plan for middle man", "remove delegation chain", "pass-through service layer", "direct call to real worker"),
        ("Specify a refactoring for inappropriate intimacy", "reduce coupling between classes", "mutually referencing modules", "bidirectional to unidirectional"),
        ("Design a refactoring strategy for alternative classes", "extract common interface", "duplicated class hierarchies", "shared abstraction introduction"),
        ("Architect a refactoring for data class", "move behavior to data holder", "anemic domain model", "rich domain model conversion"),
        ("Design a refactoring plan for refused bequest", "replace inheritance with delegation", "subclass that overrides everything", "composition-based design"),
        ("Specify a refactoring for comments as deodorizer", "extract method to replace comment", "comment-heavy legacy module", "self-documenting code"),
        ("Design a refactoring strategy for large classes", "extract superclass or module", "500-line God object", "single-responsibility split"),
        ("Architect a refactoring for complex conditionals", "replace conditional with polymorphism", "switch-based type dispatch", "strategy pattern migration"),
        ("Design a refactoring plan for mutable state", "introduce immutability", "thread-unsafe shared counter", "atomic reference migration"),
        ("Specify a refactoring for stringly-typed code", "replace string with enum", "status field string comparison", "type-safe enumeration"),
        ("Design a refactoring strategy for tight coupling", "introduce interface boundary", "directly-imported concrete class", "abstraction layer insertion"),
        ("Architect a refactoring for dead code", "safe removal with verification", "unused feature flag branches", "compilation safety guarantee"),
        ("Design a refactoring plan for parallel hierarchies", "unify with generic dispatch", "paired class hierarchies", "single hierarchy consolidation"),
    ]
    return _build_prompts(n, items, "Refactoring Strategy", "senior refactoring specialist")

def gen_3_4(n):
    items = [
        ("Design a test pyramid strategy", "unit-integration-e2e ratio", "microservice application", "fast feedback at bottom"),
        ("Specify a property-based testing approach", "Hypothesis-driven property definitions", "Python data transformation module", "edge case auto-discovery"),
        ("Design a contract test pipeline", "Pact-based consumer verification", "provider-consumer microservice pair", "breaking change detection"),
        ("Architect a mutation testing strategy", "mutation score threshold", "Java unit test suite", "test quality measurement"),
        ("Design a load test plan", "ramp-up to target throughput", "API gateway endpoint", "latency percentile at load"),
        ("Specify a chaos engineering experiment", "service termination injection", "production microservice cluster", "resilience validation under failure"),
        ("Design a fuzzing test harness", "random input generation", "C parser library", "crash reproduction guarantee"),
        ("Architect a snapshot test strategy", "component render output comparison", "React UI component library", "intentional change detection"),
        ("Design an integration test boundary", "test container for database", "Go service test suite", "real database verification"),
        ("Specify a golden master test", "output comparison for refactoring", "legacy calculation engine", "behavioral preservation guarantee"),
        ("Design a performance regression test", "benchmark with threshold enforcement", "Python inference pipeline", "automated detection on PR"),
        ("Architect a test data factory", "builder pattern for test objects", "Java integration test suite", "readable and maintainable fixtures"),
        ("Design a test for race conditions", "concurrent test execution", "Go thread-safe data structure", "data race detector pass"),
        ("Specify a test for distributed systems", "deterministic clock injection", "consensus protocol unit test", "network partition simulation"),
        ("Design a security test pipeline", "SAST and DAST integration", "web application CI pipeline", "automated vulnerability scan"),
        ("Architect a test for idempotency", "repeated call verification", "payment processing endpoint", "exactly-once behavior guarantee"),
        ("Design a test for time zones", "timezone-aware assertion", "scheduling service test", "UTC versus local verification"),
        ("Specify a test for retry logic", "flaky dependency mock", "HTTP client retry test", "backoff and exhaustion coverage"),
        ("Design a test for circuit breakers", "failure injection in integration test", "service dependency wrapper", "open and closed state verification"),
        ("Architect a test for cache invalidation", "stale read detection", "Redis-backed cache layer", "TTL and manual invalidation coverage"),
        ("Design a test for graceful shutdown", "in-flight request draining", "Go HTTP server lifecycle", "no dropped connections guarantee"),
        ("Specify a test for backpressure", "slow consumer simulation", "stream processing pipeline", "overflow handling verification"),
        ("Design a test for schema evolution", "backward compatibility check", "protobuf service migration", "old client with new server guarantee"),
        ("Architect a test for pagination", "edge case boundary conditions", "REST API list endpoint", "empty, single, and overflow pages"),
        ("Design a test for rate limiting", "burst and sustained request pattern", "API throttle middleware", "429 response under excess load"),
        ("Specify a test for error handling", "error type hierarchy verification", "Rust fallible operation", "no panic on expected errors"),
        ("Design a test for observability", "metric emission verification", "Go instrumented service", "counter and histogram presence"),
        ("Architect a test for configuration", "override precedence verification", "Python settings module", "environment and file precedence"),
        ("Design a test for feature flags", "flag evaluation with rollout percentage", "React component conditional render", "both paths tested"),
        ("Specify a test for data integrity", "transaction rollback verification", "database operation test suite", "no partial writes on failure"),
    ]
    return _build_prompts(n, items, "Testing and Validation", "test engineering lead")

def gen_3_5(n):
    items = [
        ("Design a technical debt triage system", "impact versus effort matrix", "legacy enterprise codebase", "prioritization by business risk"),
        ("Specify a debt tracking dashboard", "per-module debt inventory", "microservice platform portfolio", "trend visualization over time"),
        ("Design a debt remediation sprint plan", "20 percent allocation per sprint", "agile engineering team", "sustainable debt reduction"),
        ("Architect a dependency update cadence", "automated PR per new version", "Python monorepo", "bot-driven upgrade pipeline"),
        ("Design a code health metric suite", "complexity and churn per file", "Go microservice codebase", "hotspot identification for refactoring"),
        ("Specify a deprecation timeline policy", "two-release notice period", "internal library API surface", "consumer migration window guarantee"),
        ("Design a documentation debt audit", "stale-doc detection via code diff", "API reference documentation", "auto-flag outdated sections"),
        ("Architect a test debt reduction plan", "uncovered path identification", "legacy Java module", "critical path coverage to 80 percent"),
        ("Design an architecture debt register", "ADR-linked debt items", "evolving microservice platform", "decision context preservation"),
        ("Specify an infrastructure debt tracker", "end-of-life resource inventory", "cloud deployment portfolio", "upgrade or replace decision"),
        ("Design a security debt triage", "CVE-scoring for internal code", "web application codebase", "risk-based remediation queue"),
        ("Architect a data debt assessment", "schema quality scoring", "legacy database estate", "normalization and indexing debt"),
        ("Design a debt interest calculator", "maintenance hours per feature", "aging codebase", "new feature velocity impact"),
        ("Specify a tech debt justification template", "cost-benefit for deferral", "platform investment review", "explicit acceptance with expiry date"),
        ("Design a refactoring ROI estimator", "defect reduction versus refactor cost", "high-defect module", "business case for investment"),
        ("Architect a knowledge debt tracker", "bus-factor risk assessment", "critical system with one owner", "cross-training plan requirement"),
        ("Design a build debt reduction plan", "build time optimization target", "CI pipeline taking 45 minutes", "incremental build introduction"),
        ("Specify a deployment debt audit", "manual step inventory", "release process documentation", "automation pipeline target"),
        ("Design a library EOL remediation plan", "replacement with maintained alternative", "deprecated Python package", "drop-in replacement evaluation"),
        ("Architect a monitoring debt assessment", "observability coverage gap analysis", "production service fleet", "missing metric and alert inventory"),
        ("Design a performance debt tracker", "latency regression inventory", "API endpoint performance baseline", "remediation per endpoint"),
        ("Specify a configuration debt plan", "hardcoded value inventory", "Kubernetes manifest repository", "Helm template migration"),
        ("Design a migration debt strategy", "incremental modernization plan", "legacy framework codebase", "strangler fig application"),
        ("Architect a test infrastructure debt plan", "flaky test quarantine procedure", "CI pipeline with intermittent failures", "root cause or remove decision"),
        ("Design a logging debt reduction plan", "structured logging migration", "printf-heavy legacy codebase", "searchable log target"),
    ]
    return _build_prompts(n, items, "Technical Debt Management", "engineering manager")

def gen_3_6(n):
    items = [
        ("Design a Python 2 to 3 migration plan", "incremental compatibility layer", "legacy data processing pipeline", "per-module migration order"),
        ("Specify a monolith to microservice migration", "strangler fig with feature flags", "enterprise billing platform", "zero-downtime decomposition"),
        ("Design a database migration strategy", "dual-write with shadow reads", "MySQL to PostgreSQL transition", "zero data loss guarantee"),
        ("Architect a framework upgrade plan", "React 17 to 18 migration", "enterprise frontend application", "concurrent mode adoption"),
        ("Design a cloud migration plan", "lift-and-shift versus re-architect", "on-premise to AWS transition", "cost and timeline tradeoff"),
        ("Specify a containerization migration", "Docker packaging for legacy Java", "bare metal to Kubernetes", "stateful service handling"),
        ("Design a REST to gRPC migration", "dual-protocol transition period", "internal service API", "consumer-by-consumer switch"),
        ("Architect a message queue migration", "RabbitMQ to Kafka transition", "event-driven platform", "message format preservation"),
        ("Design a configuration management migration", "Ansible to Terraform transition", "infrastructure provisioning pipeline", "state import strategy"),
        ("Specify a CDN migration plan", "DNS-based traffic shifting", "static asset delivery platform", "cache warm-up before cutover"),
        ("Design a logging platform migration", "ELK to Grafana Loki transition", "enterprise log aggregation", "query compatibility layer"),
        ("Architect a monitoring migration", "Datadog to Prometheus transition", "infrastructure observability stack", "metric mapping document"),
        ("Design an API gateway migration", "Kong to Envoy transition", "enterprise API management", "plugin to filter mapping"),
        ("Specify a search engine migration", "Elasticsearch to OpenSearch", "product search platform", "index compatibility and reindex"),
        ("Design a CI pipeline migration", "Jenkins to GitHub Actions", "enterprise CI platform", "self-hosted to cloud runner transition"),
        ("Architect a data warehouse migration", "Redshift to Snowflake", "analytics reporting platform", "ETL pipeline adaptation"),
        ("Design an authentication migration", "LDAP to OAuth 2.1", "enterprise SSO platform", "phased application onboarding"),
        ("Specify a caching layer migration", "Memcached to Redis", "session store platform", "data structure capability unlock"),
        ("Design a runtime migration", "Node.js 16 to 20 upgrade", "production backend service", "deprecation removal and test"),
        ("Architect a service mesh migration", "Istio to Linkerd transition", "Kubernetes microservice platform", "per-namespace rollout"),
        ("Design a storage migration", "NFS to S3 for file storage", "content management platform", "access pattern adaptation"),
        ("Specify a secrets manager migration", "Vault to AWS Secrets Manager", "credential management platform", "rotation callback adaptation"),
        ("Design a test framework migration", "unittest to pytest", "Python test suite", "fixture and assertion adaptation"),
        ("Architect a build system migration", "Make to Bazel", "C++ monorepo", "hermetic build introduction"),
        ("Design a deployment migration", "bare metal to container orchestration", "legacy Java service", "state externalization strategy"),
    ]
    return _build_prompts(n, items, "Code Migration", "migration architect")

# Chapter 4 generators
def gen_4_1(n):
    items = [
        ("Design an agent orchestration framework", "DAG-based step execution", "document processing pipeline", "step dependency resolution"),
        ("Specify an agent loop pattern", "observe-plan-act cycle", "autonomous research agent", "termination condition design"),
        ("Design a tool-use agent architecture", "function calling with validation", "code review assistant agent", "tool output verification"),
        ("Architect a multi-step reasoning agent", "chain-of-thought with verification", "debugging assistant agent", "self-correction loop design"),
        ("Design a planning agent system", "goal decomposition into subtasks", "project management assistant", "dependency-aware task ordering"),
        ("Specify an agent state machine", "finite state transitions", "customer support agent bot", "escalation trigger conditions"),
        ("Design a retrieval-augmented agent", "RAG-grounded response generation", "knowledge base Q and A agent", "citation source guarantee"),
        ("Architect a reflective agent loop", "self-evaluation and retry", "writing assistant agent", "quality threshold enforcement"),
        ("Design a multi-modal agent", "text and image tool integration", "design review assistant agent", "cross-modal context fusion"),
        ("Specify a tool-calling protocol", "structured function schema", "API-integrated agent system", "parameter type enforcement"),
        ("Design an agent memory system", "conversation history summarization", "long-running support agent", "context window management"),
        ("Architect a guardrail-enforced agent", "output filter between steps", "regulated industry assistant", "compliance check per action"),
        ("Design a fallback agent strategy", "graceful degradation when tool fails", "data analysis assistant agent", "alternative tool selection"),
        ("Specify a human-in-the-loop agent", "approval gate before destructive action", "infrastructure modification agent", "confirmation with rollback plan"),
        ("Design an agent retry strategy", "exponential backoff per tool call", "web-browsing research agent", "rate limit handling and recovery"),
        ("Architect a parallel agent execution", "concurrent tool invocations", "multi-source data gathering agent", "result aggregation strategy"),
        ("Design a context management plan for agents", "sliding window with summary", "multi-hour analysis agent", "no context loss for critical facts"),
        ("Specify an agent interruption handler", "graceful stop with state persistence", "long-running batch agent", "resume from last checkpoint"),
        ("Design a tool composition strategy", "chained tool outputs as inputs", "data transformation agent", "type-safe pipeline construction"),
        ("Architect a confidence-scored agent", "uncertainty quantification per output", "risk assessment assistant agent", "low-confidence escalation protocol"),
        ("Design a multi-turn agent conversation", "clarification before action", "ambiguous request handling agent", "no assumption without confirmation"),
        ("Specify a streaming agent response", "progressive output with status updates", "long-generation code agent", "user feedback mid-generation"),
        ("Design a budget-aware agent", "token and cost tracking per step", "cost-sensitive inference agent", "budget exhaustion handling"),
        ("Architect an agent observability layer", "step-level trace logging", "production agent pipeline", "debug trail per tool call"),
        ("Design a knowledge-grounded agent", "domain-specific document retrieval", "technical documentation assistant", "hallucination prevention via grounding"),
        ("Design an agent evaluation harness", "task completion metric per scenario", "agent benchmarking suite", "reproducible evaluation guarantee"),
        ("Specify a stateless agent design", "external state persistence", "horizontally scalable agent fleet", "no sticky session requirement"),
        ("Design a tool permission hierarchy", "read versus write tool separation", "file system access agent", "destructive tool gate"),
        ("Architect an agent versioning strategy", "prompt and tool registry versioning", "production agent deployment", "rollback to prior version guarantee"),
        ("Specify a multi-agent topology", "orchestrator with specialist workers", "software development agent team", "task delegation and result merging"),
    ]
    return _build_prompts(n, items, "Agent Orchestration", "AI agent systems architect")

def gen_4_2(n):
    items = [
        ("Design a tool selection strategy", "capability-based matching", "multi-tool agent system", "best tool for subtask identification"),
        ("Specify a tool integration layer", "OpenAPI-based tool adapter", "heterogeneous API agent", "schema-driven tool registration"),
        ("Design a tool versioning scheme", "backward-compatible interface evolution", "MCP server tool catalog", "consumer impact minimization"),
        ("Architect a tool discovery mechanism", "dynamic tool registration", "extensible agent framework", "runtime tool addition capability"),
        ("Design a tool call rate limiter", "per-tool throttle enforcement", "external API-dependent agent", "quota preservation across calls"),
        ("Specify a tool output parser", "structured response extraction", "JSON-returning tool adapter", "malformed response handling"),
        ("Design a tool error handler", "graceful degradation per tool failure", "multi-tool agent workflow", "fallback tool selection"),
        ("Architect a tool sandbox", "permission-scoped execution", "shell-command tool agent", "no unrestricted system access"),
        ("Design a tool caching layer", "idempotent call memoization", "read-heavy tool dependency", "stale result invalidation"),
        ("Specify a tool composition framework", "output-to-input type matching", "pipeline of tool calls", "type-safe chaining guarantee"),
        ("Design a tool retry policy", "per-tool backoff configuration", "flaky external API integration", "retry budget enforcement"),
        ("Architect a tool audit log", "call recording for compliance", "regulated agent workflow", "parameter and output logging"),
        ("Design a tool health monitor", "availability check per tool", "multi-dependency agent platform", "degraded tool detection and alert"),
        ("Specify a tool priority queue", "urgent versus batch tool calls", "mixed-priority agent workload", "no starvation for urgent calls"),
        ("Design a tool mock framework", "test double per integration", "agent test harness", "deterministic test execution"),
        ("Architect a tool parameter validator", "schema enforcement before call", "function-calling agent layer", "invalid argument rejection"),
        ("Design a tool output transformer", "normalization across tools", "heterogeneous API agent", "uniform output format guarantee"),
        ("Specify a tool access control list", "per-agent tool whitelist", "multi-tenant agent platform", "tenant-specific tool scoping"),
        ("Design a tool timeout strategy", "per-call deadline enforcement", "long-running tool integration", "timeout and fallback procedure"),
        ("Architect a tool dependency resolver", "prerequisite tool ordering", "multi-step tool workflow", "DAG-based execution order"),
        ("Design a tool streaming interface", "progressive output for long calls", "data processing tool agent", "intermediate result consumption"),
        ("Specify a tool idempotency contract", "safe retry with key", "state-modifying tool integration", "duplicate execution prevention"),
        ("Design a tool observability hook", "metric emission per call", "production agent pipeline", "latency and error rate tracking"),
        ("Architect a tool selection optimizer", "cost and latency-aware choice", "budget-constrained agent system", "cheapest sufficient tool selection"),
        ("Design a tool circuit breaker", "failure rate-based disabling", "external API tool dependency", "automatic re-enable on recovery"),
        ("Specify a tool contract test suite", "schema verification per tool", "tool integration CI pipeline", "breaking change detection"),
        ("Design a tool result aggregator", "multi-tool output merging", "parallel information gathering agent", "deduplication and conflict resolution"),
        ("Architect a tool capability matrix", "feature comparison per tool", "overlapping tool selection", "best-fit tool recommendation"),
        ("Design a tool graceful shutdown", "in-flight call draining", "agent lifecycle management", "no orphaned tool calls guarantee"),
        ("Specify a tool permissions manifest", "read, write, and admin scope", "security-conscious agent deployment", "least-privilege enforcement per tool"),
    ]
    return _build_prompts(n, items, "Tool Integration Design", "agent infrastructure engineer")

def gen_4_3(n):
    items = [
        ("Design a multi-agent coordination protocol", "message-passing with shared state", "software development team simulation", "agent role assignment and handoff"),
        ("Specify a hierarchical agent topology", "manager with worker agents", "project execution simulation", "task delegation and result aggregation"),
        ("Design a peer-to-peer agent network", "gossip-based state sharing", "distributed knowledge gathering", "conflict resolution for contradictory findings"),
        ("Architect a blackboard agent architecture", "shared workspace for agents", "collaborative problem-solving system", "concurrent access and locking strategy"),
        ("Design a competitive agent system", "adversarial output verification", "code quality assurance with attacker and defender agents", "equilibrium-based stopping criterion"),
        ("Specify a consensus agent protocol", "voting on final output", "multi-perspective analysis system", "disagreement surfacing and resolution"),
        ("Design a pipeline agent topology", "sequential handoff chain", "content generation with review stages", "reject and rework loop design"),
        ("Architect a hub-and-spoke agent model", "central orchestrator with specialists", "DevOps automation agent team", "specialist selection per subtask"),
        ("Design a debate agent framework", "proponent and critic alternation", "design decision analysis agent", "convergence on shared conclusion"),
        ("Specify a swarm agent strategy", "emergent collective behavior", "distributed search and optimization", "local interaction rules for global goals"),
        ("Design a market-based agent coordination", "bidding for task assignment", "freelance task allocation simulation", "cost-quality tradeoff in bidding"),
        ("Architect a mediator agent pattern", "inter-agent conflict resolution", "multi-stakeholder negotiation system", "fair outcome guarantee protocol"),
        ("Design a hierarchical task network planner", "HTN decomposition for agents", "complex workflow automation", "primitive versus compound task distinction"),
        ("Specify a contract net protocol", "task announcement and bidding", "distributed resource allocation", "efficient matching under constraints"),
        ("Design a multi-agent conversation protocol", "turn-taking with agenda", "meeting facilitation agent system", "topic drift prevention mechanism"),
        ("Architect a supervised agent team", "human oversight of agent decisions", "high-stakes content moderation", "escalation threshold for human review"),
        ("Design an agent team formation strategy", "dynamic role assignment by capability", "adaptive project simulation", "optimal team composition per task"),
        ("Specify a multi-agent trust model", "reputation scoring between agents", "collaborative research agent network", "trust decay and repair mechanism"),
        ("Design a knowledge-sharing protocol for agents", "shared learning across team", "cross-domain analysis agent group", "knowledge transfer without leakage"),
        ("Architect a fault-tolerant agent team", "agent failure and replacement", "production multi-agent service", "graceful degradation when one agent fails"),
        ("Design a multi-agent debugging session", "parallel hypothesis testing", "root cause analysis agent group", "hypothesis elimination and convergence"),
        ("Specify a multi-agent resource allocation", "budget splitting per agent", "cost-constrained team execution", "fair versus priority-based allocation"),
        ("Design an agent negotiation protocol", "offer and counteroffer cycle", "price negotiation simulation agent", "agreement within budget constraint"),
        ("Architect a multi-agent logging system", "per-agent trace correlation", "production multi-agent platform", "causal chain reconstruction from logs"),
        ("Design a multi-agent evaluation harness", "team versus individual benchmark", "agent effectiveness measurement", "synergy quantification metric"),
        ("Specify a multi-agent safety boundary", "cross-agent action validation", "coordinated infrastructure change agents", "no combined destructive action guarantee"),
        ("Design an agent handoff protocol", "context transfer between agents", "multi-stage document processing", "no information loss on handoff"),
        ("Architect a multi-agent consensus dashboard", "agreement visualization per decision", "collaborative decision support system", "dissent tracking and surfacing"),
        ("Design a multi-agent test framework", "integration test for agent interactions", "multi-agent CI pipeline", "contract verification between agents"),
        ("Specify a multi-agent rollback procedure", "coordinated undo across agents", "transactional multi-agent workflow", "all-or-nothing rollback guarantee"),
    ]
    return _build_prompts(n, items, "Multi-Agent Coordination", "multi-agent systems designer")

def gen_4_4(n):
    items = [
        ("Design a human-in-the-loop approval gate", "destructive action confirmation", "infrastructure modification agent", "human confirmation before execution"),
        ("Specify a confidence-based escalation protocol", "low-confidence output routing", "AI-powered content generation pipeline", "human review for uncertain outputs"),
        ("Design a human feedback collection loop", "rating and correction interface", "AI document drafting assistant", "feedback integration into model improvement"),
        ("Architect a review queue system", "priority-sorted pending items", "AI-generated content moderation", "SLA enforcement for review time"),
        ("Design a human override mechanism", "manual correction of agent output", "automated decision pipeline", "override logging and audit trail"),
        ("Specify a human-in-the-loop sampling strategy", "random audit of auto-decisions", "automated classification pipeline", "quality assurance via spot checks"),
        ("Design a collaborative editing interface", "simultaneous human and AI editing", "code review assistant platform", "conflict resolution for concurrent edits"),
        ("Architect a disambiguation protocol", "agent asks clarifying questions", "ambiguous instruction handling agent", "no silent assumption guarantee"),
        ("Design a human-in-the-loop training pipeline", "active learning with human labels", "ML model improvement cycle", "uncertainty-based sample selection"),
        ("Specify a review fatigue mitigation plan", "load balancing for reviewers", "high-volume AI output moderation", "review queue overflow handling"),
        ("Design a human-in-the-loop safety check", "mandatory review before deployment", "AI code generation pipeline", "no unreviewed code in production guarantee"),
        ("Architect a progressive autonomy model", "gradual trust building over time", "newly deployed agent system", "supervised to autonomous transition plan"),
        ("Design a correction feedback loop", "error capture and model retraining", "production AI assistant", "continuous improvement from corrections"),
        ("Specify an escalation matrix for AI systems", "severity-based human routing", "customer support AI agent", "appropriate expertise matching"),
        ("Design a human-in-the-loop cost optimizer", "automation versus manual tradeoff", "document processing pipeline", "cost threshold for human review"),
        ("Architect a dual-key authorization for AI", "two-person rule for critical actions", "high-stakes AI decision pipeline", "no single-point-of-failure guarantee"),
        ("Design a human review dashboard", "batch review interface with context", "AI-generated code review platform", "efficient review with minimal context switching"),
        ("Specify a feedback quality metric", "inter-annotator agreement tracking", "human labeling quality assurance", "Cohen kappa threshold enforcement"),
        ("Design a human-in-the-loop experiment platform", "A versus B testing of AI outputs", "prompt optimization pipeline", "statistical significance in evaluation"),
        ("Architect a time-delayed approval workflow", "cooling-off period before execution", "large-scale AI-initiated change", "reversibility window guarantee"),
        ("Design a human-in-the-loop annotation tool", "efficient labeling interface", "training data preparation pipeline", "label quality and throughput target"),
        ("Specify a human veto protocol", "unanimous human rejection override", "multi-agent recommendation system", "hard stop on human disagreement"),
        ("Design a reviewer assignment algorithm", "expertise-based task matching", "AI output review platform", "fair workload distribution"),
        ("Architect a human-in-the-loop monitoring system", "real-time oversight dashboard", "production AI agent fleet", "live intervention capability"),
        ("Design a feedback aggregation pipeline", "structured human feedback collection", "AI system improvement cycle", "actionable insight extraction from reviews"),
        ("Specify a review SLA enforcement mechanism", "timeout escalation to higher tier", "AI output review queue", "no indefinite pending items guarantee"),
        ("Design a human-in-the-loop audit trail", "decision provenance with human checkpoint", "regulated AI decision pipeline", "full accountability chain guarantee"),
        ("Architect a human-in-the-loop fallback plan", "graceful degradation to manual", "AI service outage scenario", "continued operation during AI downtime"),
        ("Design a consensus review protocol", "multiple reviewers per output", "critical AI-generated content", "quorum-based acceptance threshold"),
        ("Specify a human correction persistence model", "learning from corrections over time", "AI assistant with user feedback", "correction integration without forgetting"),
    ]
    return _build_prompts(n, items, "Human-in-the-Loop", "human-AI interaction designer")

def gen_4_5(n):
    items = [
        ("Design an agent state persistence layer", "checkpoint with version migration", "long-running agent workflow", "resume after crash guarantee"),
        ("Specify a conversation history store", "append-only with TTL", "multi-session chat agent", "history replay for debugging"),
        ("Design an agent context buffer", "summarization-based eviction", "infinite-context agent simulation", "critical information retention guarantee"),
        ("Architect a distributed agent state store", "consistency per agent instance", "horizontally scalable agent fleet", "no state divergence guarantee"),
        ("Design a working memory manager", "priority queue for context items", "research agent with growing context", "no overflow with graceful eviction"),
        ("Specify a long-term memory store", "vector database with semantic retrieval", "knowledge-accumulating agent", "recall accuracy and freshness balance"),
        ("Design a state machine persistence model", "finite state with transition log", "multi-step agent workflow engine", "replay from any checkpoint guarantee"),
        ("Architect a session affinity strategy", "sticky routing versus stateless design", "multi-turn conversation agent", "latency versus consistency tradeoff"),
        ("Design a memory tiering strategy", "hot, warm, cold context layers", "agent with varying recall needs", "latency and cost optimization"),
        ("Specify a state snapshot frequency", "checkpoint interval optimization", "long-running batch agent", "recovery time versus overhead tradeoff"),
        ("Design an agent scratchpad", "intermediate result storage", "multi-step reasoning agent", "step result persistence for debugging"),
        ("Architect a shared agent state protocol", "cross-agent state synchronization", "coordinated multi-agent system", "eventual consistency tolerance"),
        ("Design a state migration procedure", "schema evolution for saved state", "evolving agent system over releases", "backward-compatible checkpoint loading"),
        ("Specify a memory compression strategy", "lossy summarization of old context", "long-duration conversation agent", "no critical fact loss guarantee"),
        ("Design a state cleanup mechanism", "TTL-based automatic eviction", "idle agent session management", "no unbounded state growth guarantee"),
        ("Architect a durable agent queue", "persistent task queue with ack", "agent task processing pipeline", "no task loss on crash guarantee"),
        ("Design a state versioning scheme", "optimistic concurrency control", "concurrent agent state access", "conflict detection and resolution"),
        ("Specify a memory indexing strategy", "semantic plus temporal index", "knowledge management agent", "fast recall by relevance and recency"),
        ("Design a state encryption strategy", "encryption at rest for sensitive state", "regulated agent workflow", "no plaintext state on disk guarantee"),
        ("Architect a state backup plan", "point-in-time recovery for agent state", "mission-critical agent system", "RPO of five minutes target"),
        ("Design a context window optimizer", "token budget allocation per section", "multi-part prompt agent", "no context overflow guarantee"),
        ("Specify a state observation layer", "external query without modification", "agent monitoring and debugging", "read-only introspection capability"),
        ("Design a state import-export pipeline", "serialization for migration", "agent deployment across environments", "state portability guarantee"),
        ("Architect a memory garbage collector", "reference-based eviction for unused context", "long-living agent process", "no memory leak from stale references"),
        ("Specify a concurrent state access policy", "read-write lock versus CAS", "multi-threaded agent state manager", "no data race in state access guarantee"),
    ]
    return _build_prompts(n, items, "Agent State Management", "agent infrastructure architect")

def gen_4_6(n):
    items = [
        ("Design an agent evaluation framework", "task-specific success criteria", "production agent benchmarking", "quantitative and qualitative scoring"),
        ("Specify an agent debugging trace format", "structured per-step logging", "agent troubleshooting pipeline", "root cause identification support"),
        ("Design an agent behavior replay tool", "deterministic execution from trace", "agent incident debugging", "reproduction from recorded state"),
        ("Architect an agent regression test suite", "golden scenario preservation", "agent update verification pipeline", "no behavioral regression guarantee"),
        ("Design an agent performance profiler", "token and latency breakdown per step", "production agent optimization", "bottleneck identification target"),
        ("Specify an agent hallucination detector", "grounded versus fabricated output check", "knowledge-grounded agent audit", "false claim identification rate"),
        ("Design an agent observability dashboard", "step-level metric visualization", "production agent fleet monitoring", "real-time health and performance view"),
        ("Architect an agent A versus B testing framework", "controlled comparison of agent versions", "agent improvement pipeline", "statistical significance in evaluation"),
        ("Design an agent cost analyzer", "per-step token and dollar breakdown", "budget-aware agent optimization", "cost hotspot identification"),
        ("Specify an agent failure classifier", "error taxonomy for agent issues", "production incident analysis", "root cause category assignment"),
        ("Design an agent trace viewer", "timeline visualization of tool calls", "agent debugging interface", "step-by-step execution inspection"),
        ("Architect an agent assertion library", "testable properties for agent behavior", "agent test framework", "verifiable correctness guarantee"),
        ("Design an agent smoke test", "minimal end-to-end verification", "deployment pipeline for agents", "no broken deployment guarantee"),
        ("Specify an agent quality metric suite", "accuracy, latency, cost, and safety scores", "production agent monitoring", "trend tracking and alerting"),
        ("Design an agent log aggregation pipeline", "structured log collection per step", "multi-agent fleet observability", "centralized debugging capability"),
        ("Architect an agent behavioral test harness", "scenario-based evaluation", "agent release testing pipeline", "comprehensive coverage of tool paths"),
        ("Design an agent debugging sandbox", "isolated reproduction environment", "agent incident investigation", "no side effects on production guarantee"),
        ("Specify an agent error injection framework", "fault simulation for resilience testing", "agent reliability test suite", "graceful failure verification"),
        ("Design an agent diff tool", "output comparison across agent versions", "agent update impact analysis", "regression detection per scenario"),
        ("Architect an agent alert system", "anomaly-based alerting on metrics", "production agent monitoring platform", "false positive rate minimization"),
        ("Design an agent capability matrix test", "tool coverage verification per scenario", "agent regression suite", "no untested tool path guarantee"),
        ("Specify an agent introspection endpoint", "runtime state query for debugging", "production agent API", "safe inspection without side effects"),
        ("Design an agent timeout debugger", "step-level latency profiling", "slow agent investigation", "per-step wall time breakdown"),
        ("Architect an agent test data generator", "scenario fixture creation", "agent evaluation pipeline", "diverse and representative test cases"),
        ("Design an agent behavioral drift monitor", "output distribution change detection", "production agent quality assurance", "alert on significant behavioral change"),
    ]
    return _build_prompts(n, items, "Agent Evaluation", "agent reliability engineer")

# Chapter 5 generators
def gen_5_1(n):
    items = [
        ("Design an inference latency optimization plan", "batch size tuning with throughput target", "GPU inference serving endpoint", "P99 latency below 200ms guarantee"),
        ("Specify a model quantization strategy", "INT8 post-training quantization", "production LLM inference pipeline", "accuracy preservation at lower precision"),
        ("Design a KV cache optimization layer", "prefix caching for shared system prompts", "multi-tenant LLM serving platform", "cache hit rate maximization"),
        ("Architect a speculative decoding pipeline", "draft model with verification", "large language model inference", "2x throughput improvement target"),
        ("Design a continuous batching scheduler", "dynamic batch formation", "high-throughput inference server", "GPU utilization above 80 percent"),
        ("Specify a tensor parallel sharding plan", "per-layer weight distribution", "multi-GPU inference cluster", "communication overhead minimization"),
        ("Design a pipeline parallel strategy", "micro-batch overlap across stages", "large model training and inference", "bubble time minimization"),
        ("Architect a model distillation pipeline", "teacher-student knowledge transfer", "large model compression", "latency reduction with accuracy retention"),
        ("Design a prompt caching strategy", "prefix-aware response caching", "RAG-based assistant API", "cache hit for repeated queries"),
        ("Specify a connection pooling strategy", "warm inference sessions", "model serving API gateway", "cold start elimination guarantee"),
        ("Design a load balancing strategy for inference", "GPU-aware routing", "multi-GPU inference fleet", "no hot GPU guarantee"),
        ("Architect a prefill-decode separation", " disaggregated prefill and decode", "large-scale LLM serving platform", "optimal resource utilization per phase"),
        ("Design a model warmup procedure", "eager initialization on startup", "inference service deployment", "no first-request latency spike guarantee"),
        ("Specify a memory bandwidth optimization plan", "memory layout improvement", "GPU inference kernel", "bandwidth-bound workload acceleration"),
        ("Design a dynamic sequence length strategy", "padding elimination per batch", "variable-length input inference", "no wasted compute on padding tokens"),
        ("Architect a multi-model serving platform", "time-sliced GPU sharing", "multi-tenant inference cluster", "fair resource allocation per model"),
        ("Design a streaming response optimizer", "first-token latency minimization", "LLM chat API endpoint", "sub-second first token target"),
        ("Specify a CUDA kernel optimization plan", "custom kernel for attention", "transformer inference engine", "roofline analysis and bottleneck removal"),
        ("Design a request priority queue", "latency-sensitive versus batch routing", "mixed-priority inference API", "no starvation for low-priority batch"),
        ("Architect a gradient checkpoint tradeoff", "memory versus compute balance", "large model fine-tuning pipeline", "training throughput optimization"),
        ("Design an inference autoscaling rule", "queue-depth-based scaling", "Kubernetes inference deployment", "scale-up before saturation target"),
        ("Specify a model sharding strategy for CPU", "core-affinity assignment", "edge inference deployment", "latency on commodity hardware target"),
        ("Design a response streaming protocol", "SSE with incremental JSON", "LLM streaming API design", "partial response consumption by client"),
        ("Architect a multi-LoRA serving pipeline", "dynamic adapter loading", "fine-tuned model serving platform", "per-request adapter selection guarantee"),
        ("Design an inference cold-start optimizer", "model pre-loading on scale-up", "autoscaling inference fleet", "sub-second cold start guarantee"),
        ("Specify a tokenizer optimization plan", "fast tokenization with caching", "high-throughput text processing pipeline", "no tokenization bottleneck guarantee"),
        ("Design a GPU memory budget planner", "activation versus weight memory", "inference service memory profiling", "no OOM under peak load guarantee"),
        ("Architect a request coalescing layer", "batch aggregation with deadline", "low-latency inference API", "batch without added latency guarantee"),
        ("Design an inference profiling pipeline", "per-layer timing breakdown", "model performance analysis tool", "identify top 3 latency contributors"),
        ("Specify a hardware utilization monitor", "GPU SM and memory bandwidth tracking", "production inference cluster", "utilization and efficiency metrics dashboard"),
    ]
    return _build_prompts(n, items, "Inference Performance", "ML performance engineer")

def gen_5_2(n):
    items = [
        ("Design a token cost optimization plan", "prompt compression and context pruning", "LLM-powered application platform", "30 percent cost reduction target"),
        ("Specify a model routing strategy", "cheap model for simple queries", "multi-tier LLM API gateway", "cost savings via model selection"),
        ("Design a caching strategy for LLM responses", "semantic similarity-based cache hit", "RAG question-answering platform", "cache hit rate above 40 percent target"),
        ("Architect a prompt token budget manager", "per-request token allocation", "multi-feature AI application", "no budget overrun guarantee"),
        ("Design a batch processing cost optimizer", "off-peak batch inference scheduling", "non-real-time AI workload", "50 percent cost reduction via scheduling"),
        ("Specify a model fine-tuning cost-benefit analysis", "fine-tune versus prompt engineering tradeoff", "repeated task with large prompt", "break-even usage threshold"),
        ("Design a usage-based billing meter", "token-count accurate cost tracking", "multi-tenant AI platform", "per-tenant cost allocation guarantee"),
        ("Architect a spot instance inference strategy", "preemptible GPU for batch", "batch inference workload", "70 percent cost reduction with checkpointing"),
        ("Design a context window cost optimizer", "sliding window with summarization", "long-conversation AI assistant", "no exponential token growth guarantee"),
        ("Specify a model size selection policy", "task-difficulty-based model choice", "multi-model inference platform", "cheapest sufficient model guarantee"),
        ("Design a response length limiter", "max-token enforcement per tier", "API plan with usage tiers", "no cost spike from verbose outputs"),
        ("Architect a prompt template cost audit", "token count per template version", "AI application prompt library", "cost-aware prompt optimization"),
        ("Design a multi-provider routing strategy", "cost and latency comparison across vendors", "multi-cloud AI inference platform", "cheapest provider per request class"),
        ("Specify a free-tier usage limiter", "daily token quota per user", "freemium AI API platform", "no cost overrun from free tier guarantee"),
        ("Design a cost anomaly detector", "unusual spend pattern alerting", "AI platform billing monitor", "spike detection within one hour target"),
        ("Architect a content-based deduplication layer", "identical query detection", "high-volume AI search platform", "no duplicate inference cost guarantee"),
        ("Design a model distillation cost plan", "student model for production traffic", "expensive teacher model replacement", "inference cost reduction with quality retention"),
        ("Specify a prompt chain cost optimizer", "intermediate step minimization", "multi-step agent workflow", "token reduction per step target"),
        ("Design a cost-per-request dashboard", "real-time spend visualization", "AI platform cost management", "per-feature and per-tenant cost breakdown"),
        ("Architect a reserved capacity plan", "committed use discount versus on-demand", "steady-state inference workload", "optimal commitment level calculation"),
        ("Design a semantic cache invalidation strategy", "stale response eviction", "LLM response caching layer", "freshness and cost balance"),
        ("Specify a multi-model cost benchmark", "cost per quality point comparison", "model selection for production", "Pareto-optimal model identification"),
        ("Design a token-efficient prompting strategy", "few-shot example minimization", "prompt engineering for cost", "maintained accuracy with fewer tokens"),
        ("Architect a cost alerting pipeline", "budget threshold with escalation", "enterprise AI spending control", "no silent cost overrun guarantee"),
        ("Design an embedding cost optimizer", "batch embedding with caching", "vector search platform", "no redundant embedding calls guarantee"),
        ("Specify a usage forecasting model", "capacity and cost projection", "AI platform growth planning", "monthly spend forecast with confidence interval"),
        ("Design a model warm pool cost calculator", "idle GPU cost versus cold start", "inference autoscaling decision", "optimal warm pool size target"),
        ("Architect a tiered pricing model", "per-tier feature and rate limits", "AI API commercial platform", "margin optimization per tier"),
        ("Design a cost attribution pipeline", "per-feature token cost tagging", "multi-feature AI application", "feature-level profitability analysis"),
        ("Specify a GPU utilization optimizer", "batch size to maximize throughput per dollar", "GPU inference cluster", "cost per token minimization target"),
    ]
    return _build_prompts(n, items, "Cost Optimization", "AI cost optimization engineer")

def gen_5_3(n):
    items = [
        ("Design a distributed tracing pipeline", "OpenTelemetry-based instrumentation", "microservice observability stack", "end-to-end request correlation"),
        ("Specify a structured logging standard", "JSON with correlation ID", "enterprise service fleet", "searchable and parseable log format"),
        ("Design a metrics collection pipeline", "Prometheus with histogram buckets", "production inference service", "P99 latency and error rate tracking"),
        ("Architect a log aggregation platform", "centralized log collection with retention", "multi-service observability stack", "30-day searchable retention guarantee"),
        ("Design a service mesh observability layer", "sidecar-based metric emission", "Istio service mesh deployment", "no manual instrumentation required guarantee"),
        ("Specify a distributed trace sampling strategy", "head-based versus tail-based sampling", "high-throughput API platform", "1 percent sample with anomaly retention"),
        ("Design a custom metric definition standard", "naming convention and unit specification", "enterprise metrics catalog", "consistency across teams guarantee"),
        ("Architect a health check aggregation layer", "dependency-aware readiness probe", "microservice deployment fleet", "no false positive health check guarantee"),
        ("Design an alert routing pipeline", "severity-based on-call escalation", "production incident management", "no alert fatigue guarantee"),
        ("Specify a log-based alerting rule set", "error rate and latency threshold alerts", "production API monitoring", "actionable alert per symptom"),
        ("Design a synthetic monitoring probe", "scheduled API endpoint check", "production availability monitoring", "external perspective health verification"),
        ("Architect a real-time monitoring dashboard", "Grafana with live data source", "production operations center", "sub-minute data freshness guarantee"),
        ("Design a trace correlation strategy", "W3C Trace Context header propagation", "distributed microservice call chain", "no broken trace chain guarantee"),
        ("Specify a metric cardinality guard", "label value explosion prevention", "Prometheus metrics pipeline", "no unbounded cardinality guarantee"),
        ("Design a log level strategy", "DEBUG through FATAL per environment", "enterprise application logging", "production at INFO with dynamic DEBUG toggle"),
        ("Architect an observability cost optimizer", "log volume reduction with sampling", "high-volume telemetry pipeline", "cost reduction without blind spots guarantee"),
        ("Design a service dependency map", "auto-discovered from trace data", "microservice topology visualization", "real-time dependency graph guarantee"),
        ("Specify an SLI definition template", "error budget and burn rate calculation", "SLO management platform", "structured SLI per user-facing service"),
        ("Design a golden signal dashboard", "latency, traffic, errors, saturation", "production service monitoring", "RED method for REST services guarantee"),
        ("Architect a profiling integration plan", "continuous profiling in production", "Go performance monitoring", "no overhead profiling guarantee"),
        ("Design a trace storage strategy", "hot storage with TTL-based archival", "distributed tracing platform", "cost-effective long-term retention guarantee"),
        ("Specify a metric annotation pipeline", "deployment event correlation", "production change tracking", "metric change attribution to deployments guarantee"),
        ("Design an observability-as-code pipeline", "IaC for dashboards and alerts", "GitOps observability management", "version-controlled monitoring guarantee"),
        ("Architect a multi-cluster observability federation", "cross-cluster metric aggregation", "global microservice fleet", "unified view across regions guarantee"),
        ("Design a debug log on-demand system", "runtime log level without restart", "production troubleshooting tool", "no redeploy for log level change guarantee"),
        ("Specify a telemetry pipeline architecture", "collector to backend with buffering", "enterprise observability platform", "no data loss on backend outage guarantee"),
        ("Design a business metric tracking layer", "revenue and conversion per deployment", "product analytics integration", "business impact correlation with changes guarantee"),
        ("Architect a trace-based root cause analyzer", "anomaly detection on trace spans", "automated incident diagnosis tool", "top 3 suspect spans identification guarantee"),
        ("Design a log search optimization plan", "inverted index with field filtering", "high-cardinality log search platform", "sub-second query for recent logs guarantee"),
        ("Specify an observability gap audit", "missing metric and log inventory", "production service observability review", "no blind spots for critical paths guarantee"),
    ]
    return _build_prompts(n, items, "Observability Design", "observability architect")

def gen_5_4(n):
    items = [
        ("Design a token efficiency prompt strategy", "concise instruction formatting", "LLM application prompt engineering", "maintained quality with fewer tokens"),
        ("Specify a context window management plan", "sliding window with priority retention", "multi-turn conversation agent", "no critical context loss guarantee"),
        ("Design a prompt compression technique", "abbreviation and reference elimination", "long system prompt optimization", "50 percent token reduction target"),
        ("Architect a context prioritization scheme", "importance scoring per context item", "RAG-based assistant with large context", "top-k retrieval with relevance scoring"),
        ("Design a multi-turn context strategy", "incremental summarization of history", "long conversation AI assistant", "bounded token growth per turn guarantee"),
        ("Specify a few-shot example selector", "diverse and minimal example curation", "in-context learning optimization", "maximum signal with minimum tokens"),
        ("Design a context deduplication layer", "semantic similarity for redundant text", "multi-source context aggregation", "no repeated information in context guarantee"),
        ("Architect a dynamic context window", "adaptive sizing per query complexity", "variable-difficulty AI assistant", "simple queries use fewer tokens guarantee"),
        ("Design a prompt chain optimizer", "intermediate result compression", "multi-step agent workflow", "no redundant context propagation guarantee"),
        ("Specify a conversation memory strategy", "rolling summary plus recent messages", "long-running chat application", "bounded context per request guarantee"),
        ("Design a context truncation policy", "head and tail preservation", "overflowing context window handling", "critical information at boundaries guarantee"),
        ("Architect a retrieval-augmented context ranker", "relevance-scored chunk ordering", "document-grounded AI assistant", "most relevant context first guarantee"),
        ("Design a system prompt optimization plan", "token-efficient instruction design", "enterprise LLM application", "maintained instruction clarity with fewer tokens"),
        ("Specify a context window partitioning scheme", "budget allocation per section", "multi-component prompt system", "no single section dominating context guarantee"),
        ("Design a semantic compression pipeline", "summarization of retrieved passages", "RAG context preparation layer", "information density improvement guarantee"),
        ("Architect a context versioning strategy", "snapshot for reproducibility", "production LLM request audit", "exact context replay for debugging guarantee"),
        ("Design a token budget enforcer", "hard limit with graceful truncation", "cost-sensitive AI application", "no budget overrun guarantee"),
        ("Specify a context freshness strategy", "recent over old for time-sensitive data", "news aggregation AI assistant", "no stale information in response guarantee"),
        ("Design a multi-modal context manager", "text and image token allocation", "vision-language AI assistant", "optimal cross-modal context balance guarantee"),
        ("Architect a context relevance feedback loop", "user interaction for context refinement", "adaptive retrieval system", "improved relevance over time guarantee"),
        ("Design a prompt template parameterizer", "variable substitution with token counting", "dynamic prompt construction pipeline", "no token overflow from parameters guarantee"),
        ("Specify a context embedding strategy", "pre-computed embeddings for frequent items", "RAG performance optimization", "no re-embedding for cached items guarantee"),
        ("Design a context window monitor", "token usage per request tracking", "LLM API cost and performance monitoring", "context usage trend and alert guarantee"),
        ("Architect a cross-request context sharing strategy", "shared context cache for common queries", "multi-user AI platform", "no redundant context construction guarantee"),
        ("Design a prompt minimization strategy", "instruction consolidation and deduplication", "production prompt library audit", "maintained output quality with reduced input guarantee"),
        ("Specify a context-grounding verification", "response claim tracing to context", "hallucination prevention pipeline", "no unsupported claims guarantee"),
        ("Design a multi-document context merger", "intelligent deduplication across sources", "multi-source RAG assistant", "coherent context without redundancy guarantee"),
        ("Architect a context lifecycle manager", "creation, update, and eviction policy", "long-lived agent context store", "no stale or orphaned context guarantee"),
        ("Design a token-efficient response format", "structured over verbose prose", "API response optimization", "reduced output tokens with same information guarantee"),
        ("Specify a context audit trail", "token-level provenance per response", "regulated AI system compliance", "full traceability of source material guarantee"),
    ]
    return _build_prompts(n, items, "Token and Context", "prompt optimization engineer")

def gen_5_5(n):
    items = [
        ("Design a multi-layer caching strategy", "CDN, edge, and origin cache hierarchy", "global content delivery platform", "cache hit above 90 percent target"),
        ("Specify a cache invalidation protocol", "event-driven invalidation with TTL fallback", "distributed cache layer", "no stale data beyond TTL guarantee"),
        ("Design a read-through cache layer", "transparent cache population on miss", "database access optimization", "no cache stampede guarantee"),
        ("Architect a write-behind cache strategy", "write coalescing with durability window", "high-throughput write service", "batched writes for throughput guarantee"),
        ("Design a cache warmup procedure", "pre-population on deployment", "cold-start mitigation for cache layer", "no thundering herd on first requests guarantee"),
        ("Specify a cache key design strategy", "normalization and collision-free key format", "multi-tenant cache namespace", "no cache key collision guarantee"),
        ("Design a cache eviction policy", "LRU with size and TTL enforcement", "bounded cache memory management", "no unbounded memory growth guarantee"),
        ("Architect a distributed cache topology", "consistent hashing for cache partitioning", "Redis cluster cache deployment", "no hot shard under balanced keys guarantee"),
        ("Design a cache-aside pattern with refresh", "background refresh before expiry", "latency-sensitive cached data", "no cache miss on expiry guarantee"),
        ("Specify a cache consistency model", "write-through with read repair", "read-heavy database optimization", "eventual consistency within one second guarantee"),
        ("Design a latency reduction plan", "edge caching and connection pooling", "global API response time optimization", "P50 below 50ms target"),
        ("Architect a cache sharding strategy", "virtual node distribution", "large-scale cache cluster", "even data distribution guarantee"),
        ("Design a cache monitoring dashboard", "hit rate and eviction rate tracking", "cache operations observability", "anomaly alert on hit rate drop guarantee"),
        ("Specify a cache compression strategy", "value compression for large objects", "memory-constrained cache deployment", "50 percent memory reduction guarantee"),
        ("Design a cache fallback strategy", "graceful degradation on cache outage", "cache-optional service design", "continued operation during cache failure guarantee"),
        ("Architect a multi-tier cache strategy", "local, distributed, and persistent layers", "high-performance read platform", "optimal latency and freshness tradeoff guarantee"),
        ("Design a cache preloading pipeline", "predictive population based on access patterns", "content recommendation cache", "no cold cache for popular items guarantee"),
        ("Specify a cache TTL optimization plan", "per-key TTL based on update frequency", "dynamic cache freshness tuning", "no over-stale or over-fresh data guarantee"),
        ("Design a cache lock strategy", "single-flight for cache miss prevention", "concurrent miss deduplication", "no thundering herd on popular key guarantee"),
        ("Architect a cache warming scheduler", "off-peak pre-population for daily data", "periodic data refresh cache", "fresh cache before peak hours guarantee"),
    ]
    return _build_prompts(n, items, "Caching and Latency", "performance and caching engineer")

def gen_5_6(n):
    items = [
        ("Design a telemetry pipeline architecture", "collector to storage with buffering", "enterprise observability platform", "no data loss on backend outage guarantee"),
        ("Specify an alerting rule taxonomy", "symptom-based versus cause-based alerting", "production monitoring system", "actionable alert with runbook link guarantee"),
        ("Design an SLO monitoring dashboard", "error budget burn rate visualization", "service reliability management platform", "real-time budget consumption tracking guarantee"),
        ("Architect a notification routing system", "severity and team-based escalation", "multi-team alert management", "no orphaned alert guarantee"),
        ("Design a custom metric exporter", "application-specific metric emission", "Prometheus integration for AI service", "per-request cost and latency metric guarantee"),
        ("Specify a log analysis pipeline", "structured query and anomaly detection", "production log investigation tool", "fast pattern search across billions of logs guarantee"),
        ("Design a trace sampling optimization plan", "tail-based sampling for error retention", "distributed tracing platform", "100 percent error trace retention guarantee"),
        ("Architect a real-time alerting engine", "streaming alert evaluation", "high-throughput metric pipeline", "sub-minute alert detection guarantee"),
        ("Design a composite alert rule", "multi-signal correlation for noise reduction", "production incident prevention", "no single-signal false positive guarantee"),
        ("Specify a telemetry retention policy", "per-data-type retention and archival", "compliance-aware observability storage", "regulated retention with cost optimization guarantee"),
        ("Design an alert fatigue mitigation plan", "deduplication and grouping strategy", "enterprise alert management platform", "no duplicate alert storm guarantee"),
        ("Architect a business metric telemetry layer", "revenue and conversion tracking", "product analytics integration", "business impact correlation with technical metrics guarantee"),
        ("Design a synthetic alert test", "alert injection and delivery verification", "alerting pipeline reliability test", "no silent alert failure guarantee"),
        ("Specify a metric aggregation strategy", "pre-computed rollups for dashboard speed", "high-cardinality metric platform", "sub-second dashboard query guarantee"),
        ("Design a trace-based alerting rule", "latency anomaly on trace spans", "automated performance regression detection", "no manual threshold tuning guarantee"),
        ("Architect a multi-region telemetry aggregation", "cross-region metric and log collection", "global service observability", "unified view with regional drill-down guarantee"),
        ("Design a canary deployment monitor", "metric comparison between canary and stable", "progressive delivery observability", "automatic rollback trigger guarantee"),
        ("Specify a telemetry data quality check", "completeness and freshness verification", "observability pipeline monitoring", "no silent telemetry gap guarantee"),
        ("Design an on-call alert routing policy", "rotation and escalation chain", "team alert management workflow", "no alert during off-hours for non-critical guarantee"),
        ("Design a cost telemetry tracker", "per-service resource cost attribution", "FinOps integration with observability", "real-time cost visibility guarantee"),
    ]
    return _build_prompts(n, items, "Telemetry and Alerting", "observability and alerting engineer")

# Chapter 6 generators
def gen_6_1(n):
    items = [
        ("Design a failure mode catalog", "FMEA for each component", "distributed payment processing system", "severity and probability scoring per failure"),
        ("Specify a resilience testing plan", "chaos engineering experiment design", "production microservice cluster", "validated resilience under fault injection"),
        ("Design a graceful degradation strategy", "feature shedding under partial failure", "e-commerce platform during peak load", "core checkout always available guarantee"),
        ("Architect a bulkhead isolation pattern", "resource pool per service", "multi-tenant inference platform", "no noisy neighbor cascading failure guarantee"),
        ("Design a circuit breaker configuration", "failure threshold and recovery window", "service-to-service communication layer", "no cascade from downstream failure guarantee"),
        ("Specify a timeout strategy", "per-call deadline propagation", "distributed request chain", "no indefinite wait guarantee"),
        ("Design a retry with backoff strategy", "exponential jitter and max attempts", "HTTP client integration layer", "no retry storm guarantee"),
        ("Architect a failover mechanism", "automatic primary-to-secondary switch", "database high-availability deployment", "RPO of zero and RTO under 30 seconds guarantee"),
        ("Design a health check strategy", "liveness versus readiness probe distinction", "Kubernetes service deployment", "no false positive health check guarantee"),
        ("Specify a backpressure mechanism", "queue depth and flow control", "event processing pipeline", "no memory exhaustion under load guarantee"),
        ("Design a rate limiting failure mode", "throttle behavior under overload", "API gateway under traffic spike", "graceful 429 versus crash guarantee"),
        ("Architect a dependency failure isolation", "per-dependency circuit breaker", "service with multiple downstream calls", "no one failure taking down all features guarantee"),
        ("Design a partial failure handling strategy", "feature flag for degraded mode", "multi-dependency service platform", "partial availability over total outage guarantee"),
        ("Specify a dead letter queue strategy", "poison message quarantine", "message processing pipeline", "no infinite retry loop guarantee"),
        ("Design a crash recovery procedure", "state restoration from checkpoint", "long-running agent workflow", "resume without data loss guarantee"),
        ("Architect a network partition handling plan", "split-brain prevention with quorum", "distributed consensus cluster", "no dual-writer conflict guarantee"),
        ("Design a slow consumer strategy", "buffering and shedding under lag", "stream processing pipeline", "no memory overflow from slow consumer guarantee"),
        ("Specify a dependency timeout cascade prevention", "per-layer timeout budget", "multi-hop service call chain", "no upstream timeout from downstream slowness guarantee"),
        ("Design a resource exhaustion defense", "memory and connection pool limits", "high-traffic inference service", "no OOM from resource exhaustion guarantee"),
        ("Architect a graceful shutdown procedure", "in-flight request draining with deadline", "rolling deployment of stateful service", "no dropped requests during deploy guarantee"),
        ("Design a failure detection mechanism", "heartbeat and watchdog combination", "distributed worker node fleet", "detection within 5 seconds guarantee"),
        ("Specify a load shedding policy", "priority-based request dropping under overload", "API platform during traffic surge", "premium tier always served guarantee"),
        ("Design a fail-safe default strategy", "safe default on dependency failure", "configuration-dependent service", "no crash on config unavailable guarantee"),
        ("Architect a multi-region failover plan", "region evacuation and traffic shift", "global service availability platform", "RTO under 5 minutes guarantee"),
        ("Design a failure analysis dashboard", "incident timeline and root cause", "production reliability monitoring", "MTTR reduction target guarantee"),
        ("Specify a thread pool exhaustion defense", "bounded queue with rejection policy", "Java concurrent service under load", "no unbounded queue growth guarantee"),
        ("Design a disk full failure handler", "graceful degradation and alert", "log-heavy service deployment", "no crash on disk full guarantee"),
        ("Architect a startup failure recovery plan", "retry with exponential backoff", "service with external dependency on boot", "no infinite restart loop guarantee"),
        ("Design a cache failure strategy", "fallback to origin on cache outage", "cache-dependent read service", "continued operation during cache downtime guarantee"),
        ("Specify a graceful error response strategy", "structured error with retry guidance", "API error response design", "no stack trace leakage guarantee"),
    ]
    return _build_prompts(n, items, "Failure and Resilience", "reliability engineer")

def gen_6_2(n):
    items = [
        ("Design a horizontal scaling strategy", "stateless service with auto-scaling", "web application backend service", "scale to 1000 replicas guarantee"),
        ("Specify a vertical scaling plan", "resource request and limit tuning", "Kubernetes deployment optimization", "no OOM with right-sized pods guarantee"),
        ("Design a database read scaling strategy", "read replica with routing", "high-read PostgreSQL database", "no replica lag beyond one second guarantee"),
        ("Architect a write scaling strategy", "sharding with write distribution", "high-write database platform", "no hot shard under balanced writes guarantee"),
        ("Design a cache scaling plan", "cluster expansion with rebalancing", "Redis cache under growing load", "no downtime during scale event guarantee"),
        ("Specify a queue-based scaling strategy", "consumer auto-scaling on queue depth", "message processing worker fleet", "no backlog growth under peak guarantee"),
        ("Design a GPU scaling plan", "autoscaling inference with GPU pool", "LLM inference serving platform", "scale-up within 2 minutes of load increase guarantee"),
        ("Architect a multi-region scaling strategy", "geo-distributed traffic routing", "global AI service platform", "no single region bottleneck guarantee"),
        ("Design a connection pool scaling strategy", "pool size proportional to instances", "database-backed service fleet", "no connection exhaustion at scale guarantee"),
        ("Specify a partitioning strategy for scale", "shard key selection for even distribution", "large-scale time-series database", "no hot partition under time-based writes guarantee"),
        ("Design a CDN scaling strategy", "edge POP expansion with origin shield", "global content delivery platform", "no origin overload during viral content guarantee"),
        ("Architect a microservice scaling strategy", "per-service independent autoscaling", "polyglot microservice platform", "no resource contention between services guarantee"),
        ("Design a WebSocket connection scaling plan", "sticky session with horizontal scaling", "real-time notification service", "no connection limit bottleneck guarantee"),
        ("Specify a search index scaling strategy", "sharded index with routing", "Elasticsearch cluster at scale", "no query timeout under concurrent search guarantee"),
        ("Design a batch scaling strategy", "parallelism with resource limits", "ETL pipeline scaling", "no bottleneck stage under max parallelism guarantee"),
        ("Architect a stateful service scaling strategy", "consistent hashing with partition migration", "session store at scale", "no session loss during rebalance guarantee"),
        ("Design a rate limit scaling strategy", "distributed token bucket with Redis", "API gateway at high traffic", "no over-limit from clock skew guarantee"),
        ("Specify a storage scaling plan", "tiered storage with auto-tiering", "object storage platform growth", "no cost explosion from data growth guarantee"),
        ("Design a load testing scaling plan", "ramp to 10x current traffic", "pre-scale launch readiness test", "no failure under projected peak load guarantee"),
        ("Architect a scaling decision framework", "metric-driven versus schedule-based scaling", "cloud-native service fleet", "no premature or delayed scaling guarantee"),
        ("Design a predictive scaling strategy", "forecast-based pre-scaling", "traffic-pattern-driven service", "no cold start during expected peak guarantee"),
        ("Specify a multi-tenant scaling plan", "per-tenant resource isolation and limits", "SaaS platform under growth", "no single tenant impacting others guarantee"),
        ("Design a scale-down strategy", "graceful instance termination with drain", "auto-scaling group management", "no dropped requests during scale-down guarantee"),
        ("Architect a data pipeline scaling plan", "throughput increase with partitioning", "Kafka-based event streaming platform", "no consumer lag under increased throughput guarantee"),
        ("Design a hybrid scaling strategy", "burst to cloud from on-premise", "flexible capacity management platform", "no capacity shortage during burst guarantee"),
        ("Specify a connection scaling strategy", "ephemeral port and TIME-WAIT handling", "high-throughput HTTP client service", "no port exhaustion under high concurrency guarantee"),
        ("Design a scaling cost optimizer", "right-size after scale-up event", "cloud resource management automation", "no over-provisioned resources after peak guarantee"),
        ("Architect a multi-AZ scaling strategy", "spread and anti-affinity rules", "Kubernetes production deployment", "no single AZ failure taking all pods guarantee"),
        ("Design a scaling playbook", "manual override for autoscaling rules", "on-call scaling incident response", "no uncontrolled scale event guarantee"),
        ("Specify a capacity planning model", "growth projection with resource budget", "quarterly infrastructure planning", "no capacity shortfall for projected growth guarantee"),
    ]
    return _build_prompts(n, items, "Scaling Strategy", "scalability architect")

def gen_6_3(n):
    items = [
        ("Design an error handling taxonomy", "recoverable versus unrecoverable classification", "production service error model", "no silent error swallowing guarantee"),
        ("Specify a retry with idempotency strategy", "idempotency key with safe retry", "payment processing error recovery", "no duplicate charge on retry guarantee"),
        ("Design a circuit breaker recovery procedure", "half-open probing with gradual ramp", "service dependency failure recovery", "no thundering herd on recovery guarantee"),
        ("Architect a transaction rollback strategy", "distributed transaction compensation", "saga-based order processing pipeline", "no partial commit on failure guarantee"),
        ("Design a dead letter queue recovery workflow", "inspection and reprocessing procedure", "message queue error handling", "no permanent message loss guarantee"),
        ("Specify a graceful error response format", "structured error with correlation ID", "API error response standard", "machine-readable error code guarantee"),
        ("Design an error propagation strategy", "typed error hierarchy across layers", "Go microservice error handling", "no context loss on error wrapping guarantee"),
        ("Architect a partial failure recovery plan", "per-component rollback capability", "multi-step deployment pipeline", "no all-or-nothing failure on partial error guarantee"),
        ("Design a timeout and retry budget", "per-request deadline with retry budget", "distributed call chain error handling", "no infinite retry loop guarantee"),
        ("Specify a panic recovery middleware", "catch and log for graceful degradation", "Go HTTP server error handling", "no crash from single request panic guarantee"),
        ("Design a database transaction retry strategy", "optimistic lock with retry on conflict", "concurrent update error handling", "no data loss on serialization failure guarantee"),
        ("Architect a network error recovery plan", "connection retry with circuit breaker", "HTTP client resilience layer", "no indefinite hang on network failure guarantee"),
        ("Design a degraded mode error handler", "feature shedding with user notification", "partial dependency failure scenario", "graceful user experience during outage guarantee"),
        ("Specify an error correlation strategy", "error code mapping across service boundaries", "multi-service error tracing", "root cause identification from user-facing error guarantee"),
        ("Design a retry storm prevention mechanism", "max retry cap with jitter", "cascading retry under load", "no retry amplification during outage guarantee"),
        ("Architect a fail-fast error strategy", "immediate rejection for invalid input", "API validation error handling", "no wasted compute on invalid requests guarantee"),
        ("Design a compensating transaction pattern", "undo logic for each saga step", "distributed workflow error recovery", "eventual consistency with explicit compensation guarantee"),
        ("Specify a timeout cascade prevention strategy", "per-layer timeout budget enforcement", "multi-hop service call chain", "no upstream timeout from downstream slowness guarantee"),
        ("Design an error rate monitor", "error rate spike detection and alert", "production error tracking pipeline", "alert within 1 minute of error spike guarantee"),
        ("Architect a rollback automation pipeline", "automatic rollback on health check failure", "deployment error recovery system", "no human intervention for rollback guarantee"),
        ("Design a connection error handler", "pool eviction on broken connection", "database connection error recovery", "no use of stale connections guarantee"),
        ("Specify a serialization error handler", "malformed data quarantine", "data pipeline error handling", "no pipeline halt on one bad record guarantee"),
        ("Design a concurrency error handler", "optimistic retry on version conflict", "concurrent update error recovery", "no data corruption on race condition guarantee"),
        ("Architect a disk error recovery plan", "disk full and IO error handling", "storage-dependent service error handling", "no data loss on disk error guarantee"),
        ("Design a memory error handler", "OOM with graceful degradation", "memory-constrained service error handling", "no crash from transient memory pressure guarantee"),
        ("Specify a configuration error handler", "default to safe config on parse failure", "service startup error handling", "no crash on malformed configuration guarantee"),
        ("Design a dependency error isolation", "feature flag on dependency failure", "multi-dependency service error handling", "no total outage from single dependency failure guarantee"),
        ("Architect a health-based error recovery", "health probe triggers restart", "Kubernetes pod error recovery", "no zombie pod after error guarantee"),
        ("Design an error audit trail", "structured error log with context", "production error investigation", "root cause traceable from error log guarantee"),
        ("Specify a fallback strategy for AI errors", "rule-based fallback when model fails", "AI inference error recovery pipeline", "no total outage from model unavailability guarantee"),
    ]
    return _build_prompts(n, items, "Error and Recovery", "reliability and error handling engineer")

def gen_6_4(n):
    items = [
        ("Design a disaster recovery plan", "hot standby with automatic failover", "mission-critical AI platform", "RTO under 5 minutes and RPO under 1 minute guarantee"),
        ("Specify a backup strategy", "incremental with point-in-time recovery", "production database platform", "no data loss beyond 5 minutes guarantee"),
        ("Design a multi-region disaster recovery topology", "active-passive with health-based failover", "global service availability platform", "no manual intervention for failover guarantee"),
        ("Architect a data replication strategy for DR", "synchronous within region and async across regions", "geo-replicated database deployment", "zero data loss within region guarantee"),
        ("Design a business continuity plan", "degraded mode operation during disaster", "enterprise AI platform", "critical features available within 15 minutes guarantee"),
        ("Specify a disaster recovery test schedule", "quarterly failover exercise", "DR readiness verification program", "no untested DR procedure guarantee"),
        ("Design a cold standby recovery plan", "infrastructure-as-code for rapid rebuild", "cost-optimized DR strategy", "rebuild within 30 minutes guarantee"),
        ("Architect a warm standby deployment", "scaled-down replica in secondary region", "balanced DR cost and recovery", "scale-up within 5 minutes of failover guarantee"),
        ("Design a backup verification pipeline", "automated restore test per backup", "backup integrity assurance", "no unverified backup in production guarantee"),
        ("Specify a disaster declaration procedure", "criteria and authority for failover", "DR decision-making framework", "no ambiguity in failover authority guarantee"),
        ("Design a runbook for regional outage", "step-by-step failover to secondary", "on-call DR response procedure", "complete failover within 10 minutes guarantee"),
        ("Architect a cross-region traffic shifting strategy", "DNS-based global load balancing", "multi-region service deployment", "no manual DNS update for failover guarantee"),
        ("Design a data loss prevention audit", "RPO verification per data store", "DR compliance verification", "no data store without defined RPO guarantee"),
        ("Specify a DR cost optimization plan", "right-sized standby versus active-active tradeoff", "cost-aware disaster recovery strategy", "no unnecessary standby cost guarantee"),
        ("Design a communication plan for disaster", "stakeholder notification tree", "incident communication during failover", "no delayed notification guarantee"),
        ("Architect a chaos disaster test", "region termination simulation", "DR readiness validation", "successful failover within RTO guarantee"),
        ("Design a backup encryption strategy", "encrypted backup with key rotation", "secure disaster recovery platform", "no unencrypted backup guarantee"),
        ("Specify a database clone for DR testing", "snapshot-based test environment", "non-disruptive DR testing", "no production impact from DR test guarantee"),
        ("Design a service mesh multi-region failover", "automatic locality-aware routing", "cross-region service mesh deployment", "no cross-region call after failover guarantee"),
        ("Architect a stateful service DR plan", "state replication and recovery", "stateful workload DR strategy", "no state loss on failover guarantee"),
        ("Design a configuration DR strategy", "infrastructure-as-code in version control", "rapid environment rebuild", "no manual configuration for recovery guarantee"),
        ("Specify a DNS failover strategy", "health-checked DNS routing", "global load balancing failover", "no DNS propagation delay beyond 60 seconds guarantee"),
        ("Design a container image DR plan", "multi-region image registry replication", "Kubernetes DR deployment strategy", "no image unavailable in DR region guarantee"),
        ("Architect a secrets management DR plan", "vault replication across regions", "credential availability in DR", "no secret unavailable during failover guarantee"),
        ("Design a CI pipeline DR plan", "secondary CI in failover region", "development continuity during disaster", "no development halt during regional outage guarantee"),
        ("Specify a monitoring DR plan", "observability in secondary region", "visibility during failover event", "no blind operation during disaster guarantee"),
        ("Design a load balancer failover plan", "cross-zone and cross-region failover", "traffic routing DR strategy", "no traffic to failed region guarantee"),
        ("Architect a storage DR plan", "volume replication and snapshot strategy", "persistent data DR strategy", "no data loss beyond RPO guarantee"),
        ("Design a DR compliance audit", "RTO and RPO verification per service", "regulatory DR compliance", "no service without verified DR guarantee"),
        ("Specify a partial disaster recovery plan", "per-criticality tier DR strategy", "tiered disaster recovery framework", "critical services recovered first guarantee"),
    ]
    return _build_prompts(n, items, "Disaster Recovery", "disaster recovery architect")

def gen_6_5(n):
    items = [
        ("Design an AI incident response plan", "model failure and hallucination handling", "production AI service incident management", "containment within 10 minutes guarantee"),
        ("Specify an AI incident classification", "severity by model impact and user reach", "AI platform incident severity matrix", "no misclassified incident severity guarantee"),
        ("Design a model degradation incident handler", "drift detection with rollback", "production ML model incident response", "no degraded model in production beyond 15 minutes guarantee"),
        ("Architect a prompt-related incident response", "system prompt rollback and audit", "LLM application incident handling", "no compromised prompt in production guarantee"),
        ("Design a hallucination incident procedure", "output recall and correction", "AI content generation incident response", "no hallucinated content remaining in production guarantee"),
        ("Specify a model unavailability incident plan", "fallback to cached or rule-based response", "model outage incident response", "no total outage from model downtime guarantee"),
        ("Design a data pipeline incident handler", "upstream data quality failure response", "ML pipeline incident response", "no model trained on corrupt data guarantee"),
        ("Architect an AI safety incident response", "harmful output containment and review", "AI safety incident management framework", "no harmful content reaching users guarantee"),
        ("Design a cost spike incident procedure", "anomaly detection with circuit breaker", "AI cost incident response", "no unbounded cost from runaway inference guarantee"),
        ("Specify a multi-tenant AI incident plan", "per-tenant impact assessment and isolation", "multi-tenant AI platform incident response", "no cross-tenant impact from single incident guarantee"),
        ("Design a model rollback incident procedure", "instant revert to prior model version", "AI deployment incident response", "no extended outage from bad model deploy guarantee"),
        ("Architect a tool failure incident plan", "agent tool outage with fallback", "agentic AI incident response", "no agent failure from single tool outage guarantee"),
        ("Design an AI infrastructure incident handler", "GPU cluster failure response", "inference infrastructure incident response", "no prolonged outage from hardware failure guarantee"),
        ("Specify a poisoning incident response", "training data contamination procedure", "data integrity incident response", "no deployed model from poisoned data guarantee"),
        ("Design an adversarial attack incident plan", "detected attack containment and hardening", "AI security incident response", "no continued exploitation after detection guarantee"),
        ("Architect a compliance incident handler", "regulatory violation detection and reporting", "AI compliance incident response", "no delayed regulatory notification guarantee"),
        ("Design a privacy incident response", "data leakage detection and containment", "AI privacy breach incident management", "no continued data exposure after detection guarantee"),
        ("Specify a performance incident procedure", "latency degradation detection and response", "AI performance incident response", "no prolonged latency beyond SLO guarantee"),
        ("Design a feedback loop incident handler", "corrupted feedback causing model degradation", "RLHF pipeline incident response", "no model update from poisoned feedback guarantee"),
        ("Design an AI incident postmortem template", "blameless analysis with action items", "AI incident learning framework", "no repeated incident from same root cause guarantee"),
        ("Specify an AI incident communication plan", "internal and external notification procedure", "AI incident stakeholder communication", "no delayed communication beyond SLA guarantee"),
        ("Design a model behavior incident monitor", "behavioral anomaly detection and alert", "production AI behavior monitoring", "alert within 5 minutes of behavioral change guarantee"),
        ("Architect an AI incident simulation exercise", "tabletop drill for AI-specific scenarios", "incident response readiness training", "no untested AI incident procedure guarantee"),
        ("Design a cascading AI failure containment plan", "isolation of dependent AI components", "multi-model pipeline incident response", "no cascade from one model failure to all guarantees guarantee"),
        ("Specify an AI incident escalation matrix", "technical and executive escalation path", "AI incident management workflow", "no incident without appropriate escalation guarantee"),
        ("Design a model abuse incident handler", "API misuse detection and throttling", "AI API abuse incident response", "no continued abuse after detection guarantee"),
        ("Architect a knowledge base incident plan", "RAG source corruption response", "knowledge-grounded AI incident management", "no responses from corrupted knowledge base guarantee"),
        ("Design an AI incident forensic toolkit", "prompt and response logging for analysis", "AI incident investigation tool", "complete forensic trail per incident guarantee"),
        ("Specify a vendor AI incident plan", "third-party model outage response", "external AI dependency incident handling", "no total outage from vendor model downtime guarantee"),
        ("Design an AI incident review board", "cross-functional post-incident review", "AI incident governance and learning", "no incident without documented lessons guarantee"),
    ]
    return _build_prompts(n, items, "AI Incident Response", "AI incident response engineer")

# ── Helper ──

def _build_prompts(n, items, label, role):
    """Build n prompts from items list."""
    prompts = []
    for i, (action, variant, system, concern) in enumerate(items[:n], 1):
        title = f"{label} {i}"
        body = f"You are a {role}. {action} using {variant} for a {system}. Consider {concern}, operational excellence, and long-term sustainability. Deliver a structured design document with tradeoff analysis and a verification checklist."
        prompts.append(_p(i, title, body))
    # Pad if needed (shouldn't happen if items lists are correct)
    while len(prompts) < n:
        i = len(prompts) + 1
        prompts.append(_p(i, f"{label} {i}",
            f"You are a {role}. Design a comprehensive system for scenario {i}. Consider reliability, performance, and operational readiness. Deliver a structured design with tradeoffs and verification steps."))
    return prompts

all_sections = []

def main():
    lines = []
    lines.append("# Senior AI Prompt Systems for Engineers — 1000 Prompts")
    lines.append("")

    generators = [
        # Chapter 1
        [(gen_1_1, "Distributed Systems Architecture"), (gen_1_2, "Microservices and Service Decomposition"), (gen_1_3, "Data Architecture and Storage Strategy"), (gen_1_4, "API Design and Contract Engineering"), (gen_1_5, "Event-Driven Architecture Patterns"), (gen_1_6, "System Integration and Boundary Design")],
        # Chapter 2
        [(gen_2_1, "Prompt Injection Defense Mechanisms"), (gen_2_2, "Authentication and Authorization for AI APIs"), (gen_2_3, "Data Privacy and Regulatory Compliance"), (gen_2_4, "Audit Logging and Governance Frameworks"), (gen_2_5, "Threat Modeling for AI Systems"), (gen_2_6, "Secure Deployment and Supply Chain")],
        # Chapter 3
        [(gen_3_1, "Code Generation Patterns and Scaffolding"), (gen_3_2, "Code Review and Quality Assurance"), (gen_3_3, "Refactoring Strategies for Legacy Systems"), (gen_3_4, "Testing and Validation Approaches"), (gen_3_5, "Technical Debt Management"), (gen_3_6, "Code Migration and Modernization")],
        # Chapter 4
        [(gen_4_1, "Agent Design and Orchestration Patterns"), (gen_4_2, "Tool Selection and Integration Strategy"), (gen_4_3, "Multi-Agent Coordination Protocols"), (gen_4_4, "Human-in-the-Loop System Design"), (gen_4_5, "State Management and Persistence"), (gen_4_6, "Agent Evaluation and Debugging")],
        # Chapter 5
        [(gen_5_1, "Inference Performance Tuning"), (gen_5_2, "Cost Optimization Strategies"), (gen_5_3, "Monitoring and Observability Design"), (gen_5_4, "Token Efficiency and Context Management"), (gen_5_5, "Caching and Latency Reduction"), (gen_5_6, "Telemetry and Alerting Systems")],
        # Chapter 6
        [(gen_6_1, "Failure Analysis and Resilience Patterns"), (gen_6_2, "Scaling Strategies for AI Workloads"), (gen_6_3, "Error Handling and Recovery Procedures"), (gen_6_4, "Disaster Recovery and Business Continuity"), (gen_6_5, "Incident Response for AI Systems")],
    ]

    total = 0
    for ch_idx, (ch_title, sections) in enumerate(zip(
        [c[0] for c in CHAPTERS], generators), 1):
        lines.append(f"## Chapter {ch_idx}: {ch_title}")
        lines.append("")
        for sec_idx, (gen_fn, sec_title) in enumerate(sections, 1):
            lines.append(f"### {ch_idx}.{sec_idx} {sec_title}")
            lines.append("")
            prompts = gen_fn(999)  # generate all available
            expected_count = CHAPTERS[ch_idx-1][1][sec_idx-1][1]
            prompts = prompts[:expected_count]
            for p_idx, (title, body) in enumerate(prompts, 1):
                lines.append(f"Prompt: {title}")
                lines.append("")
                lines.append(body)
                lines.append("")
                total += 1
    # Verify total
    assert total == 1000, f"Expected 1000 prompts, got {total}"

    content = "\n".join(lines)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {total} prompts to {OUT}")
    print(f"File size: {len(content)} bytes")

if __name__ == "__main__":
    main()
