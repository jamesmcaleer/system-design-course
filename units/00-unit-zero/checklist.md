# Unit 0 checklist

What Unit 0 has to produce before Unit 1 starts, with the open questions under each item. Unit 0 is done when every box is checked.

## Next session

Start by reading this checklist and `draft-decisions.md`. Suggested order: test `grade-lab` → wrap up Unit 0.

## Done

- [x] **Topic map:** every topic rated and tagged core, mention, or later. See [topic-map.md](topic-map.md).
- [x] **End state:** what the student can do by the end. See [course/end-state.md](../../course/end-state.md).
- [x] **Units draft:** 7 units plus a capstone, with hours and lab sizes. See [units-draft.md](units-draft.md).
- [x] **Textbook decision:** not used (D26).

## To do

- [x] **Lesson design:** D27–D29, [lesson-design.md](lesson-design.md). Lab prep ends with the normal understanding check.
  - Parked: test whether Mermaid renders in the VS Code extension's chat.
- [x] **Skills and the teacher's `CLAUDE.md`:** all six skills drafted (`start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab`, `grade-lab`); `seal-lab-rubric` tested on a sample lab brief.
- [x] **Repo and persistence:** layout, lesson records, `lab.md` and templates decided (D30–D33, D43, D46–D48). README progress is a banner drawn by `course/banner/banner.py`, refreshed by `wrap-lesson`; no heatmap, no Action.
- [x] **Labs that test choosing a pattern:** one target per lab that the unit's pattern doesn't solve, from Unit 2 on (D55).
- [x] **Labs:** flow, lab brief, builder, design doc, lab template, mid-lab questions and lab notes decided (D36–D43, D46, D48, D51). Laptop-scale numbers with capped containers (see [lab-environment.md](lab-environment.md)).
- [x] **Rubric rework:** targets met/missed plus five skills rated 1–4 (D56), pass rule (D57), levels in [course/grading-scale.md](../../course/grading-scale.md), and a baseline run to account for noisy Docker timings.
- [x] **Test `seal-lab-rubric`:** three runs on a throwaway brief. It now checks the brief for problems before writing, and lists only 3–5 behaviors under skill 4.
- [ ] **Test `grade-lab`** on a throwaway build.
  - Ready: the brief `private/test-lab/lab.md` and its rubric `sealed/lab-test-rubric.md` (both local only).
  - Claude builds a small version of the lab in `../labs/`, from the lab template: design doc, code, "How to run", "How to verify", baseline run and results.
  - Plant a few mistakes, and give the student the list before grading. Keep it out of the repo and the build, so the grading session can't read it. Include a missed target, a weak justification in the design doc, and a reported result that doesn't match the tests.
  - Link the build under "Lab repo" in the brief. Run `grade-lab` in a fresh session that isn't told about the mistakes, pointing it to the test paths.
  - Check that it finds the mistakes, gives sensible ratings, applies the pass rule, and doesn't show the verdict early.
  - Fix the skill if needed, then delete the build, brief and rubric.
- [x] **Grading:** rubric authoring (D44), pass rule (D57), public rubrics (D47), grading flow and conversation (D49, D50).
- [x] **Diagram style guide:** C4 zoom levels (D41), sketch-to-Mermaid flow (D59), and shapes, arrows and colors in [diagram-style.md](../../course/lab-template/diagram-style.md). Every lab repo gets a copy.
- [x] **Design work, day to day:** design docs vs. RFCs, ADRs and specs; Google's model adopted for labs (D40); C4 for diagrams (D41); planning and doc-to-code walkthroughs done.
- [x] **Roadmap:** all 7 units and the capstone planned in `course/roadmap.md`, with dates and breaks (D53, D54). Recalibrate after units 1–2.
- [x] **Docker hello world:** images, containers, ports, volumes and Compose.

## Wrap up Unit 0

In order, once everything above is done:

- [ ] **Clean up draft decisions:** delete superseded ones, merge overlaps, fix contradictions.
- [ ] **Write the ADRs:** turn only the decisions that still matter into numbered ADRs in `course/decisions/`.
- [ ] **Move rules that live only in Unit 0 files** to a permanent place: no AI design help during labs (D42), predict a case study before the reveal (`lesson-design.md`), lab environment notes.
- [ ] **Clean up `units/00-unit-zero/`:** decide what to keep, archive or delete. Fix links to it from the README and roadmap.
- [ ] **Finish the README** so anyone can use the repo: prerequisites (including basic operating systems concepts), how to start, personal details kept minimal.
- [ ] **Dry-run the skills:** start, check and wrap a throwaway lesson, then undo it.
- [ ] **Fresh review of the whole repo** by a subagent: conflicts, contradictions, whether everything serves the goals.
- [ ] **Remove the Unit 0 notice** from `CLAUDE.md`, and update the README status.

## After Unit 2

- [ ] Compare logged hours to the estimates and re-plan the remaining units. Candidate: merge Unit 4's lessons 4 and 5.

## Before the capstone

- [ ] Design it as a project, not a unit: less structure, and the student sets up the repo and resources. Decide what the skills and roadmap need for that.
