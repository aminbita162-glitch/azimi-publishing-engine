# Senior AI Prompt Systems for Engineers — 1000 Prompts

# Chapter 1: Architecture-Level System Design and Distributed Systems

## 1.1 Distributed Systems Architecture

**1** You need CAP tradeoff framework for a distributed cache behind an API gateway. Constraints: bounded staleness of at most two seconds; automatic recovery within 30 seconds; zero data loss under any failure. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**2** Contrast two competing approaches to consensus protocol for a payment gateway handling 50K TPS at peak. When does each break down? Recommend one.

**3** A service mesh managing 200 microservices is exhibiting quorum loss from simultaneous node failures. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**4** Auditors asked whether an eventually consistent document store satisfies distributed semaphore requirements. Check each: linearizable reads on the leader partition, graceful degradation under partial connectivity, bounded staleness of at most two seconds. Document gaps and remediation steps.

**5** Context: your organization runs a distributed cache behind an API gateway. The platform serves production traffic under the constraint that zero data loss under any failure.

Last quarter, merge conflicts from concurrent multi-leader writes caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign circuit breaker topology with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**6** Trace the blast radius of a hot shard receiving 80% of traffic in a Kafka cluster with 12 brokers across three racks. What downstream effects would propagate? Propose resilience measures at each layer.

**7** Stakeholders disagree on whether p99 read latency below 10 milliseconds or time-to-market matters more for write-ahead logging in a payment gateway handling 50K TPS at peak. Build the tradeoff analysis. What data would settle the debate?

**8** A team proposed using saga orchestration for a peer-to-peer node discovery mesh. Review the approach: does it satisfy no split-brain under any network condition? Identify gaps, risks, and improvement opportunities.

**9** Specify two-phase commit in a payment gateway handling 50K TPS at peak. Constraint: graceful degradation under partial connectivity. Output: architecture with failure handling.

**10** Your organization acquired a subsidiary running a multi-region database with tunable consistency. Their consistent hashing ring implementation satisfies zero data loss under any failure but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**11** Break the rollout of two-phase commit in a peer-to-peer node discovery mesh into three ordered steps. For each step, describe what could go wrong (e.g., quorum loss from simultaneous node failures) and how you would detect it.

**12** Your role: a principal architect for a financial transaction processing ledger. The team lacks expertise in hybrid logical clocks. Mentor them by producing a protocol specification with timeout and retry semantics with enough detail that a mid-level engineer could execute it.

**13** Design gossip protocol for a financial transaction processing ledger with the standard constraint that write availability during a single-region outage. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**14** A vendor recommended a leader election approach for a peer-to-peer node discovery mesh that ignores quorum loss from simultaneous node failures. Critique the vendor proposal. What are the hidden costs?

**15** Situation: an order fulfillment pipeline with compensating transactions currently runs without distributed snapshots. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for distributed snapshots. Include the current-state assessment, the target design, and the migration path.

**16** Draft a postmortem for quorum loss from simultaneous node failures in an eventually consistent document store. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover split-brain resolution in detail.

**17** Leadership wants to know whether to build or buy distributed semaphore for a stream processing pipeline with exactly-once guarantees. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**18** Plan the migration of bulkhead isolation in a distributed cache behind an API gateway from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**19** Model the scaling behavior of vector clocks in a payment gateway handling 50K TPS at peak from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**20** An external audit of an eventually consistent document store flagged the circuit breaker topology layer as non-compliant with write availability during a single-region outage. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**21** What would you measure to know that CRDT merge semantics is healthy in a financial transaction processing ledger? Define SLOs, alerting thresholds, and the debugging workflow when with hardware-accelerated crypto changes the load profile.

**22** List the failure modes of circuit breaker topology in a payment gateway handling 50K TPS at peak. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**23** Specify the read-repair protocol for a distributed cache behind an API gateway. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**24** Write an architecture decision record for choosing Phi-Accrual failure detector for an eventually consistent document store. Include context, decision, alternatives considered, and consequences. The key constraint is no split-brain under any network condition.

**25** Context: leadership approved a budget to modernize distributed snapshots across a PostgreSQL cluster with synchronous standby replicas. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is zero data loss under any failure.

Design the distributed snapshots implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**26** Model the capacity of multi-leader replication in an order fulfillment pipeline with compensating transactions with 12 replicas. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**27** Design an evaluation harness for consensus protocol in a global event log replicated across three continents. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**28** Construct hybrid logical clocks for an eventually consistent document store.

**29** Your organization runs a multi-region database with tunable consistency. During a recent incident, clock skew causing incorrect event ordering. Diagnose the root cause and propose a concrete fix.

PAGEBREAK

## 1.2 Microservices and Service Decomposition

**30** List the failure modes of event choreography in a team of 60 engineers split into 12 squads. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**31** Specify the strangler fig migration protocol for an e-commerce platform with separate checkout, catalog, and inventory domains. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**32** Draft an ADR proposing bounded context mapping for a logistics platform with routing, dispatch, and tracking domains. What are the alternatives? What is the decision? What are the measurable consequences?

**33** Plan a game day for a banking platform with account, transaction, and compliance services focusing on API composition. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**34** Context: your organization runs a monolithic application being decomposed into eight services. The platform serves production traffic under the constraint that team autonomy in technology choices.

Last quarter, a distributed monolith with synchronous coupling everywhere caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign service discovery with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**35** How would you measure the quality of strangler fig migration in a healthcare system with patient, encounter, and billing bounded contexts? Define the metrics, the baselines, and the regression detection strategy.

**36** Engineer service decomposition granularity for an e-commerce platform with separate checkout, catalog, and inventory domains. The design must satisfy this constraint: eventual consistency tolerance of five seconds. Deliver API contracts for each service boundary.

**37** A platform team deployed a banking platform with account, transaction, and compliance services. Last month, a distributed monolith with synchronous coupling everywhere. What would you change about the event sourcing implementation? Propose a migration plan.

**38** You need circuit breaker for an e-commerce platform with separate checkout, catalog, and inventory domains. Constraints: latency budget of 200 milliseconds end-to-end; data consistency across service boundaries; backward-compatible API evolution. Design a solution that meets every constraint. Where do the constraints conflict?

**39** A team inherited an e-commerce platform with separate checkout, catalog, and inventory domains with saga choreography already in production but configured for a different scale class. The current settings assume data consistency across service boundaries, which no longer holds after a 5x traffic increase. Last month, deployment ordering dependencies between services revealed the mismatch.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**40** Users report that a monolithic application being decomposed into eight services is experiencing API versioning conflicts breaking consumers. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**41** For a monolithic application being decomposed into eight services using CQRS projection, verify the following: (1) team autonomy in technology choices, (2) backward-compatible API evolution, (3) zero downtime during decomposition, (4) deployment independence between squads. Which items are currently met, and which need remediation?

**42** You are building a SaaS platform with multi-tenant isolation requirements for the first time. How would you architect bounded context mapping? Describe the ideal design and then the practical compromises.

**43** Trace the blast radius of deployment ordering dependencies between services in a banking platform with account, transaction, and compliance services. What downstream effects would propagate? Propose resilience measures at each layer.

**44** Situation: a ride-sharing backend with matching, pricing, and trip modules currently runs without data store per service. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for data store per service and a phased rollout plan. What does success look like at each phase?

**45** Review this design decision: the team chose backend-for-frontend for an e-commerce platform with separate checkout, catalog, and inventory domains claiming it satisfies zero downtime during decomposition. Is the claim justified? What would you challenge in a design review?

**46** Build circuit breaker for a SaaS platform with multi-tenant isolation requirements. Requirement: zero downtime during decomposition. No hand-waving.

**47** Why does cascading failures from a downstream service outage occur in a ride-sharing backend with matching, pricing, and trip modules? How would you detect it in production? What is the minimal fix that preserves circuit breaker integrity?

**48** Break the rollout of data store per service in a logistics platform with routing, dispatch, and tracking domains into three ordered steps. For each step, describe what could go wrong (e.g., tight coupling preventing independent releases) and how you would detect it.

**49** Your organization acquired a subsidiary running a monolithic application being decomposed into eight services. Their inter-service communication protocol implementation satisfies deployment independence between squads but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**50** Design anti-corruption layer for a healthcare system with patient, encounter, and billing bounded contexts with the standard constraint that no shared database tables between services. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**51** Someone on your team wants to skip shared library versus service entirely for a shared database causing tight coupling between services and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**52** Given a shared database causing tight coupling between services operating with 2M daily active users, design the API composition layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy data consistency across service boundaries.

**53** An incident report for a media streaming service with content, recommendation, and playback services mentions API versioning conflicts breaking consumers but skips API composition. Write the missing analysis: what role did API composition play, and what should change?

**54** A team inherited an e-commerce platform with separate checkout, catalog, and inventory domains with CQRS projection already in production but configured for a different scale class. The current settings assume latency budget of 200 milliseconds end-to-end, which no longer holds after a 5x traffic increase. Last month, deployment ordering dependencies between services revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**55** Plan the migration of strangler fig migration in a healthcare system with patient, encounter, and billing bounded contexts from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**56** You run an e-commerce platform with separate checkout, catalog, and inventory domains across three time zones. The board just approved a 20x growth plan. Audit the service mesh sidecar implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**57** Specify the contract for data ownership boundaries in a banking platform with account, transaction, and compliance services: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**58** Instrument service decomposition granularity in a healthcare system with patient, encounter, and billing bounded contexts for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs with 2M daily active users.

PAGEBREAK

## 1.3 Data Architecture and Storage Strategy

**59** For a columnar analytics warehouse with ad-hoc queries using polyglot persistence, verify the following: (1) tenant isolation with no cross-tenant query leakage, (2) query latency below 50 milliseconds p99, (3) storage cost under $0.10 per GB per month, (4) multi-region replication with two-second staleness. Which items are currently met, and which need remediation?

**60** A new greenfield project needs wide-column schema design for a columnar analytics warehouse with ad-hoc queries. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**61** What happens when compaction storms causing read latency spikes hits a relational database with 50TB of hot data? Map the cascade step by step. Which mitigations would you add to wide-column schema design to prevent each step?

**62** Stakeholders disagree on whether storage cost under $0.10 per GB per month or time-to-market matters more for schema evolution in a relational database with 50TB of hot data. Build the tradeoff analysis. What data would settle the debate?

**63** Your organization acquired a subsidiary running a relational database with 50TB of hot data. Their tombstone management implementation satisfies multi-region replication with two-second staleness but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**64** data partitioning strategy for a time-series platform ingesting 2M metrics per second. Must satisfy: schema evolution without downtime. Design it.

**65** Why does write amplification degrading throughput occur in a ledger system requiring immutable append-only storage? How would you detect it in production? What is the minimal fix that preserves write amplification integrity?

**66** Break the rollout of wide-column schema design in a relational database with 50TB of hot data into three ordered steps. For each step, describe what could go wrong (e.g., runaway queries exhausting connection pools) and how you would detect it.

**67** You are a principal architect responsible for a spatial database for real-time geofencing. Leadership wants schema evolution implemented within the quarter. Produce a storage cost model with growth projections.

**68** An external audit of a key-value store serving 1M QPS with sub-millisecond reads flagged the replication factor tradeoffs layer as non-compliant with tenant isolation with no cross-tenant query leakage. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**69** Someone on your team wants to skip schema evolution entirely for a search platform indexing 1B documents and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**70** Plan capacity for write amplification in a key-value store serving 1M QPS with sub-millisecond reads across 20 nodes. Model the throughput per node, the overhead from redundancy, and the headroom needed for point-in-time recovery with one-minute granularity. Present a sizing table.

**71** Draft a postmortem for tombstone accumulation slowing reads in a document store with flexible schema requirements. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover hot partition mitigation in detail.

**72** Should you build data partitioning strategy in-house or use an existing solution for a relational database with 50TB of hot data? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with storage cost under $0.10 per GB per month.

**73** An external audit of a graph-based social network with 500M edges flagged the wide-column schema design layer as non-compliant with schema evolution without downtime. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**74** Model the scaling behavior of data partitioning strategy in a relational database with 50TB of hot data from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**75** Design the API boundary between column-family storage and its consumers in a multi-tenant SaaS database with 10K tenants. Specify versioning, deprecation, and backward compatibility. What happens when index bloat degrading query performance occurs?

**76** What would you measure to know that time-series data modeling is healthy in a columnar analytics warehouse with ad-hoc queries? Define SLOs, alerting thresholds, and the debugging workflow when with 50TB of data changes the load profile.

**77** Conduct a risk assessment for deploying tombstone management in a spatial database for real-time geofencing. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**78** Context: your organization runs a graph-based social network with 500M edges. The platform serves production traffic under the constraint that tenant isolation with no cross-tenant query leakage.

Last quarter, compaction storms causing read latency spikes caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new polyglot persistence design that makes tenant isolation with no cross-tenant query leakage a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**79** Draft an ADR proposing B-tree versus LSM-tree for a key-value store serving 1M QPS with sub-millisecond reads. What are the alternatives? What is the decision? What are the measurable consequences?

**80** Design a chaos experiment for B-tree versus LSM-tree in a relational database with 50TB of hot data. Inject runaway queries exhausting connection pools. What should survive? What is the expected degradation? How do you verify the blast radius?

**81** Model the capacity of write amplification in a time-series platform ingesting 2M metrics per second with 50TB of data. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**82** How would you measure the quality of schema evolution in a document store with flexible schema requirements? Define the metrics, the baselines, and the regression detection strategy.

**83** Context: your organization runs a spatial database for real-time geofencing. The platform serves production traffic under the constraint that query latency below 50 milliseconds p99.

Last quarter, write amplification degrading throughput caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign compaction strategy with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**84** An on-call engineer noticed write amplification degrading throughput in a time-series platform ingesting 2M metrics per second. The root cause is unclear. Write a postmortem covering the timeline, root cause, and prevention measures.

**85** You need data partitioning strategy for a document store with flexible schema requirements. Constraints: point-in-time recovery with one-minute granularity; data retention of seven years for compliance; tenant isolation with no cross-tenant query leakage. Which approach satisfies all three constraints, and what compromise does it require?

**86** Weigh the merits of two different strategies for data lifecycle management. Which would you deploy for a columnar analytics warehouse with ad-hoc queries, and what would change your mind?

**87** Users report that a spatial database for real-time geofencing is experiencing partition skew from poor shard key selection. Diagnose the issue. What telemetry would you add to catch it earlier next time?

PAGEBREAK

## 1.4 API Design and Contract Engineering

**88** Stakeholders disagree on whether timeout of 30 seconds for long-running operations or time-to-market matters more for idempotency keys in a real-time collaboration API with WebSocket connections. Build the tradeoff analysis. What data would settle the debate?

**89** A team proposed using API composition for a search API with complex filtering and pagination. Review the approach: does it satisfy timeout of 30 seconds for long-running operations? Identify gaps, risks, and improvement opportunities.

**90** Build API gateway patterns for a search API with complex filtering and pagination. Requirement: response size under 1MB for paginated endpoints. No hand-waving.

**91** What would cause gRPC versus REST to fail in a payment API requiring idempotent operations? Describe three failure modes. For each, propose a mitigation.

**92** Context: your organization runs a public API serving 10K third-party developers. The platform serves production traffic under the constraint that idempotency for all mutating operations.

Last quarter, a webhook storm overwhelming a consumer endpoint caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new contract-first API design approach that makes idempotency for all mutating operations a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**93** Your role: a principal architect for a multi-region API with latency-based routing. The team lacks expertise in deprecation lifecycle. Mentor them by producing a versioning strategy with deprecation timeline with enough detail that a mid-level engineer could execute it.

**94** Design long-poll versus WebSocket for a notification API with webhook delivery guarantees with the standard constraint that timeout of 30 seconds for long-running operations. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**95** A team member proposed implementing error envelope design in a data export API with large payload streaming by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent schema drift between API and consumer expectations?

**96** Plan capacity for API composition in a file upload API with multipart handling with 10K consumers. Model the throughput per node, the overhead from redundancy, and the headroom needed for idempotency for all mutating operations. Present a sizing table.

**97** Context: leadership approved a budget to modernize GraphQL federation across a notification API with webhook delivery guarantees. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is backward compatibility for at least two versions.

Propose a target architecture for GraphQL federation and a phased rollout plan. What does success look like at each phase?

**98** Leadership wants to know whether to build or buy GraphQL federation for a public API serving 10K third-party developers. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**99** Your team is migrating backward compatibility for a search API with complex filtering and pagination. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining backward compatibility for at least two versions?

**100** Model the scaling behavior of backward compatibility in a file upload API with multipart handling from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**101** Define the interface contract for backward compatibility in a real-time collaboration API with WebSocket connections. What are the input guarantees, output promises, and error semantics? How does the contract handle a breaking change deployed without version bump?

**102** Context: leadership approved a budget to modernize API versioning across an internal platform API consumed by 50 teams. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is timeout of 30 seconds for long-running operations.

Design the API versioning implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**103** List the failure modes of error envelope design in a payment API requiring idempotent operations. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**104** Write the wire protocol for content negotiation in a payment API requiring idempotent operations. What are the message types? What happens on timeout? What is the idempotency contract?

**105** Draft an ADR proposing contract-first API design for a notification API with webhook delivery guarantees. What are the alternatives? What is the decision? What are the measurable consequences?

**106** Design three chaos experiments targeting GraphQL federation in a file upload API with multipart handling. One injects a deprecation timeline breaking downstream consumers, one injects latency, and one injects partial failure. What is the hypothesis for each?

**107** Situation: a notification API with webhook delivery guarantees currently runs without API gateway patterns. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the API gateway patterns implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**108** Design an evaluation harness for GraphQL federation in a search API with complex filtering and pagination. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**109** Implement schema evolution for a data export API with large payload streaming. The design must satisfy this constraint: rate limits of 100 requests per second per consumer.

**110** An on-call engineer noticed schema drift between API and consumer expectations in a file upload API with multipart handling. The root cause is unclear. Redesign the error envelope design layer to prevent a recurrence.

**111** You need webhook reliability for a multi-region API with latency-based routing. Constraints: idempotency for all mutating operations; response size under 1MB for paginated endpoints; webhook delivery with at-least-once semantics. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**112** Background: the team managing a multi-region API with latency-based routing has been operating without a formal error envelope design strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Write the architecture brief for error envelope design. Include the current-state assessment, the target design, and the migration path.

**113** A notification api with webhook delivery guarantees is exhibiting a deprecation timeline breaking downstream consumers. Trace the likely root causes. Propose a fix and a test to verify it.

**114** Before approving pagination strategies for a file upload API with multipart handling, confirm: timeout of 30 seconds for long-running operations; idempotency for all mutating operations; webhook delivery with at-least-once semantics. What evidence would you collect for each?

**115** Design deprecation lifecycle for a search API with complex filtering and pagination from scratch. No existing constraints. What does the ideal implementation look like?

**116** Trace the blast radius of rate limiting causing cascading 429 responses in an internal platform API consumed by 50 teams. What downstream effects would propagate? Propose resilience measures at each layer.

PAGEBREAK

## 1.5 Event-Driven Architecture Patterns

**117** You are a platform lead responsible for a payment system with event-driven settlement. Leadership wants event versioning strategy implemented within the quarter. Produce an event flow diagram with ordering guarantees.

**118** Design saga with compensating events for a real-time analytics pipeline processing 500K events per second with the standard constraint that event ordering within a partition. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**119** Someone on your team wants to skip event sourcing snapshotting entirely for a notification service fanning out to five channels and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**120** Given a notification service fanning out to five channels operating at 500K events per second, design the exactly-once processing layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy event ordering within a partition.

**121** Context: leadership approved a budget to modernize idempotent event consumers across a customer 360 platform aggregating events from six source systems. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is projection rebuild time under one hour.

Write the architecture brief for idempotent event consumers. Include the current-state assessment, the target design, and the migration path.

**122** Leadership wants to know whether to build or buy dead letter queue for a customer 360 platform aggregating events from six source systems. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**123** Plan the migration of exactly-once processing in a logistics platform tracking 100K shipments from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**124** You run a customer 360 platform aggregating events from six source systems at 500K events per second. The board just approved a 20x growth plan. Audit the backpressure in event pipelines implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**125** Design the API boundary between compensating action design and its consumers in a notification service fanning out to five channels. Specify versioning, deprecation, and backward compatibility. What happens when out-of-order events corrupting a projection occurs?

**126** A team inherited an order processing pipeline with 15 event types with exactly-once processing already in production but configured for a different scale class. The current settings assume dead letter handling with alerting, which no longer holds after a 5x traffic increase. Last month, a consumer crash losing in-flight events revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**127** Conduct a risk assessment for deploying saga with compensating events in a customer 360 platform aggregating events from six source systems. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**128** Specify the event-driven saga protocol for a payment system with event-driven settlement. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**129** Draft an ADR proposing backpressure in event pipelines for an audit log requiring immutable event storage. What are the alternatives? What is the decision? What are the measurable consequences?

**130** Design a chaos experiment for read model projection in a notification service fanning out to five channels. Inject out-of-order events corrupting a projection. What should survive? What is the expected degradation? How do you verify the blast radius?

**131** Context: your organization runs a logistics platform tracking 100K shipments. The platform serves production traffic under the constraint that event ordering within a partition.

Last quarter, an event storm overwhelming downstream projections caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new event-at-least-once delivery design that makes event ordering within a partition a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**132** Design an evaluation harness for compensating action design in a customer 360 platform aggregating events from six source systems. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**133** Create event-at-least-once delivery for a payment system with event-driven settlement. The design must satisfy this constraint: event schema backward compatibility.

**134** A platform team deployed a notification service fanning out to five channels. Last month, an event storm overwhelming downstream projections. Redesign the event versioning strategy layer to prevent a recurrence.

**135** You need event ordering guarantees for a billing system with event-sourced invoice state. Constraints: at-least-once delivery with idempotent consumers; dead letter handling with alerting; event schema backward compatibility. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**136** Context: leadership approved a budget to modernize projection rebuilding across a logistics platform tracking 100K shipments. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is projection rebuild time under one hour.

Propose a target architecture for projection rebuilding and a phased rollout plan. What does success look like at each phase?

**137** Monitoring detected duplicate events causing double charges in a logistics platform tracking 100K shipments. Trace the likely root causes. Propose a fix and a test to verify it.

**138** For a real-time analytics pipeline processing 500K events per second using event-at-least-once delivery, verify the following: (1) projection rebuild time under one hour, (2) event schema backward compatibility, (3) event ordering within a partition, (4) event retention of 30 days for replay. Which items are currently met, and which need remediation?

**139** You are building a real-time analytics pipeline processing 500K events per second for the first time. How would you architect read model projection? Describe the ideal design and then the practical compromises.

**140** If a consumer crash losing in-flight events occurred in an audit log requiring immutable event storage, how would the event deduplication layer respond? What are the failure modes of the failure handling itself?

**141** Context: your organization runs a customer 360 platform aggregating events from six source systems. The platform serves production traffic under the constraint that dead letter handling with alerting.

Last quarter, duplicate events causing double charges caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign event choreography with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**142** Review this design decision: the team chose event sourcing snapshotting for a booking system with concurrent reservation events claiming it satisfies at-least-once delivery with idempotent consumers. Is the claim justified? What would you challenge in a design review?

**143** Build event sourcing snapshotting for a content moderation pipeline with async review events. Requirement: event retention of 30 days for replay. No hand-waving.

**144** Why does a consumer crash losing in-flight events occur in an audit log requiring immutable event storage? How would you detect it in production? What is the minimal fix that preserves dead letter queue integrity?

**145** Break the rollout of event-driven saga in a logistics platform tracking 100K shipments into three ordered steps. For each step, describe what could go wrong (e.g., a poison message jamming the event queue) and how you would detect it.

PAGEBREAK

## 1.6 System Integration and Boundary Design

**146** Your team is migrating data synchronization for a legacy ERP system being integrated with a modern order service. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining no direct database access to the legacy system?

**147** You run an on-prem database syncing to a cloud data warehouse with 99.9% reliability. The board just approved a 20x growth plan. Audit the command dispatching implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**148** Specify the contract for customer-supplier relationship in a banking core integrated with a mobile banking app: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**149** Design the observability stack for ETL pipeline design in a payment gateway integrated with a fraud detection service. What are the golden signals? What dashboards would a new on-call engineer need?

**150** Context: your organization runs a CRM integrated with a marketing automation platform. The platform serves production traffic under the constraint that no schema changes allowed on the legacy system.

Last quarter, an anti-corruption layer leaking domain concepts caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new bounded context integration design that makes no schema changes allowed on the legacy system a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**151** Specify the open-host service protocol for a banking core integrated with a mobile banking app. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**152** Create an ADR for the adoption of command dispatching in a CRM integrated with a marketing automation platform. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**153** Design three chaos experiments targeting anti-corruption layer in a retail system connecting point-of-sale with inventory and e-commerce. One injects an API gateway timing out during batch processing, one injects latency, and one injects partial failure. What is the hypothesis for each?

**154** Build a capacity model for partnership integration in a CRM integrated with a marketing automation platform. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**155** An external audit of a legacy ERP system being integrated with a modern order service flagged the change data capture layer as non-compliant with no direct database access to the legacy system. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**156** Construct bounded context integration for a supply chain platform connecting 50 vendor systems. Deliver an integration architecture diagram with data flows.

**157** Production traffic hit a CRM integrated with a marketing automation platform and data format mismatch causing silent data loss occurred. The team needs a fix. Diagnose the root cause and propose a concrete fix.

**158** You need partnership integration for a legacy ERP system being integrated with a modern order service. Constraints: network latency of 200 milliseconds between systems; audit trail for all cross-system transactions; eventual consistency of five minutes between systems. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**159** Compare at least two architectural styles for ETL pipeline design in a CRM integrated with a marketing automation platform. Give concrete failure scenarios for each.

**160** A team inherited a healthcare integration exchanging HL7 messages with event notification already in production but configured for a different scale class. The current settings assume API rate limits from the third-party provider, which no longer holds after a 5x traffic increase. Last month, an integration breaking after a vendor API update revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**161** For a CRM integrated with a marketing automation platform using conformist pattern, verify the following: (1) API rate limits from the third-party provider, (2) data format conversion between XML and JSON, (3) audit trail for all cross-system transactions, (4) network latency of 200 milliseconds between systems. Which items are currently met, and which need remediation?

**162** You are building a mainframe batch system feeding a real-time dashboard for the first time. How would you architect conformist pattern? Describe the ideal design and then the practical compromises.

**163** What happens when data format mismatch causing silent data loss hits a payment gateway integrated with a fraud detection service? Map the cascade step by step. Which mitigations would you add to ETL pipeline design to prevent each step?

**164** You must trade off between API rate limits from the third-party provider and operational simplicity for API adapter pattern in a legacy ERP system being integrated with a modern order service. Analyze both extremes. Where is the inflection point?

**165** Context: leadership approved a budget to modernize published language across a healthcare integration exchanging HL7 messages. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is audit trail for all cross-system transactions.

Design the published language implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**166** Build canonical data model for a legacy ERP system being integrated with a modern order service. Requirement: eventual consistency of five minutes between systems. No hand-waving.

**167** Why does an anti-corruption layer leaking domain concepts occur in a banking core integrated with a mobile banking app? How would you detect it in production? What is the minimal fix that preserves shared kernel pattern integrity?

**168** Plan the migration to message translator for a legacy ERP system being integrated with a modern order service in stages. What is the riskiest step? How do you verify correctness at each stage given no direct database access to the legacy system?

**169** You are a platform lead responsible for a CRM integrated with a marketing automation platform. Leadership wants anti-corruption layer implemented within the quarter. Produce an anti-corruption layer design with mapping rules.

**170** Context: leadership approved a budget to modernize published language across a legacy ERP system being integrated with a modern order service. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is API rate limits from the third-party provider.

Design the published language implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**171** Someone on your team wants to skip command dispatching entirely for an on-prem database syncing to a cloud data warehouse and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**172** Plan capacity for API adapter pattern in a mainframe batch system feeding a real-time dashboard with 99.9% reliability. Model the throughput per node, the overhead from redundancy, and the headroom needed for no direct database access to the legacy system. Present a sizing table.

**173** Draft a postmortem for an integration breaking after a vendor API update in a payment gateway integrated with a fraud detection service. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover message translator in detail.

**174** Leadership wants to know whether to build or buy published language for a third-party logistics provider connected via REST API. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

# Chapter 2: Security, Governance, and Prompt-Injection Defense

## 2.1 Prompt Injection Defense Mechanisms

**175** Break the rollout of output filtering in a financial advisory bot with access to account data into three ordered steps. For each step, describe what could go wrong (e.g., a multi-turn manipulation gradually eroding guardrails) and how you would detect it.

**176** As a platform lead, you inherited a customer-facing assistant with tool-use capabilities with no adversarial robustness strategy. Stakeholders need a plan by Friday. Deliver a red-team test suite with adversarial prompts.

**177** Design content classification for a customer-facing assistant with tool-use capabilities with the standard constraint that system prompt never exposed to end users. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**178** A vendor recommended a role separation approach for a coding agent with shell access in a sandboxed environment that ignores a prompt leak exposing the system prompt to the user. Critique the vendor proposal. What are the hidden costs?

**179** Your organization acquired a subsidiary running a customer-facing assistant with tool-use capabilities. Their system prompt isolation implementation satisfies rate limiting on suspicious interaction patterns but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**180** Draft a postmortem for a jailbreak using unicode homoglyphs to bypass filters in a code generation assistant handling untrusted repository context. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover system prompt isolation in detail.

**181** Should you build defense-in-depth prompting in-house or use an existing solution for an email summarization agent processing phishing attempts? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with all tool calls validated against an allowlist.

**182** Your team is migrating red-teaming methodology for a financial advisory bot with access to account data. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining system prompt never exposed to end users?

**183** You run an email summarization agent processing phishing attempts across 200 tenants. The board just approved a 20x growth plan. Audit the guardrail design implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**184** Your organization acquired a subsidiary running a customer support chatbot processing untrusted user messages. Their instruction hierarchy implementation satisfies system prompt never exposed to end users but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**185** Design the observability stack for toxicity filtering in a customer-facing assistant with tool-use capabilities. What are the golden signals? What dashboards would a new on-call engineer need?

**186** Conduct a risk assessment for deploying role separation in a code generation assistant handling untrusted repository context. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**187** Design the interaction protocol for tool-use sandboxing in an email summarization agent processing phishing attempts. Specify the happy path, the error paths, and the degraded-mode behavior.

**188** Write an architecture decision record for choosing toxicity filtering for a customer support chatbot processing untrusted user messages. Include context, decision, alternatives considered, and consequences. The key constraint is audit trail of all blocked injection attempts.

**189** Background: the team managing a code generation assistant handling untrusted repository context has been operating without a formal adversarial robustness strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Propose a target architecture for adversarial robustness and a phased rollout plan. What does success look like at each phase?

**190** Build a capacity model for PII extraction prevention in an email summarization agent processing phishing attempts. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**191** Build a test suite for PII extraction prevention in an autonomous agent browsing the web for research. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**192** Architect indirect injection via untrusted content for a coding agent with shell access in a sandboxed environment. The design must satisfy this constraint: no tool execution from untrusted content. Deliver a guardrail specification with fallback responses.

**193** A platform team deployed a customer support chatbot processing untrusted user messages. Last month, a prompt leak exposing the system prompt to the user. Redesign the output filtering layer to prevent a recurrence.

**194** Context: your organization runs a multi-tenant AI platform serving adversarial users. The platform serves production traffic under the constraint that output screened for sensitive information before delivery.

Last quarter, an indirect injection embedded in a web page the agent fetched caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign output filtering with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**195** Contrast two competing approaches to guardrail design for a financial advisory bot with access to account data. When does each break down? Recommend one.

**196** Monitoring detected a prompt leak exposing the system prompt to the user in an autonomous agent browsing the web for research. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**197** Before approving safe fallback responses for a document analysis agent reading uploaded PDFs with embedded instructions, confirm: graceful degradation when injection is detected; rate limiting on suspicious interaction patterns; system prompt never exposed to end users. What evidence would you collect for each?

**198** A new greenfield project needs defense-in-depth prompting for a coding agent with shell access in a sandboxed environment. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**199** Your organization acquired a subsidiary running an email summarization agent processing phishing attempts. Their guardrail design implementation satisfies audit trail of all blocked injection attempts but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**200** Stakeholders disagree on whether audit trail of all blocked injection attempts or time-to-market matters more for content classification in a customer support chatbot processing untrusted user messages. Build the tradeoff analysis. What data would settle the debate?

**201** A team proposed using output filtering for a document analysis agent reading uploaded PDFs with embedded instructions. Review the approach: does it satisfy system prompt never exposed to end users? Identify gaps, risks, and improvement opportunities.

**202** Specify prompt template injection in an autonomous agent browsing the web for research. Constraint: rate limiting on suspicious interaction patterns. Output: architecture with failure handling.

**203** How would you verify that indirect injection via untrusted content handles a tool-use hijack from untrusted document content correctly in a customer support chatbot processing untrusted user messages? Design a test suite.

PAGEBREAK

## 2.2 Authentication and Authorization for AI APIs

**204** Plan capacity for API gateway authentication in a platform with per-tenant tool-use permissions with 500 tenants. Model the throughput per node, the overhead from redundancy, and the headroom needed for tool access scoped to the caller tenant only. Present a sizing table.

**205** Last week, a leaked API key granting unrestricted access affected a developer platform with API key management. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how API gateway authentication contributed to or mitigated the incident.

**206** Leadership wants to know whether to build or buy OAuth 2.0 token exchange for a developer platform with API key management. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**207** Plan the migration of scope downscoping in a federated identity system for AI tool access from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**208** Context: your organization runs a partner API with scoped access to specific models. The platform serves production traffic under the constraint that no cross-tenant data access under any condition.

Last quarter, a rate limit bypass via IP rotation caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign OAuth 2.0 token exchange with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**209** Specify the contract for scope downscoping in an internal AI gateway with 200 service consumers: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**210** Design the observability stack for ABAC policy enforcement in a federated identity system for AI tool access. What are the golden signals? What dashboards would a new on-call engineer need?

**211** List the failure modes of access token lifecycle in an internal AI gateway with 200 service consumers. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**212** Write the wire protocol for JWT claim validation in a platform with per-tenant tool-use permissions. What are the message types? What happens on timeout? What is the idempotency contract?

**213** An external audit of a multi-region API with token validation at edge flagged the session management layer as non-compliant with backward-compatible auth scheme migration. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**214** Plan a game day for a partner API with scoped access to specific models focusing on tenant isolation. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**215** Model the capacity of access token lifecycle in a platform with per-tenant tool-use permissions at 10K requests per second. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**216** Build a test suite for permission scoping for tool access in a multi-tenant AI API serving 500 enterprise customers. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**217** Architect credential rotation for a BYO-key platform accepting customer-provided API keys. The design must satisfy this constraint: token expiry of 15 minutes with refresh rotation. Deliver an RBAC policy matrix mapping roles to AI capabilities.

**218** Context: leadership approved a budget to modernize session management across a partner API with scoped access to specific models. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is token expiry of 15 minutes with refresh rotation.

Design the session management implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**219** You need ABAC policy enforcement for a partner API with scoped access to specific models. Constraints: audit trail of every authorization decision; backward-compatible auth scheme migration; tool access scoped to the caller tenant only. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**220** Contrast two competing approaches to token scoping for a microservice mesh with service-to-service authentication. When does each break down? Recommend one.

**221** Users report that a SaaS application with role-based AI feature gating is experiencing a tenant boundary violation from shared cache state. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**222** Auditors asked whether a partner API with scoped access to specific models satisfies principle of least privilege requirements. Check each: backward-compatible auth scheme migration, per-consumer rate limits enforced at the gateway, token expiry of 15 minutes with refresh rotation. Document gaps and remediation steps.

**223** Your organization acquired a subsidiary running a multi-tenant AI API serving 500 enterprise customers. Their session management implementation satisfies backward-compatible auth scheme migration but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**224** What happens when a rate limit bypass via IP rotation hits an internal AI gateway with 200 service consumers? Map the cascade step by step. Which mitigations would you add to service-to-service auth to prevent each step?

**225** Stakeholders disagree on whether no cross-tenant data access under any condition or time-to-market matters more for JWT claim validation in a partner API with scoped access to specific models. Build the tradeoff analysis. What data would settle the debate?

**226** Review this design decision: the team chose mutual TLS for a partner API with scoped access to specific models claiming it satisfies per-consumer rate limits enforced at the gateway. Is the claim justified? What would you challenge in a design review?

**227** Build OAuth 2.0 token exchange for a platform with per-tenant tool-use permissions. Requirement: per-consumer rate limits enforced at the gateway. No hand-waving.

**228** Context: your organization runs a multi-tenant AI API serving 500 enterprise customers. The platform serves production traffic under the constraint that zero-trust between internal services.

Last quarter, a rate limit bypass via IP rotation caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new OAuth 2.0 token exchange design that makes zero-trust between internal services a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**229** Break the rollout of JWT claim validation in a federated identity system for AI tool access into three ordered steps. For each step, describe what could go wrong (e.g., a permission escalation through prompt manipulation) and how you would detect it.

**230** Your role: a security architect for a platform with per-tenant tool-use permissions. The team lacks expertise in OAuth 2.0 token exchange. Mentor them by producing a security audit checklist for the AI gateway with enough detail that a mid-level engineer could execute it.

**231** Design mutual TLS for a platform with per-tenant tool-use permissions with the standard constraint that audit trail of every authorization decision. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**232** Someone on your team wants to skip API key rotation entirely for a platform with per-tenant tool-use permissions and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

PAGEBREAK

## 2.3 Data Privacy and Regulatory Compliance

**233** Before approving data minimization for a chatbot processing user conversations with sensitive data, confirm: PII redacted before any model inference; encryption with customer-managed keys; data residency: EU data stays in EU regions. What evidence would you collect for each?

**234** You are building a document AI extracting personal data from contracts for the first time. How would you architect cross-border data transfer? Describe the ideal design and then the practical compromises.

**235** What happens when a data residency violation from cross-region replication hits a chatbot processing user conversations with sensitive data? Map the cascade step by step. Which mitigations would you add to retention policy enforcement to prevent each step?

**236** You must trade off between GDPR compliance for EU user data and operational simplicity for encryption at rest and in transit in a document AI extracting personal data from contracts. Analyze both extremes. Where is the inflection point?

**237** Context: your organization runs a fraud detection system processing real-time transactions. The platform serves production traffic under the constraint that PII redacted before any model inference.

Last quarter, an access log missing entries for auditable operations caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign anonymization with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**238** Architect encryption at rest and in transit for a document AI extracting personal data from contracts under right to erasure within 30 days of request. Include tradeoff analysis and rollback plan.

**239** Why does an inference response echoing memorized training data occur in a financial AI model training on customer transaction data? How would you detect it in production? What is the minimal fix that preserves privacy by design integrity?

**240** Plan the migration to data minimization for a customer data platform handling PII for 10M users in stages. What is the riskiest step? How do you verify correctness at each stage given data residency: EU data stays in EU regions?

**241** As a staff engineer, you inherited a multi-region AI service with data residency requirements with no purpose limitation strategy. Stakeholders need a plan by Friday. Deliver a GDPR compliance checklist mapped to system components.

**242** Background: the team managing a chatbot processing user conversations with sensitive data has been operating without a formal secure enclaves strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Write the architecture brief for secure enclaves. Include the current-state assessment, the target design, and the migration path.

**243** Someone on your team wants to skip cross-border data transfer entirely for a multi-region AI service with data residency requirements and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**244** Plan capacity for data classification taxonomy in a document AI extracting personal data from contracts with customer-managed encryption keys. Model the throughput per node, the overhead from redundancy, and the headroom needed for GDPR compliance for EU user data. Present a sizing table.

**245** Last week, an inference response echoing memorized training data affected a training pipeline using production user data. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how data lineage tracking contributed to or mitigated the incident.

**246** Leadership wants to know whether to build or buy encryption at rest and in transit for an HR assistant accessing employee records. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**247** Background: the team managing a healthcare AI processing protected health information has been operating without a formal privacy by design strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Design the privacy by design implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**248** An hr assistant accessing employee records currently handles traffic across EU and US regions. Scale it to 10x. What breaks first in the anonymization layer? What is the migration plan?

**249** Define the interface contract for encryption at rest and in transit in a multi-region AI service with data residency requirements. What are the input guarantees, output promises, and error semantics? How does the contract handle an access log missing entries for auditable operations?

**250** What would you measure to know that key management service is healthy in an HR assistant accessing employee records? Define SLOs, alerting thresholds, and the debugging workflow when with SOC 2 Type II changes the load profile.

**251** List the failure modes of privacy by design in a fraud detection system processing real-time transactions. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**252** Context: your organization runs an HR assistant accessing employee records. The platform serves production traffic under the constraint that consent required before processing personal data.

Last quarter, an access log missing entries for auditable operations caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new PII detection and redaction design that makes consent required before processing personal data a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**253** Draft an ADR proposing differential privacy for an HR assistant accessing employee records. What are the alternatives? What is the decision? What are the measurable consequences?

**254** Plan a game day for a recommendation engine using behavioral data focusing on access logging. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**255** Create a sizing model for GDPR right to erasure in a customer data platform handling PII for 10M users across EU and US regions. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

**256** Design an evaluation harness for purpose limitation in a financial AI model training on customer transaction data. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**257** Background: the team managing a recommendation engine using behavioral data has been operating without a formal retention policy enforcement strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Propose a target architecture for retention policy enforcement and a phased rollout plan. What does success look like at each phase?

**258** Production traffic hit an HR assistant accessing employee records and an inference response echoing memorized training data occurred. The team needs a fix. What would you change about the consent management implementation? Propose a migration plan.

**259** You need data masking for a customer data platform handling PII for 10M users. Constraints: consent required before processing personal data; GDPR compliance for EU user data; encryption with customer-managed keys. Design a solution that meets every constraint. Where do the constraints conflict?

**260** Contrast two competing approaches to data masking for an HR assistant accessing employee records. When does each break down? Recommend one.

**261** A chatbot processing user conversations with sensitive data is exhibiting a data subject access request failing to locate all copies. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

PAGEBREAK

## 2.4 Audit Logging and Governance Frameworks

**262** a healthcare AI with HIPAA audit requirements requires choosing between two competing priorities in audit trail integrity: tamper-evident logs with hash chain verification versus cost efficiency. Describe the decision criteria. Which would you pick and why?

**263** A junior engineer proposed change audit for prompts for a multi-tenant platform with per-tenant audit isolation. Audit the proposal for correctness, operational readiness, and time-ordered evidence with cryptographic timestamps. List findings by severity.

**264** Architect tamper-evident logging for an AI platform requiring SOC 2 audit evidence under real-time policy violation alerting. Include tradeoff analysis and rollback plan.

**265** How would you verify that model version audit handles an audit log gap during a critical incident correctly in an AI platform requiring SOC 2 audit evidence? Design a test suite.

**266** Context: leadership approved a budget to modernize data access auditing across a healthcare AI with HIPAA audit requirements. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is audit logs retained for seven years.

Write the architecture brief for data access auditing. Include the current-state assessment, the target design, and the migration path.

**267** As a staff engineer, you inherited a model serving system logging every inference decision with no governance policy engine strategy. Stakeholders need a plan by Friday. Deliver a governance policy catalog mapped to controls.

**268** Design log immutability for a compliance automation platform for AI systems with the standard constraint that audit trail exportable in regulator-approved format. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**269** A team member proposed implementing consent audit trail in a prompt management system with version history by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a log integrity breach from insufficient hashing?

**270** You are capacity-planning data lineage audit for a financial AI system subject to regulatory examination under regulator audit. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**271** Context: leadership approved a budget to modernize evidence collection across a compliance automation platform for AI systems. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no deletion of audit records under any condition.

Write the architecture brief for evidence collection. Include the current-state assessment, the target design, and the migration path.

**272** Leadership wants to know whether to build or buy time-stamped event recording for a prompt management system with version history. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**273** Your team is migrating consent audit trail for a healthcare AI with HIPAA audit requirements. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining no deletion of audit records under any condition?

**274** You run a model registry with deployment audit trails for SOC 2. The board just approved a 20x growth plan. Audit the audit log retention implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**275** Define the interface contract for consent audit trail in a financial AI system subject to regulatory examination. What are the input guarantees, output promises, and error semantics? How does the contract handle a model decision without traceability to its prompt version?

**276** A team inherited an enterprise AI governance platform with append-only audit log already in production but configured for a different scale class. The current settings assume real-time policy violation alerting, which no longer holds after a 5x traffic increase. Last month, a governance bypass through direct database access revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**277** Enumerate the top five risks for log immutability in a prompt management system with version history. For each: likelihood, impact, and mitigation. Prioritize a log integrity breach from insufficient hashing as one of the five.

**278** Design the interaction protocol for append-only audit log in a prompt management system with version history. Specify the happy path, the error paths, and the degraded-mode behavior.

**279** Write an architecture decision record for choosing hash chain verification for a model serving system logging every inference decision. Include context, decision, alternatives considered, and consequences. The key constraint is audit trail exportable in regulator-approved format.

**280** Design three chaos experiments targeting time-stamped event recording in a prompt management system with version history. One injects a log integrity breach from insufficient hashing, one injects latency, and one injects partial failure. What is the hypothesis for each?

**281** Situation: a compliance automation platform for AI systems currently runs without time-stamped event recording. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for time-stamped event recording. Include the current-state assessment, the target design, and the migration path.

**282** Build a test suite for access audit trail in an AI platform requiring SOC 2 audit evidence. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**283** Construct hash chain verification for a compliance automation platform for AI systems. The design must satisfy this constraint: time-ordered evidence with cryptographic timestamps.

**284** Your organization runs a model registry with deployment audit trails. During a recent incident, a compliance report contradicting the actual audit trail. Diagnose the root cause and propose a concrete fix.

**285** You need access audit trail for a healthcare AI with HIPAA audit requirements. Constraints: real-time policy violation alerting; every AI decision logged with model version and input hash; audit trail exportable in regulator-approved format. Rank the constraints by rigidity. Which one would you relax first, and what breaks if you do?

**286** An external audit of a compliance automation platform for AI systems flagged the log immutability layer as non-compliant with no deletion of audit records under any condition. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**287** Monitoring detected a tampered log entry going undetected in a data pipeline with governance checkpoints. Trace the likely root causes. Propose a fix and a test to verify it.

**288** Before approving access audit trail for a model registry with deployment audit trails, confirm: real-time policy violation alerting; audit logs retained for seven years; no deletion of audit records under any condition. What evidence would you collect for each?

**289** You are building a model serving system logging every inference decision for the first time. How would you architect evidence collection? Describe the ideal design and then the practical compromises.

**290** What happens when a compliance report contradicting the actual audit trail hits a compliance automation platform for AI systems? Map the cascade step by step. Which mitigations would you add to append-only audit log to prevent each step?

PAGEBREAK

## 2.5 Threat Modeling for AI Systems

**291** Create a sizing model for supply chain threats in an agentic system with web browsing and tool execution with 10K daily queries. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

**292** Build a test suite for supply chain threats in a multi-model platform routing between vendors. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**293** Design prompt injection surface for an agentic system with web browsing and tool execution. The design must satisfy this constraint: red-team assessment before every production deployment.

**294** An on-call engineer noticed a model inversion reconstructing training data from outputs in a speech-to-text system in a high-security environment. The root cause is unclear. What would you change about the threat intelligence for AI implementation? Propose a migration plan.

**295** Situation: a speech-to-text system in a high-security environment currently runs without supply chain threats. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the supply chain threats implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**296** Contrast two competing approaches to backdoor injection for a speech-to-text system in a high-security environment. When does each break down? Recommend one.

**297** Users report that a vision model deployed in a safety-critical context is experiencing a data poisoning backdoor triggering on specific inputs. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**298** Auditors asked whether a fine-tuned model trained on proprietary data satisfies membership inference requirements. Check each: output screening to prevent sensitive data leakage, red-team assessment before every production deployment, tool-use restricted to an allowlist with argument validation. Document gaps and remediation steps.

**299** Design poisoning of fine-tuning data for a speech-to-text system in a high-security environment from scratch. No existing constraints. What does the ideal implementation look like?

**300** Situation: a vision model deployed in a safety-critical context currently runs without model extraction attacks. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for model extraction attacks and a phased rollout plan. What does success look like at each phase?

**301** a speech-to-text system in a high-security environment requires choosing between two competing priorities in token-level adversarial inputs: red-team assessment before every production deployment versus cost efficiency. Describe the decision criteria. Which would you pick and why?

**302** A team proposed using inference-time evasion for a RAG system with external knowledge sources. Review the approach: does it satisfy adversarial robustness tested against 1000 attack vectors? Identify gaps, risks, and improvement opportunities.

**303** prompt injection surface for a vision model deployed in a safety-critical context. Must satisfy: red-team assessment before every production deployment. Design it.

**304** How would you verify that prompt injection surface handles an adversarial input causing unsafe model output correctly in a recommendation model trained on user behavior? Design a test suite.

**305** Situation: a code generation model with repository access currently runs without distillation-based model theft. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for distillation-based model theft. Include the current-state assessment, the target design, and the migration path.

**306** Your role: a staff engineer for a code generation model with repository access. The team lacks expertise in model inversion attacks. Mentor them by producing an attack surface analysis with risk ratings with enough detail that a mid-level engineer could execute it.

**307** Design data poisoning vectors for a multi-model platform routing between vendors with the standard constraint that no model weights extractable via API queries. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**308** A team member proposed implementing adversarial input testing in an agentic system with web browsing and tool execution by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a supply chain compromise in a model dependency?

**309** Given a fine-tuned model trained on proprietary data operating under regulator scrutiny, design the API abuse patterns layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy adversarial robustness tested against 1000 attack vectors.

**310** Situation: a speech-to-text system in a high-security environment currently runs without supply chain threats. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for supply chain threats and a phased rollout plan. What does success look like at each phase?

**311** Make or buy for adversarial input testing in a fraud detection model processing adversarial transactions? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**312** Plan the migration of token-level adversarial inputs in a vision model deployed in a safety-critical context from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**313** A multi-model platform routing between vendors currently handles traffic with 10K daily queries. Scale it to 10x. What breaks first in the side-channel leakage layer? What is the migration plan?

**314** Design the API boundary between gradient-based attacks and its consumers in a fraud detection model processing adversarial transactions. Specify versioning, deprecation, and backward compatibility. What happens when a membership inference revealing individual training records occurs?

**315** Your organization acquired a subsidiary running a recommendation model trained on user behavior. Their distillation-based model theft implementation satisfies output screening to prevent sensitive data leakage but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**316** List the failure modes of API abuse patterns in a speech-to-text system in a high-security environment. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**317** Write the wire protocol for membership inference in a RAG system with external knowledge sources. What are the message types? What happens on timeout? What is the idempotency contract?

**318** Write an architecture decision record for choosing tool-use exploitation for an agentic system with web browsing and tool execution. Include context, decision, alternatives considered, and consequences. The key constraint is tool-use restricted to an allowlist with argument validation.

**319** Design three chaos experiments targeting data poisoning vectors in a production LLM serving external users. One injects a membership inference revealing individual training records, one injects latency, and one injects partial failure. What is the hypothesis for each?

PAGEBREAK

## 2.6 Secure Deployment and Supply Chain

**320** Make or buy for patch management in a CI/CD pipeline building and deploying AI model artifacts? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**321** Migrate a deployment pipeline for a regulated AI system from its current sigstore verification approach to a new design. The migration must preserve admission control blocking unsigned or vulnerable images and achieve every artifact signed and verified before deployment. Minimize downtime.

**322** You run a deployment pipeline for a regulated AI system across 200 services. The board just approved a 20x growth plan. Audit the zero-trust deployment implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**323** Define the interface contract for patch management in a deployment pipeline for a regulated AI system. What are the input guarantees, output promises, and error semantics? How does the contract handle a supply chain attack via a compromised package registry?

**324** Context: leadership approved a budget to modernize base image scanning across a fine-tuning pipeline downloading datasets from external sources. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is SBOM generated for every build with transitive dependencies.

Write the architecture brief for base image scanning. Include the current-state assessment, the target design, and the migration path.

**325** List the failure modes of transitive dependency audit in a fine-tuning pipeline downloading datasets from external sources. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**326** Write the wire protocol for immutable infrastructure in a deployment pipeline for a regulated AI system. What are the message types? What happens on timeout? What is the idempotency contract?

**327** Draft an ADR proposing provenance tracking for a CI/CD pipeline building and deploying AI model artifacts. What are the alternatives? What is the decision? What are the measurable consequences?

**328** Design three chaos experiments targeting secrets management in a container registry serving 500 microservice images. One injects a supply chain attack via a compromised package registry, one injects latency, and one injects partial failure. What is the hypothesis for each?

**329** A team inherited a CI/CD pipeline building and deploying AI model artifacts with dependency scanning already in production but configured for a different scale class. The current settings assume SBOM generated for every build with transitive dependencies, which no longer holds after a 5x traffic increase. Last month, a model weight file tampered with during transfer revealed the mismatch.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**330** Design an evaluation harness for provenance tracking in a model serving platform with 200 dependencies. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**331** Create secrets management for a multi-tenant platform with per-tenant model images.

**332** An on-call engineer noticed a runtime vulnerability exploited after deployment in a federated learning system with participant node images. The root cause is unclear. What would you change about the build reproducibility implementation? Propose a migration plan.

**333** You need build reproducibility for a deployment pipeline for a regulated AI system. Constraints: reproducible builds from locked dependency manifests; no deployment of images with critical vulnerabilities; admission control blocking unsigned or vulnerable images. Rank the constraints by rigidity. Which one would you relax first, and what breaks if you do?

**334** Context: your organization runs a container registry serving 500 microservice images. The platform serves production traffic under the constraint that SBOM generated for every build with transitive dependencies.

Last quarter, a transitive dependency with a critical CVE going undetected caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new dependency pinning design that makes SBOM generated for every build with transitive dependencies a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**335** A deployment pipeline for a regulated ai system is exhibiting a supply chain attack via a compromised package registry. Trace the likely root causes. Propose a fix and a test to verify it.

**336** Before approving immutable infrastructure for a model serving platform with 200 dependencies, confirm: no deployment of images with critical vulnerabilities; secrets never stored in container images or environment variables; SBOM generated for every build with transitive dependencies. What evidence would you collect for each?

**337** Design secrets management for a model serving platform with 200 dependencies from scratch. No existing constraints. What does the ideal implementation look like?

**338** Trace the blast radius of a model weight file tampered with during transfer in a Kubernetes platform with custom AI operator images. What downstream effects would propagate? Propose resilience measures at each layer.

**339** Situation: a model serving platform with 200 dependencies currently runs without base image scanning. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for base image scanning. Include the current-state assessment, the target design, and the migration path.

**340** A team proposed using runtime security monitoring for a fine-tuning pipeline downloading datasets from external sources. Review the approach: does it satisfy secrets never stored in container images or environment variables? Identify gaps, risks, and improvement opportunities.

**341** Specify dependency scanning in a model serving platform with 200 dependencies. Constraint: SBOM generated for every build with transitive dependencies. Output: architecture with failure handling.

**342** How would you verify that vulnerability management handles a transitive dependency with a critical CVE going undetected correctly in a fine-tuning pipeline downloading datasets from external sources? Design a test suite.

**343** Break the rollout of build reproducibility in a multi-tenant platform with per-tenant model images into three ordered steps. For each step, describe what could go wrong (e.g., a secret leaked through a container layer) and how you would detect it.

**344** Situation: a deployment pipeline for a regulated AI system currently runs without software bill of materials. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for software bill of materials. Include the current-state assessment, the target design, and the migration path.

**345** Design CI/CD pipeline security for an inference serving stack with GPU drivers and CUDA with the standard constraint that reproducible builds from locked dependency manifests. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**346** A vendor recommended a base image scanning approach for a container registry serving 500 microservice images that ignores a base image with a backdoored package. Critique the vendor proposal. What are the hidden costs?

**347** Plan capacity for SBOM generation in a model serving platform with 200 dependencies with reproducible builds. Model the throughput per node, the overhead from redundancy, and the headroom needed for secrets never stored in container images or environment variables. Present a sizing table.

**348** Draft a postmortem for a transitive dependency with a critical CVE going undetected in a fine-tuning pipeline downloading datasets from external sources. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover CI/CD pipeline security in detail.

# Chapter 3: Production Code Generation, Review, and Refactoring

## 3.1 Code Generation Patterns and Scaffolding

**349** Model the scaling behavior of AST transformation in a CLI that generates API clients from OpenAPI specs from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**350** Design the API boundary between spec-to-implementation mapping and its consumers in an infrastructure-as-code generator from architecture descriptions. Specify versioning, deprecation, and backward compatibility. What happens when a template that generates deprecated API patterns occurs?

**351** Instrument infrastructure scaffolding in a prompt-driven codegen system for internal libraries for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs under 5 seconds per generation.

**352** Enumerate the top five risks for code generation pipeline in a template engine generating CRUD endpoints from schema. For each: likelihood, impact, and mitigation. Prioritize a template that generates deprecated API patterns as one of the five.

**353** Context: your organization runs a prompt-driven codegen system for internal libraries. The platform serves production traffic under the constraint that generated code passes all linting and type checks.

Last quarter, a template that generates deprecated API patterns caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign scaffold customization with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**354** Create an ADR for the adoption of config-as-code generation in an AI coding assistant generating boilerplate for 50 services. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**355** Plan a game day for a template engine generating CRUD endpoints from schema focusing on AST transformation. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**356** Build a capacity model for template scaffolding in a test scaffold generator producing property-based tests. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**357** Build a test suite for AST transformation in a code generation pipeline for multi-language SDKs. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**358** Context: your organization runs a template engine generating CRUD endpoints from schema. The platform serves production traffic under the constraint that generation is deterministic from the same input.

Last quarter, a spec-to-code mismatch introducing logic errors caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new code generation pipeline design that makes generation is deterministic from the same input a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**359** Production traffic hit a code generation tool producing microservice scaffolds and generated code that breaks existing tests occurred. The team needs a fix. What would you change about the type-safe generation implementation? Propose a migration plan.

**360** You need prompt-to-code translation for a template engine generating CRUD endpoints from schema. Constraints: generated code passes all linting and type checks; generation completes under 5 seconds for typical schemas; generation is deterministic from the same input. Which approach satisfies all three constraints, and what compromise does it require?

**361** Contrast two competing approaches to template scaffolding for a template engine generating CRUD endpoints from schema. When does each break down? Recommend one.

**362** Monitoring detected a scaffold producing non-compilable code in a code generator producing typed SDK clients from protobuf. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**363** Context: leadership approved a budget to modernize codegen output validation across an AI coding assistant generating boilerplate for 50 services. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is generation completes under 5 seconds for typical schemas.

Write the architecture brief for codegen output validation. Include the current-state assessment, the target design, and the migration path.

**364** A new greenfield project needs code generation from specs for a test scaffold generator producing property-based tests. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**365** What happens when generated code with hardcoded secrets or credentials hits an infrastructure-as-code generator from architecture descriptions? Map the cascade step by step. Which mitigations would you add to config-as-code generation to prevent each step?

**366** Stakeholders disagree on whether no manual edits required to generated output or time-to-market matters more for code generation from specs in an AI coding assistant generating boilerplate for 50 services. Build the tradeoff analysis. What data would settle the debate?

**367** A junior engineer proposed scaffold customization for a code generator producing typed SDK clients from protobuf. Audit the proposal for correctness, operational readiness, and no manual edits required to generated output. List findings by severity.

**368** Your organization acquired a subsidiary running a prompt-driven codegen system for internal libraries. Their schema-driven generation implementation satisfies generated tests cover all generated code paths but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**369** How would you verify that API client generation handles generated code with hardcoded secrets or credentials correctly in a code generation pipeline for multi-language SDKs? Design a test suite.

**370** Break the rollout of infrastructure scaffolding in an AI coding assistant generating boilerplate for 50 services into three ordered steps. For each step, describe what could go wrong (e.g., generated code that breaks existing tests) and how you would detect it.

**371** As a principal architect, you inherited a migration script generator for database schema changes with no codegen output validation strategy. Stakeholders need a plan by Friday. Deliver a scaffold template with customization hooks.

**372** Design type-safe generation for an AI coding assistant generating boilerplate for 50 services with the standard constraint that generated code passes all linting and type checks. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**373** An external audit of a code generation tool producing microservice scaffolds flagged the DSL design layer as non-compliant with generation is deterministic from the same input. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**374** You are capacity-planning template scaffolding for a template engine generating CRUD endpoints from schema with deterministic output. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**375** Last week, a template that generates deprecated API patterns affected a code generation tool producing microservice scaffolds. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how infrastructure scaffolding contributed to or mitigated the incident.

**376** Leadership wants to know whether to build or buy DSL design for an infrastructure-as-code generator from architecture descriptions. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**377** Migrate a code generation pipeline for multi-language SDKs from its current prompt-to-code translation approach to a new design. The migration must preserve generation is deterministic from the same input and achieve generated tests cover all generated code paths. Minimize downtime.

PAGEBREAK

## 3.2 Code Review and Quality Assurance

**378** Compare at least two architectural styles for review bottleneck analysis in a monorepo with 200 PRs per week requiring review. Give concrete failure scenarios for each.

**379** Monitoring detected a quality gate bypass via emergency hotfix process in a microservice platform with cross-cutting code review needs. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**380** For a codebase with 1M lines under automated quality gates using review SLA enforcement, verify the following: (1) risk-tiered review depth based on change scope, (2) AI-assisted review suggestions validated by a human, (3) review evidence retained for audit trail, (4) every change reviewed by at least two engineers. Which items are currently met, and which need remediation?

**381** Design merge queue management for a multi-language repository with different review rules per language from scratch. No existing constraints. What does the ideal implementation look like?

**382** Context: your organization runs a safety-critical system requiring formal review sign-off. The platform serves production traffic under the constraint that security review for all authentication-related changes.

Last quarter, a reviewer fatigue leading to rubber-stamp approvals caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new review evidence retention design that makes security review for all authentication-related changes a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**383** a startup scaling from 10 to 50 engineers needing review process requires choosing between two competing priorities in review bottleneck analysis: no merge without passing all quality gates versus cost efficiency. Describe the decision criteria. Which would you pick and why?

**384** A junior engineer proposed performance review checklist for a team of 80 engineers with a mandatory review bottleneck. Audit the proposal for correctness, operational readiness, and review turnaround under 4 hours for non-blocking changes. List findings by severity.

**385** Build review bottleneck analysis for a multi-language repository with different review rules per language. Requirement: every change reviewed by at least two engineers. No hand-waving.

**386** What would cause quality gate enforcement to fail in a codebase with 1M lines under automated quality gates? Describe three failure modes. For each, propose a mitigation.

**387** Context: your organization runs a legacy codebase with no existing review culture. The platform serves production traffic under the constraint that every change reviewed by at least two engineers.

Last quarter, a quality gate bypass via emergency hotfix process caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign static analysis integration with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**388** Your role: a security architect for a microservice platform with cross-cutting code review needs. The team lacks expertise in code review automation. Mentor them by producing a review process design with tiered risk categories with enough detail that a mid-level engineer could execute it.

**389** Design performance review checklist for an open-source project with external contributor reviews with the standard constraint that risk-tiered review depth based on change scope. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**390** A vendor recommended a pull request templates approach for a team of 80 engineers with a mandatory review bottleneck that ignores a security vulnerability merged despite review. Critique the vendor proposal. What are the hidden costs?

**391** You are capacity-planning review evidence retention for a safety-critical system requiring formal review sign-off across 80 engineers. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**392** A team inherited a regulated codebase requiring dual-review for changes with security review integration already in production but configured for a different scale class. The current settings assume review turnaround under 4 hours for non-blocking changes, which no longer holds after a 5x traffic increase. Last month, an AI-assisted review suggesting incorrect fixes revealed the mismatch.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**393** Make or buy for pull request templates in a startup scaling from 10 to 50 engineers needing review process? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**394** Migrate a startup scaling from 10 to 50 engineers needing review process from its current technical review board approach to a new design. The migration must preserve no merge without passing all quality gates and achieve security review for all authentication-related changes. Minimize downtime.

**395** An open-source project with external contributor reviews currently handles traffic with AI assistance. Scale it to 10x. What breaks first in the architecture review process layer? What is the migration plan?

**396** Define the interface contract for review checklist design in a microservice platform with cross-cutting code review needs. What are the input guarantees, output promises, and error semantics? How does the contract handle a security vulnerability merged despite review?

**397** Context: leadership approved a budget to modernize code quality metrics across a legacy codebase with no existing review culture. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is risk-tiered review depth based on change scope.

Write the architecture brief for code quality metrics. Include the current-state assessment, the target design, and the migration path.

**398** Enumerate the top five risks for architecture review process in a multi-language repository with different review rules per language. For each: likelihood, impact, and mitigation. Prioritize an AI-assisted review suggesting incorrect fixes as one of the five.

**399** Design the interaction protocol for AI-assisted review in a microservice platform with cross-cutting code review needs. Specify the happy path, the error paths, and the degraded-mode behavior.

**400** Draft an ADR proposing review checklist design for a multi-language repository with different review rules per language. What are the alternatives? What is the decision? What are the measurable consequences?

**401** Plan a game day for a safety-critical system requiring formal review sign-off focusing on technical review board. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**402** Context: your organization runs a multi-language repository with different review rules per language. The platform serves production traffic under the constraint that security review for all authentication-related changes.

Last quarter, a static analysis tool producing excessive false positives caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign review checklist design with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**403** How would you measure the quality of risk-based review prioritization in a team of 80 engineers with a mandatory review bottleneck? Define the metrics, the baselines, and the regression detection strategy.

**404** Specify security review integration for an open-source project with external contributor reviews.

**405** Your organization runs a safety-critical system requiring formal review sign-off. During a recent incident, a security vulnerability merged despite review. Write a postmortem covering the timeline, root cause, and prevention measures.

**406** You need architecture review process for a microservice platform with cross-cutting code review needs. Constraints: every change reviewed by at least two engineers; review turnaround under 4 hours for non-blocking changes; AI-assisted review suggestions validated by a human. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

PAGEBREAK

## 3.3 Refactoring Strategies for Legacy Systems

**407** Draft an ADR proposing strangler facade for a legacy database with stored procedures being extracted. What are the alternatives? What is the decision? What are the measurable consequences?

**408** Plan a game day for a 15-year-old monolith with 500K lines of COBOL focusing on rollback safety. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**409** Build a capacity model for test-driven migration in a legacy database with stored procedures being extracted. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**410** How would you measure the quality of behavior preservation verification in a mainframe system with batch processing replacing real-time? Define the metrics, the baselines, and the regression detection strategy.

**411** Your organization acquired a subsidiary running a mainframe system with batch processing replacing real-time. Their test harness retrofitting implementation satisfies no behavior change detectable by end users but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**412** Your organization runs a mainframe system with batch processing replacing real-time. During a recent incident, a data loss during incremental migration. What would you change about the feature flag migration implementation? Propose a migration plan.

**413** You need parallel runs for a PHP codebase being migrated to a modern framework. Constraints: rollback path available until full cutover; migration completes within 18 months; no behavior change detectable by end users. Which approach satisfies all three constraints, and what compromise does it require?

**414** Compare at least two architectural styles for test harness retrofitting in a desktop application being web-ified. Give concrete failure scenarios for each.

**415** Monitoring detected a dependency on the legacy system blocking full cutover in a PHP codebase being migrated to a modern framework. Trace the likely root causes. Propose a fix and a test to verify it.

**416** Context: your organization runs a 10-year-old reporting system rewritten for real-time. The platform serves production traffic under the constraint that no behavior change detectable by end users.

Last quarter, a data inconsistency between old and new systems caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign interface extraction with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**417** A new greenfield project needs legacy decomposition for a desktop application being web-ified. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**418** If a data loss during incremental migration occurred in a 15-year-old monolith with 500K lines of COBOL, how would the legacy code isolation layer respond? What are the failure modes of the failure handling itself?

**419** Stakeholders disagree on whether both systems running in parallel for 30 days or time-to-market matters more for test-driven migration in a legacy authentication system being replaced with OAuth. Build the tradeoff analysis. What data would settle the debate?

**420** Review this design decision: the team chose legacy decomposition for a 15-year-old monolith with 500K lines of COBOL claiming it satisfies both systems running in parallel for 30 days. Is the claim justified? What would you challenge in a design review?

**421** A team inherited a 15-year-old monolith with 500K lines of COBOL with strangler fig pattern already in production but configured for a different scale class. The current settings assume no downtime during migration, which no longer holds after a 5x traffic increase. Last month, a data inconsistency between old and new systems revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**422** Why does a missing test allowing a regression into production occur in a mainframe system with batch processing replacing real-time? How would you detect it in production? What is the minimal fix that preserves incremental migration integrity?

**423** Break the rollout of interface extraction in a 15-year-old monolith with 500K lines of COBOL into three ordered steps. For each step, describe what could go wrong (e.g., a behavior change discovered after cutover) and how you would detect it.

**424** As a security architect, you inherited a legacy authentication system being replaced with OAuth with no approval testing strategy. Stakeholders need a plan by Friday. Deliver a migration risk assessment with mitigation plan.

**425** Design approval testing for a flat-file data system being migrated to a relational database with the standard constraint that both systems running in parallel for 30 days. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**426** Context: your organization runs a legacy database with stored procedures being extracted. The platform serves production traffic under the constraint that migration completes within 18 months.

Last quarter, a data inconsistency between old and new systems caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign feature flag migration with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**427** Given a desktop application being web-ified operating with 500K lines, design the parallel runs layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy no downtime during migration.

**428** Draft a postmortem for a performance regression in the new system in a SOAP-based service being modernized to REST and gRPC. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover seam abstraction in detail.

**429** Leadership wants to know whether to build or buy approval testing for a 10-year-old reporting system rewritten for real-time. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**430** Plan the migration of rollback safety in a PHP codebase being migrated to a modern framework from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**431** Your organization acquired a subsidiary running a SOAP-based service being modernized to REST and gRPC. Their feature flag migration implementation satisfies regression suite covering all migrated functionality but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**432** Define the interface contract for feature flag migration in a legacy billing system with no test coverage. What are the input guarantees, output promises, and error semantics? How does the contract handle a migration stall after 60% completion?

**433** What would you measure to know that data migration strategy is healthy in a desktop application being web-ified? Define SLOs, alerting thresholds, and the debugging workflow when with golden master tests changes the load profile.

**434** Conduct a risk assessment for deploying interface extraction in a legacy billing system with no test coverage. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**435** Specify the interface extraction protocol for a SOAP-based service being modernized to REST and gRPC. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

PAGEBREAK

## 3.4 Testing and Validation Approaches

**436** Walk through the implementation of unit test isolation for a real-time system with timing-sensitive behavior in four phases: design, prototype, harden, deploy. At each phase, identify the primary risk. The final system must satisfy contract tests for every integration point.

**437** As a platform lead, you inherited a CI pipeline with 30-minute test suite with no test environment parity strategy. Stakeholders need a plan by Friday. Deliver a test strategy document with pyramid rationale.

**438** Design mutation testing for a legacy codebase with zero test coverage with the standard constraint that zero flaky tests in the critical path. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**439** A team member proposed implementing snapshot testing in a distributed system with 200 integration points by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a load test missing the production bottleneck?

**440** Context: your organization runs a multi-tenant SaaS with tenant-specific test data. The platform serves production traffic under the constraint that test data isolated per test run.

Last quarter, a load test missing the production bottleneck caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign test environment parity with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**441** Last week, a production bug passing all existing tests affected a multi-tenant SaaS with tenant-specific test data. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how coverage as a metric contributed to or mitigated the incident.

**442** Make or buy for test pyramid design in a multi-tenant SaaS with tenant-specific test data? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**443** Plan the migration of regression test suite in a data pipeline requiring end-to-end validation from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**444** Model the scaling behavior of test environment parity in a real-time system with timing-sensitive behavior from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**445** Context: your organization runs a mission-critical service with 99.99% uptime requirement. The platform serves production traffic under the constraint that integration tests run against production-like environments.

Last quarter, a coverage metric of 90% with untested critical paths caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new flaky test elimination design that makes integration tests run against production-like environments a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**446** Instrument test parallelization in a legacy codebase with zero test coverage for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs across 50 services.

**447** Enumerate the top five risks for coverage as a metric in a distributed system with 200 integration points. For each: likelihood, impact, and mitigation. Prioritize a coverage metric of 90% with untested critical paths as one of the five.

**448** Write the wire protocol for test pyramid design in a real-time system with timing-sensitive behavior. What are the message types? What happens on timeout? What is the idempotency contract?

**449** Write an architecture decision record for choosing unit test isolation for a CI pipeline with 30-minute test suite. Include context, decision, alternatives considered, and consequences. The key constraint is zero flaky tests in the critical path.

**450** Context: leadership approved a budget to modernize flaky test elimination across a machine learning pipeline requiring reproducibility. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is mutation score above 60% for core modules.

Write the architecture brief for flaky test elimination. Include the current-state assessment, the target design, and the migration path.

**451** Build a capacity model for regression test suite in a data pipeline requiring end-to-end validation. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**452** Build a test suite for canary testing in a real-time system with timing-sensitive behavior. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**453** Design property-based testing for a CI pipeline with 30-minute test suite.

**454** An on-call engineer noticed an integration test failing only in CI in a payment system requiring deterministic test outcomes. The root cause is unclear. Redesign the mutation testing layer to prevent a recurrence.

**455** Context: your organization runs a CI pipeline with 30-minute test suite. The platform serves production traffic under the constraint that zero flaky tests in the critical path.

Last quarter, a test suite taking 45 minutes to run caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new mocking versus stubbing design that makes zero flaky tests in the critical path a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**456** Compare at least two architectural styles for regression test suite in a real-time system with timing-sensitive behavior. Give concrete failure scenarios for each.

**457** Users report that a data pipeline requiring end-to-end validation is experiencing a flaky test blocking deploys multiple times per week. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**458** Auditors asked whether a real-time system with timing-sensitive behavior satisfies unit test isolation requirements. Check each: zero flaky tests in the critical path, test suite completes in under 10 minutes, mutation score above 60% for core modules. Document gaps and remediation steps.

**459** Design behavior-driven testing for a machine learning pipeline requiring reproducibility from scratch. No existing constraints. What does the ideal implementation look like?

**460** Your organization acquired a subsidiary running a multi-tenant SaaS with tenant-specific test data. Their property-based testing implementation satisfies contract tests for every integration point but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**461** You must trade off between test data isolated per test run and operational simplicity for snapshot testing in a microservice architecture with flaky integration tests. Analyze both extremes. Where is the inflection point?

**462** A junior engineer proposed test pyramid design for a payment system requiring deterministic test outcomes. Audit the proposal for correctness, operational readiness, and test coverage above 85% for business logic. List findings by severity.

**463** Build test pyramid design for a CI pipeline with 30-minute test suite. Requirement: mutation score above 60% for core modules. No hand-waving.

**464** Why does a test environment drift causing false confidence occur in a multi-tenant SaaS with tenant-specific test data? How would you detect it in production? What is the minimal fix that preserves unit test isolation integrity?

PAGEBREAK

## 3.5 Technical Debt Management

**465** Stakeholders disagree on whether debt prioritized by risk, not by age or time-to-market matters more for maintenance burden quantification in an organization with no visibility into technical debt. Build the tradeoff analysis. What data would settle the debate?

**466** A junior engineer proposed remediation sprint planning for a codebase with circular dependencies preventing modular testing. Audit the proposal for correctness, operational readiness, and debt prioritized by risk, not by age. List findings by severity.

**467** dependency debt for a 5-year-old platform with accumulated debt across 300 services. Must satisfy: no new debt introduced without a tracking ticket. Design it.

**468** What would cause debt interest calculation to fail in a team spending 60% of time on maintenance versus features? Describe three failure modes. For each, propose a mitigation.

**469** Context: your organization runs a microservice ecosystem with inconsistent error handling. The platform serves production traffic under the constraint that debt prioritized by risk, not by age.

Last quarter, a refactoring effort that took six months and delivered nothing caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new debt service level agreements design that makes debt prioritized by risk, not by age a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**470** You are a platform lead responsible for a team spending 60% of time on maintenance versus features. Leadership wants remedification sequencing implemented within the quarter. Produce a debt prioritization matrix with remediation sequencing.

**471** Design complexity hotspot analysis for a startup that prioritized speed over quality for 3 years with the standard constraint that debt prioritized by risk, not by age. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**472** Someone on your team wants to skip documentation debt entirely for a system with 200 known TODO comments and 50 FIXME markers and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**473** You are capacity-planning infrastructure debt for a startup that prioritized speed over quality for 3 years at 3x feature cost. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**474** A team inherited a codebase with circular dependencies preventing modular testing with test debt already in production but configured for a different scale class. The current settings assume stakeholder communication on debt impact every release, which no longer holds after a 5x traffic increase. Last month, a debt registry that is stale and unused revealed the mismatch.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**475** Make or buy for debt prioritization matrix in a team spending 60% of time on maintenance versus features? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**476** Migrate an organization with no visibility into technical debt from its current code ownership and debt approach to a new design. The migration must preserve debt prioritized by risk, not by age and achieve critical debt resolved before new feature work. Minimize downtime.

**477** You run a team spending 60% of time on maintenance versus features at 3x feature cost. The board just approved a 20x growth plan. Audit the debt communication to stakeholders implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**478** Specify the contract for architectural debt in a startup that prioritized speed over quality for 3 years: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**479** Your organization acquired a subsidiary running a codebase where the original architects have left. Their debt communication to stakeholders implementation satisfies debt prioritized by risk, not by age but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**480** Enumerate the top five risks for documentation debt in a system with 200 known TODO comments and 50 FIXME markers. For each: likelihood, impact, and mitigation. Prioritize a refactoring effort that took six months and delivered nothing as one of the five.

**481** Design the interaction protocol for remedification sequencing in a microservice ecosystem with inconsistent error handling. Specify the happy path, the error paths, and the degraded-mode behavior.

**482** Write an architecture decision record for choosing debt burn-down tracking for a codebase with circular dependencies preventing modular testing. Include context, decision, alternatives considered, and consequences. The key constraint is debt registry updated quarterly.

**483** Design a chaos experiment for architectural debt in a team spending 60% of time on maintenance versus features. Inject a quality metric incentivizing the wrong behavior. What should survive? What is the expected degradation? How do you verify the blast radius?

**484** A team inherited a startup that prioritized speed over quality for 3 years with remedification sequencing already in production but configured for a different scale class. The current settings assume debt remediation budget of 20% per sprint, which no longer holds after a 5x traffic increase. Last month, a quality metric incentivizing the wrong behavior revealed the mismatch.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**485** Build a test suite for debt remediation ROI in a regulated system where debt blocks compliance requirements. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**486** Engineer code ownership and debt for a platform where every feature takes 3x longer than estimated. The design must satisfy this constraint: stakeholder communication on debt impact every release.

**487** An on-call engineer noticed a team unable to ship features due to maintenance burden in a platform where every feature takes 3x longer than estimated. The root cause is unclear. Write a postmortem covering the timeline, root cause, and prevention measures.

**488** You need debt service level agreements for a team spending 60% of time on maintenance versus features. Constraints: stakeholder communication on debt impact every release; debt prioritized by risk, not by age; debt registry updated quarterly. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**489** Your organization acquired a subsidiary running a platform where every feature takes 3x longer than estimated. Their maintenance burden quantification implementation satisfies no new debt introduced without a tracking ticket but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**490** The on-call dashboard shows a critical outage caused by ignored technical debt in a regulated system where debt blocks compliance requirements. Trace the likely root causes. Propose a fix and a test to verify it.

**491** Before approving debt service level agreements for a system with 200 known TODO comments and 50 FIXME markers, confirm: critical debt resolved before new feature work; no new debt introduced without a tracking ticket; debt registry updated quarterly. What evidence would you collect for each?

**492** A new greenfield project needs infrastructure debt for a platform where every feature takes 3x longer than estimated. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**493** Trace the blast radius of a stakeholder refusing to allocate debt remediation time in a codebase with circular dependencies preventing modular testing. What downstream effects would propagate? Propose resilience measures at each layer.

PAGEBREAK

## 3.6 Code Migration and Modernization

**494** Build authentication system migration for a REST API migrating to gRPC. Requirement: migration completed within 6 months. No hand-waving.

**495** How would you verify that framework upgrade handles a compatibility gap discovered post-cutover correctly in a PostgreSQL database migrating to CockroachDB? Design a test suite.

**496** Break the rollout of library deprecation handling in a monorepo migrating from Pants to Bazel into three ordered steps. For each step, describe what could go wrong (e.g., a compatibility gap discovered post-cutover) and how you would detect it.

**497** As a platform lead, you inherited a Elasticsearch 6.x cluster upgrading to 8.x with no observability stack migration strategy. Stakeholders need a plan by Friday. Deliver a rollback procedure with trigger conditions.

**498** Situation: a CI pipeline migrating from Jenkins to GitHub Actions currently runs without message queue migration. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for message queue migration and a phased rollout plan. What does success look like at each phase?

**499** A team member proposed implementing container orchestration migration in a RabbitMQ-based system migrating to Kafka by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a team resistance blocking adoption of the new system?

**500** Given an on-prem system migrating to Kubernetes operating with rollback safety, design the dependency major version bump layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy both old and new systems running in parallel.

**501** Draft a postmortem for a migration stalling at 50% completion in a PostgreSQL database migrating to CockroachDB. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover observability stack migration in detail.

**502** Should you build observability stack migration in-house or use an existing solution for an on-prem system migrating to Kubernetes? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with team trained on the new technology before cutover.

**503** A team inherited a Python 2 codebase of 300K lines needing Python 3 migration with search engine migration already in production but configured for a different scale class. The current settings assume no downtime during migration, which no longer holds after a 5x traffic increase. Last month, a migration stalling at 50% completion revealed the mismatch.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**504** An on-prem system migrating to kubernetes currently handles traffic with zero downtime. Scale it to 10x. What breaks first in the message queue migration layer? What is the migration plan?

**505** Design the API boundary between runtime upgrade and its consumers in a Python 2 codebase of 300K lines needing Python 3 migration. Specify versioning, deprecation, and backward compatibility. What happens when a compatibility gap discovered post-cutover occurs?

**506** Instrument message queue migration in a REST API migrating to gRPC for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs with rollback safety.

**507** List the failure modes of runtime upgrade in a monorepo migrating from Pants to Bazel. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**508** Context: leadership approved a budget to modernize API migration across a CI pipeline migrating from Jenkins to GitHub Actions. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is migration completed within 6 months.

Write the architecture brief for API migration. Include the current-state assessment, the target design, and the migration path.

**509** Write an architecture decision record for choosing observability stack migration for a service mesh migrating from Istio to Linkerd. Include context, decision, alternatives considered, and consequences. The key constraint is migration completed within 6 months.

**510** Design three chaos experiments targeting Python 2 to 3 migration in an on-prem system migrating to Kubernetes. One injects a migration exceeding the 6-month timeline by 8 months, one injects latency, and one injects partial failure. What is the hypothesis for each?

**511** Model the capacity of search engine migration in a CI pipeline migrating from Jenkins to GitHub Actions with zero downtime. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**512** How would you measure the quality of database engine migration in a CI pipeline migrating from Jenkins to GitHub Actions? Define the metrics, the baselines, and the regression detection strategy.

**513** Context: your organization runs a CI pipeline migrating from Jenkins to GitHub Actions. The platform serves production traffic under the constraint that team trained on the new technology before cutover.

Last quarter, a migration stalling at 50% completion caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign message queue migration with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**514** Production traffic hit an on-prem system migrating to Kubernetes and a performance regression in the new framework occurred. The team needs a fix. What would you change about the package manager migration implementation? Propose a migration plan.

**515** You need authentication system migration for a PostgreSQL database migrating to CockroachDB. Constraints: no downtime during migration; team trained on the new technology before cutover; data integrity verified at each stage. Rank the constraints by rigidity. Which one would you relax first, and what breaks if you do?

**516** Compare at least two architectural styles for build system migration in a monorepo migrating from Pants to Bazel. Give concrete failure scenarios for each.

**517** The on-call dashboard shows a migration exceeding the 6-month timeline by 8 months in a REST API migrating to gRPC. Trace the likely root causes. Propose a fix and a test to verify it.

**518** An external audit of a REST API migrating to gRPC flagged the framework upgrade layer as non-compliant with data integrity verified at each stage. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**519** A new greenfield project needs database engine migration for a REST API migrating to gRPC. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**520** What happens when a migration exceeding the 6-month timeline by 8 months hits an on-prem system migrating to Kubernetes? Map the cascade step by step. Which mitigations would you add to CI pipeline migration to prevent each step?

**521** Stakeholders disagree on whether no downtime during migration or time-to-market matters more for authentication system migration in a Elasticsearch 6.x cluster upgrading to 8.x. Build the tradeoff analysis. What data would settle the debate?

**522** A team proposed using dependency major version bump for a Elasticsearch 6.x cluster upgrading to 8.x. Review the approach: does it satisfy team trained on the new technology before cutover? Identify gaps, risks, and improvement opportunities.

# Chapter 4: Agentic Multi-Step Workflows and Tool-Use Loops

## 4.1 Agent Design and Orchestration Patterns

**523** Model the scaling behavior of ReAct pattern in a multi-step workflow agent handling insurance claim processing from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**524** Specify the contract for dynamic tool selection in a document processing agent that extracts, classifies, and routes: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**525** Design the observability stack for agent orchestration patterns in a code review agent that reads diffs and suggests improvements. What are the golden signals? What dashboards would a new on-call engineer need?

**526** Enumerate the top five risks for reward signal design in a DevOps agent that diagnoses incidents and proposes remediation. For each: likelihood, impact, and mitigation. Prioritize an agent exceeding the context window mid-task as one of the five.

**527** Situation: a compliance agent that audits configurations against policies currently runs without action-space design. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the action-space design implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**528** Write an architecture decision record for choosing context window budgeting for a customer support agent that retrieves knowledge and answers tickets. Include context, decision, alternatives considered, and consequences. The key constraint is maximum 10 tool calls per task.

**529** Design three chaos experiments targeting retrieval-augmented planning in a data analysis agent that queries databases and builds charts. One injects an agent producing incorrect output from correct tool results, one injects latency, and one injects partial failure. What is the hypothesis for each?

**530** Create a sizing model for multi-step reasoning chains in a data analysis agent that queries databases and builds charts with human approval gates. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

**531** Design an evaluation harness for ReAct pattern in a code review agent that reads diffs and suggests improvements. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**532** Context: leadership approved a budget to modernize planning loop design across a customer support agent that retrieves knowledge and answers tickets. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no more than 3 retry attempts per tool call.

Propose a target architecture for planning loop design and a phased rollout plan. What does success look like at each phase?

**533** An on-call engineer noticed an agent making a destructive call without confirmation in a document processing agent that extracts, classifies, and routes. The root cause is unclear. Diagnose the root cause and propose a concrete fix.

**534** You need tool-use loop architecture for a multi-step workflow agent handling insurance claim processing. Constraints: context window budget of 8K tokens; human approval required before destructive actions; no more than 3 retry attempts per tool call. Design a solution that meets every constraint. Where do the constraints conflict?

**535** Contrast two competing approaches to dynamic tool selection for a customer support agent that retrieves knowledge and answers tickets. When does each break down? Recommend one.

**536** Users report that a multi-step workflow agent handling insurance claim processing is experiencing an agent stuck in a tool-call loop. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**537** A team inherited a compliance agent that audits configurations against policies with agent retry policies already in production but configured for a different scale class. The current settings assume human approval required before destructive actions, which no longer holds after a 5x traffic increase. Last month, an agent hallucinating a tool that does not exist revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**538** A new greenfield project needs human delegation triggers for a research agent that browses the web and synthesizes findings. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**539** Trace the blast radius of an agent making a destructive call without confirmation in a data analysis agent that queries databases and builds charts. What downstream effects would propagate? Propose resilience measures at each layer.

**540** Stakeholders disagree on whether human approval required before destructive actions or time-to-market matters more for agent lifecycle management in a customer support agent that retrieves knowledge and answers tickets. Build the tradeoff analysis. What data would settle the debate?

**541** A team proposed using agent termination conditions for a research agent that browses the web and synthesizes findings. Review the approach: does it satisfy maximum 10 tool calls per task? Identify gaps, risks, and improvement opportunities.

**542** Context: your organization runs a multi-step workflow agent handling insurance claim processing. The platform serves production traffic under the constraint that context window budget of 8K tokens.

Last quarter, an agent producing incorrect output from correct tool results caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new reflection and self-correction design that makes context window budget of 8K tokens a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**543** Why does an agent making a destructive call without confirmation occur in a DevOps agent that diagnoses incidents and proposes remediation? How would you detect it in production? What is the minimal fix that preserves ReAct pattern integrity?

**544** Break the rollout of agent state machine design in a testing agent that generates and runs test cases into three ordered steps. For each step, describe what could go wrong (e.g., an agent hallucinating a tool that does not exist) and how you would detect it.

**545** Your role: a reliability engineer for a document processing agent that extracts, classifies, and routes. The team lacks expertise in sequential versus parallel execution. Mentor them by producing a tool-use protocol with retry and fallback semantics with enough detail that a mid-level engineer could execute it.

**546** Design agent termination conditions for a code review agent that reads diffs and suggests improvements with the standard constraint that response under 60 seconds for typical tasks. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**547** Context: leadership approved a budget to modernize reward signal design across a coding agent that implements features from issue descriptions. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is human approval required before destructive actions.

Write the architecture brief for reward signal design. Include the current-state assessment, the target design, and the migration path.

**548** You are capacity-planning retrieval-augmented planning for a research agent that browses the web and synthesizes findings with human approval gates. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**549** An incident report for a data analysis agent that queries databases and builds charts mentions an agent producing incorrect output from correct tool results but skips context window budgeting. Write the missing analysis: what role did context window budgeting play, and what should change?

**550** Should you build sequential versus parallel execution in-house or use an existing solution for a multi-step workflow agent handling insurance claim processing? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with graceful failure when a tool returns an error.

**551** Plan the migration of sequential versus parallel execution in a research agent that browses the web and synthesizes findings from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

PAGEBREAK

## 4.2 Tool Selection and Integration Strategy

**552** Plan a game day for a research agent with web search and scraping tools focusing on tool composition patterns. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**553** Model the capacity of tool rate limiting in a compliance agent with policy lookup and audit tools across 10 agents. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**554** Build a test suite for tool error handling in a customer service agent with CRM and ticketing tools. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**555** Create tool schema design for a DevOps agent with infrastructure management tools.

**556** Background: the team managing a coding agent with file-system, shell, and search tools has been operating without a formal tool capability advertisement strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Design the tool capability advertisement implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**557** You need tool result formatting for a data agent with database query and visualization tools. Constraints: tool calls rate-limited to 10 per minute; tool descriptions under 200 tokens each; tool selection explainable for audit purposes. Rank the constraints by rigidity. Which one would you relax first, and what breaks if you do?

**558** Compare at least two architectural styles for semantic tool matching in a data agent with database query and visualization tools. Give concrete failure scenarios for each.

**559** Users report that a research agent with web search and scraping tools is experiencing a tool returning unstructured output the agent cannot parse. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**560** Auditors asked whether a research agent with web search and scraping tools satisfies tool versioning requirements. Check each: tool selection explainable for audit purposes, destructive tools require human confirmation, tool descriptions under 200 tokens each. Document gaps and remediation steps.

**561** Context: your organization runs a DevOps agent with infrastructure management tools. The platform serves production traffic under the constraint that destructive tools require human confirmation.

Last quarter, an agent selecting the wrong tool for a task caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign tool timeout enforcement with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**562** What happens when a tool description too vague for reliable selection hits a compliance agent with policy lookup and audit tools? Map the cascade step by step. Which mitigations would you add to tool idempotency to prevent each step?

**563** a multi-agent system where agents share a tool catalog requires choosing between two competing priorities in tool schema design: tool results formatted for context efficiency versus cost efficiency. Describe the decision criteria. Which would you pick and why?

**564** A team proposed using tool schema design for a document agent with OCR, extraction, and classification tools. Review the approach: does it satisfy tool catalog versioned and backward compatible? Identify gaps, risks, and improvement opportunities.

**565** Build tool mock for testing for a coding agent with file-system, shell, and search tools. Requirement: tool calls rate-limited to 10 per minute. No hand-waving.

**566** Your organization acquired a subsidiary running a multi-agent system where agents share a tool catalog. Their tool timeout enforcement implementation satisfies tool descriptions under 200 tokens each but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**567** Walk through the implementation of tool call tracing for a multi-agent system where agents share a tool catalog in four phases: design, prototype, harden, deploy. At each phase, identify the primary risk. The final system must satisfy tool calls rate-limited to 10 per minute.

**568** You are a security architect responsible for a customer service agent with CRM and ticketing tools. Leadership wants tool timeout enforcement implemented within the quarter. Produce a tool testing strategy with mocks and integration tests.

**569** Design tool description optimization for a document agent with OCR, extraction, and classification tools with the standard constraint that tool selection explainable for audit purposes. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**570** Someone on your team wants to skip tool idempotency entirely for a multi-agent system where agents share a tool catalog and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**571** An external audit of a customer service agent with CRM and ticketing tools flagged the tool result formatting layer as non-compliant with tool descriptions under 200 tokens each. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**572** An incident report for a document agent with OCR, extraction, and classification tools mentions a tool call leaking sensitive data in its output but skips tool error handling. Write the missing analysis: what role did tool error handling play, and what should change?

**573** Make or buy for tool idempotency in a multi-agent system where agents share a tool catalog? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**574** Migrate a coding agent with file-system, shell, and search tools from its current tool rate limiting approach to a new design. The migration must preserve argument validation before every tool call and achieve tool selection explainable for audit purposes. Minimize downtime.

**575** A multi-agent system where agents share a tool catalog currently handles traffic with human confirmation for destructive tools. Scale it to 10x. What breaks first in the tool capability advertisement layer? What is the migration plan?

**576** Your organization acquired a subsidiary running a document agent with OCR, extraction, and classification tools. Their tool discovery implementation satisfies tool results formatted for context efficiency but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**577** What would you measure to know that tool idempotency is healthy in a document agent with OCR, extraction, and classification tools? Define SLOs, alerting thresholds, and the debugging workflow when under 200 tokens per description changes the load profile.

**578** Conduct a risk assessment for deploying tool error handling in a document agent with OCR, extraction, and classification tools. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**579** Specify the tool composition patterns protocol for a document agent with OCR, extraction, and classification tools. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**580** Write an architecture decision record for choosing tool result formatting for a customer service agent with CRM and ticketing tools. Include context, decision, alternatives considered, and consequences. The key constraint is destructive tools require human confirmation.

PAGEBREAK

## 4.3 Multi-Agent Coordination Protocols

**581** You are building a team of 5 agents collaboratively writing a research report for the first time. How would you architect agent federation? Describe the ideal design and then the practical compromises.

**582** What happens when two agents producing contradictory results for the same task hits a federated agent system spanning multiple organizations? Map the cascade step by step. Which mitigations would you add to agent message passing to prevent each step?

**583** Stakeholders disagree on whether agent results aggregated within 30 seconds or time-to-market matters more for shared blackboard architecture in a multi-agent incident response system with role-based agents. Build the tradeoff analysis. What data would settle the debate?

**584** Review this design decision: the team chose agent topology design for a pipeline of 10 agents processing a complex document claiming it satisfies no agent has access to another agent internal state. Is the claim justified? What would you challenge in a design review?

**585** Context: leadership approved a budget to modernize agent role specialization across a swarm of agents collectively optimizing a supply chain. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is agent results aggregated within 30 seconds.

Write the architecture brief for agent role specialization. Include the current-state assessment, the target design, and the migration path.

**586** Why does two agents producing contradictory results for the same task occur in a federated agent system spanning multiple organizations? How would you detect it in production? What is the minimal fix that preserves hierarchical agent orchestration integrity?

**587** Break the rollout of result aggregation from multiple agents in a multi-agent system where a coordinator delegates to specialists into three ordered steps. For each step, describe what could go wrong (e.g., an agent deadlock waiting for another agent response) and how you would detect it.

**588** As a staff engineer, you inherited a swarm of agents collectively optimizing a supply chain with no agent federation strategy. Stakeholders need a plan by Friday. Deliver a coordinator failover design.

**589** Design agent federation for a multi-agent incident response system with role-based agents with the standard constraint that graceful degradation when one agent fails. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**590** An external audit of a multi-agent system where a coordinator delegates to specialists flagged the agent coordinator pattern layer as non-compliant with no agent has access to another agent internal state. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**591** Plan capacity for agent coordinator pattern in a multi-agent system where a coordinator delegates to specialists under 30 seconds total. Model the throughput per node, the overhead from redundancy, and the headroom needed for coordinator overhead under 10% of total compute. Present a sizing table.

**592** An incident report for a multi-agent debate system for adversarial analysis mentions an agent deadlock waiting for another agent response but skips agent task decomposition. Write the missing analysis: what role did agent task decomposition play, and what should change?

**593** Make or buy for shared blackboard architecture in a hierarchical agent system with manager and worker agents? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**594** Your team is migrating hierarchical agent orchestration for a hierarchical agent system with manager and worker agents. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining conflicts between agents resolved within 3 rounds?

**595** Context: your organization runs a collaborative coding system with architect, implementer, and tester agents. The platform serves production traffic under the constraint that agent communication latency under 200 milliseconds.

Last quarter, a message storm overwhelming the communication channel caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign agent federation with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**596** Define the interface contract for agent consensus mechanisms in a swarm of agents collectively optimizing a supply chain. What are the input guarantees, output promises, and error semantics? How does the contract handle a topology bottleneck at the coordinator?

**597** Design the observability stack for result aggregation from multiple agents in a hierarchical agent system with manager and worker agents. What are the golden signals? What dashboards would a new on-call engineer need?

**598** Enumerate the top five risks for result aggregation from multiple agents in a team of 5 agents collaboratively writing a research report. For each: likelihood, impact, and mitigation. Prioritize a cascading agent failure propagating through the system as one of the five.

**599** Write the wire protocol for agent competition and cooperation in a team of 5 agents collaboratively writing a research report. What are the message types? What happens on timeout? What is the idempotency contract?

**600** Your organization acquired a subsidiary running a hierarchical agent system with manager and worker agents. Their agent consensus mechanisms implementation satisfies agent results aggregated within 30 seconds but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**601** Design three chaos experiments targeting agent task decomposition in a multi-agent system where a coordinator delegates to specialists. One injects an agent deadlock waiting for another agent response, one injects latency, and one injects partial failure. What is the hypothesis for each?

**602** Model the capacity of agent consensus mechanisms in a multi-agent system where a coordinator delegates to specialists with coordinator failover. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**603** Build a test suite for agent message passing in a team of 5 agents collaboratively writing a research report. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**604** Create agent swarm patterns for a hierarchical agent system with manager and worker agents. The design must satisfy this constraint: no agent has access to another agent internal state.

**605** Situation: a team of 5 agents collaboratively writing a research report currently runs without agent competition and cooperation. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for agent competition and cooperation and a phased rollout plan. What does success look like at each phase?

**606** You need agent role specialization for a pipeline of 10 agents processing a complex document. Constraints: agent results aggregated within 30 seconds; agent communication latency under 200 milliseconds; graceful degradation when one agent fails. Design a solution that meets every constraint. Where do the constraints conflict?

**607** Weigh the merits of two different strategies for agent swarm patterns. Which would you deploy for a team of 5 agents collaboratively writing a research report, and what would change your mind?

**608** A federated agent system spanning multiple organizations is exhibiting a cascading agent failure propagating through the system. Diagnose the issue. What telemetry would you add to catch it earlier next time?

PAGEBREAK

## 4.4 Human-in-the-Loop System Design

**609** Auditors asked whether a document processing pipeline with human review for edge cases satisfies review checkpoint design requirements. Check each: human review within 4 hours of escalation, no more than 20 items per reviewer per hour, escalation rate under 5% of total decisions. Document gaps and remediation steps.

**610** You are building a content moderation system with human review for borderline cases for the first time. How would you architect human-AI collaboration patterns? Describe the ideal design and then the practical compromises.

**611** If a confidence threshold too high causing excessive escalations occurred in a legal document analyzer with human verification for contracts, how would the human override patterns layer respond? What are the failure modes of the failure handling itself?

**612** Stakeholders disagree on whether escalation rate under 5% of total decisions or time-to-market matters more for escalation triggers in a content moderation system with human review for borderline cases. Build the tradeoff analysis. What data would settle the debate?

**613** Background: the team managing an autonomous agent that must escalate uncertain decisions to a human has been operating without a formal confidence calibration for delegation strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Design the confidence calibration for delegation implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**614** Specify approval evidence logging in a legal document analyzer with human verification for contracts. Constraint: escalation triggered by confidence below 80%. Output: architecture with failure handling.

**615** What would cause human feedback incorporation to fail in a customer service agent escalating complex cases to human agents? Describe three failure modes. For each, propose a mitigation.

**616** Plan the migration to ambiguity detection for a document processing pipeline with human review for edge cases in stages. What is the riskiest step? How do you verify correctness at each stage given approval queue managed to prevent reviewer overload?

**617** You are a security architect responsible for a compliance system with human review for policy exceptions. Leadership wants human override patterns implemented within the quarter. Produce an approval evidence logging design.

**618** Situation: a coding agent requiring human review before committing changes currently runs without confidence calibration for delegation. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the confidence calibration for delegation implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**619** A vendor recommended a safety interlock design approach for a customer service agent escalating complex cases to human agents that ignores an escalation trigger that never fires for critical cases. Critique the vendor proposal. What are the hidden costs?

**620** Plan capacity for human feedback incorporation in an autonomous agent that must escalate uncertain decisions to a human with audit trail. Model the throughput per node, the overhead from redundancy, and the headroom needed for human override logged with rationale. Present a sizing table.

**621** Draft a postmortem for an escalation trigger that never fires for critical cases in a document processing pipeline with human review for edge cases. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover human veto authority in detail.

**622** Should you build review prioritization in-house or use an existing solution for a coding agent requiring human review before committing changes? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with escalation rate under 5% of total decisions.

**623** Context: your organization runs a content moderation system with human review for borderline cases. The platform serves production traffic under the constraint that human override logged with rationale.

Last quarter, an escalation storm overwhelming the human review queue caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign human override patterns with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**624** Model the scaling behavior of human-AI collaboration patterns in a financial agent requiring human approval for transactions over $10K from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**625** Design the API boundary between confidence-based delegation and its consumers in a coding agent requiring human review before committing changes. Specify versioning, deprecation, and backward compatibility. What happens when a progressive autonomy model granting too much too fast occurs?

**626** Instrument review fatigue mitigation in a document processing pipeline with human review for edge cases for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs at 80% confidence threshold.

**627** Conduct a risk assessment for deploying human-AI collaboration patterns in a customer service agent escalating complex cases to human agents. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**628** Context: your organization runs an autonomous agent that must escalate uncertain decisions to a human. The platform serves production traffic under the constraint that escalation rate under 5% of total decisions.

Last quarter, an approval latency exceeding the 4-hour SLA caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign review checkpoint design with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**629** Draft an ADR proposing escalation triggers for a coding agent requiring human review before committing changes. What are the alternatives? What is the decision? What are the measurable consequences?

**630** Plan a game day for a document processing pipeline with human review for edge cases focusing on batch approval interfaces. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**631** Create a sizing model for progressive autonomy in a legal document analyzer with human verification for contracts at 80% confidence threshold. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

**632** How would you measure the quality of human feedback incorporation in a financial agent requiring human approval for transactions over $10K? Define the metrics, the baselines, and the regression detection strategy.

**633** Your organization acquired a subsidiary running a legal document analyzer with human verification for contracts. Their exception handling workflow implementation satisfies no more than 20 items per reviewer per hour but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**634** A platform team deployed a data pipeline with human validation for anomalous records. Last month, a human override bypassing the audit trail. What would you change about the confidence calibration for delegation implementation? Propose a migration plan.

**635** You need ambiguity detection for a coding agent requiring human review before committing changes. Constraints: no autonomous action for high-risk decisions; escalation triggered by confidence below 80%; no more than 20 items per reviewer per hour. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**636** Contrast two competing approaches to human override patterns for an autonomous agent that must escalate uncertain decisions to a human. When does each break down? Recommend one.

PAGEBREAK

## 4.5 State Management and Persistence

**637** Make or buy for agent resume from checkpoint in a coding agent resuming interrupted work sessions? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**638** Your team is migrating checkpoint and restore for a document processing agent handling 1000-page documents. Design a phased migration with verification at each stage. What is the riskiest phase, and how do you mitigate it while maintaining checkpoint every 10 tool calls?

**639** A document processing agent handling 1000-page documents currently handles traffic under 1MB per session. Scale it to 10x. What breaks first in the cross-session memory layer? What is the migration plan?

**640** Define the interface contract for agent memory tiers in a coding agent resuming interrupted work sessions. What are the input guarantees, output promises, and error semantics? How does the contract handle a cross-tenant state leak from shared storage?

**641** Context: your organization runs a document processing agent handling 1000-page documents. The platform serves production traffic under the constraint that no cross-tenant state leakage.

Last quarter, a state store outage bricking all active sessions caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new state migration between agent versions design that makes no cross-tenant state leakage a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**642** List the failure modes of semantic memory storage in a document processing agent handling 1000-page documents. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**643** Specify the cross-session memory protocol for a customer service agent with 30-day conversation history. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**644** Create an ADR for the adoption of state consistency guarantees in a collaborative agent with shared workspace state. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**645** Design three chaos experiments targeting cross-session memory in a personal assistant agent with persistent user preferences. One injects a context window overflow from unpruned history, one injects latency, and one injects partial failure. What is the hypothesis for each?

**646** Situation: a collaborative agent with shared workspace state currently runs without episodic memory. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for episodic memory and a phased rollout plan. What does success look like at each phase?

**647** Build a test suite for long-term memory design in a personal assistant agent with persistent user preferences. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**648** Create conversation state persistence for a coding agent resuming interrupted work sessions.

**649** Production traffic hit a coding agent resuming interrupted work sessions and an agent losing state during a server restart occurred. The team needs a fix. Redesign the state compression layer to prevent a recurrence.

**650** You need conversation replay for a document processing agent handling 1000-page documents. Constraints: state restoration under 2 seconds; state size under 1MB per session; no cross-tenant state leakage. Design a solution that meets every constraint. Where do the constraints conflict?

**651** Background: the team managing a multi-agent system with shared state coordination has been operating without a formal conversation state persistence strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Write the architecture brief for conversation state persistence. Include the current-state assessment, the target design, and the migration path.

**652** Monitoring detected a checkpoint frequency causing performance degradation in a customer service agent with 30-day conversation history. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**653** For a workflow agent with 50-step state machines using conversation state persistence, verify the following: (1) conversation history retained for 30 days, (2) graceful degradation when state store is unavailable, (3) state size under 1MB per session, (4) state schema backward compatible across agent versions. Which items are currently met, and which need remediation?

**654** You are building a multi-tenant agent platform with per-tenant state isolation for the first time. How would you architect checkpoint and restore? Describe the ideal design and then the practical compromises.

**655** If a context window overflow from unpruned history occurred in a coding agent resuming interrupted work sessions, how would the conversation state persistence layer respond? What are the failure modes of the failure handling itself?

**656** Context: your organization runs a collaborative agent with shared workspace state. The platform serves production traffic under the constraint that conversation history retained for 30 days.

Last quarter, an agent losing state during a server restart caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign checkpoint frequency with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**657** Review this design decision: the team chose state consistency guarantees for a customer service agent with 30-day conversation history claiming it satisfies state restoration under 2 seconds. Is the claim justified? What would you challenge in a design review?

**658** Build episodic memory for a coding agent resuming interrupted work sessions. Requirement: checkpoint every 10 tool calls. No hand-waving.

**659** Why does a checkpoint frequency causing performance degradation occur in a multi-tenant agent platform with per-tenant state isolation? How would you detect it in production? What is the minimal fix that preserves conversation replay integrity?

**660** Break the rollout of agent state schema evolution in a coding agent resuming interrupted work sessions into three ordered steps. For each step, describe what could go wrong (e.g., a checkpoint frequency causing performance degradation) and how you would detect it.

**661** Background: the team managing a multi-tenant agent platform with per-tenant state isolation has been operating without a formal working memory management strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Design the working memory management implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**662** Design working memory management for a personal assistant agent with persistent user preferences with the standard constraint that graceful degradation when state store is unavailable. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**663** A vendor recommended a stateless versus stateful agent design approach for a workflow agent with 50-step state machines that ignores an agent losing state during a server restart. Critique the vendor proposal. What are the hidden costs?

**664** You are capacity-planning checkpoint frequency for a document processing agent handling 1000-page documents with 10-call checkpoints. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

PAGEBREAK

## 4.6 Agent Evaluation and Debugging

**665** You are a security architect responsible for an agent with intermittent hallucination in tool arguments. Leadership wants tool call validation implemented within the quarter. Produce a debugging procedure for agent failures.

**666** Design tool call validation for a production agent whose behavior changed after a model update with the standard constraint that hallucination rate below 2% for factual claims. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**667** A team member proposed implementing agent behavior regression testing in a production agent with a 15% task failure rate by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a trace missing critical decision points?

**668** You are capacity-planning tool call validation for an agent with intermittent hallucination in tool arguments with 2% hallucination ceiling. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**669** Context: leadership approved a budget to modernize agent observability across a multi-step agent producing inconsistent results across runs. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no regression introduced by prompt or model changes.

Propose a target architecture for agent observability and a phased rollout plan. What does success look like at each phase?

**670** Leadership wants to know whether to build or buy agent observability for a production agent with a 15% task failure rate. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**671** Plan the migration of agent observability in a multi-step agent producing inconsistent results across runs from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**672** You run a test suite for validating agent behavior across 100 tasks under 10 minutes. The board just approved a 20x growth plan. Audit the failure mode cataloging implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**673** Define the interface contract for agent evaluation frameworks in a debugging tool for tracing agent decision chains. What are the input guarantees, output promises, and error semantics? How does the contract handle a tool call hallucination producing invalid arguments?

**674** Context: your organization runs an agent with intermittent hallucination in tool arguments. The platform serves production traffic under the constraint that evaluation covers at least 100 task scenarios.

Last quarter, a model update causing a 20% drop in task success caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new agent debugging tools design that makes evaluation covers at least 100 task scenarios a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**675** List the failure modes of execution trace logging in a regression testing pipeline for agent prompt changes. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**676** Design the interaction protocol for execution trace logging in a regression testing pipeline for agent prompt changes. Specify the happy path, the error paths, and the degraded-mode behavior.

**677** Draft an ADR proposing tool call inspection for an agent monitoring system tracking success metrics. What are the alternatives? What is the decision? What are the measurable consequences?

**678** Design a chaos experiment for agent A/B testing in a regression testing pipeline for agent prompt changes. Inject a trace missing critical decision points. What should survive? What is the expected degradation? How do you verify the blast radius?

**679** Context: your organization runs a multi-step agent producing inconsistent results across runs. The platform serves production traffic under the constraint that success rate above 90% for production agents.

Last quarter, an agent failing silently without error logging caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign success rate metrics with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**680** How would you measure the quality of agent A/B testing in a multi-agent system with undiagnosed coordination failures? Define the metrics, the baselines, and the regression detection strategy.

**681** Architect agent output verification for an evaluation harness for agent task suites. The design must satisfy this constraint: hallucination rate below 2% for factual claims.

**682** A platform team deployed a debugging tool for tracing agent decision chains. Last month, a regression introduced by a prompt change. Diagnose the root cause and propose a concrete fix.

**683** You need agent observability for a test suite for validating agent behavior across 100 tasks. Constraints: evaluation suite runs in under 10 minutes; evaluation covers at least 100 task scenarios; no regression introduced by prompt or model changes. Rank the constraints by rigidity. Which one would you relax first, and what breaks if you do?

**684** Context: leadership approved a budget to modernize agent output verification across an agent monitoring system tracking success metrics. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is success rate above 90% for production agents.

Write the architecture brief for agent output verification. Include the current-state assessment, the target design, and the migration path.

**685** Monitoring detected an agent producing correct output for wrong reasons in an agent monitoring system tracking success metrics. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**686** For a production agent with a 15% task failure rate using agent smoke testing, verify the following: (1) evaluation suite runs in under 10 minutes, (2) trace data retained for 30 days, (3) success rate above 90% for production agents, (4) hallucination rate below 2% for factual claims. Which items are currently met, and which need remediation?

**687** Design agent output verification for a regression testing pipeline for agent prompt changes from scratch. No existing constraints. What does the ideal implementation look like?

**688** Trace the blast radius of an evaluation suite not covering real-world edge cases in a debugging tool for tracing agent decision chains. What downstream effects would propagate? Propose resilience measures at each layer.

**689** Context: your organization runs an agent with intermittent hallucination in tool arguments. The platform serves production traffic under the constraint that trace data retained for 30 days.

Last quarter, a tool call hallucination producing invalid arguments caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new trace analysis design that makes trace data retained for 30 days a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**690** Review this design decision: the team chose tool call inspection for a debugging tool for tracing agent decision chains claiming it satisfies evaluation covers at least 100 task scenarios. Is the claim justified? What would you challenge in a design review?

**691** Architect agent A/B testing for an agent monitoring system tracking success metrics under no regression introduced by prompt or model changes. Include tradeoff analysis and rollback plan.

**692** Why does a model update causing a 20% drop in task success occur in a multi-step agent producing inconsistent results across runs? How would you detect it in production? What is the minimal fix that preserves agent observability integrity?

# Chapter 5: Performance, Cost Optimization, and Observability

## 5.1 Inference Performance Tuning

**693** Migrate a fine-tuned model with high traffic variance from its current speculative decoding approach to a new design. The migration must preserve no request queuing for more than 100ms and achieve batch size adaptive to load. Minimize downtime.

**694** Model the scaling behavior of GPU utilization maximization in a streaming inference system with token-by-token output from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**695** Define the interface contract for inference graph optimization in a fine-tuned model with high traffic variance. What are the input guarantees, output promises, and error semantics? How does the contract handle a request timeout from long context processing?

**696** Design the observability stack for prefill optimization in a vision model pipeline processing 500 images per second. What are the golden signals? What dashboards would a new on-call engineer need?

**697** Situation: a fine-tuned model with high traffic variance currently runs without tensor parallelism. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for tensor parallelism. Include the current-state assessment, the target design, and the migration path.

**698** Specify the tensor parallelism protocol for a batch inference pipeline processing 1M documents nightly. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**699** Write an architecture decision record for choosing speculative decoding for an embedding generation service for 100M documents. Include context, decision, alternatives considered, and consequences. The key constraint is no request queuing for more than 100ms.

**700** Design three chaos experiments targeting GPU memory management in a real-time inference API with 50ms p99 latency requirement. One injects a memory fragmentation degrading performance over time, one injects latency, and one injects partial failure. What is the hypothesis for each?

**701** Model the capacity of KV cache management in a real-time inference API with 50ms p99 latency requirement under 50ms p99. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**702** A team inherited a streaming inference system with token-by-token output with GPU memory management already in production but configured for a different scale class. The current settings assume cold start under 10 seconds, which no longer holds after a 5x traffic increase. Last month, a quantization causing accuracy regression revealed the mismatch.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**703** Create model loading optimization for a multi-model serving platform with dynamic routing. The design must satisfy this constraint: cold start under 10 seconds.

**704** An on-call engineer noticed a latency spike from KV cache eviction in a GPU cluster serving 20 different model variants. The root cause is unclear. Redesign the GPU utilization maximization layer to prevent a recurrence.

**705** You need attention optimization for a fine-tuned model with high traffic variance. Constraints: no request queuing for more than 100ms; throughput of 5000 tokens per second per GPU; p99 latency under 50 milliseconds. Design a solution that meets every constraint. Where do the constraints conflict?

**706** Contrast two competing approaches to tensor parallelism for a vision model pipeline processing 500 images per second. When does each break down? Recommend one.

**707** Context: leadership approved a budget to modernize decode throughput tuning across a streaming inference system with token-by-token output. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is throughput of 5000 tokens per second per GPU.

Design the decode throughput tuning implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**708** Auditors asked whether a batch inference pipeline processing 1M documents nightly satisfies kernel fusion requirements. Check each: p99 latency under 50 milliseconds, throughput of 5000 tokens per second per GPU, cold start under 10 seconds. Document gaps and remediation steps.

**709** Design attention optimization for a GPU cluster serving 20 different model variants from scratch. No existing constraints. What does the ideal implementation look like?

**710** If a memory fragmentation degrading performance over time occurred in a streaming inference system with token-by-token output, how would the speculative decoding layer respond? What are the failure modes of the failure handling itself?

**711** You must trade off between p99 latency under 50 milliseconds and operational simplicity for quantization strategies in a vision model pipeline processing 500 images per second. Analyze both extremes. Where is the inflection point?

**712** Background: the team managing a fine-tuned model with high traffic variance has been operating without a formal kernel fusion strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Propose a target architecture for kernel fusion and a phased rollout plan. What does success look like at each phase?

**713** Build request batching for a real-time inference API with 50ms p99 latency requirement. Requirement: no request queuing for more than 100ms. No hand-waving.

**714** Why does a memory fragmentation degrading performance over time occur in a GPU cluster serving 20 different model variants? How would you detect it in production? What is the minimal fix that preserves attention optimization integrity?

**715** Break the rollout of prefix caching in a vision model pipeline processing 500 images per second into three ordered steps. For each step, describe what could go wrong (e.g., a request timeout from long context processing) and how you would detect it.

**716** Your role: a principal architect for a vision model pipeline processing 500 images per second. The team lacks expertise in memory-mapped weights. Mentor them by producing a performance benchmark suite with enough detail that a mid-level engineer could execute it.

**717** A team inherited an LLM serving platform handling 1000 concurrent requests with dynamic batching strategies already in production but configured for a different scale class. The current settings assume cold start under 10 seconds, which no longer holds after a 5x traffic increase. Last month, a GPU OOM during peak traffic revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**718** A team member proposed implementing inference latency reduction in a multi-model serving platform with dynamic routing by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a request timeout from long context processing?

**719** Given a real-time inference API with 50ms p99 latency requirement operating at 5000 tokens per second, design the quantization strategies layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy cold start under 10 seconds.

**720** Last week, a request timeout from long context processing affected a batch inference pipeline processing 1M documents nightly. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how attention optimization contributed to or mitigated the incident.

PAGEBREAK

## 5.2 Cost Optimization Strategies

**721** An on-call engineer noticed a free tier abuse causing disproportionate cost in a platform spending $500K per month on LLM API calls. The root cause is unclear. Write a postmortem covering the timeline, root cause, and prevention measures.

**722** You need prompt compression for a multi-model platform routing between GPT-4 and Llama. Constraints: monthly cost under $100K; per-query cost under $0.01; model selection optimized for cost-quality tradeoff. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**723** Compare at least two architectural styles for token cost optimization in a RAG system with retrieval and generation costs. Give concrete failure scenarios for each.

**724** An agent platform with 20 tools and variable token usage is exhibiting a cost spike from an unexpected traffic surge. Trace the likely root causes. Propose a fix and a test to verify it.

**725** Context: leadership approved a budget to modernize budget enforcement across a RAG system with retrieval and generation costs. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no tenant exceeds their monthly quota.

Write the architecture brief for budget enforcement. Include the current-state assessment, the target design, and the migration path.

**726** You are building a multi-model platform routing between GPT-4 and Llama for the first time. How would you architect token budget allocation? Describe the ideal design and then the practical compromises.

**727** What happens when a token budget exhausted mid-month hits a code generation service with high token consumption? Map the cascade step by step. Which mitigations would you add to batch versus real-time cost tradeoff to prevent each step?

**728** Stakeholders disagree on whether no tenant exceeds their monthly quota or time-to-market matters more for model size selection in a startup with a $10K monthly AI budget. Build the tradeoff analysis. What data would settle the debate?

**729** A junior engineer proposed prompt compression for a code generation service with high token consumption. Audit the proposal for correctness, operational readiness, and no tenant exceeds their monthly quota. List findings by severity.

**730** Situation: a chatbot serving 1M conversations per month currently runs without inference cost modeling. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the inference cost modeling implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**731** Why does a cache miss rate causing 3x expected cost occur in a platform spending $500K per month on LLM API calls? How would you detect it in production? What is the minimal fix that preserves model distillation for cost reduction integrity?

**732** Break the rollout of API cost negotiation in an agent platform with 20 tools and variable token usage into three ordered steps. For each step, describe what could go wrong (e.g., a billing discrepancy from inaccurate cost attribution) and how you would detect it.

**733** As a principal architect, you inherited a RAG system with retrieval and generation costs with no model distillation for cost reduction strategy. Stakeholders need a plan by Friday. Deliver a token budget allocation plan per use case.

**734** Design token cost optimization for a multi-tenant AI service with per-tenant cost tracking with the standard constraint that model selection optimized for cost-quality tradeoff. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**735** A team inherited a multi-model platform routing between GPT-4 and Llama with prompt compression already in production but configured for a different scale class. The current settings assume per-query cost under $0.01, which no longer holds after a 5x traffic increase. Last month, a token budget exhausted mid-month revealed the mismatch.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**736** You are capacity-planning inference cost modeling for a RAG system with retrieval and generation costs at 1M conversations per month. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**737** Draft a postmortem for a cache miss rate causing 3x expected cost in a code generation service with high token consumption. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover usage-based pricing design in detail.

**738** Make or buy for spot instance usage in a document processing pipeline with 10M monthly requests? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**739** Plan the migration of cost attribution per tenant in a chatbot serving 1M conversations per month from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**740** Situation: a RAG system with retrieval and generation costs currently runs without multi-vendor cost arbitrage. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for multi-vendor cost arbitrage and a phased rollout plan. What does success look like at each phase?

**741** Define the interface contract for model routing by complexity in a document processing pipeline with 10M monthly requests. What are the input guarantees, output promises, and error semantics? How does the contract handle a token budget exhausted mid-month?

**742** What would you measure to know that free tier rate limiting is healthy in a code generation service with high token consumption? Define SLOs, alerting thresholds, and the debugging workflow when at $500K per month changes the load profile.

**743** Enumerate the top five risks for cost-per-query optimization in a startup with a $10K monthly AI budget. For each: likelihood, impact, and mitigation. Prioritize a prompt inflation increasing token count by 50% as one of the five.

**744** Specify the request deduplication protocol for a code generation service with high token consumption. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**745** Your organization acquired a subsidiary running a code generation service with high token consumption. Their cost attribution per tenant implementation satisfies budget alert at 80% utilization but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**746** Design a chaos experiment for multi-vendor cost arbitrage in a platform spending $500K per month on LLM API calls. Inject a prompt inflation increasing token count by 50%. What should survive? What is the expected degradation? How do you verify the blast radius?

**747** Model the capacity of usage-based pricing design in an agent platform with 20 tools and variable token usage with $10K budget. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**748** How would you measure the quality of inference cost modeling in a multi-model platform routing between GPT-4 and Llama? Define the metrics, the baselines, and the regression detection strategy.

PAGEBREAK

## 5.3 Monitoring and Observability Design

**749** Design metric taxonomy design for a multi-tenant AI service with per-tenant observability. The design must satisfy this constraint: traces sampled at 1% for high-traffic endpoints. Deliver a metric taxonomy for inference workloads.

**750** An on-call engineer noticed a latency regression undetected for 6 hours in an agent system with 15-step execution traces. The root cause is unclear. What would you change about the golden signal set for AI implementation? Propose a migration plan.

**751** You need log retention policy for a RAG pipeline with retrieval and generation stages. Constraints: observability overhead under 5% of system resources; p99 latency alert within 5 minutes of threshold breach; traces sampled at 1% for high-traffic endpoints. Which approach satisfies all three constraints, and what compromise does it require?

**752** Weigh the merits of two different strategies for error budget management. Which would you deploy for an AI platform with 50 microservices and 200 endpoints, and what would change your mind?

**753** Your organization acquired a subsidiary running a RAG pipeline with retrieval and generation stages. Their golden signal set for AI implementation satisfies p99 latency alert within 5 minutes of threshold breach but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**754** Before approving trace sampling strategy for a real-time inference API with p99 latency monitoring, confirm: metrics retained for 90 days; SLO of 99.95% availability; observability overhead under 5% of system resources. What evidence would you collect for each?

**755** A new greenfield project needs custom metric instrumentation for a multi-model inference platform with shared infrastructure. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**756** What happens when a model quality drift undetected until customer complaints hits a fine-tuning pipeline with training and evaluation stages? Map the cascade step by step. Which mitigations would you add to custom metric instrumentation to prevent each step?

**757** You must trade off between metric cardinality under 10K per metric and operational simplicity for metric cardinality management in a multi-model inference platform with shared infrastructure. Analyze both extremes. Where is the inflection point?

**758** Context: your organization runs a RAG pipeline with retrieval and generation stages. The platform serves production traffic under the constraint that logs retained for 30 days.

Last quarter, a metric cardinality explosion crashing the monitoring stack caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new error budget management design that makes logs retained for 30 days a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**759** error budget management for a fine-tuning pipeline with training and evaluation stages. Must satisfy: metrics retained for 90 days. Design it.

**760** What would cause observability stack architecture to fail in a batch inference pipeline with nightly monitoring? Describe three failure modes. For each, propose a mitigation.

**761** Plan the migration to log retention policy for a multi-tenant AI service with per-tenant observability in stages. What is the riskiest step? How do you verify correctness at each stage given logs retained for 30 days?

**762** You are a security architect responsible for a multi-tenant AI service with per-tenant observability. Leadership wants log retention policy implemented within the quarter. Produce an observability architecture with tracing and metrics.

**763** A team inherited a multi-tenant AI service with per-tenant observability with correlation across telemetry signals already in production but configured for a different scale class. The current settings assume metric cardinality under 10K per metric, which no longer holds after a 5x traffic increase. Last month, a trace sampling rate too low to catch rare failures revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**764** Someone on your team wants to skip latency percentile tracking entirely for a RAG pipeline with retrieval and generation stages and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**765** Given a fine-tuning pipeline with training and evaluation stages operating with 99.95% SLO, design the SLO definition for inference layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy traces sampled at 1% for high-traffic endpoints.

**766** Draft a postmortem for a metric cardinality explosion crashing the monitoring stack in a model serving system with 99.95% SLO. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover error budget management in detail.

**767** Make or buy for metric cardinality management in a model serving system with 99.95% SLO? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**768** Your organization acquired a subsidiary running a multi-model inference platform with shared infrastructure. Their SLO definition for inference implementation satisfies observability overhead under 5% of system resources but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**769** You run a RAG pipeline with retrieval and generation stages with 1% trace sampling. The board just approved a 20x growth plan. Audit the error budget management implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**770** Design the API boundary between log aggregation strategy and its consumers in an agent system with 15-step execution traces. Specify versioning, deprecation, and backward compatibility. What happens when a trace sampling rate too low to catch rare failures occurs?

**771** Instrument alert threshold tuning in a model serving system with 99.95% SLO for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs at 10M requests per day.

**772** Enumerate the top five risks for trace sampling strategy in a multi-model inference platform with shared infrastructure. For each: likelihood, impact, and mitigation. Prioritize a missing span breaking distributed trace correlation as one of the five.

**773** A team inherited an agent system with 15-step execution traces with dashboard design for AI systems already in production but configured for a different scale class. The current settings assume p99 latency alert within 5 minutes of threshold breach, which no longer holds after a 5x traffic increase. Last month, a metric cardinality explosion crashing the monitoring stack revealed the mismatch.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**774** Create an ADR for the adoption of dashboard design for AI systems in a batch inference pipeline with nightly monitoring. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**775** Design a chaos experiment for custom metric instrumentation in a multi-tenant AI service with per-tenant observability. Inject a missing span breaking distributed trace correlation. What should survive? What is the expected degradation? How do you verify the blast radius?

**776** Build a capacity model for model quality drift detection in an AI platform with 50 microservices and 200 endpoints. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

PAGEBREAK

## 5.4 Token Efficiency and Context Management

**777** Architect multi-turn context management for a RAG system retrieving 50 documents per query. The design must satisfy this constraint: no context overflow under any condition. Deliver a conversation history management design.

**778** A platform team deployed a conversation agent with 100-turn histories. Last month, a context deduplication removing needed duplicates. Diagnose the root cause and propose a concrete fix.

**779** You need prompt compression techniques for a multi-turn agent with escalating context costs. Constraints: no context overflow under any condition; context window of 128K tokens; context assembly under 500ms. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**780** Weigh the merits of two different strategies for semantic deduplication of context. Which would you deploy for a multi-turn agent with escalating context costs, and what would change your mind?

**781** Context: your organization runs a conversation agent with 100-turn histories. The platform serves production traffic under the constraint that retrieval results under 4K tokens.

Last quarter, a summarization losing key details from history caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign dynamic context assembly with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**782** Before approving conversation summarization for a document analysis agent processing 200-page documents, confirm: conversation history pruned to last 20 turns; relevant context recall above 85%; retrieval results under 4K tokens. What evidence would you collect for each?

**783** You are building a legal analysis agent with case law context for the first time. How would you architect token-efficient prompt formatting? Describe the ideal design and then the practical compromises.

**784** Trace the blast radius of a context truncation losing critical information in a research agent synthesizing multiple sources. What downstream effects would propagate? Propose resilience measures at each layer.

**785** You must trade off between token cost per request under 2000 tokens and operational simplicity for retrieval granularity tuning in a multi-turn agent with escalating context costs. Analyze both extremes. Where is the inflection point?

**786** Context: your organization runs a conversation agent with 100-turn histories. The platform serves production traffic under the constraint that relevant context recall above 85%.

Last quarter, a conversation history growing unbounded caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new context window overflow handling design that makes relevant context recall above 85% a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**787** prompt compression techniques for a document analysis agent processing 200-page documents. Must satisfy: context window of 128K tokens. Design it.

**788** Why does a retrieval returning irrelevant context wasting tokens occur in a coding agent with large codebase context? How would you detect it in production? What is the minimal fix that preserves context pruning algorithms integrity?

**789** Walk through the implementation of retrieval-augmented context selection for a document analysis agent processing 200-page documents in four phases: design, prototype, harden, deploy. At each phase, identify the primary risk. The final system must satisfy conversation history pruned to last 20 turns.

**790** As a reliability engineer, you inherited a legal analysis agent with case law context with no retrieval optimization for context strategy. Stakeholders need a plan by Friday. Deliver a retrieval optimization plan with recall targets.

**791** Context: your organization runs a conversation agent with 100-turn histories. The platform serves production traffic under the constraint that no context overflow under any condition.

Last quarter, a context truncation losing critical information caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign context window overflow handling with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**792** A team member proposed implementing prompt compression techniques in a customer service agent with conversation history by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a retrieval returning irrelevant context wasting tokens?

**793** Given a customer service agent with conversation history operating under 2000 tokens per request, design the context window overflow handling layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy no context overflow under any condition.

**794** An incident report for a research agent synthesizing multiple sources mentions a summarization losing key details from history but skips conversation summarization. Write the missing analysis: what role did conversation summarization play, and what should change?

**795** Make or buy for chunking strategy optimization in a legal analysis agent with case law context? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**796** Context: your organization runs a coding agent with large codebase context. The platform serves production traffic under the constraint that context window of 128K tokens.

Last quarter, a context deduplication removing needed duplicates caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new conversation summarization design that makes context window of 128K tokens a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**797** You run a customer service agent with conversation history under 500ms assembly. The board just approved a 20x growth plan. Audit the token-efficient prompt formatting implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**798** Define the interface contract for multi-turn context management in a coding agent with large codebase context. What are the input guarantees, output promises, and error semantics? How does the contract handle a token count miscalculation causing budget overrun?

**799** Instrument retrieval optimization for context in a document analysis agent processing 200-page documents for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs across 100 turns.

**800** List the failure modes of retrieval optimization for context in a customer service agent with conversation history. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**801** Context: your organization runs a research agent synthesizing multiple sources. The platform serves production traffic under the constraint that no context overflow under any condition.

Last quarter, a context deduplication removing needed duplicates caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign context relevance scoring with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**802** Create an ADR for the adoption of context window overflow handling in a conversation agent with 100-turn histories. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**803** Design three chaos experiments targeting multi-turn context management in a coding agent with large codebase context. One injects a context truncation losing critical information, one injects latency, and one injects partial failure. What is the hypothesis for each?

**804** Create a sizing model for context window overflow handling in a document analysis agent processing 200-page documents under 500ms assembly. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

PAGEBREAK

## 5.5 Caching and Latency Reduction

**805** Plan capacity for cache warming techniques in a code generation service with template caching with 50% hit rate. Model the throughput per node, the overhead from redundancy, and the headroom needed for no stale responses served for mutable data. Present a sizing table.

**806** Last week, a cache partition causing inconsistent results across regions affected a translation service with phrase-level caching. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how LRU versus LFU for AI workloads contributed to or mitigated the incident.

**807** Should you build cache hit rate optimization in-house or use an existing solution for a multi-region AI service with cross-region cache sync? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with cache warm within 5 minutes of deployment.

**808** Migrate a document processing pipeline with expensive inference steps from its current cache hit rate optimization approach to a new design. The migration must preserve cache hit rate above 50% and achieve cache warm within 5 minutes of deployment. Minimize downtime.

**809** Your organization acquired a subsidiary running a code generation service with template caching. Their cache warming techniques implementation satisfies cache hit rate above 50% but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**810** Specify the contract for cache key design in a translation service with phrase-level caching: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**811** Instrument cache replication across regions in a multi-model routing platform with response caching for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs with 50% hit rate.

**812** List the failure modes of cache warming techniques in a real-time inference API with 20ms latency budget. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**813** Write the wire protocol for cache consistency models in a search augmentation system with query result caching. What are the message types? What happens on timeout? What is the idempotency contract?

**814** Context: your organization runs a real-time inference API with 20ms latency budget. The platform serves production traffic under the constraint that per-tenant cache isolation enforced.

Last quarter, a cold cache causing first-request latency spikes caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new persistent versus ephemeral cache design that makes per-tenant cache isolation enforced a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**815** Design a chaos experiment for cold cache mitigation in a multi-tenant AI platform with per-tenant cache isolation. Inject a cache miss rate spike during traffic surge. What should survive? What is the expected degradation? How do you verify the blast radius?

**816** Create a sizing model for multi-tier caching in a real-time inference API with 20ms latency budget at 1M queries per day. What is the minimum viable deployment? What is the recommended production deployment? What is the cost difference?

**817** Design an evaluation harness for persistent versus ephemeral cache in a search augmentation system with query result caching. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**818** Construct cache warming techniques for a search augmentation system with query result caching. The design must satisfy this constraint: per-tenant cache isolation enforced.

**819** Situation: a real-time inference API with 20ms latency budget currently runs without LRU versus LFU for AI workloads. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the LRU versus LFU for AI workloads implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**820** You need semantic caching for a code generation service with template caching. Constraints: no stale responses served for mutable data; cache memory under 8GB per node; cache lookup under 5 milliseconds. Design a solution that meets every constraint. Where do the constraints conflict?

**821** Weigh the merits of two different strategies for cache partitioning for multi-tenant. Which would you deploy for a search augmentation system with query result caching, and what would change your mind?

**822** Users report that a translation service with phrase-level caching is experiencing a cache key collision serving wrong tenant responses. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**823** For a multi-region AI service with cross-region cache sync using cache partitioning for multi-tenant, verify the following: (1) no stale responses served for mutable data, (2) per-tenant cache isolation enforced, (3) cache memory under 8GB per node, (4) cache warm within 5 minutes of deployment. Which items are currently met, and which need remediation?

**824** Background: the team managing a multi-model routing platform with response caching has been operating without a formal prefix caching for inference strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Propose a target architecture for prefix caching for inference and a phased rollout plan. What does success look like at each phase?

**825** Trace the blast radius of a cache partition causing inconsistent results across regions in a multi-tenant AI platform with per-tenant cache isolation. What downstream effects would propagate? Propose resilience measures at each layer.

**826** Stakeholders disagree on whether per-tenant cache isolation enforced or time-to-market matters more for cold cache mitigation in a multi-region AI service with cross-region cache sync. Build the tradeoff analysis. What data would settle the debate?

**827** A team proposed using persistent versus ephemeral cache for a search augmentation system with query result caching. Review the approach: does it satisfy cache hit rate above 50%? Identify gaps, risks, and improvement opportunities.

**828** Specify prefix caching for inference in a translation service with phrase-level caching. Constraint: cache hit rate above 50%. Output: architecture with failure handling.

**829** Your organization acquired a subsidiary running a search augmentation system with query result caching. Their prefix caching for inference implementation satisfies cache warm within 5 minutes of deployment but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**830** Plan the migration to ttl-based cache expiry for a multi-model routing platform with response caching in stages. What is the riskiest step? How do you verify correctness at each stage given no stale responses served for mutable data?

**831** As a security architect, you inherited a multi-region AI service with cross-region cache sync with no cache invalidation strategies strategy. Stakeholders need a plan by Friday. Deliver a cache key specification with collision prevention.

**832** Design eviction policy tuning for a search augmentation system with query result caching with the standard constraint that cache hit rate above 50%. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

PAGEBREAK

## 5.6 Telemetry and Alerting Systems

**833** You run a multi-region AI service with cross-region alert correlation with 500 alert rules. The board just approved a 20x growth plan. Audit the alerting for model quality implementation: what scales linearly, what scales poorly, and what needs a rewrite?

**834** Specify the contract for alerting for model quality in a multi-region AI service with cross-region alert correlation: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**835** Design the observability stack for alert history analysis in an AI platform with 500 alert rules causing alert fatigue. What are the golden signals? What dashboards would a new on-call engineer need?

**836** List the failure modes of threshold tuning methodology in a production LLM service with 99.95% SLO and 20-person on-call. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**837** Context: your organization runs a RAG pipeline with retrieval and generation alerting. The platform serves production traffic under the constraint that no alert for known maintenance windows.

Last quarter, a model quality drift undetected by existing alerts caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new alert correlation and deduplication design that makes no alert for known maintenance windows a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**838** Draft an ADR proposing pageless alerting for non-critical issues for an agent system with multi-step execution monitoring. What are the alternatives? What is the decision? What are the measurable consequences?

**839** Design three chaos experiments targeting multi-signal alerting in a multi-model inference platform with per-model SLOs. One injects an alert with no runbook causing delayed resolution, one injects latency, and one injects partial failure. What is the hypothesis for each?

**840** Build a capacity model for on-call rotation design in a model quality monitoring system with drift alerts. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**841** Design an evaluation harness for alert routing and escalation in a cost monitoring system with budget breach alerts. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**842** An external audit of a batch inference pipeline with nightly completion alerts flagged the alert history analysis layer as non-compliant with alert deduplication within 5-minute windows. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**843** An on-call engineer noticed a cross-region alert correlation missing a regional outage in a batch inference pipeline with nightly completion alerts. The root cause is unclear. Redesign the on-call rotation design layer to prevent a recurrence.

**844** You need alert severity classification for a RAG pipeline with retrieval and generation alerting. Constraints: alert-to-resolution time under 15 minutes for critical; alert deduplication within 5-minute windows; no more than 5 actionable alerts per on-call shift. Design a solution that meets every constraint. Where do the constraints conflict?

**845** Compare at least two architectural styles for threshold tuning methodology in a multi-region AI service with cross-region alert correlation. Give concrete failure scenarios for each.

**846** Monitoring detected an alert rule referencing a deprecated metric in a batch inference pipeline with nightly completion alerts. Diagnose the issue. What telemetry would you add to catch it earlier next time?

**847** A team inherited a multi-model inference platform with per-model SLOs with runbook automation already in production but configured for a different scale class. The current settings assume every alert has a linked runbook, which no longer holds after a 5x traffic increase. Last month, a cross-region alert correlation missing a regional outage revealed the mismatch.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**848** Design alert routing and escalation for an agent system with multi-step execution monitoring from scratch. No existing constraints. What does the ideal implementation look like?

**849** What happens when an alert with no runbook causing delayed resolution hits a RAG pipeline with retrieval and generation alerting? Map the cascade step by step. Which mitigations would you add to alert silencing during maintenance to prevent each step?

**850** Stakeholders disagree on whether alert severity reviewable and adjustable or time-to-market matters more for proactive alerting from trend signals in a multi-region AI service with cross-region alert correlation. Build the tradeoff analysis. What data would settle the debate?

**851** Review this design decision: the team chose alert history analysis for a multi-model inference platform with per-model SLOs claiming it satisfies alert-to-resolution time under 15 minutes for critical. Is the claim justified? What would you challenge in a design review?

**852** Context: your organization runs an AI platform with 500 alert rules causing alert fatigue. The platform serves production traffic under the constraint that alert deduplication within 5-minute windows.

Last quarter, a budget breach alerting arriving 12 hours late caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new burn rate alerting design that makes alert deduplication within 5-minute windows a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**853** Why does a cross-region alert correlation missing a regional outage occur in an AI platform with 500 alert rules causing alert fatigue? How would you detect it in production? What is the minimal fix that preserves pageless alerting for non-critical issues integrity?

**854** Break the rollout of alert silencing during maintenance in an AI platform with 500 alert rules causing alert fatigue into three ordered steps. For each step, describe what could go wrong (e.g., an alert rule referencing a deprecated metric) and how you would detect it.

**855** Your role: a security architect for a batch inference pipeline with nightly completion alerts. The team lacks expertise in alert correlation and deduplication. Mentor them by producing an alerting strategy with severity tiers and routing with enough detail that a mid-level engineer could execute it.

**856** Design incident detection from metrics for a batch inference pipeline with nightly completion alerts with the standard constraint that SLO burn rate alerting with 1-hour and 6-hour windows. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**857** Context: your organization runs a batch inference pipeline with nightly completion alerts. The platform serves production traffic under the constraint that alert severity reviewable and adjustable.

Last quarter, a critical incident missed by the alerting system caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new alerting for model quality design that makes alert severity reviewable and adjustable a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**858** Plan capacity for alert silencing during maintenance in a multi-tenant AI platform with per-tenant alerting with 99.95% SLO. Model the throughput per node, the overhead from redundancy, and the headroom needed for no more than 5 actionable alerts per on-call shift. Present a sizing table.

**859** Draft a postmortem for an alert rule referencing a deprecated metric in an agent system with multi-step execution monitoring. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover alert rule design in detail.

**860** Leadership wants to know whether to build or buy burn rate alerting for a multi-region AI service with cross-region alert correlation. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

# Chapter 6: Reliability, Failure Modes, and Scaling

## 6.1 Failure Analysis and Resilience Patterns

**861** You are building a notification system with multi-channel delivery for the first time. How would you architect retry with exponential backoff? Describe the ideal design and then the practical compromises.

**862** If a health check passing while the service is degraded occurred in a microservice platform with 200 services and shared dependencies, how would the timeout design layer respond? What are the failure modes of the failure handling itself?

**863** You must trade off between no more than 3 retry attempts with exponential backoff and operational simplicity for retry with exponential backoff in a search system with retrieval and ranking failure modes. Analyze both extremes. Where is the inflection point?

**864** A team proposed using circuit breaker design for a real-time inference API depending on 5 downstream services. Review the approach: does it satisfy circuit breaker opens after 5 consecutive failures? Identify gaps, risks, and improvement opportunities.

**865** Context: your organization runs a notification system with multi-channel delivery. The platform serves production traffic under the constraint that circuit breaker opens after 5 consecutive failures.

Last quarter, a health check passing while the service is degraded caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new health check design approach that makes circuit breaker opens after 5 consecutive failures a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**866** What would cause timeout budget allocation to fail in a search system with retrieval and ranking failure modes? Describe three failure modes. For each, propose a mitigation.

**867** Walk through the implementation of rate limiting as resilience for a multi-tenant AI platform with noisy-neighbor problems in four phases: design, prototype, harden, deploy. At each phase, identify the primary risk. The final system must satisfy circuit breaker opens after 5 consecutive failures.

**868** You are a principal architect responsible for a notification system with multi-channel delivery. Leadership wants circuit breaker design implemented within the quarter. Produce a graceful degradation design with fallback tiers.

**869** Design failure mode analysis for an agent system with tool-use dependencies on external services with the standard constraint that no more than 3 retry attempts with exponential backoff. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**870** Context: your organization runs a microservice platform with 200 services and shared dependencies. The platform serves production traffic under the constraint that no more than 3 retry attempts with exponential backoff.

Last quarter, a downstream service outage cascading through 20 services caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign readiness versus liveness probes with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**871** Plan capacity for bulkhead isolation in a real-time inference API depending on 5 downstream services across 200 services. Model the throughput per node, the overhead from redundancy, and the headroom needed for timeout of 2 seconds for all external calls. Present a sizing table.

**872** Draft a postmortem for a health check passing while the service is degraded in a streaming inference pipeline with 10 processing stages. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover chaos engineering for resilience in detail.

**873** Make or buy for load shedding in a search system with retrieval and ranking failure modes? Build the decision matrix. What is the break-even point in engineer-months? What is the risk of each path?

**874** Migrate a microservice platform with 200 services and shared dependencies from its current circuit breaker design approach to a new design. The migration must preserve no more than 3 retry attempts with exponential backoff and achieve bulkhead pool size of 10 per dependency. Minimize downtime.

**875** Situation: a notification system with multi-channel delivery currently runs without timeout budget allocation. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Write the architecture brief for timeout budget allocation. Include the current-state assessment, the target design, and the migration path.

**876** Specify the contract for readiness versus liveness probes in a multi-region AI platform with cross-region dependencies: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**877** Design the observability stack for cascading failure prevention in a search system with retrieval and ranking failure modes. What are the golden signals? What dashboards would a new on-call engineer need?

**878** Conduct a risk assessment for deploying failure mode analysis in a notification system with multi-channel delivery. What is the worst-case scenario? What is the most likely scenario? How do they differ?

**879** Design the interaction protocol for partial failure handling in a multi-region AI platform with cross-region dependencies. Specify the happy path, the error paths, and the degraded-mode behavior.

**880** Background: the team managing an agent system with tool-use dependencies on external services has been operating without a formal retry with exponential backoff strategy. Operational toil is rising, and the on-call rotation is stretched thin.

Write the architecture brief for retry with exponential backoff. Include the current-state assessment, the target design, and the migration path.

**881** Plan a game day for a multi-tenant AI platform with noisy-neighbor problems focusing on health check design. What faults would you inject? What are the success criteria? What did you learn from the last game day?

**882** Model the capacity of dependency isolation in a search system with retrieval and ranking failure modes with 2-second timeout. Where are the bottlenecks? At what load does linear scaling break? What is the cost per unit of throughput?

**883** Build a test suite for readiness versus liveness probes in a data pipeline with 50 microservices and 20 external APIs. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**884** Implement cascading failure prevention for a payment processing system with external banking APIs.

**885** An external audit of a data pipeline with 50 microservices and 20 external APIs flagged the failure mode analysis layer as non-compliant with circuit breaker opens after 5 consecutive failures. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**886** You need bulkhead isolation for a streaming inference pipeline with 10 processing stages. Constraints: degraded mode serving cached results when the model is unavailable; no cascading failure under any single dependency outage; bulkhead pool size of 10 per dependency. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**887** Contrast two competing approaches to fail-fast versus fail-safe for a multi-region AI platform with cross-region dependencies. When does each break down? Recommend one.

**888** Monitoring detected a timeout misconfiguration causing thread pool exhaustion in a multi-region AI platform with cross-region dependencies. Diagnose the issue. What telemetry would you add to catch it earlier next time?

PAGEBREAK

## 6.2 Scaling Strategies for AI Workloads

**889** Build a test suite for autoscaling signal selection in a multi-region AI service with cross-region failover. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**890** Build scaling curve modeling for an LLM inference platform scaling from 10 to 500 replicas. Deliver a GPU scheduling algorithm with packing rules.

**891** A platform team deployed a multi-model serving system with 50 model variants. Last month, a cold start exceeding 60 seconds during traffic surge. What would you change about the priority-based resource allocation implementation? Propose a migration plan.

**892** You need scale-up versus scale-out tradeoffs for a coding agent platform with variable concurrency. Constraints: autoscaling based on queue depth and GPU utilization; scale-to-zero after 5 minutes of idle; scale-up within 60 seconds of load increase. Design a solution that meets every constraint. Where do the constraints conflict?

**893** Context: your organization runs a vision model pipeline scaling with image batch size. The platform serves production traffic under the constraint that scale-to-zero after 5 minutes of idle.

Last quarter, a scaling curve not matching actual traffic patterns caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new scale-to-zero for cost efficiency design that makes scale-to-zero after 5 minutes of idle a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**894** The on-call dashboard shows a load balancer distributing traffic to cold replicas in an embedding service scaling to 100M documents. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**895** For a coding agent platform with variable concurrency using capacity headroom management, verify the following: (1) scale-up within 60 seconds of load increase, (2) scale-to-zero after 5 minutes of idle, (3) multi-model packing on shared GPUs, (4) GPU utilization above 70% during peak. Which items are currently met, and which need remediation?

**896** Design horizontal scaling for AI workloads for a multi-model serving system with 50 model variants from scratch. No existing constraints. What does the ideal implementation look like?

**897** If a GPU fragmentation preventing model placement occurred in an embedding service scaling to 100M documents, how would the priority-based resource allocation layer respond? What are the failure modes of the failure handling itself?

**898** Context: leadership approved a budget to modernize capacity headroom management across a multi-region AI service with cross-region failover. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is scale-up within 60 seconds of load increase.

Design the capacity headroom management implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**899** A team proposed using cold start mitigation for a real-time inference API with 100x traffic variance. Review the approach: does it satisfy no cold start exceeding 10 seconds? Identify gaps, risks, and improvement opportunities.

**900** batch-aware scaling for an LLM inference platform scaling from 10 to 500 replicas. Must satisfy: scale-to-zero after 5 minutes of idle. Design it.

**901** Why does a cold start exceeding 60 seconds during traffic surge occur in a coding agent platform with variable concurrency? How would you detect it in production? What is the minimal fix that preserves cold start mitigation integrity?

**902** Plan the migration to multi-model packing on shared GPUs for a vision model pipeline scaling with image batch size in stages. What is the riskiest step? How do you verify correctness at each stage given autoscaling based on queue depth and GPU utilization?

**903** Context: your organization runs a GPU cluster with 100 GPUs serving 20 model types. The platform serves production traffic under the constraint that multi-model packing on shared GPUs.

Last quarter, a scale-to-zero causing request drops during warmup caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign batch-aware scaling with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**904** Design queue-based autoscaling for an LLM inference platform scaling from 10 to 500 replicas with the standard constraint that multi-model packing on shared GPUs. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**905** A vendor recommended a queue-based autoscaling approach for a multi-model serving system with 50 model variants that ignores a scale-to-zero causing request drops during warmup. Critique the vendor proposal. What are the hidden costs?

**906** Plan capacity for multi-region load distribution in an embedding service scaling to 100M documents at 70% GPU utilization. Model the throughput per node, the overhead from redundancy, and the headroom needed for scale-up within 60 seconds of load increase. Present a sizing table.

**907** Draft a postmortem for a load balancer distributing traffic to cold replicas in a multi-region AI service with cross-region failover. The executive summary should be understandable by a non-technical stakeholder. The technical section should cover queue-based autoscaling in detail.

**908** Situation: a multi-region AI service with cross-region failover currently runs without GPU fragmentation management. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Propose a target architecture for GPU fragmentation management and a phased rollout plan. What does success look like at each phase?

**909** Plan the migration of scale-to-zero for cost efficiency in a coding agent platform with variable concurrency from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**910** A multi-tenant inference platform with per-tenant scaling currently handles traffic at 70% GPU utilization. Scale it to 10x. What breaks first in the horizontal scaling for AI workloads layer? What is the migration plan?

**911** Specify the contract for traffic-aware model placement in an embedding service scaling to 100M documents: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**912** Instrument scale-to-zero for cost efficiency in a multi-model serving system with 50 model variants for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs under 60-second scale-up.

**913** Context: leadership approved a budget to modernize capacity headroom management across a vision model pipeline scaling with image batch size. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is autoscaling based on queue depth and GPU utilization.

Write the architecture brief for capacity headroom management. Include the current-state assessment, the target design, and the migration path.

**914** Write the wire protocol for scaling curve modeling in a vision model pipeline scaling with image batch size. What are the message types? What happens on timeout? What is the idempotency contract?

**915** Draft an ADR proposing priority-based resource allocation for a vision model pipeline scaling with image batch size. What are the alternatives? What is the decision? What are the measurable consequences?

**916** Design three chaos experiments targeting batch-aware scaling in a real-time inference API with 100x traffic variance. One injects a scaling curve not matching actual traffic patterns, one injects latency, and one injects partial failure. What is the hypothesis for each?

PAGEBREAK

## 6.3 Error Handling and Recovery Procedures

**917** Walk through the implementation of compensating transaction design for a real-time inference API with error budget management in four phases: design, prototype, harden, deploy. At each phase, identify the primary risk. The final system must satisfy fail-closed for security-sensitive operations.

**918** You are a reliability engineer responsible for a multi-tenant platform with per-tenant error isolation. Leadership wants graceful error responses implemented within the quarter. Produce a fail-open versus fail-closed decision matrix.

**919** Design error classification for AI systems for a data pipeline with 50 stages and partial failure tolerance with the standard constraint that no silent error swallowing. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**920** A vendor recommended a graceful error responses approach for a real-time inference API with error budget management that ignores an error response leaking internal system details. Critique the vendor proposal. What are the hidden costs?

**921** Your organization acquired a subsidiary running a multi-step agent with 10 tool dependencies. Their idempotent error recovery implementation satisfies fail-closed for security-sensitive operations but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**922** Last week, an idempotency violation causing duplicate charges affected a data pipeline with 50 stages and partial failure tolerance. Write a blameless postmortem covering the timeline, root cause, contributing factors, and action items. Include a section on how error alerting thresholds contributed to or mitigated the incident.

**923** Leadership wants to know whether to build or buy idempotent error recovery for a workflow engine with 20-step transactions and compensation. Prepare the recommendation with a cost model, a risk analysis, and a fallback plan if the chosen path fails.

**924** Plan the migration of partial failure recovery in a data pipeline with 50 stages and partial failure tolerance from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**925** A workflow engine with 20-step transactions and compensation currently handles traffic with 3 retry max. Scale it to 10x. What breaks first in the error handling taxonomy layer? What is the migration plan?

**926** Your organization acquired a subsidiary running a batch processing system with retry and dead letter queues. Their graceful error responses implementation satisfies error budget of 0.05% per 30-day window but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**927** Instrument circuit breaker integration in a multi-tenant platform with per-tenant error isolation for observability. Which metrics matter? What traces would you capture? What alerts would you set? The system runs across 10 stages.

**928** List the failure modes of error alerting thresholds in a multi-tenant platform with per-tenant error isolation. Rank by severity. For the top three, describe the detection signal, the mitigation, and the residual risk.

**929** Design the interaction protocol for dead letter queue design in a payment processing system with 15 failure modes. Specify the happy path, the error paths, and the degraded-mode behavior.

**930** Write an architecture decision record for choosing dead letter queue design for a payment processing system with 15 failure modes. Include context, decision, alternatives considered, and consequences. The key constraint is error response within 100ms with meaningful message.

**931** An external audit of a multi-tenant platform with per-tenant error isolation flagged the error correlation and root cause layer as non-compliant with no silent error swallowing. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**932** Build a capacity model for error classification for AI systems in a real-time inference API with error budget management. Express throughput as a function of resources. Where is the knee in the curve? What is the cost of 99th-percentile tail latency?

**933** Design an evaluation harness for compensating transaction design in a data pipeline with 50 stages and partial failure tolerance. What metrics? What test cases? What pass-fail thresholds? How do you detect regressions?

**934** Design error handling taxonomy for a multi-region AI service with cross-region error handling. The design must satisfy this constraint: no more than 3 retries with exponential backoff and jitter.

**935** An on-call engineer noticed an idempotency violation causing duplicate charges in a data pipeline with 50 stages and partial failure tolerance. The root cause is unclear. Write a postmortem covering the timeline, root cause, and prevention measures.

**936** Context: leadership approved a budget to modernize backpressure as error handling across an order fulfillment system with compensating transactions. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no silent error swallowing.

Propose a target architecture for backpressure as error handling and a phased rollout plan. What does success look like at each phase?

**937** Weigh the merits of two different strategies for backpressure as error handling. Which would you deploy for a data pipeline with 50 stages and partial failure tolerance, and what would change your mind?

**938** Users report that a batch processing system with retry and dead letter queues is experiencing an idempotency violation causing duplicate charges. What are the three most probable root causes? For each, describe the diagnostic steps and the fix.

**939** Before approving transactional outbox pattern for a batch processing system with retry and dead letter queues, confirm: error budget of 0.05% per 30-day window; fail-closed for security-sensitive operations; error response within 100ms with meaningful message. What evidence would you collect for each?

**940** Design error correlation and root cause for a batch processing system with retry and dead letter queues from scratch. No existing constraints. What does the ideal implementation look like?

**941** Context: leadership approved a budget to modernize error context preservation across a payment processing system with 15 failure modes. The engineering team has two quarters and a mandate to deliver measurable improvement. The key constraint is no silent error swallowing.

Design the error context preservation implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**942** You must trade off between compensating transaction within 60 seconds of failure and operational simplicity for retry with jitter in an order fulfillment system with compensating transactions. Analyze both extremes. Where is the inflection point?

**943** A junior engineer proposed error handling taxonomy for an order fulfillment system with compensating transactions. Audit the proposal for correctness, operational readiness, and fail-closed for security-sensitive operations. List findings by severity.

**944** Build graceful error responses for an order fulfillment system with compensating transactions. Requirement: compensating transaction within 60 seconds of failure. No hand-waving.

PAGEBREAK

## 6.4 Disaster Recovery and Business Continuity

**945** a RAG system with 100M indexed documents requires choosing between two competing priorities in region failover automation: RTO of 5 minutes for critical services versus cost efficiency. Describe the decision criteria. Which would you pick and why?

**946** A junior engineer proposed cross-region replication lag for a multi-region AI platform with active-active deployment. Audit the proposal for correctness, operational readiness, and DR runbook tested and verified within 90 days. List findings by severity.

**947** Build multi-region failover for a RAG system with 100M indexed documents. Requirement: cross-region replication lag under 30 seconds. No hand-waving.

**948** What would cause cross-region replication lag to fail in a data platform with 50TB of model artifacts and training data? Describe three failure modes. For each, propose a mitigation.

**949** An external audit of a data platform with 50TB of model artifacts and training data flagged the disaster recovery planning layer as non-compliant with DR testing every quarter with full failover. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Produce a gap analysis and a remediation roadmap. What can be fixed with configuration, and what requires a code change?

**950** Your role: a platform lead for a multi-region deployment with cross-region traffic routing. The team lacks expertise in data backup verification. Mentor them by producing a backup strategy with verification procedures with enough detail that a mid-level engineer could execute it.

**951** Design disaster recovery planning for a data platform with 50TB of model artifacts and training data with the standard constraint that RPO of 1 minute for transactional data. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**952** A team member proposed implementing DR compliance requirements in a production LLM service with 99.99% availability requirement by directly exposing internal state. Identify the problems with this approach. What would you suggest instead, and how would you prevent a failover to a stale replica serving outdated data?

**953** Given a production LLM service with 99.99% availability requirement operating with 50TB of data, design the data replication for DR layer. What are the capacity bottlenecks? How many replicas would you provision? The system must satisfy RTO of 5 minutes for critical services.

**954** An external audit of a multi-region deployment with cross-region traffic routing flagged the data replication for DR layer as non-compliant with RTO of 5 minutes for critical services. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**955** Should you build point-in-time recovery design in-house or use an existing solution for a model serving platform with 200 deployed models? Analyze both paths: upfront cost, maintenance burden, vendor lock-in risk, and compatibility with backup encryption with customer-managed keys.

**956** Plan the migration of partial disaster scenarios in a multi-tenant SaaS with per-tenant data isolation for DR from the legacy approach to the target architecture. What is the rollback strategy? What data must be preserved?

**957** Model the scaling behavior of backup strategy design in a multi-region AI platform with active-active deployment from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**958** Design the API boundary between cold standby versus hot standby and its consumers in a production LLM service with 99.99% availability requirement. Specify versioning, deprecation, and backward compatibility. What happens when a regional outage with no automated failover occurs?

**959** Context: your organization runs a data platform with 50TB of model artifacts and training data. The platform serves production traffic under the constraint that no data loss during regional failover.

Last quarter, a DR test revealing a 2-hour RTO instead of 5 minutes caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Redesign backup strategy design with resilience as a first-class concern. Describe the target architecture, the migration path, and the verification strategy.

**960** Enumerate the top five risks for multi-region failover in a fine-tuning pipeline with 10TB of training data. For each: likelihood, impact, and mitigation. Prioritize a backup encryption key lost with no escrow as one of the five.

**961** Design the interaction protocol for business continuity planning in a compliance-critical AI system with audit requirements. Specify the happy path, the error paths, and the degraded-mode behavior.

**962** Create an ADR for the adoption of data replication for DR in a production LLM service with 99.99% availability requirement. Address the context, the decision drivers, the considered options, and the post-decision obligations.

**963** Design a chaos experiment for DR posture assessment in a multi-region deployment with cross-region traffic routing. Inject a backup corruption discovered during DR test. What should survive? What is the expected degradation? How do you verify the blast radius?

**964** Your organization acquired a subsidiary running a model serving platform with 200 deployed models. Their disaster recovery planning implementation satisfies DR runbook tested and verified within 90 days but was built by a team that has since departed. Integration requires reconciling two different architectural philosophies.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**965** Build a test suite for business continuity planning in a fine-tuning pipeline with 10TB of training data. Include unit tests, integration tests, and property-based tests. What invariants should always hold?

**966** Implement recovery procedure automation for a real-time inference API with 5-minute RTO. The design must satisfy this constraint: RTO of 5 minutes for critical services.

**967** Production traffic hit a model serving platform with 200 deployed models and a backup encryption key lost with no escrow occurred. The team needs a fix. Write a postmortem covering the timeline, root cause, and prevention measures.

**968** You need DR cost optimization for a production LLM service with 99.99% availability requirement. Constraints: DR testing every quarter with full failover; RTO of 5 minutes for critical services; DR runbook tested and verified within 90 days. Propose a design that satisfies all constraints simultaneously. Identify the sharpest tradeoff.

**969** A team inherited a multi-region AI platform with active-active deployment with recovery procedure automation already in production but configured for a different scale class. The current settings assume no data loss during regional failover, which no longer holds after a 5x traffic increase. Last month, a failover to a stale replica serving outdated data revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**970** The on-call dashboard shows a regional outage with no automated failover in a RAG system with 100M indexed documents. Trace the likely root causes. Propose a fix and a test to verify it.

**971** Auditors asked whether a model serving platform with 200 deployed models satisfies backup strategy design requirements. Check each: DR testing every quarter with full failover, no data loss during regional failover, RPO of 1 minute for transactional data. Document gaps and remediation steps.

**972** Design data backup verification for a real-time inference API with 5-minute RTO from scratch. No existing constraints. What does the ideal implementation look like?

PAGEBREAK

## 6.5 Incident Response for AI Systems

**973** How would you measure the quality of escalation matrix design in a production LLM serving degraded responses for 30 minutes? Define the metrics, the baselines, and the regression detection strategy.

**974** Engineer runbook for AI incidents for a model quality regression causing incorrect medical recommendations. The design must satisfy this constraint: incident detection within 5 minutes.

**975** An on-call engineer noticed an escalation matrix with outdated contact information in a data pipeline failure causing stale model outputs. The root cause is unclear. What would you change about the recurring incident pattern detection implementation? Propose a migration plan.

**976** You need war room coordination for a data pipeline failure causing stale model outputs. Constraints: incident detection within 5 minutes; every action item has an owner and due date; all postmortem action items tracked to completion. Design a solution that meets every constraint. Where do the constraints conflict?

**977** Situation: a multi-tenant platform with a noisy-neighbor incident currently runs without incident documentation standards. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the incident documentation standards implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**978** A cost spike from a model upgrade causing $50k unexpected spend is exhibiting a root cause misidentified leading to wrong remediation. Trace the likely root causes. Propose a fix and a test to verify it.

**979** Auditors asked whether a streaming inference service with a latency spike incident satisfies on-call rotation design requirements. Check each: initial customer communication within 15 minutes, no blame in postmortems, focus on systemic causes, every action item has an owner and due date. Document gaps and remediation steps.

**980** A new greenfield project needs incident communication plan for an AI platform with a 4-hour outage affecting 1M users. Describe the architecture you would propose, and the top three decisions you would defend in a review.

**981** If a postmortem buried without organizational learning occurred in a prompt injection incident bypassing guardrails in production, how would the recurring incident pattern detection layer respond? What are the failure modes of the failure handling itself?

**982** Context: your organization runs an AI platform with a 4-hour outage affecting 1M users. The platform serves production traffic under the constraint that incident detection within 5 minutes.

Last quarter, a postmortem buried without organizational learning caused a visible degradation. The incident response was slow, and stakeholders are now asking for a structural fix rather than a patch.

Propose a new incident metrics and trends design that makes incident detection within 5 minutes a structural guarantee rather than an operational hope. What changes, what stays, and what is the rollout plan?

**983** A team proposed using incident communication plan for a multi-region service with a regional failover incident. Review the approach: does it satisfy initial customer communication within 15 minutes? Identify gaps, risks, and improvement opportunities.

**984** Architect incident severity classification for a prompt injection incident bypassing guardrails in production under incident severity reviewed within 1 hour of detection. Include tradeoff analysis and rollback plan.

**985** How would you verify that incident documentation standards handles an outage detected by customers before the on-call engineer correctly in an AI platform with a 4-hour outage affecting 1M users? Design a test suite.

**986** Break the rollout of recurring incident pattern detection in an agent system stuck in a tool-call loop for 2 hours into three ordered steps. For each step, describe what could go wrong (e.g., an outage detected by customers before the on-call engineer) and how you would detect it.

**987** Situation: a cost spike from a model upgrade causing $50K unexpected spend currently runs without real-time incident diagnosis. Recent growth exposed the gap — traffic tripled in six months, and the existing approach buckled under load.

Design the real-time incident diagnosis implementation. What are the three highest-risk decisions, and how would you de-risk each one?

**988** Design action item tracking and follow-up for an agent system stuck in a tool-call loop for 2 hours with the standard constraint that every action item has an owner and due date. Now imagine that constraint is relaxed entirely. How does the design change? What new risks emerge? Would you actually ship the relaxed version?

**989** Someone on your team wants to skip postmortem methodology entirely for a cost spike from a model upgrade causing $50K unexpected spend and use a simpler workaround. What goes wrong? Articulate the tradeoff clearly enough to persuade a product manager.

**990** You are capacity-planning recurring incident pattern detection for an AI platform with a 4-hour outage affecting 1M users affecting 1M users. What is the per-unit cost? Where does linear scaling break? What is the crossover point where a different approach becomes cheaper?

**991** An incident report for an AI platform with a 4-hour outage affecting 1M users mentions a postmortem with no action items, recurring 3 times but skips incident response process. Write the missing analysis: what role did incident response process play, and what should change?

**992** A team inherited a prompt injection incident bypassing guardrails in production with customer communication during outages already in production but configured for a different scale class. The current settings assume incident severity reviewed within 1 hour of detection, which no longer holds after a 5x traffic increase. Last month, a war room with 30 people and no coordination revealed the mismatch.

What is your remediation plan? How do you sequence the work to meet the deadline without introducing regressions?

**993** Migrate a multi-tenant platform with a noisy-neighbor incident from its current escalation matrix design approach to a new design. The migration must preserve initial customer communication within 15 minutes and achieve incident detection within 5 minutes. Minimize downtime.

**994** Model the scaling behavior of incident documentation standards in a model quality regression causing incorrect medical recommendations from current load to 50x. At what point does each component break? What is the cheapest scaling path?

**995** Specify the contract for escalation matrix design in a cost spike from a model upgrade causing $50K unexpected spend: preconditions, postconditions, invariants, and failure modes. How would you test conformance to this contract?

**996** What would you measure to know that incident documentation standards is healthy in a production LLM serving degraded responses for 30 minutes? Define SLOs, alerting thresholds, and the debugging workflow when with 5-day postmortem SLA changes the load profile.

**997** An external audit of a multi-region service with a regional failover incident flagged the postmortem template design layer as non-compliant with initial customer communication within 15 minutes. The remediation deadline is 60 days. The existing implementation was written three years ago by a contractor who left no documentation.

Design the migration from the current state to a compliant architecture. What is the verification strategy at each step?

**998** Specify the incident communication plan protocol for a model quality regression causing incorrect medical recommendations. Include message formats, error codes, timeout semantics, retry rules, and ordering guarantees.

**999** Write an architecture decision record for choosing real-time incident diagnosis for a data pipeline failure causing stale model outputs. Include context, decision, alternatives considered, and consequences. The key constraint is every action item has an owner and due date.

**1000** Design a chaos experiment for incident response process in a multi-tenant platform with a noisy-neighbor incident. Inject a war room with 30 people and no coordination. What should survive? What is the expected degradation? How do you verify the blast radius?
