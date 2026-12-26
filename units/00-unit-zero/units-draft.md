# Units draft

Working plan, built backwards from [end-state.md](end-state.md) and the [topic map](topic-map.md), where every topic is tagged core, mention, or later. It's meant to be solid enough to follow, and changed only when the real hours from units 1–2 say so.

## Calendar and time

- **Semester:** Jan 19 – May 8, 2027 (15.6 weeks). Off: spring break Mar 6–14, and nationals Mar 29 – Apr 4 (the tournament is Mar 31 – Apr 3).
- **Working weeks:** about 13.5. Capstone: 2 weeks. Units: about 11.5 weeks.
- **Hours:** about 7–8 a week, mostly Tuesday and Thursday, plus about half a weekend day. Other fixed commitments: classes Mon/Wed/Fri, volleyball twice a week, and in the second half of the semester a Wednesday-evening class.
- **Available:** about 95 h at 7 h/week, about 108 h at 8 h/week.

## Estimated hours

| Piece | Estimate |
|---|---|
| Concept lesson (about 3 core topics) | 1.5–2 h |
| Mention: a sentence or a quick drill inside a lesson, enough to know the term and where it sits on the map | about 5–10 min |
| Small lab: short prep + lab + short grading | about 4 h |
| Full lab: walkthrough (2) + prep (1) + lab (6) + grading (1) | about 10 h |

| Unit | Core | Mention | Concept lessons | Lab | Est. hours |
|---|---|---|---|---|---|
| 1 Anatomy of a system | 10 | 4 | 3 | small | ~10 |
| 2 The server | 8 | 6 | 3 | full | ~16 |
| 3 The database | 9 | 6 | 3 | small | ~10 |
| 4 Scaling the stateless tier | 9 | 5 | 3 | full | ~16 |
| 5 Scaling the data | 5 | 4 | 2 | small | ~8 |
| 6 Correctness and async | 12 | 8 | 4 | full | ~18 |
| 7 Surviving production | 9 | 8 | 4 | small | ~12 |
| Capstone | 1 | 2 | 1 | project | ~15 |
| **Total** | | | | | **~109** |

In unit 1, design docs, load testing and the reverse proxy are taught through the lab, so the concept lessons carry about 7 core topics.

**Fit:** about 95–110 h of work against 95–108 h available. It works at 7–8 hours a week with little slack, so units 1, 3 and 5 being lighter matters. Unit 5 is the lightest and falls near April, around nationals.

**Calibrate after units 1 and 2:** compare actual hours to these estimates and adjust.

## Labs

Lab size fits its purpose (D24). Lab time goes into the design doc, diagrams, directing the builder, reading code, and measuring, not writing code. Log how long the baseline system takes to stand up in each lab; it should shrink.

- **Small (U1, U3, U5, U7):** one question answered by measuring. No separate walkthrough; the concept lessons' drills prepare for it.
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
