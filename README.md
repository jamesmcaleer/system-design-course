<img src="course/banner/banner.svg" alt="SD101, Intro to System Design: course progress" width="100%">

# System Design Course

A system design course taught by an AI agent. You learn a concept, design a system that needs it, and measure whether your design works.

**Status:** Unit 0. Unit 1 starts January 2027.

## Why

Code is increasingly written with AI agents. What matters more and more is understanding how code fits into and affects a system: recognizing architectures and patterns, knowing their tradeoffs, using the right terms, drawing the diagrams, and going from a problem to a design built from known patterns.

## How it works

1. **Learn.** Each lesson teaches a concept, like caching or load balancing. The agent starts with a problem the concept solves and asks how you would solve it. Then it teaches the concept, starting from your answer.
2. **Design.** Each unit ends with a lab. You get a problem and measurable requirements, like how fast the system must respond under a given load. You write the design doc. The ideas have to be yours: no AI will suggest or critique them at this stage.
3. **Build.** A separate agent builds what your design doc says, in small steps. You stay in the loop. You review each step, and the agent turns to you when the design is unclear.
4. **Measure.** You test the finished system and compare the results with each requirement.
5. **Grade.** The agent grades the lab with a rubric that was written and sealed before you started.

## Units

**Unit 0 is a low-stakes introduction.** It's a much shorter unit on what system design is and why it's done. Use it to get a feel for the course and decide what to change before Unit 1: the teaching style, the skills, the lesson structure, the labs and grading, or the repo layout.

The [roadmap](course/roadmap.md) has every lesson, date and lab idea.

| Unit | Title | Lab repo |
|---|---|---|
| 0 | [What system design is](units/00-what-system-design-is/) | |
| 1 | Anatomy of a system | |
| 2 | The server | |
| 3 | The database | |
| 4 | Scaling the stateless tier | |
| 5 | Scaling the data | |
| 6 | Correctness and async | |
| 7 | Surviving production | |
| | Capstone | |

## Skills

These commands run the course.

| Skill | What it does |
|---|---|
| [`/start-lesson`](.claude/skills/start-lesson/SKILL.md) | Starts the next lesson or resumes an unfinished one |
| [`/check-understanding`](.claude/skills/check-understanding/SKILL.md) | Asks you questions at the end of a lesson, once the material is covered |
| [`/wrap-lesson`](.claude/skills/wrap-lesson/SKILL.md) | Saves the lesson record and updates your progress |
| [`/seal-lab-rubric`](.claude/skills/seal-lab-rubric/SKILL.md) | Writes the hidden grading rubric for a lab |
| [`/create-lab`](.claude/skills/create-lab/SKILL.md) | Creates the lab's own repo |
| [`/grade-lab`](.claude/skills/grade-lab/SKILL.md) | Tests the finished lab, discusses it with you and grades it |

## Take the course

You should be able to read and write basic code, and use a terminal and Git.

You need [Claude Code](https://claude.com/claude-code) (or your harness of choice), [Docker](https://www.docker.com/), Python 3 and the [GitHub CLI](https://cli.github.com/), signed in.

1. Fork this repo and clone your fork.
2. Clear any existing progress. Delete the folders in `units/`, set every lesson in the roadmap to `todo`, and remove their links from the table above.
3. Set your own dates in the roadmap.
4. Run `python3 course/banner/banner.py` to reset the banner.
5. Open your harness in the repo and run `/start-lesson`.

Wrapping a lesson pushes to your fork, and each lab gets its own public GitHub repo.

## Want to make a different course?

The structure of this course could work for other subjects where you build something and measure it. How that will work is still undecided. The open questions are in [Make the course subject agnostic](notes/make-the-course-subject-agnostic.md).

## Index

| Path | What it is |
|---|---|
| [Roadmap](course/roadmap.md) | Every unit and lesson |
| [Decisions](course/decisions/) | Why the course works the way it does |
| [Lab template](course/lab-template/) | What every lab repo starts from |
| [Course setup](course/setup/) | The topic map and checklist from designing the course |
| [Notes](notes/) | Ideas saved for later |
| [CLAUDE.md](CLAUDE.md) | The agent's instructions as the teacher |
