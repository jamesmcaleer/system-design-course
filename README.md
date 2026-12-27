<img src="course/banner/banner.svg" alt="SD101, Intro to System Design: course progress" width="100%">

# System Design Course

A self-paced system design course. This repo is built for an AI agent to teach it.

**Why:** Code is increasingly written with AI agents. What matters more and more is understanding how code fits into and affects a system: recognizing architectures and patterns, knowing their tradeoffs, using the right terms, drawing the diagrams, and going from a problem to a design built from known patterns. This course builds that skill on purpose, with hands-on labs where results get measured, before a job demands it and leaves no time to learn it properly.

**Not interview prep.** It's a long-term engineering skill; interview benefits are a side effect.

**Status:** Unit 0, designing the course itself. Unit 1 starts January 2027.

## How it works

- **Units** cover one area of system design each. A unit is a series of lessons: an intro, concept lessons, often a walkthrough, then lab prep and grading.
- **Lessons** are interactive sessions with Claude as the teacher, started with `/start-lesson` and closed with `/wrap-lesson`.
- **Labs** happen in separate repos. The student writes a design doc, an AI builder implements it without filling design gaps, and the result is measured against the lab brief's targets. A sealed rubric grades it.

## Where things are

| Path | What's there |
|---|---|
| [course/end-state.md](course/end-state.md) | The goals: what the student can do by the end |
| [course/grading-scale.md](course/grading-scale.md) | How labs are rated |
| [course/roadmap.md](course/roadmap.md) | Every unit and lesson, with dates and status |
| [course/decisions/](course/decisions/) | Final decisions (ADRs) |
| [course/lab-template/](course/lab-template/) | What each new lab repo starts from: the builder's instructions, the design doc template |
| [.claude/skills/](.claude/skills/) | The skills that run lessons and labs |
| [CLAUDE.md](CLAUDE.md) | The teacher's instructions |
| `units/NN-unit-title/` | Each unit's lesson records, diagrams, walkthrough, lab brief and rubric |
| [notes/](notes/) | Ideas parked for later |
| [units/00-unit-zero/](units/00-unit-zero/) | Unit 0 working documents: the [checklist](units/00-unit-zero/checklist.md), [draft decisions](units/00-unit-zero/draft-decisions.md), topic map, units draft |
