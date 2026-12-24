---
name: seal-lab-rubric
description: Have a subagent write the sealed grading rubric for the current lab. Use when the lab brief is final.
disable-model-invocation: true
---

# Seal the lab rubric

1. Confirm the lab brief in `units/NN-unit-title/lab.md` is final.
2. Spawn a subagent. Give it the contents of `subagent.md`, the path to `lab.md`, and the rubric path `sealed/lab-NN-rubric.md`.
3. Do NOT read the rubric. Do NOT ask the subagent about its contents.
4. Tell the student the rubric is sealed.
