# Lost and found: design doc

## 1. Context and scope

**Problem:** A campus building's front desk keeps lost items in a drawer and logs them in a paper notebook. About 10 items come in each week. When someone asks about a lost item, staff flip through pages of handwriting. Last month the notebook itself went missing for two days, and nobody knew what was in the drawer or what had been returned.

**Terms**

- **Lost:** the item is in the possession of the Lost and Found desk. It's "lost" to its owner.
- **Found:** the item has been returned to its owner. It's no longer in the desk's possession.

## 2. Goals and non-goals

**Goals**

- Replace the notebook entirely with a small system.
- A desk worker can add a lost item to the list, with a timestamp.
- A desk worker can mark a lost item as found, with a timestamp and the campus ID number of the student it was returned to.
- A desk worker can view current lost items with their descriptive properties and possibly an image. The items themselves are in the desk next to the computer.
- A desk worker can view past lost items that are now found, with the ID of the student each was returned to and the item's image.
- Looking up an item is easy: search by item type, brand or color, all optional.
- The interface for entering a new item is clean.

**Non-goals**

- The public can view the list of lost items online to see if the desk has theirs.
- The system detects that a new lost item was lost and found before, and alerts the student it thinks is the owner.

## 3. Design

### 3.1 Parts (each program that runs separately, and how they connect)

- **Interface:** an HTML page on the desk computer. It sends requests to the API.
- **API server:** exposes the endpoints, which are the boundary. Inside, it may have one file per operation. It doesn't matter whether a request comes from the interface or a terminal.
- **Database:** PostgreSQL, running as its own program. It stores the items.

```mermaid
flowchart LR
  ui["Interface<br/>(HTML page)"]:::service
  api["API server<br/>(exposes the endpoints)"]:::service
  db[("Database<br/>(one row per item)")]:::store

  ui -->|sends requests| api
  api -->|reads and writes items| db

  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
  classDef store fill:#2da04433,stroke:#2da044,stroke-width:2px
```

All of these run on one machine.

### 3.2 Interface

**Table of items (main page)**

```mermaid
flowchart TB
  subgraph table["Table view (main page)"]
    t2["+ add new"]:::service
    t1["filters"]:::service
    t3["name | status | ▢"]:::service
    t4["~ | ~ | ▢"]:::service
    t5["~ | ~ | ▢"]:::service
    t6["(clicking item opens its page)"]:::service
    t2 ~~~ t3
    t1 ~~~ t3
    t3 ~~~ t4 ~~~ t5 ~~~ t6
  end

  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
```

- Each row shows the name, status, image and date added
- Sort by most recently submitted
- Sort by lost or found
- Search by property fields

**Item page**

```mermaid
flowchart TB
  subgraph item["Item view"]
    i2["status<br/>name<br/>id"]:::service
    i1["img"]:::service
    i3["properties (editable)"]:::service
    i4["status can be changed <u>here</u><br/>(although it also appears at top of screen)"]:::service
    i5["save changes"]:::service
    i2 ~~~ i3
    i1 ~~~ i3
    i3 ~~~ i4 ~~~ i5
  end

  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
```

- Shows the image, name, timestamps, status, person returned to (optional) and properties
- Button to mark the item found or lost
- Button to delete the item, which asks for confirmation first

**Add new item**

```mermaid
flowchart TB
  subgraph new["New item"]
    n1["+<br/>add img"]:::service
    n2["name"]:::service
    n3["properties"]:::service
    n4["* required"]:::service
    n5["create item"]:::service
    n1 ~~~ n2 ~~~ n3 ~~~ n4 ~~~ n5
  end

  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
```

- Empty fields to fill out
- Submit button; the status defaults to lost

### 3.3 Endpoints

- **`create_item(properties)`:** adds an item to the database with all of its properties.
  - The properties don't include an ID. The system generates it.
  - An unknown property name returns an error, and nothing is saved.
- **`remove_item(id)`:** permanently removes an item from the database.
  - This isn't the same as marking an item found. A found item stays in the database.
  - An ID that isn't in the database returns an error, and nothing is deleted.
- **`get_item(id)`:** returns all of an item's metadata.
- **`get_items(filter?)`:** returns every item that matches the filter, with all of its fields.
  - **Filters, all optional:**
    - Status: lost or found. Left out, it includes both.
    - Color and size: one or more values. "None" is a value too, for items where it wasn't entered.
    - Brand and item type: one or more, ignoring capital letters and spaces.
    - Student ID the item was returned to: one or more.
    - Time added and time found: a date range with a lower bound, an upper bound or both. An item that hasn't been found never matches a time found.
  - An item has to match every filter used. In a filter with several values, it has to match any one of them.
  - An invalid value, like the color "redd", or an unknown filter name, like "colour", returns an error. Ignoring it would show items that don't match, with no warning.
  - Sorting isn't part of this endpoint. The interface sorts what it gets back.
  - A normal search leaves out soft-deleted data. A special search includes it.
  - Possible addition: a misspelled name or brand still returns similar ones.
- **`update_item(id, properties)`:** changes only the properties provided, and returns the updated item.
  - Example: change the status to found.
  - The ID and the timestamps can't be changed by the client.
  - Changing the status to found sets the found time. Changing it back to lost clears it.
  - An ID that isn't in the database returns an error.

### 3.4 Main flow

**Scenario 1: a student asks about a lost item**

1. A student comes up to the desk and asks about their item. The desk worker asks for some of its properties.
2. The desk worker visually scans the table first. For example, if it's a water bottle, they might just scan through the water bottles. They can also apply filters and search by brand name or color.
3. The desk worker tells the student whether the item comes up, and so whether it's at the desk.
4. If they have it and give it to the student, they mark the item as found and write down the student's ID number with the item.

If another student later asks for the same item, the ID helps find out who the real owner is:

1. A student fakes that the item is theirs and takes it. The desk has that student's ID noted.
2. The truthful owner comes up and asks for the item. The desk sees it marked as found and given to someone else.
3. The desk notes the situation in the item's extras, along with the truthful owner's ID and any other context needed.
4. The desk reaches out to the first student and retrieves the item.
5. Once the item is physically back with its owner, the desk worker types the rightful owner's ID into the student ID field. They can keep the first student's ID in the extras as a record. The status still says found, but now it's correctly found.

**Scenario 2: a student wants their information removed**

1. A student asks for all information about them to be removed from the database, and provides their student ID.
2. The desk worker filters by that student ID and gets a list of all the items tied to it.
3. The student ID is removed from each item. The items stay, because an item's record isn't the student's data.

The removal happens in two phases, in case the student took an item that wasn't theirs and the real owner comes in later:

1. **Soft delete:** the student ID no longer comes up in a normal search. A special search can still find it, to resolve a dispute.
2. **Full delete:** after a waiting period, the student ID is permanently deleted. Undecided: 30 days or 2 months.

**Scenario 3: someone turns in an item**

1. A student shows the desk an item they found with no one around it.
2. The desk worker takes the item, fills out the fields, and creates the item in the database. They might also take a photo and attach it during creation.
3. The desk worker files the item away in the desk, locker, or wherever it's stored.

### 3.5 Data storage (what is saved, and its fields)

A PostgreSQL relational database, with one row per item, indexed by ID.

| Field | Required? | Notes |
|---|---|---|
| ID | yes | Generated by the system, in increasing order |
| Name | yes | |
| Status | yes | Lost or found |
| Time added | yes | Set by the server |
| Time last updated | yes | Set by the server |
| Time found | no | Set by the server. Empty while the item is lost |
| Returned to | no | Student ID number |
| Item type | no | Example: bottle |
| Color | no | Picked from a short fixed list, about 8 colors, so the same color isn't entered several ways |
| Size | no | Small, medium or large |
| Brand | no | Free text |
| Image | no | Stored as an image path |
| Extras | no | A list, for context such as a dispute |

## 4. Alternatives considered

### 4.1 How the system is set up

#### Chosen: an API server and a PostgreSQL database on one machine

- **Gains:** it separates the boundaries of the system. That makes it easier to scale later, use multiple databases, or move the server and database to a different machine.
- **Costs:** it's a bit more complicated than doing everything on the desktop with files. The database can also go down while the API is still running.
- **Why PostgreSQL:** we want a clean separation between the API and the database. The load doesn't require it.

#### Not chosen: everything local, with no server

The interface calls program files through the terminal, passing them the inputs, and the files edit a SQLite database.

```mermaid
flowchart LR
  ui["<b>Desktop interface</b><br/>html?<br/>calls local program files to run commands<br/>updates visual state w/ program responses"]:::service
  term["<b>Terminal</b><br/>middleman for UI + API endpt functions"]:::service

  subgraph cmds["Command files"]
    create["create"]:::service
    read["read"]:::service
    update["update"]:::service
    delete["delete"]:::service
  end

  db[("<b>sqlite db</b><br/>one row per item<br/>indexed by id")]:::store

  ui <--> term
  term <--> create
  term <--> read
  term <--> update
  cmds <--> db

  classDef service fill:#2f81f733,stroke:#2f81f7,stroke-width:2px
  classDef store fill:#2da04433,stroke:#2da044,stroke-width:2px
```

- **Gains:** it's simpler, and SQLite is a closer match for a problem this small. There's no separate database program, so the database can't go down on its own.
- **Why not:** the boundaries aren't separated, so it's harder to scale or move to another machine.

#### Not chosen: hosting the server and database on another machine

The desktop client would reach it over the intranet if the server is local, or over the internet if it's elsewhere.

- **Gains:** more room to scale and modularize. It could connect many lost and found desks, so one desk could look up items at the others and point a person to the right place.
- **Why not:** unneeded for a single lost and found desk.

### 4.2 What `get_items` returns

#### Chosen: every item in full

- **Gains:** the interface can show and sort by any field without the endpoint changing. What the table shows, plus what it sorts by, is already close to every field.
- **Costs:** the response grows with every field added to an item. In a system with much larger items, we would choose the preview instead.

#### Not chosen: a preview of each item

The preview would hold only the fields the table shows or sorts by.

- **Gains:** the response stays small as items gain more fields.
- **Why not:** it would leave out only a few small fields, and the endpoint would have to change each time the table shows or sorts by something new.

#### Not chosen: only the IDs

- **Gains:** it's the smallest response.
- **Why not:** the interface would have to call `get_item` once for every row in the table. If something ever needs only the IDs, it can have its own endpoint.

### 4.3 How brand names are matched

#### Chosen: store the brand as typed, and ignore capital letters and spaces when filtering

- **Gains:** nothing the desk worker typed is lost, and the matching rule can change later without touching stored data.
- **Costs:** the database works out the simplified form of each brand on every search.

#### Not chosen: clean up the brand before storing it

- **Gains:** searches compare the stored text directly, and brands look the same everywhere.
- **Why not:** the original text is gone, and every endpoint that writes a brand has to apply the rule.

### 4.4 Whether the student ID depends on the status

#### Chosen: no rule

- **Gains:** an item can be returned to someone with no student ID, like a teacher or a visitor. The ID can be added later, and it can stay on record if the item comes back to the desk.
- **Costs:** nothing stops a lost item from having a student ID by mistake.

#### Not chosen: an item has a student ID if and only if it's found

- **Gains:** the two fields can never disagree.
- **Why not:** it blocks all three of those cases.

## 5. Failure handling

- **The database is down:** the desk can't look anything up.
  - The interface shows an error: the database is down and we cannot verify. This must look clearly different from a search with no matches, so the desk worker doesn't tell a student their item isn't there.
  - The desk worker searches the physical items by hand. The basic job can still be done without the system.
  - When the database comes back, it has kept its previous state. The desk worker enters any items taken in or given out while it was down.
- **The computer's disk dies:** the volume is gone, and every record with it.
  - Every day, a scheduled job backs up the data to an external drive plugged into the desk computer.
  - A recovery script starts a new database from the backup.
  - Not built in this version.
- **The database drifts from the physical items:** once a week, the desk worker checks that the items in the desk match the items with status lost, and fixes any differences with `update_item`.
- **The desk has the item, but the search doesn't find it:** the logged properties were wrong, or the student gave the wrong ones. Examples: a misspelled brand, confusion over color, or a dispute about size.
  - The desk worker scans the physical items before telling the student they don't have it.
- **The item goes to the wrong student:** handled by the student ID and extras, as in scenario 1.

## 6. How we check it works

**Before launch: tests**

- **Integration tests, on every endpoint (create, read, update, delete):** start from a known state, call the endpoint, and check that it reached the database and the state changed correctly.
- **Unit tests, with the database stubbed:**
  - Calling an endpoint with certain data calls the right function.
  - The server reads the properties correctly.
  - A misspelled name or brand still finds similar ones, if we add that.
  - When the interface gets a "database down" response, it shows the right message.
- **Regression tests:** the tests of key functionality above, run again after every change.

**Checks with exact results**

Run them all with `python3 checks.py`.

| Check | Do | Pass |
|---|---|---|
| Create | Create a blue bottle, then get it by its ID | The same name and color come back, with status lost |
| Database down | Shut off the database, then call `get_item` with an ID | A specific error comes back saying the database is down |
| Update | Create an item, update some of its properties, then get it by its ID | The properties match the update, not the values it was created with |
| Correct the student | Create an item. Update it with the wrong student ID and mark it found. Then update it with the correct student ID | The item has the correct student ID and its status is still found |
| Database container replaced | Create an item and get it. Delete the database container, create a new one, then get the item again | The item is exactly the same as before |

**After launch: measuring**

- Get desk worker feedback on how quickly they can handle students' questions.
- Log the average time between starting a new item and submitting it.
- Log cases of the wrong student receiving an item.
- Let the desk worker note afterward that the desk had an item they told a student it didn't have, with feedback on what the system showed them.
- Save search queries, to compare what the student described with what the desk worker entered when the item came in.
