# Course setup checklist

What has to be done before Unit 1 starts, with the open questions under each item. Setup is done when every box is checked.

## Next session

Start by reading this checklist and the ADRs in `course/decisions/`. Next: run `/start-lesson` in a new session to begin Unit 0, lesson 1.

## Done

- [x] **Topic map:** every topic rated and tagged core, mention, or later. See [topic-map.md](topic-map.md).
- [x] **End state:** what the student can do by the end. See [course/end-state.md](../../course/end-state.md).
- [x] **Units draft:** 7 units plus a capstone, with hours and lab sizes. Now in [course/roadmap.md](../../course/roadmap.md).
- [x] **Textbook decision:** not used (ADR 1).

## To do

- [x] **Lesson design:** ADR 3 and `start-lesson`. Lab prep ends with the normal understanding check.
  - Parked: test whether Mermaid renders in the VS Code extension's chat.
- [x] **Skills and the teacher's `CLAUDE.md`:** all six skills drafted (`start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab`, `grade-lab`); `seal-lab-rubric` tested on a sample lab brief.
- [x] **Repo and persistence:** layout, lesson records, `lab.md` and templates decided (ADRs 4, 7, 8, 13). README progress is a banner drawn by `course/banner/banner.py`, refreshed by `wrap-lesson`; no heatmap, no Action.
- [x] **Labs that test choosing a pattern:** one target per lab that the unit's pattern doesn't solve, from Unit 2 on (ADR 8).
- [x] **Labs:** flow, lab brief, builder, design doc, lab template, mid-lab questions and lab notes decided (ADRs 2, 7–12). Laptop-scale numbers with capped containers.
- [x] **Rubric rework:** targets met/missed plus five skills rated 1–4 and the pass rule (ADR 14), levels in [course/grading-scale.md](../../course/grading-scale.md), and a baseline run to account for noisy Docker timings.
- [x] **Test `seal-lab-rubric`:** three runs on a throwaway brief. It now checks the brief for problems before writing, and lists only 3–5 behaviors under skill 4.
- [x] **Grading:** rubric authoring and public rubrics (ADR 13), pass rule (ADR 14), grading flow and conversation (`grade-lab`).
- [x] **Diagram style guide:** C4 zoom levels and sketch-to-Mermaid flow (ADR 12), and shapes, arrows and colors in [diagram-style.md](../../course/lab-template/diagram-style.md). Every lab repo gets a copy.
- [x] **Design work, day to day:** design docs vs. RFCs, ADRs and specs; Google's model adopted for labs (ADR 11); C4 for diagrams (ADR 12); planning and doc-to-code walkthroughs done.
- [x] **Roadmap:** all 7 units and the capstone planned in `course/roadmap.md`, with dates and breaks (ADR 2). Recalibrate after units 1–2.
- [x] **Docker hello world:** a first look at images, containers, ports, volumes and Compose. Taught properly in Unit 0's walkthrough.

## Wrap up setup

In order, once everything above is done:

- [x] **Clean up draft decisions:** replaced by the ADRs and deleted.
- [x] **Write the ADRs:** 14 ADRs and a template in [course/decisions/](../../course/decisions/).
- [x] **Move rules that live only in Unit 0 files** to a permanent place: how to present case studies, testable lab targets and Toxiproxy are now in `start-lesson`.
- [x] **Clean up the setup files:** kept this checklist and the topic map, now in `course/setup/`. Tasks for later in the course moved to `notes/`.
- [x] **Finish the README** so anyone can use the repo: prerequisites, how to start, personal details kept minimal.
- [x] **Make Unit 0 a real unit:** in the roadmap, README and banner, with the setup files moved out of `units/`.
- [ ] **Run Unit 0:** use the real skills from start to grade, with a real lab repo. Then improve the skills based on what we find.
- [ ] **Fresh review of the whole repo** by a subagent: conflicts, contradictions, whether everything serves the goals.
  - Check that every skill or process that creates or edits a document has a valid template, and that its instructions say where to find it.
- [ ] **Remove the setup notice** from `CLAUDE.md`, and update the README status. ADRs are locked from then on.

## Found during Unit 0

Problems with the skills, templates and rules, noted during lessons and fixed between them.

- [ ] **Concept lessons don't step back to the big picture** (lesson 1): one scenario took the whole lesson, and the general takeaways came only when the student asked. `start-lesson` has no step for them.
- [ ] **Diagrams end up in two places** (lesson 2): `.mmd` files in `diagrams/` show only code when opened in the editor, so the diagrams were also embedded in the design doc. The two copies can drift apart. Decide where a diagram lives when a doc uses it.
- [ ] **The walkthrough built too much at once** (lesson 2): the teacher wrote every endpoint in one step, before teaching what was in them (queries, transactions). Build one small piece at a time, explain it, and let the student direct the next one. The student needs to practice directing a builder, because that's what they do in the lab.
- [ ] **The design doc wasn't stress-tested before building** (lesson 2): several decisions, like the filters and what `get_items` returns, were settled only once the build reached them. In real work, a doc gets challenged until it can be built from. Decide how walkthroughs should do this. In labs, AI still can't critique the design before grading (`start-lesson`).
- [ ] **Finding the right balance with an AI builder isn't a stated goal** (lesson 2): the student wants to use walkthroughs to find out how much to direct, how much to do by hand, and how to stay close enough to know what the code looks like. Consider adding it to `course/end-state.md`.
