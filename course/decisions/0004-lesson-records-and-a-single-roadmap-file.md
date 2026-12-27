# 4. Lesson records and a single roadmap file

Date: 2026-12-27

## Status

Accepted

## Context

Each Claude session starts without memory of earlier ones. The repo has to tell the teacher what has been taught, what the student understood, and what comes next.

Reading every past lesson in full would use up a session's context. The student also wants to see progress and compare hours spent with the estimates.

## Options considered

- **A separate log, in date order.** All history would be in one place. Not chosen because it would repeat the lesson records and sit apart from the units.
- **Rules for which files to look up and when.** Lookups would be more predictable. Not chosen because clear filenames and a short summary at the top of each record do the job with less to maintain.
- **One record per lesson, in its unit's folder, plus one roadmap.** Chosen. The record is the log, and the roadmap shows what's next.

## Decision

We will treat the lesson as the basic unit of work. We will write one record per lesson in `units/NN-unit-title/lessons/`, named after its number and title in the roadmap. Each record will begin with the student's understanding of each topic and any parked questions, so older records can be skimmed from the top.

We will keep every unit and lesson, with its status, in `course/roadmap.md`. Planned dates will be per unit, not per lesson. We won't add topics to the roadmap after a lesson covers more than planned; that goes in the record.

We won't keep a separate log.

## Consequences

- A new session can find the next lesson and the student's weak spots from a few files.
- The records also supply the hours for re-planning and the progress for the README banner.
- Nothing guarantees that the teacher opens the right older record.
- There's no single file with the full history in date order.
- A lesson that isn't wrapped up with `/wrap-lesson` leaves no record.
