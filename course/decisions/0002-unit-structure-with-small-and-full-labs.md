# 2. Unit structure, with small and full labs

Date: 2026-12-27

## Status

Accepted

## Context

Each unit has to teach new concepts, show how they work in a running system, and have the student apply them alone. Labs are where the student practices the most, but they also take the most time. A full lab takes roughly 6 hours and a small one about 3.5, before preparation and grading.

A full lab in every unit doesn't fit in the semester. The process itself is also new at first: the lessons, the design doc, the builder, Docker, load testing and grading.

## Options considered

- **The same full sequence in every unit.** It would be predictable. Not chosen because it takes too much time, and some units only need one question answered by measuring.
- **A lab in the middle of each unit.** The student would practice sooner. Not chosen because the lab would come before some of the unit's concepts.
- **One combined lesson for the walkthrough and lab prep.** It would be shorter. Not chosen because the two have different jobs: one teaches with feedback, and the other prepares graded work without design help.
- **Start directly with Unit 1.** It would save a few hours. Not chosen because the student would learn the process and the main material at the same time.
- **One structure with two lab sizes, after a short Unit 0.** Chosen. The time goes to the units that need it, and the process is learned first, when little is at stake.

## Decision

We will build every unit in the same order: an intro lesson, concept lessons, a walkthrough where there is one, lab prep, then grading. The lab runs alongside the lab prep lesson, in its own repo, and isn't a lesson itself.

- **Intro:** names each of the unit's ideas and places it in the whole system.
- **Walkthrough:** the student drafts a design doc, the teacher reviews it, and they build the system together. It is a different system from the lab's.
- **Lab prep:** turns the lab idea into a brief and clears up its ambiguities.

Unit 0 will be a light introduction to system design and to how the course works. It will use every part of a normal unit on simple material: one concept lesson in place of the intro, a walkthrough, lab prep with a small lab, and grading. Its lab targets will be simple checks, without load testing.

Units 2, 4 and 6 will have a full lab with a walkthrough. Units 1, 3, 5 and 7 will have a small lab, which answers one question by measuring. Small labs won't have a walkthrough, except in Units 0 and 1. The capstone will have a full lab without a walkthrough.

## Consequences

- The student gets design feedback in the walkthrough before a graded full lab.
- Support is gradually removed: learn, build together, then build alone.
- Units 3, 5 and 7 have no walkthrough, so their concept lessons have to prepare the student for the lab.
- The student can adjust the course after Unit 0, before the main material starts.
- Unit 0 adds about 7 hours, and its walkthrough and lab overlap somewhat with Unit 1's.
- The Unit 1 walkthrough adds a few hours to a small unit.
- Unit 7 and the capstone don't have two full labs back to back, but Unit 7's production topics get less lab time.
