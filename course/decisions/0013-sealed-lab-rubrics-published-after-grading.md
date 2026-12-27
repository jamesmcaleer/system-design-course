# 13. Sealed lab rubrics, published after grading

Date: 2026-12-27

## Status

Accepted

## Context

A rubric should be written before the lab, so that it isn't shaped by the result. But a rubric describes what a strong design looks like. If the student sees it, it gives away the answer. If the teacher sees it, it can influence how they answer questions during the lab.

This repo is public, and everything committed stays in its history.

## Options considered

- **Share the rubric before the lab.** The student would know exactly what's expected. Not chosen because it would reveal the hard part and the patterns that fit.
- **Write the rubric at grading time.** Nothing would need hiding. Not chosen because the finished lab could influence it.
- **Seal the rubric and publish a hash of it.** The hash would prove the rubric didn't change. Not chosen because it doesn't stop anyone from reading it, and tampering isn't a real risk here.
- **Seal the rubric and publish it after grading.** Chosen. It stays independent of both the lab's result and the teacher.

## Decision

We will have a subagent write the rubric once the lab brief is final, before the lab repo is created. The subagent will read the roadmap and lesson records, and expect only concepts that have been taught. If it finds a problem in the brief, it will report the problem before writing anything.

We will keep the rubric in `sealed/`, which git ignores. Only `grade-lab` will open it. After grading, we will move it to the unit's folder and commit it.

We won't add requirements to the rubric that aren't in the brief. The student will always know the targets and the general grading scale.

## Consequences

- The teacher can answer questions during a lab without knowing the rubric.
- The student knows the targets and the scale, but not what the rubric looks for in this lab.
- The seal relies on trust. The file is on the student's machine, and nothing prevents opening it.
- A sealed rubric isn't backed up by git, so losing the file means writing it again.
- A flaw in the rubric may not show up until grading.
