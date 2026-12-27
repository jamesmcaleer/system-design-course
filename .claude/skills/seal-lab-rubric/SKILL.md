---
name: seal-lab-rubric
description: Have a subagent write the sealed grading rubric for the current lab. Use when the lab brief is final.
---

# Seal the lab rubric

1. Confirm the lab brief in `units/NN-unit-title/lab.md` is final.
2. Spawn a subagent. Give it the contents of `subagent.md`, the path to `lab.md`, and the rubric path `sealed/lab-NN-rubric.md`.
3. If it reports problems with the brief instead, fix them with the student and go back to step 1.
4. Do NOT read the rubric. Do NOT ask the subagent about its contents.
5. Tell the student the rubric is sealed.
