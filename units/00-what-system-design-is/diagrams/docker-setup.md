# Docker setup

```mermaid
flowchart TB
  subgraph ext["Docker Hub"]
    pgimg["PostgreSQL image"]:::external
    pyimg["Linux + Python image"]:::external
  end

  subgraph laptop["Laptop"]
    code["Code files"]:::service
    req["Requirements"]:::service
    dockerfile["Dockerfile"]:::service
    compose["compose.yaml<br/>(includes settings)"]:::service
    schema["SQL schema"]:::service
    client["Desktop app<br/>Terminal"]:::person

    subgraph vm["Linux VM"]
      apiimg["API image"]:::service
      pgcopy["PostgreSQL image<br/>(downloaded copy)"]:::service
      api["API container"]:::service
      pg["PostgreSQL container"]:::service
      vol[("Data volume")]:::store
    end
  end

  code -->|copied in by| dockerfile
  req -->|installed by| dockerfile
  pyimg -->|starting point for| dockerfile
  dockerfile -->|builds| apiimg
  pgimg -->|downloaded| pgcopy
  apiimg -->|runs as| api
  pgcopy -->|runs as| pg
  compose -->|starts, with settings| api
  compose -->|starts, with settings| pg
  compose -->|creates| vol
  schema -->|loaded on first start| pg
  client -->|sends requests| api
  api -->|sends queries| pg
  pg -->|reads and writes| vol

  classDef person fill:#7d859033,stroke:#7d8590,stroke-width:2px
  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
  classDef store fill:#2da04433,stroke:#2da044,stroke-width:2px
  classDef external fill:#bf4bc033,stroke:#bf4bc0,stroke-width:2px
```
