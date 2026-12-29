---
unit: 0
lesson: 1
title: What a system is, and why you design one
dates: [2026-12-28]
hours: 1.5
status: done
---

## Understanding

- What a system is, and its boundary: **solid**
  - Draws the boundary around what you own; treats outside services as things that can fail
  - Left the cook and the tablet app out of the food truck system
- Requirements: **solid**
  - Clarifies terms and asks how things work today, and lets the answers change the design
  - Asked for the real problem only after a nudge, in both the lesson and the check. Own takeaway: start with the problem
- Tradeoffs: **solid**
  - Shaky at first in the check: named a benefit or a small cost. Then showed how a wrong wait estimate hurts in both directions
- Why write a design doc, and when to skip it: **solid**
- What goes in a design doc: **shaky**
  - Lists the right sections, and finds failures and their damage
  - Needed several prompts for specifics, stopped before saying what the doc should decide, and never mentioned how to check that the system works
  - Left for lesson 2, where the student drafts a real one

## Parked questions

- How do containers work at the hardware level, and are they really separate systems? (Lesson 2)
- How does a database make a check and a write one indivisible step? (Unit 3)
- Do caches live on servers? (Unit 4)

## Covered

1. **Problem:** A gear-loan program for a climbing club runs on one laptop. Now 200 members want to borrow and return gear from their phones. What has to change?
2. **Attempt:** Client, address, always-on server, API and database with each item's state. Asked whether a server and database share a computer: both happen, and one machine is plenty here.
3. **Two workflows:** A, take the gear then log it; B, claim it on the phone then pick it up. The student first said the technology was about the same, but found that in A the shelf is the truth, and that B may need three states: available, claimed, taken.
4. **Race condition:** Two members want the last rope at once. In A the physical world picks the winner; in B the database does. Corrected: databases run many transactions at once, and the system needs exactly one winner, not the truly first one.
5. **What a system is:** The student's definition was the parts you own, with clients and Stripe outside. Built on it: parts that work together for a purpose, inside a boundary you choose. The app is yours but runs on a device you don't control.
6. **Requirements:** The student asked about unique vs. counted items, staffing, trust and a shared tablet, but not what problem the club has. The answer: members travel 30 minutes and find the gear gone.
7. **Choice and tradeoff:** Chose B on phones. Its cost: it only works if the database matches the shelf, and people forget. The student proposed one counter per item, with a rope as a maximum of 1. Added loan records for who has what.
8. **Failure:** A claim still open after 24 hours. The student proposed a 1-hour hold that expires, traced a late pickup, and concluded that state drifts from the real world when nothing enforces it. Added: accept some drift, and make it easy to notice and fix.
9. **Design docs:** What goes wrong if three engineers get only one sentence. The student outlined the problem, rules, API, data, scenarios, alternatives and tradeoffs. Added non-goals and how to check it works. Split branches into states, key flows and failures.
10. **Takeaways:** People bring solutions, not problems; start with the simplest design that fits; there's no best design, only the best fit; every choice gives something up; ask what goes wrong at every step. *These came only when the student asked. The single scenario took the whole lesson without a step back to the big picture.*
11. **Understanding check:** Food truck orders (boundary), a tutoring center's waiting screen (requirements and tradeoffs), and a mailroom design doc next to a 20-line script (design docs). Spotted the drift problem again in the mailroom, unprompted.

## Case studies

None

## Diagrams

None
