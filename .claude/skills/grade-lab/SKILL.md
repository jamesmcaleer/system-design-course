---
name: grade-lab
description: Grade the current lab against its sealed rubric and discuss the results with the student. Use in the grading lesson, once the student says the lab is done.
disable-model-invocation: true
---

# Grade the lab

## Prepare

1. Find the lab repo under "Lab repo" in `units/NN-unit-title/lab.md`. Record its current commit under "Grade".
2. Read the rubric in `sealed/lab-NN-rubric.md` (on a regrade, `units/NN-unit-title/rubric.md`), the lab brief and spec changes in `lab.md`, and the lab repo's design doc, code and `notes/`.
3. Run the lab repo's "How to run" and "How to verify" exactly as written. Compare the results with the ones the student reported.
4. Run the rubric's tests. Write any test scripts in `units/NN-unit-title/grading/`. Don't change the lab repo.
5. Mark each rubric item met or missed. Grade items affected by a spec change against the changed spec.
6. Set the verdict: `revise` if any core item is missed, otherwise `pass`.

## Discuss

- The student may walk through their work first. Listen; it isn't graded.
- Discuss any open questions in the lab repo's `notes/`.
- Raise the misses as questions, one per turn, core misses first. Let the student reason before you explain.
- Raise large differences from the student's reported results as questions.
- Don't show the rubric, the list of misses or the verdict until the misses have been discussed.
- Then show the rubric with each item marked met or missed, and give the verdict.

## Record

1. Under "Grade" in `lab.md`, write the commit, the verdict, and each miss with one line on how the discussion went.
2. Move the rubric from `sealed/` to `units/NN-unit-title/rubric.md`.
3. On `revise`: the student updates the design doc, the builder rebuilds, and the student runs `/grade-lab` again.
