# Draft decisions

Mock ADRs: decisions that feel settled but can still change during Unit 0. When one is final, it becomes a numbered ADR in [course/decisions/](../../course/decisions/) and is removed from this list.

Format: **Decision.** Why. *Gives up:* what it costs.

## Course structure

**D1. The lesson is the atomic unit.** A unit contains many lessons. A Claude session lasts at least one lesson; a lesson takes as long as it takes. Sessions start with fresh context, so the repo has to make picking up the next lesson easy. *Gives up:* tracking time spent per lesson.

**D2. Unit shape: intro lesson → concept lessons → walkthrough lesson → lab prep lesson → lab → grading lesson.** It's gradual release ("I do, we do, you do"): learn, build together, then build solo. *Gives up:* a lab in the middle of each unit.

**D3. Every lesson has drills.** Drills are practical, interactive applications of a concept ("how would we build this one component?"), not production quality. In walkthrough lessons, the drills are build steps. *Gives up:* pure-theory lessons.

**D4. Lessons are planned in the roadmap and can be split or merged at runtime.** The intro to each unit is itself a planned lesson, so no special rule is needed for it. Changes are recorded in the log. *Gives up:* fully improvised lessons.

**D5. The walkthrough and lab prep have separate jobs.** The walkthrough teaches how the technology works inside a running system, and builds something *next to* the lab, not the lab itself. Lab prep covers what the lab asks: expanding the lab plan from the roadmap, environment setup, and a design review. Nothing is taught twice. *Gives up:* one combined lesson.

## Labs and grading

**D6. Each lab is its own repo, created from a lab template and linked from its unit folder.** Claude Code loads `CLAUDE.md` files from parent folders, so a lab inside the course repo would see course context. The template carries the builder's `CLAUDE.md`, a `notes/` folder (for questions to bring to the grading lesson), and a copy of the diagram style guide. *Gives up:* one repo holding everything.

**D7. Lab rubrics are sealed.** The rubric is written before the lab, only its hash is committed, and it's revealed after grading, so learning comes from finding mistakes rather than reading the answer first. A subagent writes the rubric so the teacher session never sees it and can't leak it. Rubric creation follows written authoring rules (format, what gets graded, how tests run). *Gives up:* knowing the criteria up front.

**D8. Lab prep order: expand the lab plan → seal the rubric → create the lab repo.** The design review in lab prep is question-only: the teacher may ask, not suggest designs. The lab prep session can stay open during the lab for questions. *Gives up:* design help from the teacher during the lab.

**D9. In the grading lesson, the student defends their choices before the rubric is revealed.** *Gives up:* nothing significant.

**D10. Redos go through the student.** The student revises the design doc, the builder rebuilds, and the lab is graded again. The teacher explains but doesn't fix. *Gives up:* faster redos.

## Roles and skills

**D11. No teacher or builder skills.** Each role lives in its repo's `CLAUDE.md`: the course repo is the teacher, the lab template is the builder. *Gives up:* switching roles inside one repo.

**D12. The teacher probes hard.** It asks "why" and "what breaks if…", doesn't accept "yeah, I get it", and records shaky explanations at wrap-up. *Gives up:* comfortable lessons.

**D13. `start-lesson` carries the lesson flow; `CLAUDE.md` carries role and style.** Lesson flow (warm-up, overview, concepts with explain-backs, drills, check) only matters during a lesson, so it loads with the skill. No separate teach or drill skills. *Gives up:* invoking drills as a command (asking for one in plain words still works).

**D14. Skills cover procedures only.** Working list, names still open: `start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab`, `grade-lab`. Notes need no skill, only a convention in `CLAUDE.md`.

## Repo and persistence

**D15. Notes live in a folder, one file per topic.** *Gives up:* one place to scan.

**D16. A diagram style guide exists and is shared by the course repo and the lab template.** Its contents are undecided. *Gives up:* nothing.

**D17. The topic map is temporary.** It lives in `units/00-unit-zero/`, not the permanent structure.

**D18. Teacher mode is off during Unit 0.** Unit 0 designs the course collaboratively; the teacher role starts in Unit 1. *Gives up:* nothing.

**D19. Case studies come only from public sources**, across many companies.

## Course arc

**D20. Show the whole system early, then zoom in.** An early unit builds a low-resolution but working version of a complete system, so every later topic has a place on a map the student already knows. *Gives up:* starting with depth on any one component.

**D21. Each lab is a new problem, not one system that grows.** Each lab rebuilds a baseline system for a different use case (repeated practice), and its challenge is the new pattern. Labs can pick whatever problem best shows their pattern, including problems where some components don't belong. *Gives up:* the continuity of one system, and some time spent rebuilding the baseline in each lab.

**D22. Case studies run through the whole course,** inside lessons and understanding checks, starting at the low-resolution stage. They're not a phase saved for the end. *Gives up:* nothing significant.

**D23. Phase sequence:** see the whole system → one server, deep → scale it out (midpoint) → make it correct and decoupled → make it survive and operate → capstone. Phases aren't units; a phase can become one or more units. *Gives up:* topic-by-topic (textbook) order.

**D24. Lab size fits its purpose.** Small labs (U1, U3, U5) answer one question by measuring: no separate walkthrough (the concept lessons' drills cover it), short lab prep and grading. Full labs (U2, U4, U6, U7) use the whole walkthrough → prep → lab → grading sequence. Lab work is design, diagrams, directing the builder, reading code and measuring, not writing code. *Gives up:* uniform labs, and a walkthrough before small labs.

**D25. Seven units plus a capstone, with topics split into core, mention and later.** Correctness and async are merged into one unit with a shared lab. See [units-draft.md](units-draft.md). Plan to follow it, and revisit only after comparing the real hours from units 1–2. *Gives up:* covering every topic in depth, and separate units for correctness and async.

**D26. No textbook backbone.** *Designing Data-Intensive Applications* isn't used to structure the course; the topic map, end state and units draft do that. *Gives up:* a ready-made, well-tested topic order.

## Lessons

**D27. Lessons are problem first:** warm-up → problem → attempt → build on it and name the concept → explain → explain-back → drills → case study → understanding check → wrap-up. The flow and teaching pointers are guidance, left to the teacher's judgment. See [lesson-design.md](lesson-design.md). *Gives up:* the predictability of explaining first.

**D28. Case studies cite real public sources, checked on the web during the lesson.** *Gives up:* speed; a case study from memory would be faster but might be invented.

**D29. The understanding check covers this lesson; the warm-up covers older material.** Shaky answers are worked on before the lesson ends, not just recorded. *Gives up:* a fixed lesson length.

## Persistence

**D30. Each lesson's record lives in its unit folder (`units/NN-topic/lessons/MM-topic.md`); there's no separate `log/`.** The record is the log. Its front matter (`dates` lists every day worked, `hours` is the student's rough estimate, `status` is done or partial) feeds the heatmap and calibration. Sections: Covered (numbered, in lesson order, with concrete scenarios and numbers), Understanding (one line per topic: solid / shaky / missed / not assessed), Parked questions, Case studies, Diagrams. See [mock-lesson-record.md](mock-lesson-record.md). *Gives up:* one chronological folder.

**D31. Files are arranged for how Claude naturally works, not governed by lookup rules.** Descriptive filenames let a folder listing show what's relevant; Claude opens only what it needs (for example, an old record that makes a good warm-up). *Gives up:* guaranteed lookup behavior.

**D32. Templates live with the skill that uses them** (the lesson record template with `wrap-lesson`). The design doc template likely belongs in the lab template repo, pending the "design work, day to day" research. *Gives up:* one templates folder.

**D33. The roadmap is one file, `course/roadmap.md`, in a fixed format** (written at the top of the file): one section per unit with planned dates per unit, a numbered lesson list with type and status, record filenames taken from the lesson's number and title, and no sub-points added after the fact. *Gives up:* per-lesson dates.

**D34. Every unit opens with an intro lesson:** a high-level tour that names each of the unit's ideas and places it on the system map before going into detail. Lesson types: intro, concept, walkthrough, lab prep, lab, grading. *Gives up:* nothing significant.

**D35. Walkthroughs build a real system, built by the teacher,** in `units/NN-unit-title/walkthrough/`, starting with a design doc. The teacher walks the student through each step, keeps them involved with questions, and has them run and test it. The lab differs: the student designs and the builder builds. *Gives up:* the student designing in the walkthrough.
