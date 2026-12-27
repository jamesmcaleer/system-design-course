# Diagram palette samples

The same diagram in three palettes. Preview this file in VS Code in dark and light themes. Delete it once a palette is chosen.

## A. Dark boxes, bright borders

```mermaid
flowchart LR
  customer(["Customer"]):::person
  lb["Load balancer"]:::service
  api["API server"]:::service
  cache[("Cache")]:::store
  db[("Database")]:::store
  queue[["Order queue"]]:::async
  worker["Worker"]:::service
  pay["Payment provider"]:::external
  customer -->|HTTPS| lb
  lb --> api
  api -->|read first| cache
  api -->|on a miss| db
  api -.->|order placed| queue
  queue -.-> worker
  worker -->|charge| pay

  classDef person fill:#30363d,stroke:#b1bac4,color:#ffffff,stroke-width:2px
  classDef service fill:#1f3a5f,stroke:#58a6ff,color:#ffffff,stroke-width:2px
  classDef store fill:#1b4332,stroke:#3fb950,color:#ffffff,stroke-width:2px
  classDef async fill:#5a3a0a,stroke:#e3a03b,color:#ffffff,stroke-width:2px
  classDef external fill:#4a2545,stroke:#db78c8,color:#ffffff,stroke-width:2px
```

## B. Pastel boxes, dark text

```mermaid
flowchart LR
  customer(["Customer"]):::person
  lb["Load balancer"]:::service
  api["API server"]:::service
  cache[("Cache")]:::store
  db[("Database")]:::store
  queue[["Order queue"]]:::async
  worker["Worker"]:::service
  pay["Payment provider"]:::external
  customer -->|HTTPS| lb
  lb --> api
  api -->|read first| cache
  api -->|on a miss| db
  api -.->|order placed| queue
  queue -.-> worker
  worker -->|charge| pay

  classDef person fill:#d0d7de,stroke:#6e7781,color:#1f2328,stroke-width:2px
  classDef service fill:#b6d7ff,stroke:#2f7bd9,color:#1f2328,stroke-width:2px
  classDef store fill:#b4e6c1,stroke:#2e9e4f,color:#1f2328,stroke-width:2px
  classDef async fill:#ffdf9e,stroke:#c47f12,color:#1f2328,stroke-width:2px
  classDef external fill:#f3c6ea,stroke:#b8509f,color:#1f2328,stroke-width:2px
```

## C. Solid mid-tone boxes, white text

```mermaid
flowchart LR
  customer(["Customer"]):::person
  lb["Load balancer"]:::service
  api["API server"]:::service
  cache[("Cache")]:::store
  db[("Database")]:::store
  queue[["Order queue"]]:::async
  worker["Worker"]:::service
  pay["Payment provider"]:::external
  customer -->|HTTPS| lb
  lb --> api
  api -->|read first| cache
  api -->|on a miss| db
  api -.->|order placed| queue
  queue -.-> worker
  worker -->|charge| pay

  classDef person fill:#57606a,stroke:#8c959f,color:#ffffff,stroke-width:2px
  classDef service fill:#1f6feb,stroke:#79b8ff,color:#ffffff,stroke-width:2px
  classDef store fill:#1a7f37,stroke:#56d364,color:#ffffff,stroke-width:2px
  classDef async fill:#9a6700,stroke:#e3b341,color:#ffffff,stroke-width:2px
  classDef external fill:#a0408a,stroke:#e79bd6,color:#ffffff,stroke-width:2px
```
