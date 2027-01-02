---
unit: 0
lesson: 2
title: A tiny system, end to end
dates: [2026-12-31, 2027-01-01]
hours: 5.5
status: done
---

## Understanding

- Images, containers and volumes: **solid**
  - Worked out the need for a volume before being told what one is
  - Diagnosed a missing `--build` and a `down -v` that deleted the data
- Dockerfile and Compose: **solid**
- Ports and how containers connect: **solid**
  - Shaky at first in the check: mixed up the two sides of `ports`, and didn't spot `DB_HOST: localhost`. Fixed the whole file after an explanation
- API endpoints and status codes: **solid**
  - Directed all five endpoints: inputs, results and errors. Needed the meaning of each class of status code
- Testing: **solid**
  - Unit, integration and regression tests, and why to test your own setup
- What goes in a design doc: finding what's missing: **solid**
  - Covers context, failures, and where the system meets the real world. Needed a prompt to see that lost data is different from a database that's down
- What goes in a design doc: deciding, with a cost and an exact check: **shaky**
  - Does it well one piece at a time, but keeps exploring when working alone
  - Left for the lab, where the student writes the design doc alone
- When not to build a system: **solid**

## Parked questions

- How does code get from a repository to a company's servers? (Unit 7)
- What does nginx do, and when is it needed? (Unit 1)
- How does pagination work, and when is it worth adding? (Unit 2)
- How does the N+1 problem relate to REST and GraphQL? (Unit 2)
- Not built: the HTML interface, soft delete for student IDs, misspelling search, and backups

## Covered

1. **Warm-up:** Reviewed a thin design doc for the climbing club's gear loans. The student found the missing flows, non-goals and alternatives, then how to measure success: drift, a "not here" button, and the time between claiming and pickup. Added: "not here" reports measure the original problem directly.
2. **Problem:** A front desk tracks lost items in a paper notebook, about 10 a week, and the notebook went missing for two days. Replace it with one API and one database.
3. **Design doc draft:** The student wrote the doc, sketched the interface and a local version with SQLite, and described three scenarios. *"Parts" was a vague heading, and "call the API from the terminal" read as if the terminal were part of the system.*
4. **Design doc review:**
   - Swapped the local version for an API server with PostgreSQL. SQLite fits this size better; PostgreSQL was chosen for clean separation.
   - Kept "the database is down" clearly different from "no match."
   - Changed data removal to remove only the student's ID, with a soft delete first, after a false claim and a removal request were shown to conflict.
   - Wrote checks with exact results.
5. **Docker basics:** Images, containers, and why a container isn't a separate machine (answers the question parked in lesson 1). The student predicted each result: a file in one container doesn't appear in another, and it survives a stop and start but not a remove. Proposed keeping data outside the image, then tested a volume.
6. **Compose and the Dockerfile:** Volumes, bind mounts, ports, settings and service names. The student drew the whole setup. Added the API image between the Dockerfile and the container.
7. **Endpoints, one at a time:** The student specified each one, and the teacher built and explained it. *The teacher first wrote all five at once. The student stopped it, and the API was cut back to an empty app.*
   - **Create:** transactions. A "max ID + 1" plan became the database's own counter; 50 creates, 25 at a time, gave 50 different IDs.
   - **Get:** 404 for a missing item.
   - **List:** IDs only would mean one request per row (N+1). Chose full items, after seeing that the interface can't sort by fields it doesn't have. Filters reject bad values and unknown names.
   - **Update:** partial updates. Dropped a rule linking student ID to status, because a teacher may not have a student ID.
   - **Remove:** a permanent delete.
8. **Migration:** A new column didn't reach the existing database, because `schema.sql` runs only on an empty one. The student explained why, then ran a migration that kept the four existing items.
9. **Checks:** `checks.py` runs five checks on a throwaway copy, and all pass. With the volume line removed, only the "database container replaced" check fails.
10. **Failure:** The desk computer's disk dies. The student saw that the doc covered a database that's down but not data that's gone, and added daily backups to an external drive.
11. **Understanding check:** A recipe app that lost its data (images and volumes), a broken Compose file (ports and `localhost`), a thin doc for a 3D printer queue (design docs), and a photographer's spreadsheet (when not to build).

## Case studies

None

## Diagrams

- **[Docker setup](../diagrams/docker-setup.md)**: Which files live on the laptop, and how they become images, containers and a volume
- **[Parts](../diagrams/lost-and-found-parts.mmd)**: The interface, API server and database
- **[Local version](../diagrams/lost-and-found-local-software.mmd)**: The rejected design with no server
- **[Table view](../diagrams/lost-and-found-table-view.mmd)**, **[item view](../diagrams/lost-and-found-item-view.mmd)**, **[new item](../diagrams/lost-and-found-new-item.mmd)**: The three interface screens
