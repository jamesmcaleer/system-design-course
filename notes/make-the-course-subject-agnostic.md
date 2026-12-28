# Make the course subject agnostic

The goal is that someone can swap a small set of files and get a course on a different subject. Today the subject is spread across many files.

## Written for system design

- `course/roadmap.md`: the units and lessons. The format at the top is generic.
- `course/end-state.md`: the learning goals.
- `course/grading-scale.md`: the five skills are design skills.
- `course/lab-template/`: the design doc, the diagram style and the builder's instructions.
- `CLAUDE.md`: the role and the diagram rules.
- `start-lesson`: the walkthrough and lab prep steps, including Docker and Toxiproxy, and the lab brief template.
- `seal-lab-rubric`: `subagent.md` names the course and the five skills.
- `grade-lab`: the pass rule depends on skills 1 and 2.
- `create-lab`: the lab repo's name.
- `course/banner/banner.py`: the course name, short unit names and total hours.
- `README.md`

## Already generic

- `check-understanding`
- `wrap-lesson`
- The roadmap format, the lesson records and sealing the rubric

## To decide

- Whether the subject's content moves into one folder that the skills read from.
- Whether labs must always be something built and measured. Subjects like history would need another kind of lab.
- Whether the framework becomes its own template repo.
