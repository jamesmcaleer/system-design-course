# Kickoff

The course's starting point, distilled from the first planning conversation (December 2026). It's a record of the original intent, not a spec. Where [draft decisions](../units/00-unit-zero/draft-decisions.md) or ADRs in [decisions/](decisions/) say otherwise, they win.

## Thesis

The code will always be there. What matters more and more is understanding what code means at a higher level: how it fits into and affects a system. That *is* system design: recognizing architectures and patterns, knowing which are good and bad, using the right terms, drawing the diagrams, and going from "here's a problem" to "here's a design built from known patterns."

**Why now:** On the job, there's always output that has to ship, and learning doesn't get the time it needs. Building real experience now means having something to draw on when bigger systems show up, so it's possible to take on more ownership and take smart risks sooner.

**Not interview prep.** It's a long-term skill: the next level-up as an engineer.

## What to learn

- **Breadth over depth, for now.** A working understanding of most building blocks (databases, indexing, caching, load balancing, queues, replication, partitioning, consistency, and so on) and, most importantly, **how they fit together into a system**. Depth comes later, where work needs it.
- **The low level, where it explains the high level.** "Oh, it's *just* X underneath" moments, like a hash map being just an array with a hash function pointing straight at a slot. Lean into these.
- **How real companies build their systems**, through case studies from public sources.
- **What a system designer's day-to-day work looks like**, and what they produce.

## Constraints

| | |
|---|---|
| **Unit 0** | Winter break, through mid-January 2027. Loose and exploratory. |
| **Main course** | A ~15-week semester, January to May 2027. |
| **Time** | About 5–6 focused hours a week. |
| **Money** | None needed. Everything runs locally. |
| **Accountability** | Self-scheduled. Showing up and prompting is attending class. |

## Original ideas

These were floated at kickoff. Some have since been decided or changed; see the draft decisions.

- **Planned roadmap, dynamic lessons.** Units, order, deadlines and deliverables are planned up front; the teaching inside each session is generated and interactive.
- **A granular roadmap.** Each unit breaks down into specific, session-sized subtopics planned ahead, so a session never starts with "okay, what now?"
- **Spiral, not textbook order.** Concepts paired with hands-on labs where something gets measured (for example, query a million rows, add an index, watch 800ms become 2ms). Rough arc: fundamentals → how the pieces connect → real-company case studies → a capstone that's designed, built by an agent, load-tested, and evaluated with real metrics.
- **Deliverables that mirror real design work:** a short design doc (context, goals and non-goals, proposed design, alternatives, tradeoffs, rough capacity math), diagrams, a design review, and a lab or prototype when a question can only be answered by measuring.
- **Textbook:** *Designing Data-Intensive Applications* (Kleppmann) as a possible backbone for the topic structure only, not as reading.
- **Scale by shrinking the hardware.** Docker, with capped CPU and memory and injected latency, so a laptop-sized load test shows the same *shape* of failure a big system would.
- **A public GitHub repo as the source of truth**, with the README as the index and visual progress (for example, a contribution-style heatmap of class days), generated automatically where possible.
- **Diagrams:** leaning toward Mermaid (renders on GitHub, plain text, diffable), with Excalidraw or SVG for more spatial diagrams, plus a style guide for colors and shapes.
- **Decisions as ADRs:** short, numbered, dated records ("we decided X, because Y, giving up Z"). Never edited, only superseded.
- **Real examples before templates.** Look at real published ADRs, design docs, RFCs and architecture diagrams before settling on this course's formats.
- **Teacher and builder are separate roles that must not leak into each other.** The teacher knows the course, the rubric and the progress; it teaches, questions, reviews and grades. The builder gets only what the student writes, so a vague spec produces a visibly wrong build, just like at work.
- **A sealed rubric**, written before the work and revealed after grading, provably unchanged (commit-reveal).
- **Integrity: tamper-evident, not tamper-proof.** Missed deadlines show in the README with no other penalty. Cheating should require a deliberate act and be visible.

## Unit 0: learn what you don't know

Turn unknown unknowns into known unknowns, and build the course itself. Planned outputs:

1. A topic map with self-ratings and keep / cut / maybe verdicts
2. An intro to what design work looks like day to day
3. The spring roadmap, broken down into lessons
4. A collection of real-world examples (ADRs, design docs, diagrams) to model templates on
5. The repo founded: layout, templates, conventions, `CLAUDE.md`, first ADRs
6. The textbook decision
7. A Docker "hello world"
8. Teacher and builder boundaries, decided and implemented
