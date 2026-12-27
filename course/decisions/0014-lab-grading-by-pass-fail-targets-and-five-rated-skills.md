# 14. Lab grading by pass/fail targets and five rated skills

Date: 2026-12-27

## Status

Accepted

## Context

A lab produces two kinds of evidence. Measurements show whether the system meets its targets. The design doc and the results show how well the student reasoned. A system can meet its targets with weak reasoning, and a well-reasoned design can miss one.

The student wants to see growth from lab to lab, so the ratings have to be comparable. Tests run in Docker on a laptop, where timings vary between runs.

## Options considered

- **One overall grade.** It's simple. Not chosen because it hides whether the system or the reasoning was weak.
- **Different criteria for each lab.** They would fit each lab closely. Not chosen because results couldn't be compared between labs.
- **Pass/fail targets plus the same rated skills in every lab.** Chosen. It keeps results and reasoning apart, and shows growth.

## Decision

We will mark each target in the lab brief as met or missed. We will rate five skills from 1 to 4, using the descriptions in `course/grading-scale.md`:

1. Finding the hard part
2. Choosing and justifying patterns
3. Handling failure
4. Design document and planning
5. Measuring and learning from results

A lab will pass when every target is met, skills 1 and 2 are rated 3 or higher, and no other skill is rated 1. Otherwise the student will revise the design doc, the builder will rebuild, and the lab will be graded again.

We will excuse a missed target only when the baseline load test shows that the lab environment caused it. A skill that a lab doesn't test won't be rated or counted.

We won't have optional targets. We won't require a rebuild for a 2 in skills 3, 4 or 5; it will be discussed and recorded.

## Consequences

- The student can follow each skill across the whole course.
- Each lab's rubric only adds notes on what a strong answer looks like, since the scale stays the same.
- One missed target means a revision, even when the reasoning is strong. That can add time to a tight schedule.
- Ratings are the teacher's judgment and can vary between sessions. The level descriptions and one line of evidence per rating limit this.
- Weak spots in skills 3 to 5 can carry over to the next lab.
