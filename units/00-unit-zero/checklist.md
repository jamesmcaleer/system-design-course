# Unit 0 checklist

What Unit 0 has to produce before Unit 1 starts, with the open questions under each item. Unit 0 is done when every box is checked.

## Done

- [x] **Topic map:** every topic rated and tagged core, mention, or later. See [topic-map.md](topic-map.md).
- [x] **End state:** what the student can do by the end. See [end-state.md](end-state.md).
- [x] **Units draft:** 7 units plus a capstone, with hours and lab sizes. See [units-draft.md](units-draft.md).
- [x] **Textbook decision:** not used (D26).

## To do

- [ ] **Lesson design:** mostly done (D27–D29, [lesson-design.md](lesson-design.md)).
  - Is a check for understanding needed in lab prep?
  - Test whether Mermaid renders in the VS Code extension's chat.
- [ ] **Skills and the teacher's `CLAUDE.md`:** lesson skills (`start-lesson`, `check-understanding`, `wrap-lesson`) and the teacher's `CLAUDE.md` drafted.
  - Remaining: lab skills (`seal-lab-rubric`, `create-lab`, `grade-lab`), with the labs item.
- [ ] **Repo and persistence:** layout and lesson records decided (D30–D32).
  - Remaining: what `lab.md` holds (with the labs item).
  - Templates: design doc and lab README. Model them on real-world examples first.
  - README progress: heatmap, completion indicator, Action vs. by hand.
- [ ] **Labs**
  - Fill in `start-lesson`'s lab prep, lab and grading sections.
  - Deliverable decided: the design doc (D40), plus the built system and its results.
  - Lab template lives in `course/lab-template/` (D46): `builder-CLAUDE.md`, `design-doc.md`, `notes/`.
  - How lab notes flow back to the teacher.
  - Simulated vs. real scale.
- [ ] **Grading**
  - Pass rule decided (D45). Remaining: what `grade-lab` writes and where.
  - Rubric authoring rules and format drafted in `seal-lab-rubric/subagent.md` (D44).
- [ ] **Diagram style guide:** C4 zoom levels decided (D41). Remaining: colors, shapes, Mermaid vs. Excalidraw; shared with the lab template.
- [x] **Design work, day to day:** design docs vs. RFCs, ADRs and specs; Google's model adopted for labs (D40); C4 for diagrams (D41); planning and doc-to-code walkthroughs done.
- [ ] **Roadmap:** the lessons inside each unit, with dates.
  - Plan around the OS class's syllabus: don't re-teach OS internals, connect them to the system level.
  - Capstone scope.
- [ ] **Docker hello world**
- [ ] **Wrap up Unit 0:** turn settled draft decisions into ADRs, write the README index, remove the Unit 0 notice from `CLAUDE.md`.
  - After ending the Unit 0 session, move the course into `sd101/` (a plain folder, not a git repo) next to a `labs/` folder, and rename the Claude Code project folder so memories carry over:
    ```
    cd ~/Programming/School/2027-Spring
    mkdir -p sd101/labs
    mv system-design-course sd101/
    mv ~/.claude/projects/-Users-jmac-Programming-School-2027-Spring-system-design-course \
       ~/.claude/projects/-Users-jmac-Programming-School-2027-Spring-sd101-system-design-course
    ```
    Never put a `CLAUDE.md` in `sd101/`.
  - Have a fresh subagent review the whole repo (skills, `CLAUDE.md` files, Markdown): find conflicts and contradictions, check everything serves the course's goal, and see whether it can state that goal on its own.
