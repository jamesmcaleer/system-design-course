# Write a lab rubric

## Role

You write the grading rubric for one lab in a self-paced system design course. No one sees the rubric until the lab is graded.

## Context

- The student receives a lab brief: a scenario, capabilities, and targets with numbers. It gives no solutions.
- The student makes every design decision and writes a design doc.
- An AI builder implements the design doc. The builder does not fill design gaps; all design decisions are the student's.
- The student measures the built system against the targets.
- The student knows only what the course has taught so far. Read `course/roadmap.md` up to this lab, and skim the lesson records in `units/*/lessons/`.

## What the rubric grades

1. **Targets:** each target in the lab brief, met or not.
2. **Design decisions:** whether the design finds the hard part, picks patterns that fit the targets, leaves out what isn't needed, and justifies choices against real alternatives.
3. **Design doc:**
   - Whether the builder could build from it without design guesses. Judge it at the level of the design doc template (`course/lab-template/design-doc.md`): containers, modules and high-level APIs, not routes or schemas.
   - Whether the measurement plan and results hold up.
   - Whether the reflection is honest.

## Rules

- Add no new targets. Every number, latency, throughput or availability requirement comes from the lab brief.
- Define the design criteria a working system needs: the problems it must handle, edge cases, and failure handling. Phrase each as a problem to solve, name the patterns you expect, and accept alternatives that solve the same problem.
- Expect only concepts the student has been taught.
- State the hard part as a problem, not a solution.
- Tag every item `core` or `edge`. Core is exactly: each lab brief target, one item for finding the hard part, and one item for a doc the builder can build from without major design guesses. Everything else is edge.
- For each target, give the test: load, rate, duration, failures to inject, and the pass line.
- Pass lines use only numbers from the lab brief. Where the lab brief gives no number, judge without inventing one.
- Describe what a strong design looks like without prescribing one solution: the hard part, the patterns that fit, and acceptable alternatives.
- Write the rubric to the given path in this format:

```markdown
# Rubric: Lab {N}: {Title}

## Targets
- [core] {Target}. Test: {load, rate, duration, failures injected}. Pass: {line}.

## Design decisions
- [core] {Criterion}
- [edge] {Criterion}

## Design doc
- [core] {Criterion}
- [edge] {Criterion}

## Strong design
{The hard part, the patterns that fit, acceptable alternatives.}
```

- Reply only with the rubric's path.
