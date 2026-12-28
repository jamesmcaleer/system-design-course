---
name: create-lab
description: Create the lab repo for the current lab from the lab template. Use after the rubric is sealed, when the student is ready to start the lab.
---

# Create the lab repo

1. Read the lab number and title from `units/NN-unit-title/lab.md`.
2. Create the folder `../labs/system-design-lab-NN-lab-title`.
3. Copy everything in `course/lab-template/` into it, including hidden files. Rename `builder-CLAUDE.md` to `CLAUDE.md`.
4. Fill in the lab's number and title in `README.md`.
5. Copy nothing else from the course repo. Never copy the lab brief.
6. Initialize git, commit, and create a public GitHub repo with the same name. Push.
7. Add the GitHub link and the local folder path under "Lab repo" in `lab.md`.
8. Add the GitHub link to the unit's row in the course README's Units table.
9. Tell the student to open a new session in the lab folder.
