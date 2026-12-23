# Topic map (temporary, Unit 0 only)

Maps unknown unknowns into known unknowns. It feeds the roadmap and is not part of the permanent course structure. Sections marked *(adjacent)* sit next to system design rather than at its core.

**Rating:** never heard of it · heard the word · could explain it · could use it
Ratings measure familiarity, not mastery. "Could use it" means "have used it," not "confident doing it alone." No topic is skipped or rushed because of its rating.
**Verdict:** **core** (taught properly in unit N) · **mention** (a sentence or a drill in unit N, so the word and its place on the map are known) · **later** (not covered; learn it when it comes up). Units are in [units-draft.md](units-draft.md).
**★** priority

**Themes across every area:** knowing what something is for isn't the goal.
1. **In the system:** how each topic works inside a real system, and how it would actually be implemented.
2. **On the team:** how it works for a team of engineers building and running that system day to day. Examples raised: sharing secrets across a team and developing locally without them; testing your code against a teammate's feature that's flagged off.

## 1. Foundations and the design process

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Functional vs. non-functional requirements | What the system does vs. how well it must do it (speed, uptime, cost) | never heard | U1 core |
| Back-of-the-envelope estimation | Rough math for traffic, storage and bandwidth to size a design | never heard | U1 core |
| Latency numbers | Rough costs of memory, disk, network and cross-region trips | never heard | U1 core |
| Throughput vs. latency | How much work per second vs. how long one request takes | heard the word | U1 core |
| Percentiles and tail latency | p50/p99: why the slowest requests matter more than the average | heard the word | U1 core |
| Availability and "nines" | What 99.9% vs. 99.99% uptime means in minutes of downtime | never heard | U1 core |
| SLIs, SLOs, SLAs | Measured indicators, internal targets, and promises to customers | heard the word | U7 mention |
| Vertical vs. horizontal scaling | A bigger machine vs. more machines | heard the word | U4 core |
| Stateless vs. stateful services | Whether a server keeps data between requests, and why that decides how it scales | heard the word | U2 core |
| Design docs and design reviews | How designs are written, proposed, and critiqued at real companies | heard the word | U1 core |

**Area 1 notes:** Throughput/latency, scaling, and stateless/stateful: high-level sense, can't explain them yet. Design docs: already writes them when building with AI, but unsure of the right granularity, and where the line falls between an idea and its implementation. Worth answering directly in the course, since it's the same skill as writing specs for the builder.

## 2. Under the hood

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Memory and storage hierarchy | CPU cache → RAM → SSD → network, and the orders of magnitude between them | could explain it | U1 mention |
| Processes, threads and concurrency | How a server handles many requests at once | heard the word | U2 core |
| Event loops and async I/O | Handling thousands of connections with few threads (Node, nginx) | heard the word | U2 core |
| Locks: pessimistic vs. optimistic | Block others while working vs. detect conflicts and retry | heard the word | U3 core |
| Serialization formats | JSON vs. Protobuf/Avro: size, speed, and schema evolution | never heard | U2 mention |
| Compression | Trading CPU for smaller storage and network transfer | never heard | U4 mention |

**Area 2 notes:** Memory hierarchy and processes are understood within one machine (from a computer architecture course: CPU caches, pipelined and out-of-order processors). The gap is how they fit into a larger system. Event loops: has used Node and nginx without knowing how they work underneath; a priority, wants real time here. Locks: high-level idea only. The bridge from CPU knowledge to servers is the OS: what happens while a request waits on I/O.

## 3. Networking and communication

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Life of a request | Everything between typing a URL and seeing a page | never heard | U1 core |
| DNS | How names become IP addresses, and how it's used for routing | heard the word | U1 mention |
| TCP vs. UDP | Reliable ordered delivery vs. fast fire-and-forget | heard the word | U1 mention |
| HTTP/1.1, HTTP/2, HTTP/3 | How the web's protocol evolved and why it matters for performance | heard the word | U2 mention |
| TLS | Encryption on the wire, and what the handshake costs | heard the word | U1 mention |
| REST API design | Resources, verbs, status codes, pagination, versioning | could explain it | U2 core |
| RPC and gRPC | Calling another service like a function | heard the word | U2 mention |
| GraphQL ★ | Clients asking for exactly the data they need | heard the word | U2 core |
| Real-time: polling, WebSockets, SSE | Ways to push updates to clients | heard the word | U2 core |
| Reverse proxy | A server in front of your servers (nginx) | heard the word | U1 core |
| API gateway | One front door for many services: routing, auth, rate limits | could explain it | U2 mention |
| CDN | Caching content close to users around the world | heard the word | U4 core |

**Area 3 notes:** Mostly familiar as words, not as mechanisms. REST: knows CRUD, not resource modeling, verbs or versioning. Real-time: can explain WebSockets at a basic level, hasn't heard of SSE. ★ GraphQL: relevant to upcoming work; a priority. API gateway: wants to go deeper. Recurring theme: knows what these are for, not how they fit into a larger system.

## 4. Load balancing and traffic

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Load balancers: L4 vs. L7 | Balancing by connection vs. by request content | never heard | U4 core |
| Load-balancing algorithms | Round robin, least connections, hashing, weighted | heard the word | U4 core |
| Health checks and failover | Detecting dead servers and routing around them | heard the word | U4 core |
| Rate limiting | Capping requests per client: token bucket, sliding window | heard the word | U7 core |
| Service discovery | How services find each other's addresses as machines come and go | never heard | U7 mention |
| Autoscaling | Adding and removing machines automatically with load | never heard | U4 mention |

**Area 4 notes:** Can explain what a load balancer is for, at the highest level, but not how one works. Lab idea: implement load balancing.

## 5. Data storage

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Relational databases and SQL | Tables, joins, and the default choice for most data | could use it | U3 core |
| ACID transactions | All-or-nothing changes that keep data correct | never heard | U3 core |
| Isolation levels | How much concurrent transactions can see of each other | never heard | U3 mention |
| Indexes | Structures that let queries skip scanning every row | heard the word | U3 core |
| Storage engines: B-trees vs. LSM-trees | Two ways databases lay data out on disk, read-optimized vs. write-optimized | never heard | U3 mention |
| Query planning | How the database decides how to run a query (`EXPLAIN`) | never heard | U3 core |
| Normalization vs. denormalization | Storing each fact once vs. duplicating for faster reads | never heard | U3 core |
| Data modeling for access patterns | Designing schemas around how data is read and written | heard the word | U3 core |
| Connection pooling | Reusing database connections because opening them is expensive | never heard | U3 mention |
| Schema migrations | Changing a live database's structure without downtime | could use it | U7 mention |
| Key-value stores | The simplest database: get and put by key | could explain it | U3 core |
| Document databases | Storing JSON-like records (MongoDB) | heard the word | U3 core |
| Wide-column stores | Massive-scale tables built for writes (Cassandra) | never heard | U3 mention |
| Graph databases | Data as nodes and relationships | heard the word | U3 mention |
| Object storage | Storing files and blobs at scale (S3) | never heard | U3 mention |
| Search engines and inverted indexes | Full-text search (Elasticsearch) | heard the word | later |
| Time-series databases | Storage built for metrics and timestamped data | heard the word | later |

**Area 5 notes:** Has worked with relational databases; wants more hands-on experience, not SQL memorization. Schema migrations: done at small scale (versioned SQLite migrations in an app), not on a live system. Indexes: a key goal of the course; vaguely remembers trees or heaps underneath.

## 6. Caching

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Caching basics | Hit ratio, and the layers where caches live (browser, CDN, app, DB) | could explain it | U4 core |
| Caching strategies | Cache-aside, read-through, write-through, write-back | heard the word | U4 core |
| Eviction policies | LRU, LFU, TTL: what to throw out when full | heard the word | U4 mention |
| Cache invalidation | Keeping cached data from going stale | could explain it | U4 core |
| Cache stampede | Many requests missing at once and flooding the database | never heard | U4 mention |
| Distributed caches | A shared cache across servers (Redis, Memcached) | heard the word | U4 core |
| HTTP caching | `Cache-Control`, ETags, and letting browsers and CDNs cache for you | never heard | U4 mention |

**Area 6 notes:** Knows caching from computer architecture (write-through, write-back, write-around, LRU), and the terms carry over. Can explain basic invalidation (another writer changes the source, your cached copy goes stale), not the strategies for handling it. Gap: caching beyond one machine (CDNs, browser, shared caches).

## 7. Scaling data

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Replication: single-leader | One primary takes writes, replicas copy it | heard the word | U5 core |
| Replication: multi-leader and leaderless | Writes accepted in many places, with conflicts to resolve | never heard | U5 mention |
| Replication lag | Replicas falling behind, and anomalies like not seeing your own write | never heard | U5 core |
| Read replicas | Scaling reads by sending them to copies | never heard | U5 core |
| Partitioning (sharding) | Splitting data across machines | heard the word | U5 core |
| Consistent hashing | Spreading keys so adding a machine moves little data | never heard | U5 core |
| Hot spots | One key or shard getting far more traffic than the rest | never heard | U5 mention |

**Area 7 notes:** Replication and sharding known only as words. Mostly new territory.

## 8. Distributed systems

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Failure in distributed systems | Partial failure, network partitions, slow vs. dead nodes | never heard | U6 core |
| CAP and PACELC | The consistency vs. availability tradeoff during (and outside) partitions | never heard | U6 core |
| Consistency models | Strong, eventual, causal: what readers are guaranteed to see | never heard | U6 core |
| Quorums | Requiring a majority to read or write | never heard | U6 mention |
| Consensus (Raft, Paxos) | Getting machines to agree despite failures | never heard | U6 mention |
| Leader election | Picking one node in charge, and split brain when two think they are | never heard | U5 mention |
| Clocks and ordering | Why timestamps lie, and logical clocks | never heard | later |
| Distributed transactions: 2PC and sagas | Keeping changes across services consistent | never heard | U6 mention |
| Idempotency | Making repeated requests safe (paying twice is bad) | could explain it | U6 core |
| Delivery semantics | At-most-once, at-least-once, "exactly-once" | never heard | U6 core |

**Area 8 notes:** All new except idempotency, which was explained correctly unprompted: a unique ID on a payment request so repeats don't charge twice (the idempotency key pattern).

## 9. Asynchronous processing and messaging

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Message queues | Buffering work between producers and consumers (SQS, RabbitMQ) | could explain it | U6 core |
| Background jobs and workers | Moving slow work out of the request path | heard the word | U6 core |
| Pub/sub | One event, many subscribers | could use it | U6 core |
| Event streaming and logs | A durable, replayable event log (Kafka) | heard the word | U6 core |
| Backpressure | Slowing producers when consumers can't keep up | never heard | U6 core |
| Dead-letter queues | Where failed messages go to be inspected | never heard | U6 mention |
| Event-driven architecture | Services reacting to events instead of calling each other | could use it | U6 core |
| Change data capture | Turning database changes into an event stream | never heard | U6 mention |
| Transactional outbox | Reliably publishing an event when a database write happens | never heard | U6 core |
| Event sourcing and CQRS | Storing events as the source of truth; separate read and write models | never heard | U6 mention |

**Area 9 notes:** The most familiar area so far. Has built an app with pub/sub and event-driven architecture (broker, subscribers, decoupling) and knows the producer/consumer idea from interview prep. Wants to learn it formally, and message queues are a priority. Not familiar with specific technologies (RabbitMQ, Kafka).

## 10. Architecture patterns

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Monolith vs. microservices | One deployable vs. many services, and the real costs of each | could explain it | Capstone core |
| Modular monolith | One deployable with strong internal boundaries | never heard | Capstone mention |
| Service boundaries and domain-driven design | Deciding where one service ends and another begins | never heard | Capstone mention |
| Serverless | Functions run on demand without managing servers | heard the word | later |
| Batch vs. stream processing | Processing data in big chunks later vs. continuously as it arrives | could explain it | U6 mention |
| Data pipelines and warehouses | ETL, and analytics data kept separate from production | never heard | later |
| Multi-tenancy | Many customers sharing one system safely | never heard | later |
| Multi-region architecture | Running across regions for latency and disaster survival | never heard | later |

**Area 10 notes:** Monolith vs. microservices: high-level differences only. Batch processing: familiar from working with EEG data; stream processing is new.

## 11. Reliability and resilience

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Timeouts, retries, backoff, jitter | Failing fast and retrying without making things worse | could explain it | U7 core |
| Circuit breakers | Stop calling a failing dependency for a while | never heard | U7 core |
| Bulkheads | Isolating resources so one failure doesn't sink everything | never heard | U7 mention |
| Load shedding and graceful degradation | Dropping or simplifying work under overload instead of collapsing | never heard | U7 mention |
| Cascading failures | One slow component taking down the whole system | never heard | U7 core |
| Redundancy and failover | Removing single points of failure | heard the word | U7 mention |
| Backups and disaster recovery | RPO/RTO: how much data you can lose and how fast you recover | heard the word | U7 mention |
| Chaos engineering | Breaking things on purpose to find weaknesses | never heard | later |

**Area 11 notes:** Can explain timeouts, retries and exponential backoff, not jitter. Knows redundancy and backups as ideas, not how they're implemented.

## 12. Observability and operations *(adjacent)*

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Logs, metrics, traces | The three ways to see what a running system is doing | heard the word | U7 core |
| Distributed tracing | Following one request across many services | never heard | U7 core |
| Alerting and on-call | Getting paged for the right things | never heard | U7 mention |
| Load testing | Measuring how a system behaves under traffic | never heard | U1 core |
| Deployment strategies | Rolling, blue-green, canary releases | never heard | U7 core |
| Feature flags | Turning code on and off without deploying | could use it | U7 core |
| Containers (Docker) | Packaging an app with everything it needs to run | heard the word | Unit 0 |
| Orchestration (Kubernetes) | Running and scheduling containers across many machines | heard the word | later |
| Infrastructure as code | Defining servers and networks in files (Terraform) | never heard | later |

**Area 12 notes:** Has created a feature flag at work but not seen how flags are managed behind the scenes. Open question raised: what happens to a connected system when a feature is flagged off? Docker: heard of only; the Unit 0 Docker hello world covers the basics. Load testing is needed for the labs regardless of verdict.

## 13. Security *(adjacent)*

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Authentication vs. authorization | Who you are vs. what you're allowed to do | heard the word | U2 core |
| Sessions vs. tokens (JWT) | Two ways to remember a logged-in user | could use it | U2 core |
| OAuth and OpenID Connect | Delegated login ("Sign in with Google") | could use it | U2 mention |
| Encryption in transit and at rest | Protecting data on the wire and on disk | never heard | U2 mention |
| Secrets management | Keeping keys and passwords out of code | heard the word | U7 core |

**Area 13 notes:** Has used sessions, JWTs and OAuth; wants a review of how they actually work. Secrets: knows `.env` files. Open question raised: how does a team of engineers develop locally without everyone holding every secret?

## 14. Specialized building blocks *(adjacent)*

| Topic | What it is | Rating | Verdict |
|---|---|---|---|
| Unique ID generation | Creating unique IDs across machines (Snowflake IDs, UUIDs) | heard the word | U5 mention |
| Probabilistic data structures | Bloom filters, HyperLogLog: approximate answers with little memory | never heard | later |
| Geospatial indexing | Finding things near a location (geohashes, quadtrees) | never heard | later |
| Ledgers and money movement | Double-entry bookkeeping and correctness for financial systems | never heard | U6 mention |
| ML and LLM serving | Serving models: batching, GPUs, caching, latency | never heard | later |
| Client-side system design | Offline sync and conflict handling for mobile and web clients | heard the word | later |

**Area 14 notes:** Knows UUIDs, not Snowflake IDs. Everything else is new.
