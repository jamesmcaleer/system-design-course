# Draft decisions

Mock ADRs: decisions that feel settled but can still change during Unit 0. When one is final, it becomes a numbered ADR in [course/decisions/](../../course/decisions/) and is removed from this list.

Format: **Decision.** Why. *Gives up:* what it costs.

## Course structure

**D1. The lesson is the atomic unit.** A unit contains many lessons. A Claude session lasts at least one lesson; a lesson takes as long as it takes. Sessions start with fresh context, so the repo has to make picking up the next lesson easy. *Gives up:* tracking time spent per lesson.

**D2. Unit shape: intro lesson → concept lessons → walkthrough lesson → lab prep lesson → lab → grading.** It's gradual release ("I do, we do, you do"): learn, build together, then build solo. *Gives up:* a lab in the middle of each unit.

**D3. Every lesson has drills.** Drills are practical, interactive applications of a concept ("how would we build this one component?"), not production quality. In walkthrough lessons, the drills are build steps. *Gives up:* pure-theory lessons.

**D4. Lessons are planned in the roadmap and can be split or merged at runtime.** The intro to each unit is itself a planned lesson, so no special rule is needed for it. Changes are recorded in the log. *Gives up:* fully improvised lessons.

**D5. The walkthrough and lab prep have separate jobs.** The walkthrough teaches how the technology works inside a running system, and builds something *next to* the lab, not the lab itself. Lab prep covers what the lab asks: expanding the lab idea from the roadmap into a brief, clearing up its ambiguities, and acting as a sounding board for concepts. No design review; design feedback happens in the walkthrough (D35). Nothing is taught twice. *Gives up:* one combined lesson.

## Labs and grading

**D6. Each lab is its own repo, created from a lab template and linked from its unit folder.** Claude Code loads `CLAUDE.md` files from parent folders, so a lab inside the course repo would see course context. The template carries the builder's `CLAUDE.md`, a `notes/` folder (for questions to bring to grading), and a copy of the diagram style guide. *Gives up:* one repo holding everything.

**D7. Lab rubrics are sealed.** A subagent writes the rubric into `sealed/` (gitignored) before the lab, so the teacher session never knows it and can't steer the student. Only `grade-lab` opens it; it's revealed after grading. No hash: a hash proves the rubric wasn't changed but doesn't prevent reading, and tampering isn't a real risk. The lab brief states what's asked, numbers included; the rubric states how the work is judged (hidden tests of stated requirements, design quality, justified tradeoffs, measurement rigor, clarity) and adds no unstated requirements. Spec changes made mid-lab are logged in `lab.md`, and grading takes them into account. *Gives up:* knowing the criteria up front, and proof the rubric was unchanged.

**D8. Lab prep order: write the lab brief → seal the rubric → create the lab repo.** The lab prep session can stay open while the student builds. The teacher never helps with the design. It only clears up ambiguities in the lab brief and acts as a sounding board when the student is confused about a concept. *Gives up:* design help from the teacher during the lab.

**D9. No formal defense at grading.** The design doc, finished before the rubric is opened, already commits the student's reasoning; its alternatives section is the defense. The student may walk through their work at the start, ungraded. *Gives up:* a spoken defense before the reveal.

**D10. Redos go through the student.** The student revises the design doc, the builder rebuilds, and the lab is graded again. The teacher explains but doesn't fix. *Gives up:* faster redos.

## Roles and skills

**D11. No teacher or builder skills.** Each role lives in its repo's `CLAUDE.md`: the course repo is the teacher, the lab template is the builder. *Gives up:* switching roles inside one repo.

**D12. The teacher probes hard.** It asks "why" and "what breaks if…", doesn't accept "yeah, I get it", and records shaky explanations at wrap-up. *Gives up:* comfortable lessons.

**D13. `start-lesson` carries the lesson flow; `CLAUDE.md` carries role and style.** Lesson flow (warm-up, overview, concepts with explain-backs, drills, check) only matters during a lesson, so it loads with the skill. No separate teach or drill skills. *Gives up:* invoking drills as a command (asking for one in plain words still works).

**D14. Skills cover procedures only.** Working list, names still open: `start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab`, `grade-lab`. Notes need no skill, only a convention in `CLAUDE.md`.

## Repo and persistence

**D15. Notes live in a folder, one file per topic.** *Gives up:* one place to scan.

**D16. A diagram style guide exists and is shared by the course repo and the lab template.** It lives in `course/lab-template/diagram-style.md`. Shapes and labels follow common conventions so the habits carry over to other repos. *Gives up:* nothing.

**D17. The topic map is temporary.** It lives in `units/00-unit-zero/`, not the permanent structure.

**D18. Teacher mode is off during Unit 0.** Unit 0 designs the course collaboratively; the teacher role starts in Unit 1. *Gives up:* nothing.

**D19. Case studies come only from public sources**, across many companies.

## Course arc

**D20. Show the whole system early, then zoom in.** An early unit builds a low-resolution but working version of a complete system, so every later topic has a place on a map the student already knows. *Gives up:* starting with depth on any one component.

**D21. Each lab is a new problem, not one system that grows.** Each lab rebuilds a baseline system for a different use case (repeated practice), and its challenge is the new pattern. Labs can pick whatever problem best shows their pattern, including problems where some components don't belong. *Gives up:* the continuity of one system, and some time spent rebuilding the baseline in each lab.

**D22. Case studies run through the whole course,** inside lessons and understanding checks, starting at the low-resolution stage. They're not a phase saved for the end. *Gives up:* nothing significant.

**D23. Phase sequence:** see the whole system → one server, deep → scale it out (midpoint) → make it correct and decoupled → make it survive and operate → capstone. Phases aren't units; a phase can become one or more units. *Gives up:* topic-by-topic (textbook) order.

**D24. Lab size fits its purpose.** Small labs (U1, U3, U5, U7) answer one question by measuring: no separate walkthrough except in Unit 1 (D53) (the concept lessons' drills cover it), short lab prep and grading. Full labs (U2, U4, U6) use the whole walkthrough → prep → lab → grading sequence. Lab work is design, diagrams, directing the builder, reading code and measuring, not writing code. *Gives up:* uniform labs, and a walkthrough before small labs.

**D25. Seven units plus a capstone, with topics split into core, mention and later.** Correctness and async are merged into one unit with a shared lab. See [units-draft.md](units-draft.md). Plan to follow it, and revisit only after comparing the real hours from units 1–2. *Gives up:* covering every topic in depth, and separate units for correctness and async.

**D26. No textbook backbone.** *Designing Data-Intensive Applications* isn't used to structure the course; the topic map, end state and units draft do that. *Gives up:* a ready-made, well-tested topic order.

## Lessons

**D27. Lessons are problem first:** warm-up → problem → attempt → build on it and name the concept → explain → explain-back → drills → case study → understanding check → wrap-up. The flow and teaching pointers are guidance, left to the teacher's judgment. See [lesson-design.md](lesson-design.md). *Gives up:* the predictability of explaining first.

**D28. Case studies cite real public sources, checked on the web during the lesson.** *Gives up:* speed; a case study from memory would be faster but might be invented.

**D29. The understanding check covers this lesson; the warm-up covers older material.** Shaky answers are worked on before the lesson ends, and the record rates understanding at the end of the lesson. Later progress goes in the later lesson's record. *Gives up:* a fixed lesson length.

## Persistence

**D30. Each lesson's record lives in its unit folder (`units/NN-topic/lessons/MM-topic.md`); there's no separate `log/`.** The record is the log. Its front matter (`dates` lists every day worked, `hours` is the student's rough estimate, and for lab prep includes the lab, `status` is done or partial) feeds the heatmap and calibration. Sections: Understanding (one line per topic: solid / shaky / missed / not assessed) and Parked questions first, so older records can be skimmed from the top; then Covered (numbered, in lesson order, with concrete scenarios and numbers), Case studies, Diagrams. See [mock-lesson-record.md](mock-lesson-record.md). *Gives up:* one chronological folder.

**D31. Files are arranged for how Claude naturally works, not governed by lookup rules.** Descriptive filenames let a folder listing show what's relevant; Claude opens only what it needs (for example, an old record that makes a good warm-up). *Gives up:* guaranteed lookup behavior.

**D32. Templates live with the skill that uses them** (the lesson record template with `wrap-lesson`). The design doc template likely belongs in the lab template repo, pending the "design work, day to day" research. *Gives up:* one templates folder.

**D33. The roadmap is one file, `course/roadmap.md`, in a fixed format** (written at the top of the file): one section per unit with planned dates per unit, a numbered lesson list with type and status, record filenames taken from the lesson's number and title, and no sub-points added after the fact. *Gives up:* per-lesson dates.

**D34. Every unit opens with an intro lesson:** a high-level tour that names each of the unit's ideas and places it on the system map before going into detail. Lesson types: intro, concept, walkthrough, lab prep, grading. The lab itself happens in its own repo and isn't a roadmap lesson; after lab prep, the next lesson is grading. *Gives up:* nothing significant.

**D35. In walkthroughs, the student drafts the design doc and the teacher reviews it, then builds the system from it,** in `units/NN-unit-title/walkthrough/`. This is where the student gets design feedback before a graded lab. The teacher walks the student through each step, keeps them involved with questions, and has them run and test it. The lab differs: no design feedback until grading. *Gives up:* a shorter walkthrough.

## Labs

**D36. The builder never sees the lab brief.** The lab brief lives in the course repo (`lab.md`). The student turns it into their own design doc, written and sketched by hand if they like; the builder may reformat it into Markdown and Mermaid verbatim, errors included, without judging it. *Gives up:* builder help with the design.

**D37. Design is the student's; implementation is the builder's.** The design doc covers everything down to modules and their high-level APIs. The builder implements inside modules, lists every implementation choice it makes, and never fills design gaps: where the doc is unclear on design, it names the unclear part and asks, without recommendations. The student answers by updating the doc. The build happens in small increments, each one reviewed by the student, code included. *Gives up:* speed, and a fully specified implementation.

**D38. Mid-lab questions go to the teacher in the course repo** (the lab prep session, which stays open during the lab). The teacher clarifies without designing, and can change the lab brief's specifications if the student hits a real problem. *Gives up:* nothing significant.

**D39. Labs teach four things:** transfer (applying patterns to a new problem), specs (a design a builder can build without guessing), measurement (proving requirements with numbers), and failure (seeing what breaks and whether the design contains it). Lab briefs give requirements with real numbers. *Gives up:* open-ended labs without pass lines.

**D40. The lab design doc follows Google's design doc model, sized as a mini design doc** (1–3 pages for small labs, more for full ones): context and scope (the lab brief in the student's words) → goals and non-goals (requirements with numbers) → design (context diagram, containers diagram with why each exists, modules and high-level APIs, key flows, data storage, capacity math) → alternatives considered → failure handling and observability → measurement plan → results and reflection (after the build). No separate RFC or spec. The student writes and sketches it by hand; the builder may format it into Markdown and Mermaid verbatim. Diagrams follow C4's zoom levels (context, containers, components). *Gives up:* a separate implementation spec.

**D41. Diagrams use C4 zoom levels:** context, containers, components (code level rarely). *Gives up:* free-form diagrams.

**D42. During a lab, the student designs from their own understanding.** Allowed: their lesson records, official documentation, and articles explaining how things work. Not allowed: asking any AI, in the course or outside it, to design the lab or critique the design before grading. *Gives up:* AI help with the design, which is normal at work.

**D43. Lab briefs are concrete about outcomes and silent about solutions.** A lab brief states what success looks like from the user's side, with numbers (throughput, latency percentiles, availability, limits), and never names components, technologies or design choices. Working out what the targets demand is the student's job. The rubric subagent decides how to judge the result and how to test each target, but adds no unstated requirements. The lab brief is written early in the lab prep lesson, from `.claude/skills/start-lesson/lab-brief-template.md`, into `units/NN-unit-title/lab.md`, which later collects the lab repo link, spec changes and the grade. *Gives up:* easier, more guided labs.

**D44. The rubric subagent knows the student's scope.** It reads the roadmap up to the current lab and skims the lesson records, and expects only concepts taught so far. It writes the test for each target and, for each of the five skills, notes on what a strong answer looks like in this lab (D56), without prescribing one solution. *Gives up:* rubrics that stretch beyond what's been taught.

**D46. The lab template lives in the course repo, in `course/lab-template/`.** `create-lab` copies it into a new, separate lab repo and renames `builder-CLAUDE.md` to `CLAUDE.md`. Inside the course repo the builder's instructions aren't named `CLAUDE.md`, so they never load into teacher or subagent sessions. Each lab repo keeps the snapshot it was created from. *Gives up:* a GitHub template repo.

**D47. Rubrics go public after grading.** `sealed/` is gitignored so a rubric stays out of the public repo and its history until grading. `grade-lab` moves the rubric to `units/NN-unit-title/rubric.md`, where it's committed when the grading lesson wraps up. *Gives up:* nothing significant.

**D48. The lab repo says how to run and verify it.** The lab template's `README.md` has "How to run" and "How to verify" sections, kept current by the builder from the measurement plan. Grading runs them exactly as written. *Gives up:* nothing significant.

**D49. Grading runs the student's checks, then its own.** The teacher pins the lab repo's commit in `lab.md`, reproduces the student's results, then runs the rubric's tests. Large differences from the reported results are raised as questions, not automatic fails. The teacher's test scripts live in `units/NN-unit-title/grading/`, never in the lab repo. *Gives up:* nothing significant.

**D50. The grading conversation works like a design review.** The teacher opens with questions about missed targets and weak skills ("what happens if…?") and lets the student reason about them first. The full rubric, the ratings and the verdict (pass or revise) come at the end. *Gives up:* a quicker, direct grade.

**D51. Grading is a lesson; the lab isn't.** The lab runs in parallel with the lab prep lesson, which is wrapped when the lab is done. The roadmap's last two lessons in a unit are lab prep, then grading. The lab itself happens in its own repo, with its progress in `lab.md`. Mid-lab questions are handled under the lab prep limits (`start-lesson`'s Lab questions section). The grading lesson runs `grade-lab`, and `/wrap-lesson` commits it. *Gives up:* nothing significant.

**D52. The finished course should be usable by anyone.** Keep personal details out of permanent course files, and state prerequisites publicly, including basic operating systems concepts, which lessons connect to rather than re-teach. *Gives up:* some personalization in the permanent files.

**D53. Unit 1 gets a walkthrough even though its lab is small.** The first lab is also the first time through the whole process (design doc, builder, Docker, load testing), so the teacher models it end to end first. *Gives up:* about 2 hours.

**D54. Unit 7's lab is small; the capstone is the full one.** Two full labs back to back would repeat each other. Unit 7's lab targets its new skill (contain a failure, find it with tracing) without a walkthrough; the capstone brings everything together and gets the freed time. *Gives up:* a full production-failure lab.

**D55. From Unit 2 on, every lab has one target the unit's pattern doesn't solve.** It needs something from an earlier unit, or is simple enough that adding the pattern is a mistake. The student knows there is one, but not which. Otherwise the unit gives away the lab's answer, and only the capstone tests choosing a pattern. *Gives up:* somewhat shorter labs.

**D56. Rubrics have two parts: targets are met or missed, and five fixed skills are rated 1–4.** The skills are the same in every lab, so growth shows from lab to lab: (1) finding the hard part, (2) choosing and justifying patterns, (3) handling failure, (4) design document and planning, (5) measuring and learning from results. Skill 2 judges the reasoning before the build; skill 5 judges what the evidence shows after it. 1–2 is below the bar, 3–4 is above it. Each level gets a concrete description, and each lab's rubric adds notes on what a strong answer looks like. The pass rule is D57. *Gives up:* a single kind of result.

**D57. A lab passes when every target in the lab brief is met, skills 1 and 2 are rated 3 or higher, and no other skill is a 1.** Anything else is `revise`. There are no optional targets: if it's in the brief, it counts. A missed target is excused only when the baseline load test shows the lab environment caused it. A skill the lab doesn't test is marked "not rated" and doesn't count. A 2 in skills 3–5 is discussed and recorded, with no rebuild. The rule lives in `grade-lab`; the level descriptions live in one shared file that `grade-lab` and the rubric subagent both read. *Gives up:* a rebuild for every weak spot.

**D58. The design doc is a living document, graded as submitted.** There's one doc per lab. The student starts building when it's good enough, and updates it whenever the builder's questions expose something unclear; every decision in it is the student's. When a decision changes, the doc says what changed and why. Results and reflection are added after the build. The lab repo's `notes/` holds only questions for grading. *Gives up:* a measure of how complete the first draft was.

**D59. Diagrams start as hand sketches and are kept in Mermaid.** The student sketches on paper or a tablet and sends a photo; Claude translates it into Mermaid as drawn, without adding or fixing anything. Later changes are prompted. Mermaid renders in GitHub, PRs, issues and Markdown previews, and git shows what changed. No Excalidraw. *Gives up:* editing the final diagram by hand, and control over layout.
