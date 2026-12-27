# 5. Claude's roles in `CLAUDE.md`, procedures in skills

Date: 2026-12-27

## Status

Accepted

## Context

Claude acts as the teacher in this repo and as the builder in lab repos. Each role applies to a whole session. Other instructions, such as how to start a lesson or grade a lab, matter only at certain moments.

Claude Code loads `CLAUDE.md` at the start of every session. A skill's full instructions load only when the skill is used. Instructions that aren't relevant take up context and attention.

## Options considered

- **A skill for each role.** One repo could switch between teacher and builder. Not chosen because the role would depend on remembering to run a skill, and each repo only needs one role.
- **Everything in `CLAUDE.md`.** There would be one file to read. Not chosen because every session would load procedures it doesn't use.
- **Roles in `CLAUDE.md`, procedures in skills.** Chosen. Each instruction loads when it's needed.

## Decision

We will define the teacher's role and style in this repo's `CLAUDE.md`, and the builder's in the lab template's.

We will write a skill only for a procedure with a clear start: `start-lesson`, `check-understanding`, `wrap-lesson`, `seal-lab-rubric`, `create-lab` and `grade-lab`. The flow of a lesson will live in `start-lesson`.

We won't make skills for roles, or for things the student can simply ask for, such as a drill or a note.

## Consequences

- Every session starts in the right role without a command.
- `CLAUDE.md` stays short.
- One repo can't switch between teacher and builder.
- A lesson started without `/start-lesson` may not follow the lesson flow.
- A rule can end up in both `CLAUDE.md` and a skill, and the two can drift apart.
