# Roadmap

## Format

- One section per unit: `## Unit N: Title`, then a line `Planned: <start> – <end> · Lab: small|full · Estimate: <N> hours`. The estimate covers the whole unit, including the lab.
- Planned dates are per unit and can change. Revisit them after units 1 and 2.
- A `## Break` section marks time off, with its dates. A unit's planned dates can span a break.
- Lessons are a numbered list: `N. **Title** · type · status`, with sub-points as needed.
- Types: `intro`, `concept`, `walkthrough`, `lab prep`, `grading`. Lesson 1 of every unit is the `intro`, except in Unit 0 and the capstone.
- Status: `todo`, `partial`, `done`. The next lesson is the first one that isn't `done`.
- A lesson's record is `units/NN-unit-title/lessons/MM-lesson-title.md`, from its number and title in kebab case.
- A sub-point prefixed `mention:` is minor. Give it a sentence or a quick drill after the lesson's main topics; it isn't the lesson's focus.
- A `lab prep` lesson has a `Lab idea:` sub-point, expanded into the lab brief.
- Lessons can be split or merged as the course goes. Update the list here, and keep the numbers of finished lessons.
- Don't add sub-points when a lesson covers more than planned. Extra detail goes in the lesson record.
- The lab itself happens in its own repo and isn't listed. Its progress lives in the unit's `lab.md`. After `lab prep`, the next lesson is `grading`.

## Unit 0: What system design is
Planned: Dec 29 – Jan 18 · Lab: small · Estimate: 7 hours

A light, high-level unit that introduces system design and how the course works. Assume no experience with Docker or design docs. Leave load testing, percentiles, estimation and the details of a request for Unit 1.

1. **What a system is, and why you design one** · concept · done
   - What a system is, and what designing one means
   - Why design before building: requirements, tradeoffs, and what goes wrong without a design
   - What a design doc is for
2. **A tiny system, end to end** · walkthrough · todo
   - Docker from the beginning: images, containers, ports, volumes and Compose
   - A short design doc for one API and one database: the problem, the parts, one main flow, and how to check it works
   - Build it, run it, replace a container and see what happens to the data
3. **Lab prep: an RSVP list** · lab prep · todo
   - Lab idea: an RSVP list for a club event; it starts from a clean checkout with one command, loses no RSVPs when any container is replaced, and rejects invalid RSVPs
   - Every target is a simple check that passes or fails, with no load test
4. **Grading** · grading · todo
   - Before this lesson, follow the steps in [notes/test-grade-lab.md](../notes/test-grade-lab.md)

## Unit 1: Anatomy of a system
Planned: Jan 19 – Jan 30 · Lab: small · Estimate: 15 hours

1. **The whole system at low resolution** · intro · todo
2. **Life of a request** · concept · todo
   - From typing a URL to a response: DNS, TCP and TLS (what they do), reverse proxy, app server, database
   - What each hop costs: latency numbers
   - mention: the memory and storage hierarchy
3. **Measuring a system** · concept · todo
   - Latency vs. throughput
   - Percentiles and tail latency
   - Availability and nines
   - What a load test is
4. **From problem to requirements** · concept · todo
   - Functional vs. non-functional requirements
   - Back-of-the-envelope estimation
5. **From design doc to measured system** · walkthrough · todo
   - Design docs and C4 levels, written for a tiny system
   - Build it in Docker, load-test it, read the results
6. **Lab prep: a complete system and its breaking point** · lab prep · todo
   - Lab idea: build a complete basic system; find the load where p99 breaks, and the bottleneck that caused it
7. **Grading** · grading · todo

## Unit 2: The server
Planned: Jan 31 – Feb 14 · Lab: full · Estimate: 19 hours

1. **What a server does all day** · intro · todo
2. **Designing APIs** · concept · todo
   - REST: resources, verbs, status codes, pagination, versioning
   - mention: gRPC, HTTP/1.1 vs. 2 vs. 3, serialization formats, API gateways
3. **GraphQL** · concept · todo
   - Schemas, queries and resolvers
   - The N+1 problem
   - When to choose it over REST
4. **Many connections at once** · concept · todo
   - Processes, threads and event loops, connected to the operating system
   - Stateless vs. stateful servers
   - Real-time: polling, long polling, server-sent events, WebSockets
5. **Who's calling** · concept · todo
   - Authentication vs. authorization
   - Sessions vs. tokens (JWT)
   - mention: OAuth and OpenID Connect, encryption in transit and at rest
6. **An API server, end to end** · walkthrough · todo
   - A small API with authentication, built from a design doc and load-tested
7. **Lab prep: live updates** · lab prep · todo
   - Lab idea: push live updates to many connected clients within a time target; justify the delivery approach with measurements
8. **Grading** · grading · todo

## Unit 3: The database
Planned: Feb 15 – Feb 25 · Lab: small · Estimate: 14 hours

1. **Where the data lives** · intro · todo
   - Before this lesson, follow the steps in [notes/re-plan-after-unit-2.md](../notes/re-plan-after-unit-2.md)
2. **Relational databases and SQL** · concept · todo
   - Tables, keys and relationships
   - Writing queries: filtering, joins, aggregation
3. **Transactions** · concept · todo
   - ACID
   - Pessimistic vs. optimistic locking
   - mention: isolation levels
4. **Indexes** · concept · todo
   - How an index works: B-trees
   - Query planning and `EXPLAIN`
   - mention: B-trees vs. LSM-trees, connection pooling
5. **Modeling data** · concept · todo
   - Normalization vs. denormalization
   - Modeling for access patterns
   - Key-value and document databases
   - mention: wide-column and graph databases, object storage
6. **Lab prep: a slow query** · lab prep · todo
   - Lab idea: a large table and a query workload that's too slow; meet a latency target and prove why it works
7. **Grading** · grading · todo

## Unit 4: Scaling the stateless tier
Planned: Feb 26 – Mar 20 · Lab: full · Estimate: 19 hours

1. **When one server isn't enough** · intro · todo
2. **Load balancing** · concept · todo
   - Vertical vs. horizontal scaling
   - L4 vs. L7 load balancers, balancing algorithms
   - Health checks and failover
   - mention: autoscaling
3. **Caching** · concept · todo
   - Where caches live, and hit ratio
   - Cache-aside, write-through, write-back
   - Distributed caches
   - mention: eviction policies
4. **Keeping caches correct** · concept · todo
   - Invalidation and TTLs
   - mention: cache stampedes
5. **Caching at the edge** · concept · todo
   - CDNs
   - mention: HTTP caching, compression
6. **Scaling a read-heavy service** · walkthrough · todo
   - Add load balancing and a cache to a service, and measure before and after
7. **Lab prep: a traffic spike** · lab prep · todo
   - Lab idea: a read-heavy service facing a traffic spike, with latency, freshness and failure targets
8. **Grading** · grading · todo

## Break
Mar 6 – Mar 14

## Unit 5: Scaling the data
Planned: Mar 21 – Mar 28 · Lab: small · Estimate: 10 hours

1. **When one database isn't enough** · intro · todo
2. **Replication** · concept · todo
   - Single-leader replication and read replicas
   - Replication lag and read-your-writes
   - mention: multi-leader and leaderless replication, leader election
3. **Partitioning** · concept · todo
   - Sharding: by range vs. by hash
   - Consistent hashing
   - mention: hot spots, unique ID generation
4. **Lab prep: reads at scale** · lab prep · todo
   - Lab idea: scale reads past one database while users still see their own writes; measure the lag
5. **Grading** · grading · todo

## Break
Mar 29 – Apr 4

## Unit 6: Correctness and async
Planned: Apr 5 – Apr 18 · Lab: full · Estimate: 19 hours

1. **When parts fail independently** · intro · todo
2. **Failure and consistency** · concept · todo
   - Partial failure and network partitions
   - CAP and PACELC
   - Consistency models
   - mention: quorums, consensus
3. **Doing it exactly once** · concept · todo
   - Idempotency
   - At-most-once, at-least-once, "exactly-once"
   - mention: 2PC and sagas, ledgers
4. **Queues and workers** · concept · todo
   - Message queues and background jobs
   - Backpressure
   - mention: dead-letter queues
5. **Events** · concept · todo
   - Pub/sub and event streaming
   - Event-driven architecture
   - The transactional outbox
   - mention: change data capture, event sourcing, batch vs. stream processing
6. **An async pipeline** · walkthrough · todo
   - A queue, workers, retries and idempotent processing
7. **Lab prep: nothing lost, nothing doubled** · lab prep · todo
   - Lab idea: an order pipeline that survives crashes, retries and duplicate messages without losing or doubling an order
8. **Grading** · grading · todo

## Unit 7: Surviving production
Planned: Apr 19 – Apr 25 · Lab: small · Estimate: 14 hours

1. **What goes wrong in production** · intro · todo
2. **Failing gracefully** · concept · todo
   - Timeouts, retries, backoff and jitter
   - Circuit breakers
   - Cascading failures
   - mention: bulkheads, load shedding
3. **Protecting the system** · concept · todo
   - Rate limiting
   - mention: redundancy and failover, backups and disaster recovery
4. **Seeing inside** · concept · todo
   - Logs, metrics and traces
   - Distributed tracing
   - mention: SLIs and SLOs, alerting
5. **Shipping safely as a team** · concept · todo
   - Deployment strategies
   - Feature flags
   - Secrets management
   - mention: schema migrations, service discovery
6. **Lab prep: a failing dependency** · lab prep · todo
   - Lab idea: a dependency degrades under load; contain the damage within targets and find the cause with tracing
7. **Grading** · grading · todo

## Capstone
Planned: Apr 26 – May 6 · Lab: full · Estimate: 14 hours

1. **Monoliths and microservices** · concept · todo
   - Before this lesson, read [notes/capstone-as-a-project.md](../notes/capstone-as-a-project.md) and decide how to run the capstone
   - Monolith vs. microservices
   - mention: modular monoliths, service boundaries
2. **Lab prep: capstone** · lab prep · todo
   - Lab idea: a new problem, designed end to end from everything in the course
   - Keep ADRs in the capstone repo, using the [ADR template](decisions/0000-template.md)
3. **Grading** · grading · todo
