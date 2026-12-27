# 8. Outcome-only lab briefs

Date: 2026-12-27

## Status

Accepted

## Context

A lab brief tells the student what to build. If it names components or technologies, it gives away the design. If it's vague, the student can't tell whether the design works, and the lab can't be graded fairly.

Each lab also belongs to a unit, and the unit's topic hints at the answer. In a unit about caching, the student can guess that the lab needs a cache.

## Options considered

- **Guided briefs that name the components to use.** They're easier to follow. Not chosen because the student would practice building, not designing.
- **Open-ended briefs without numbers.** They leave the most freedom. Not chosen because there would be no way to prove that a design works.
- **Outcomes with numbers, and no solutions.** Chosen. The student has to work out what the numbers demand.

## Decision

We will write lab briefs that say what the system must do for its users, with numeric targets such as throughput, latency and availability. We won't name components, technologies or design choices that the student should make.

From Unit 2 on, each lab will include one target that the unit's own pattern doesn't solve. It will either need something from an earlier unit, or be simple enough that adding the pattern is a mistake. The student will know that such a target exists, but not which one it is.

## Consequences

- The student practices going from requirements to a design, and choosing when not to use a pattern.
- Every target can be tested, so results can be proved with measurements.
- Labs are harder, and the student may misread what a target demands.
- Briefs are harder to write. The numbers have to be realistic on a laptop, and the wording must not hint at a solution.
- The extra target makes each lab somewhat longer.
