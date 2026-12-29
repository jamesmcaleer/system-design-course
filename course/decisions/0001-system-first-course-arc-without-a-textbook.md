# 1. System-first course arc without a textbook

Date: 2026-12-27

## Status

Accepted

## Context

The course covers many topics in about one semester, at 7–8 hours a week. Its goals, in `course/end-state.md`, are about whole systems: mapping them, reasoning about their failures, and choosing between alternatives.

Individual topics, such as caching or replication, make more sense once the student knows where they sit in a system. The topics also build on each other, so their order matters. There isn't time to cover all of them in depth.

## Options considered

- **Follow a textbook, such as *Designing Data-Intensive Applications*.** It offers a well-tested topic order. Not chosen because the course is built backwards from its own goals, which don't match one book.
- **Go topic by topic, in depth from the start.** Each topic would be complete before the next. Not chosen because the student wouldn't see how the parts fit together until late.
- **Show a whole system first, then go deeper into each part.** Chosen. Every later topic has a place in a system the student already knows.

## Decision

We will start with a short Unit 0 that introduces system design and how the course works. Unit 1 will show a complete, simple, working system. The units after it will go deeper in this order: one server, its database, scaling the servers, scaling the data, correctness and async work, and surviving production. A capstone will bring everything together.

We will have seven main units and a capstone. Correctness and async will share one unit and one lab. We will teach core topics in depth and give minor ones a brief mention.

We won't structure the course around a textbook. We won't re-plan the units until we can compare real hours with the estimates, after Unit 2.

## Consequences

- The student can place each new topic in a system from Unit 1 on.
- Unit 1 is broad and leaves many questions open until later units.
- Some topics are only mentioned, and others are left out.
- The topic order is our own and hasn't been tested. It may need to change after Unit 2.
