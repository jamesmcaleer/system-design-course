# Units draft

Working plan, built backwards from [end-state.md](../../course/end-state.md) and the [topic map](topic-map.md), where every topic is tagged core, mention, or later. It's meant to be solid enough to follow, and changed only when the real hours from units 1–2 say so.

## Calendar and time

- **Semester:** Jan 19 – May 8, 2027 (15.6 weeks). Off: spring break Mar 6–14, and nationals Mar 29 – Apr 4 (the tournament is Mar 31 – Apr 3).
- **Working weeks:** about 13.5. Capstone: 2 weeks. Units: about 11.5 weeks.
- **Hours:** about 7–8 a week, mostly Tuesday and Thursday, plus about half a weekend day. Other fixed commitments: classes Mon/Wed/Fri, volleyball twice a week, and in the second half of the semester a Wednesday-evening class.
- **Available:** about 95 h at 7 h/week, about 108 h at 8 h/week.

## Estimated hours

Lessons are listed in `course/roadmap.md`. Estimates per piece:

| Piece | Estimate |
|---|---|
| Intro lesson | about 1.25 h |
| Concept lesson | about 1.75 h |
| Mention: a sentence or a quick drill inside a lesson | about 5–10 min |
| Walkthrough | about 2.5 h |
| Lab prep | about 1.25 h |
| Small lab / full lab (the student's time in the lab repo) | about 3.5 h / about 6 h |
| Grading | about 1 h |

| Unit | Lessons | Lab | Est. hours |
|---|---|---|---|
| 1 Anatomy of a system | intro, 3 concept, walkthrough | small | ~15 |
| 2 The server | intro, 4 concept, walkthrough | full | ~19 |
| 3 The database | intro, 4 concept | small | ~14 |
| 4 Scaling the stateless tier | intro, 4 concept, walkthrough | full | ~19 |
| 5 Scaling the data | intro, 2 concept | small | ~10 |
| 6 Correctness and async | intro, 4 concept, walkthrough | full | ~19 |
| 7 Surviving production | intro, 4 concept | small | ~14 |
| Capstone | 1 concept | full size | ~14 |
| **Total** | | | **~125** |

**Fit:** about 125 h at these estimates, against 95–108 h available. If concept lessons average closer to 1 h, the total drops to about 105 h. The plan is to follow the roadmap as written and recalibrate.

**Calibrate after units 1 and 2:** compare actual hours to these estimates and adjust.

## Labs

Lab size fits its purpose (ADR 2). Lab time goes into the design doc, diagrams, directing the builder, reading code, and measuring, not writing code. Log how long the baseline system takes to stand up in each lab; it should shrink.

- **Small (U1, U3, U5, U7):** one question answered by measuring. No separate walkthrough, except in Unit 1 (ADR 2); the concept lessons' drills prepare for it.
- **Full (U2, U4, U6):** the whole sequence: walkthrough → lab prep → lab → grading.
- **Capstone:** a full-size lab with no walkthrough; it draws on everything before it.

## Units

| # | Unit | Core focus | Lab idea |
|---|---|---|---|
| 1 | Anatomy of a system | Requirements, latency and throughput, percentiles, estimation, availability, life of a request, design docs, the full low-resolution map | Stand up a baseline (proxy → 2 app servers → database), load-test it, read its p99 |
| 2 | The server | HTTP and REST, GraphQL ★, real-time, stateless vs. stateful, authentication and sessions/JWT; concurrency and event loops as one connecting lesson (the OS class covers internals) | Build a real-time feature three ways (polling, SSE, WebSockets) and measure each |
| 3 | The database | Relational databases, ACID transactions, locks, indexes, query planning, data modeling, key-value and document databases | A million rows: add indexes, read `EXPLAIN` |
| 4 | Scaling the stateless tier | Vertical vs. horizontal scaling, load balancing (L4/L7, algorithms, health checks), caching (strategies, invalidation, distributed caches), CDNs | A read-heavy app falls over; fix it with a load balancer and a cache, and prove it |
| 5 | Scaling the data | Replication, replication lag, read replicas, partitioning, consistent hashing | Watch replica lag break read-your-writes |
| 6 | Correctness and async | Partial failure, CAP, consistency models, idempotency, delivery semantics; queues and workers, pub/sub, event streaming, backpressure, event-driven architecture, the outbox | An order or payment pipeline that survives retries, crashes and duplicate messages without losing or doubling anything |
| 7 | Surviving production | Timeouts, retries and backoff, circuit breakers, cascading failures, rate limiting, observability and tracing, deploys, feature flags, secrets | Inject latency until failures cascade, contain it, and find the cause with tracing |
| — | Capstone | Opens with monolith vs. microservices; design → build → load-test → evaluate | A new problem, designed end to end |
