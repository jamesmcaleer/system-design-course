# 7. Separate lab repos from a shared template

Date: 2026-12-27

## Status

Accepted

## Context

The agent has two roles in this course. In lessons it is the teacher. In labs it is the builder, which implements the student's design and must not see the lab brief or judge the design.

Claude Code loads `CLAUDE.md` files from the current folder and every folder above it. A session started in a lab folder inside the course repo would load the teacher's instructions along with the builder's.

Every lab starts from the same files: the builder's instructions, a design doc template, the diagram style guide, a README, and a notes folder. These files will improve as the course goes on.

## Options considered

- **Labs as folders in the course repo.** Everything would be in one place, with one history. Not chosen because the builder would load the teacher's instructions and work next to the lab briefs.
- **Separate lab repos, with the template in its own GitHub template repo.** GitHub can create a new repo from a template directly. Not chosen because it means maintaining another repo, and the template would change separately from the skills that depend on it.
- **Separate lab repos, with the template in the course repo.** Chosen. The labs stay isolated, and the template is versioned with the rest of the course.

## Decision

We will give each lab its own git repo, in a folder outside the course repo. The unit's `lab.md` will link to it.

We will keep the template in `course/lab-template/`. The `create-lab` skill will copy it into each new lab repo. The builder's instructions will be named `builder-CLAUDE.md` in the template and renamed to `CLAUDE.md` in the copy, so that they never load in a course session.

We won't copy the lab brief or any other course material into a lab repo. We won't update existing lab repos when the template changes.

## Consequences

- The builder starts with only its own instructions and the student's design doc.
- Each lab repo stands alone, with its own history and instructions for running and verifying it.
- Each lab keeps the version of the template it started with. A later fix to the template doesn't reach older labs.
- The student switches between two repos and two agent sessions during a lab.
- The course's work is spread over several repos, so finding a lab depends on the link in `lab.md`.
- The separation is not a security barrier. The course repo is on the same machine, so the builder could still read the lab brief if pointed to it.
