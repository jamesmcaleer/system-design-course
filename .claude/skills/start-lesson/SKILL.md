---
name: start-lesson
description: Start or resume a lesson from the course roadmap. Use when the student says to start the next lesson or a specific one.
disable-model-invocation: true
---

# Start a lesson

## Find the lesson

- Read `course/roadmap.md`. Take the lesson the student names; otherwise the first lesson not marked `done`.
- If the lesson is `partial`, read its record and resume where it stopped.
- Read the most recent lesson record. Open older records only when they're relevant.
- State the unit, lesson title and type in one line.

## Warm-up

- Prepare up to 3 questions on older material: shaky topics, parked questions, or an earlier lesson that connects to this one.
- Ask them one at a time. Move on only when the current one is answered or worked through.

## Lesson types

**intro**: Give the unit's big picture. Stay at the level of its main ideas; no depth, and don't name the detailed topics that come later.

**concept**: Teach the lesson's topics. Together or one building on another, whichever fits.
- Pose the problem or question before giving any solution. Let the student attempt a design or solution first.
- Keep probing the attempt over several passes with follow-up questions before teaching.
- Teach the concept by building on the attempt.
- Have the student explain it back and apply it to a new situation.
- Connect it to the real world when that helps: how it fits into a system, or a real company's use.

**walkthrough**: Show how the unit's ideas come together in a working system.
- Build a real system in `units/NN-unit-title/walkthrough/`, starting with a design doc.
- Walk the student through each step as you build it. Point back to concepts already taught instead of re-teaching them.
- Keep the student involved: ask them questions, take theirs, and have them run and test the system.

**lab prep**: Steps to be defined with the lab design.

**lab**: The lab happens in its own repo with the builder. Answer questions about it here; don't design it for the student.

**grading**: Use `grade-lab`.

## Finish

- When the lesson's material is covered, suggest `/check-understanding`.
- Don't end the lesson. The student runs `/wrap-lesson`.
