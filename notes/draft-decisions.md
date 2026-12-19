# Draft decisions

Mock ADRs: decisions that feel settled but can still change during Unit 0. When one is final, it becomes a numbered ADR in [course/decisions/](../course/decisions/) and is removed from this list.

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
