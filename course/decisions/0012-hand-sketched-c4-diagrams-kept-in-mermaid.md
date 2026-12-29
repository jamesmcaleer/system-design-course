# 12. Hand-sketched C4 diagrams kept in Mermaid

Date: 2026-12-27

## Status

Accepted

## Context

Drawing a system is part of designing it, and the student thinks best when sketching by hand. Diagrams also need to live in the repo, show up on GitHub, and be easy to change.

Diagrams that mix levels of detail or use different symbols each time are hard to read and compare.

## Options considered

- **Excalidraw or another drawing tool.** It gives full control over the layout. Not chosen because git can't show clearly what changed, and the agent can't edit the drawings as easily.
- **Mermaid from the start.** There would be no translation step. Not chosen because writing diagram code gets in the way of thinking.
- **Hand sketches, translated into Mermaid.** Chosen. The student thinks on paper, and the repo keeps a version that's easy to change.

## Decision

We will start diagrams as hand sketches, on paper or a tablet. The agent will translate a photo of the sketch into Mermaid exactly as drawn, without adding or fixing anything. Later changes will be made by drawing on the existing diagram or by prompting. The images will be deleted once the student approves the Mermaid version.

We will use the zoom levels of the C4 model: context, containers and components. We will rarely draw the code level. All Mermaid diagrams will follow `course/lab-template/diagram-style.md`, in the course and in lab repos.

We won't keep diagrams in Excalidraw or other drawing tools.

## Consequences

- Diagrams show up on GitHub and in Markdown previews, and git shows what changed.
- Each diagram has one level of detail, and all of them use the same style.
- The original sketches aren't kept, so there's no record of how a diagram started.
- Mermaid controls the layout, so large diagrams can look awkward.
- Mistakes in a sketch carry over into the Mermaid version, which is intended.
- Mermaid doesn't show up in a terminal, so quick sketches in a terminal chat are plain text.
