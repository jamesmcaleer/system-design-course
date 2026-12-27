# Example, with load balancer

```mermaid
flowchart LR
  customer["Customer (person)"]:::person
  lb["Load balancer"]:::service
  api["API server"]:::service
  db[("Database")]:::store
  queue["Orders (queue)"]:::async
  worker["Worker"]:::service
  pay["Stripe (external)"]:::external

  customer -->|places order| lb
  lb -->|forwards order| api
  api -->|saves order| db
  api -.->|order placed| queue
  worker -->|takes next order| queue
  worker -->|charges card| pay

  classDef person fill:#7d859033,stroke:#7d8590,stroke-width:2px
  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
  classDef store fill:#2da04433,stroke:#2da044,stroke-width:2px
  classDef async fill:#bf870033,stroke:#bf8700,stroke-width:2px
  classDef external fill:#bf4bc033,stroke:#bf4bc0,stroke-width:2px
```

Dashed: the caller doesn't wait.
