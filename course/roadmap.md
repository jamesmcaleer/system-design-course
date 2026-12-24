# Roadmap

Lessons not planned yet. They'll be built in Unit 0 from the [units draft](../units/00-unit-zero/units-draft.md).

## Format

- One section per unit: `## Unit N: Title`, then a line `Planned: <start> – <end> · Lab: small|full`.
- Planned dates are per unit and can change. Revisit them after units 1 and 2.
- Lessons are a numbered list: `N. **Title** · type · status`, with sub-points as needed.
- Types: `intro`, `concept`, `walkthrough`, `lab prep`, `grading`. Lesson 1 of every unit is the `intro`.
- Status: `todo`, `partial`, `done`. The next lesson is the first one that isn't `done`.
- A lesson's record is `units/NN-unit-title/lessons/MM-lesson-title.md`, from its number and title in kebab case.
- Don't add sub-points when a lesson covers more than planned. Extra detail goes in the lesson record.
- The lab itself happens in its own repo and isn't listed. Its progress lives in the unit's `lab.md`. After `lab prep`, the next lesson is `grading`.

Example:

```markdown
## Unit 1: Anatomy of a system
Planned: Jan 19 – Jan 29 · Lab: small

1. **The whole system at low resolution** · intro · done
   - Life of a request, end to end
   - Every box: what it does, why it's there
2. **Latency, throughput and percentiles** · concept · partial
3. **Lab prep: baseline system** · lab prep · todo
4. **Grading** · grading · todo
```
