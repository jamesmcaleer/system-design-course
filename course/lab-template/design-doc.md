# {System name}: design doc

<!-- Fill in the sections the lab needs. A small lab can leave some short or empty.
Keep this doc current during the build. When a decision changes, update its section and add a line on what changed and why. -->

## 1. Context and scope

{The problem, restated in your own words. What exists already, and what this system has to do.}

## 2. Goals and non-goals

**Goals**

- {Requirement, with its number: e.g. redirect p99 under {N} ms at {N} requests/sec}
- {Requirement}

**Non-goals**

- {Something that could reasonably be a goal but is deliberately left out}

## 3. Design

### 3.1 Context (C4 level 1)

{Diagram: the system as one box, its users, and the outside systems it talks to.}

### 3.2 Containers (C4 level 2)

{Diagram: every separately running piece and how they connect.}

| Container | Technology | Resource limits | Why it's here |
|---|---|---|---|
| {Name} | {Technology} | {CPU, memory} | {The requirement or problem it addresses} |

### 3.3 Modules and APIs (C4 level 3)

{A container holds modules; a module offers APIs. One subsection per container with your logic in it. Skip containers with none, like a database or cache.}

#### {Container 1 name}

{Diagram: the modules inside this container and which call which.}

| Module | Responsibility | Calls |
|---|---|---|
| {Module A} | {What it's responsible for} | {Modules or containers it calls} |
| {Module B} | {What it's responsible for} | {Modules or containers it calls} |

**APIs**

- **{Module A}: {operation}:** {What it does, in a sentence}
  - **Inputs:** {What it takes}
  - **Returns:** {What it gives back}
  - **Behavior:** {Rules that matter: validation, errors, retries, idempotency, ordering, limits}
- **{Module A}: {another operation}:** {...}
- **{Module B}: {operation}:** {...}

#### {Container 2 name}

{Diagram: the modules inside this container and which call which.}

| Module | Responsibility | Calls |
|---|---|---|
| {Module A} | {What it's responsible for} | {Modules or containers it calls} |
| {Module B} | {What it's responsible for} | {Modules or containers it calls} |

**APIs**

- **{Module A}: {operation}:** {What it does, in a sentence}
  - **Inputs:** {What it takes}
  - **Returns:** {What it gives back}
  - **Behavior:** {Rules that matter: validation, errors, retries, idempotency, ordering, limits}
- **{Module A}: {another operation}:** {...}
- **{Module B}: {operation}:** {...}

### 3.4 Key flows

1. **{Flow name}:** {Step-by-step path of a request through the containers and modules}

### 3.5 Data storage

| Data | Stored in | Why there |
|---|---|---|
| {What} | {Where} | {Reason} |

### 3.6 Capacity math

{Rough numbers: requests per second, storage size and growth, cache size, and what each component must handle.}

## 4. Alternatives considered

- **{Decision}:** chose {option} over {other option} because {reason}. Gives up {cost}.

## 5. Failure handling and observability

- **{Failure: e.g. cache goes down}:** {What happens, and what the design does about it}
- **Observability:** {What's measured or logged to see the system's health}

## 6. Measurement plan

| Requirement | Test | Pass line |
|---|---|---|
| Baseline | {Same load, against an endpoint that does no work} | None: shows how much of a result is the laptop |
| {Requirement} | {How it's tested: load, rate, duration, failure injected} | {Number} |

## 7. Results and reflection

*Filled in after the build.*

| Requirement | Target | Measured | Result |
|---|---|---|---|
| Baseline | None | {Measured} | |
| {Requirement} | {Target} | {Measured} | {pass / fail} |

{What surprised you, what you'd change, and why.}
