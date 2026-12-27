# Base system

```mermaid
flowchart LR
  user["User"]:::person
  client["Client"]:::person
  server["Server"]:::service
  db[("db")]:::store

  user -->|action| client
  client -->|request| server
  server -->|response| client
  server -->|req| db
  db -->|res| server

  classDef person fill:#7d859033,stroke:#7d8590,stroke-width:2px
  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
  classDef store fill:#2da04433,stroke:#2da044,stroke-width:2px
```
