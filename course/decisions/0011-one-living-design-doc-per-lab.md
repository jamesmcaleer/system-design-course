# 11. One living design doc per lab

Date: 2026-12-27

## Status

Accepted

## Context

The builder works only from what the student writes down, and grading needs a record of the student's reasoning. Teams use several kinds of documents for this, including design docs, RFCs, specs and ADRs. Each one takes time to write and keep current.

The builder's questions will expose gaps after the build has started, so the first draft will rarely be final.

## Options considered

- **A design doc plus a separate implementation spec.** The spec could be very precise. Not chosen because the two would overlap, and labs are small enough for one document.
- **A design doc frozen before the build.** It would show how complete the first draft was. Not chosen because the doc would stop matching the system.
- **A spoken defense at grading, before the rubric is opened.** It would test the student's reasoning directly. Not chosen because the doc already records the reasoning and the alternatives.
- **One design doc, kept current.** Chosen. It guides the build and is the record that gets graded.

## Decision

We will use one design doc per lab, based on Google's design doc model and kept short. It will cover context, goals, the design, alternatives, failure handling, a measurement plan, and results. The template is `course/lab-template/design-doc.md`.

The student will start the build when the doc is good enough, and update it whenever something becomes clear or changes. When a decision changes, the doc will say what changed and why. We will grade the doc as submitted.

We won't write a separate RFC or spec for a lab, or hold a formal defense.

## Consequences

- There's one place to look for the design, its reasons and its results.
- The doc matches the system that was built.
- Grading doesn't show how complete the first draft was, though git history keeps earlier versions that were committed.
- The student has to keep updating the doc during the build, which is easy to skip.
- Reasoning that isn't written down may not count, even if the student had it.
