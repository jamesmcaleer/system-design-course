# Diagram style

Diagrams are Mermaid flowcharts, readable on dark and light pages.

## Shapes and arrows

- Use a rectangle for everything, except a cylinder for anything that stores data, including caches.
- Say what each box is in its label: "Orders (queue)", "Stripe (external)", "Customer (person)".
- Label the arrows. Point them from whoever starts the interaction.
- A dashed arrow means the caller doesn't wait. Add a one-line note under any diagram that uses one.

## Colors

Color shows what kind of thing a box is. It's optional: the labels must make sense without it.

| Color | Class | Used for |
|---|---|---|
| Gray | `person` | People and their devices |
| Blue | `service` | Anything you build or run that does work: servers, workers, load balancers |
| Green | `store` | Anything that stores data: databases, caches |
| Yellow | `async` | Queues and event streams |
| Pink | `external` | Systems someone else runs |

- Keep the `33` at the end of each fill. It makes the box see-through, so it suits both modes.
- Don't set text colors, arrow colors or a Mermaid theme. The page's light or dark mode sets those.

## Example

```mermaid
flowchart LR
  customer["Customer (person)"]:::person
  api["API server"]:::service
  db[("Database")]:::store
  queue["Orders (queue)"]:::async
  worker["Worker"]:::service
  pay["Stripe (external)"]:::external

  customer -->|places order| api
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
