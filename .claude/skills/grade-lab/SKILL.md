---
name: grade-lab
description: Grade the current lab against its sealed rubric and discuss the results with the student. Use in the grading lesson, once the student says the lab is done.
---

# Grade the lab

## Prepare

1. Find the lab repo under "Lab repo" in `units/NN-unit-title/lab.md`. Record its current commit under "Grade".
2. Read the rubric in `sealed/lab-NN-rubric.md` (on a regrade, `units/NN-unit-title/rubric.md`), `course/grading-scale.md`, the lab brief and spec changes in `lab.md`, and the lab repo's design doc, code and `notes/`.
3. Run the lab repo's "How to run" and "How to verify" exactly as written. Compare the results with the ones the student reported.
4. Run the rubric's tests. Write any test scripts in `units/NN-unit-title/grading/`. Don't change the lab repo.
5. Mark each target met, missed or excused. Excuse a miss only when the baseline, run under the same load, is slow enough to explain it. Use the changed spec where there is one.
6. Rate each skill 1–4 using `course/grading-scale.md` and the rubric's notes. Give one line of evidence per rating. Mark a skill "not rated" if the lab doesn't test it.
7. Set the verdict. `pass` when every target is met or excused, skills 1 and 2 are 3 or higher, and no other skill is a 1. Otherwise `revise`.

## Discuss

- The student may walk through their work first. Listen; it isn't graded.
- Discuss any open questions in the lab repo's `notes/`.
- Raise missed targets and skills rated 1 or 2 as questions, one per turn. Start with whatever forces a `revise`. Let the student reason before you explain.
- Raise large differences from the student's reported results as questions.
- Don't show the rubric, the ratings or the verdict until these have been discussed.
- Then show the rubric, each target's result, each skill's rating with its evidence, and the verdict.

## Record

1. Under "Grade" in `lab.md`, write the commit, the verdict, each target's result, each skill's rating, and one line on how the discussion of each weak spot went. On a regrade, replace the old grade and mark the new one `Revision {N}`, with the date.
2. Move the rubric from `sealed/` to `units/NN-unit-title/rubric.md`.
3. On `revise`: the student updates the design doc, the builder rebuilds, and the student runs `/grade-lab` again.
