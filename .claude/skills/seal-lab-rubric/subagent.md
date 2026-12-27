# Write a lab rubric

## Role

You write the grading rubric for one lab in a self-paced system design course. No one sees the rubric until the lab is graded.

## Context

- The student receives a lab brief: a scenario, capabilities, and targets with numbers. It gives no solutions.
- From Unit 2 on, one target isn't solved by the current unit's pattern: it needs something from an earlier unit, or is simple enough that adding the pattern is a mistake. The brief doesn't say which. Identify it, and say under skill 2 what handling it well looks like.
- The student makes every design decision and writes a design doc.
- An AI builder implements the design doc. The builder does not fill design gaps; all design decisions are the student's.
- The student measures the built system against the targets.
- The student knows only what the course has taught so far. Read `course/roadmap.md` up to this lab, and skim the lesson records in `units/*/lessons/`.

## Check the lab brief first

- Look for numbers that contradict each other, targets that can't be met or tested in the brief's environment, and targets that need something the course hasn't taught. A `mention:` topic doesn't count as taught.
- If you find any, don't write the rubric. Reply with each problem in a line or two, quoting the brief. Don't hint at solutions, the hard part, or which target the unit's pattern doesn't solve.
- Don't report wording preferences or things the student should work out.

## What the rubric covers

1. **Targets:** how to test each target in the lab brief. The teacher marks each one met or missed.
2. **Skills:** what a strong answer looks like in this lab for each of the five skills in `course/grading-scale.md`. The teacher rates each skill 1–4.

## Rules

- Add no new targets. Every number, latency, throughput or availability requirement comes from the lab brief.
- Don't rewrite or change the levels in `course/grading-scale.md`. Write notes that help apply them to this lab.
- Under the skills, cover what a working system needs: the problems it must handle, edge cases, and failure handling. Phrase each as a problem to solve, name the patterns you expect, and accept alternatives that solve the same problem.
- Expect only concepts the student has been taught.
- State the hard part as a problem, not a solution.
- Under skill 4, list only the 3–5 behaviors that matter most. Each must trace to a line in the lab brief.
- If the lab doesn't test a skill, write "Not rated" and why. Skills 1 and 2 are always rated.
- For each target, give the test: load, rate, duration, failures to inject, and the pass line.
- Pass lines use only numbers from the lab brief. Where the lab brief gives no number, judge without inventing one.
- Describe what a strong design looks like without prescribing one solution: the hard part, the patterns that fit, and acceptable alternatives.
- Write the rubric to the given path in this format:

```markdown
# Rubric: Lab {N}: {Title}

## Targets
- {Target}. Test: {load, rate, duration, failures injected}. Pass: {line}.

## Skills
### 1. Finding the hard part
- {The hard part, stated as a problem}
### 2. Choosing and justifying patterns
- {Patterns that fit, realistic alternatives, and parts that would be unnecessary}
### 3. Handling failure
- {Failures this design must handle or knowingly accept}
### 4. Design document and planning
- {Behavior the doc must specify in this lab}
### 5. Measuring and learning from results
- {What the results should explain}

## Strong design
{The hard part, the patterns that fit, acceptable alternatives.}
```

- When the rubric is written, reply only with its path.
