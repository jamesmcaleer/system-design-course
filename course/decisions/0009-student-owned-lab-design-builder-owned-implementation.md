# 9. Student-owned lab design, builder-owned implementation

Date: 2026-12-27

## Status

Accepted

## Context

The course teaches system design, and the student directs an AI builder instead of writing the code. An AI builder will readily fill gaps in a design with reasonable choices. When that happens, the student doesn't notice the gap, and the finished system no longer shows what the student can design.

Specifying every line of the implementation would take too long and isn't the skill being taught.

## Options considered

- **The builder fills gaps and suggests improvements.** This is faster and closer to everyday work with AI. Not chosen because it hides what the student missed.
- **The student specifies everything, including the code inside modules.** Nothing would be left to the builder. Not chosen because it moves the time from design to implementation.
- **A line between design and implementation.** Chosen. The student decides everything that shapes the system, and the builder handles the rest.

## Decision

We will make the student responsible for the design, down to the modules and their high-level APIs. The builder will implement what's inside the modules and list the implementation choices it makes.

When the design doc is unclear, the builder will name the gap and ask, without recommending an answer. The student will answer by updating the doc. The builder will work in small steps, and the student will review each one, including the code.

The builder won't see the lab brief, judge the design, or correct mistakes in the student's notes and diagrams.

## Consequences

- The finished system reflects the student's design, including its mistakes.
- The builder's questions show the student where the design is incomplete.
- Labs are slower than letting the builder decide.
- The builder may build something it could tell won't meet the targets, since it can't see them unless they're in the design doc.
- The line between design and implementation isn't always clear, so the builder has to use judgment.
