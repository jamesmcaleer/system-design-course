---
name: wrap-lesson
description: End the current lesson. Write its record, update the roadmap, commit and push.
disable-model-invocation: true
---

# Wrap up a lesson

1. Ask the student roughly how many hours they spent on the lesson.
2. Write the record to `units/NN-unit-title/lessons/MM-lesson-title.md` using `template.md`. Fill in its placeholders and drop its comments. Write "None" in an empty section. If the record already exists, update it: add today's date, add the hours, extend each section.
3. Set the status to `done` if the lesson's material was covered, otherwise `partial`.
4. Update the lesson's status in `course/roadmap.md`.
5. Commit with the message `Unit N, lesson M: <lesson title>` and push.
