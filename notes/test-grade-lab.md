# Test `grade-lab` on a practice lab

Do this before Unit 1's grading lesson.

The goal is to check that `grade-lab` finds mistakes we planted on purpose. The lab brief, `private/test-lab/lab.md`, and its rubric, `sealed/lab-test-rubric.md`, are ready. Both exist only on the student's Mac.

1. The agent builds a small version of the lab in `../labs/`, from the lab template. It includes the design doc, the code, "How to run", "How to verify", a baseline run and the results.
2. The agent plants a few mistakes in it: a missed target, a weak justification in the design doc, and a reported result that doesn't match the tests.
3. The agent gives the student the list of mistakes. The list stays out of the repo and the build, so the grading session can't read it.
4. Add the build's location under "Lab repo" in the brief.
5. Run `grade-lab` in a new session. Give it the test paths, but don't tell it about the mistakes.
6. Check that it finds the mistakes, gives sensible ratings, applies the pass rule, and doesn't show the verdict early.
7. Fix the skill if needed. Then delete the build, the brief and the rubric.
