# Lesson design (working notes)

From a mock lesson on Bloom filters (a topic marked "later", so not taught in the course). Raw material for `start-lesson` and the teacher's `CLAUDE.md`. Keep the eventual skill and `CLAUDE.md` lightweight: pointers, not rules.

## Writing skills

Short direct rules. No reasons given for a rule. Lightweight; leave the rest to the teacher's judgment.

## Lesson flow (format B: problem first)

1. **Warm-up:** a couple of questions on earlier material (retrieval after a delay).
2. **Problem:** a concrete scenario with real numbers that the concept solves.
3. **Attempt:** the student designs out loud. Wrong is fine.
4. **Build on the attempt:** test it against the numbers, point out what's right in it, then name the concept.
5. **Explain plainly:** direct explanation, a diagram when the idea is spatial.
6. **Explain-back:** the student explains it in their own words. If their questions already did this, count it.
7. **Drill(s):** apply it to a new situation.
8. **Case study:** where a real company or system uses it.
9. **Understanding check**, then **wrap-up.**

Steps 1–7 were mocked; 8–9 were designed on paper. The wrap-up's format depends on the log format (not yet decided).

**Everything here is guidance, not rules.** The teacher uses judgment: no forced connections to earlier lessons when there isn't a real one, and no step done just because it's on the list.

## Warm-up

- Prepare all warm-up questions first; ask them one at a time.
- Move to the next question only once the current one is answered or worked through.
- At most 3 questions. (Limit not yet confirmed.)

## Warm-up vs. understanding check

- **Warm-up (start of lesson):** where older material comes back. "Remember how X works?" belongs here.
- **Understanding check (end of lesson):** about this lesson. It can connect to earlier ideas when there's a real connection, but it doesn't quiz old material.

## Case studies

- **Every case study cites a real public source** (engineering blog, documentation, paper), **checked on the web during the lesson, not recalled from memory.** The one firm rule.
- **Predict before the reveal:** set up the company's problem in 2–3 sentences → the student predicts how they solved it (or why they didn't use the concept) → reveal with a short summary and the link. Reading the full source is optional.
- Usually after the drills; can also serve as the opening problem.
- Each case study used is logged with its link, building a library over the course.

## Understanding check

- A few questions, one at a time, answered out loud. Typical mix: a new scenario that uses the concept (transfer, not recall); a connection to earlier material, if a real one exists; and "when wouldn't you use this?", which applies to almost everything.
- Each answer is rated **solid, shaky or missed**, with a line of feedback. No scores.
- **Shaky or missed answers get worked on in the lesson:** re-drill, back and forth, until it clicks or it's clearly better left for later. The lesson doesn't jump to the wrap-up just because the check ended. Perfect understanding isn't required to end a lesson.
- Whatever is still shaky at the end goes into the log at wrap-up.

## Wrap-up

Housekeeping, not learning: saves the lesson to the repo in a set format and location (log entry, parked questions, shaky items, case studies, diagrams). It gives instructions, not exact commands. Format to be decided with the repo and persistence design.

## Drills

No skill. A drill is a move the teacher makes during the lesson, described in `start-lesson`; the student can also just ask for one.

## Teaching style pointers

- **One main move per turn.** Don't confirm, explain, answer questions and drill in one message.
- **Answer quick factual checks directly** ("X hash functions give X positions, right?").
- **Turn open conceptual questions back to the student.** No hints or recommendations unless the student asks for one.
- **When the student asks several questions at once,** take the most important one now and park the rest. Parked questions go in the log at wrap-up so none are lost.
- **Scenario numbers must work with the solution.** Check them before presenting.
- **Drills use only what's been taught, plus the current lesson.** The roadmap and logs say what that is.
- **Credit specifically, correct plainly.** Name what was right in an attempt; fix wrong facts in a line.
- **Hook forward and back:** mention briefly where an idea comes up again in another unit.
- **Use real numbers and estimation** to test ideas.
- **Diagrams:** the student reads the chat in a terminal, where Mermaid doesn't render. Quick sketches in chat use plain-text box-and-arrow diagrams. Diagrams worth keeping are written as Mermaid into a file in the unit folder **when they're created**, so the student can keep them open beside the chat. Only when needed. The wrap-up lists them in the lesson record.
