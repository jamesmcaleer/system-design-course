# Unit 0 checklist

What Unit 0 has to produce before Unit 1 starts, with the open questions under each item. Unit 0 is done when every box is checked.

## Before the next session

Run in a terminal after exiting the current Claude Code session, then start the next session from `~/Programming/School/2027-Spring/sd101/system-design-course`:

```
cd ~/Programming/School/2027-Spring
mkdir -p sd101/labs
mv system-design-course sd101/
mv ~/.claude/projects/-Users-jmac-Programming-School-2027-Spring-system-design-course \
   ~/.claude/projects/-Users-jmac-Programming-School-2027-Spring-sd101-system-design-course
```
Never put a `CLAUDE.md` in `sd101/`.

## Next session

Start by reading this checklist and `draft-decisions.md`. Suggested order: diagram style guide → README progress → Docker hello world → wrap up Unit 0.

Test material for the lab skills: `test-lab/lab.md` is a sample lab brief, and `sealed/lab-test-rubric.md` (local only, gitignored) is the rubric `seal-lab-rubric` wrote for it. Use them to test `grade-lab` before Unit 1.

## Done

- [x] **Topic map:** every topic rated and tagged core, mention, or later. See [topic-map.md](topic-map.md).
- [x] **End state:** what the student can do by the end. See [end-state.md](end-state.md).
- [x] **Units draft:** 7 units plus a capstone, with hours and lab sizes. See [units-draft.md](units-draft.md).
- [x] **Textbook decision:** not used (D26).

## To do

- [x] **Lesson design:** D27–D29, [lesson-design.md](lesson-design.md). Lab prep ends with the normal understanding check.
  - Parked: test whether Mermaid renders in the VS Code extension's chat.
- [x] **Skills and the teacher's `CLAUDE.md`:** all six skills drafted (`start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab`, `grade-lab`); `seal-lab-rubric` tested on a sample lab brief.
- [ ] **Repo and persistence:** layout, lesson records, `lab.md` and templates decided (D30–D33, D43, D46–D48).
  - Remaining: README progress (heatmap, completion indicator, Action vs. by hand). Missed planned dates show in the README with no other penalty. Aim for tamper-evident, not tamper-proof: base status on GitHub's server-side timestamps (like push times), not commit dates.
- [x] **Labs:** flow, lab brief, builder, design doc, lab template, mid-lab questions and lab notes decided (D36–D43, D46, D48, D51). Laptop-scale numbers with capped containers (see [lab-environment.md](lab-environment.md)).
- [x] **Grading:** rubric authoring (D44), pass rule (D45), public rubrics (D47), grading flow and conversation (D49, D50).
- [ ] **Diagram style guide:** C4 zoom levels decided (D41). Remaining: colors, shapes, Mermaid vs. Excalidraw; shared with the lab template.
- [x] **Design work, day to day:** design docs vs. RFCs, ADRs and specs; Google's model adopted for labs (D40); C4 for diagrams (D41); planning and doc-to-code walkthroughs done.
- [x] **Roadmap:** all 7 units and the capstone planned in `course/roadmap.md`, with dates and breaks (D53, D54). Recalibrate after units 1–2.
- [ ] **Docker hello world**
- [ ] **Wrap up Unit 0:** turn settled draft decisions into ADRs, write the README index, remove the Unit 0 notice from `CLAUDE.md`.
  - Make the repo usable by anyone: a public-facing README with prerequisites (including basic operating systems concepts), and personal details kept minimal.
  - Have a fresh subagent review the whole repo (skills, `CLAUDE.md` files, Markdown): find conflicts and contradictions, check everything serves the course's goal, and see whether it can state that goal on its own.
