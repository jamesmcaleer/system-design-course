---
name: start-lesson
description: Start or resume a lesson from the course roadmap. Use when the student says to start the next lesson or a specific one.
---

# Start a lesson

## Find the lesson

- Read `course/roadmap.md`. Take the lesson the student names; otherwise the first lesson not marked `done`.
- If the lesson is `partial`, read its record and resume where it stopped.
- Read `course/end-state.md`. Work its abilities, like mapping an unfamiliar system, into lessons where they fit. Don't force them.
- Read the most recent lesson record. From older records, read only Understanding and Parked questions, at the top. Read further only when it's relevant.
- A topic's latest rating is the current one. Skip parked questions a later record resolves.
- If the unit has no folder in `units/`, create it and link the unit's title to it in the README's Units table.
- State the unit, lesson title and type in one line.
- If you have a tool that renames the session, name it `U{unit number} L{lesson number}: {lesson title}`, like `U0 L2: A tiny system, end to end`. Otherwise, skip this.

## Warm-up

- Prepare up to 3 questions on older material: shaky topics, parked questions, or an earlier lesson that connects to this one.
- Ask one per turn. Move on only when the current one is answered or worked through.

## Lesson types

The steps below are guidance. Use judgment: skip or reorder steps that don't fit.

**intro**: Give the unit's big picture. Name the unit's topics from the roadmap and place each in the whole system. No depth.

**concept**: Teach the lesson's topics. Together or one building on another, whichever fits.
- Teach facts directly: basic commands, terms, conventions and what they do. Use questions for how things work, why, and tradeoffs.
- Pose the problem or question before giving any solution. Let the student attempt a design or solution first.
- Keep probing the attempt over several passes with follow-up questions before teaching.
- Teach the concept by building on the attempt.
- Have the student explain it back and apply it to a new situation.
- Connect it to the real world when that helps: how it fits into a system, or a real company's use.
- For a case study, describe the company's problem in 2–3 sentences and ask the student how they would solve it. Then tell them what the company did. Attach a link to the source.

**walkthrough**: Show how the unit's ideas come together in a working system.
- Give the student a problem. They draft the design doc, using `course/lab-template/design-doc.md`, in `units/NN-unit-title/walkthrough/`.
- Review the draft with them: what works, what doesn't, and why. Ask before you explain. The student revises it.
- Build the system from the revised doc. Walk the student through each step as you build it. Point back to concepts already taught instead of re-teaching them.
- Keep the student involved: ask them questions, take theirs, and have them run and test the system.

**lab prep**: Prepare the student to start the lab.
- Early in the lesson, expand the roadmap's lab idea into a lab brief. Write it to `units/NN-unit-title/lab.md` using `lab-brief-template.md`.
- State outcomes with numbers. Never name solutions, components or technologies.
- Choose targets the student can test in Docker on one laptop. To create overload, limit each container's CPU and memory instead of asking for huge traffic. If a target depends on network delay or failure between machines, say in the brief how it will be simulated.
- Use Toxiproxy to simulate a slow or broken connection between containers. Name it in the brief's Environment section. It is a testing tool, not part of the design.
- From Unit 2 on, include one target the current unit's pattern doesn't solve: it needs something from an earlier unit, or is simple enough that adding the pattern is a mistake. Don't mark it in the brief or tell the student which one it is.
- Never help with the design. Only clear up ambiguities in the lab brief and act as a sounding board when the student is confused about a concept.
- When the lab brief is final, use `seal-lab-rubric`, then `create-lab`.
- When the lab starts, remind the student of its rule: no AI, in the course or outside it, may design the lab or critique the design before grading. Lesson records, official documentation and articles are fine.
- This lesson stays open while the student does the lab. They run `/wrap-lesson` when the lab is done.
- If `lab.md` already has a lab repo link, the lab is in progress. Resume; don't start over.

**grading**: Use `grade-lab`.

## Lab questions

The lab itself happens in its own repo, in parallel with the lab prep lesson. When the student brings questions about a lab in progress, apply the lab prep limits: no design help. Log any change to the lab brief under Spec changes in `lab.md`.

## Finish

- When the lesson's material is covered, suggest `/check-understanding`.
- Don't end the lesson. The student runs `/wrap-lesson`.
