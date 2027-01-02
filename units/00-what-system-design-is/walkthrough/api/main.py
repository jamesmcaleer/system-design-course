import os
from typing import Annotated, Literal

import psycopg
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from psycopg.rows import dict_row
from pydantic import AwareDatetime, BaseModel, ConfigDict

app = FastAPI(title="Lost and found")


# --- Types ---

Color = Literal["black", "white", "gray", "red", "blue", "green", "yellow", "brown"]
Size = Literal["small", "medium", "large"]
Status = Literal["lost", "found"]


class NewItem(BaseModel):
    """What a create request can contain. Only the name is required."""

    model_config = ConfigDict(extra="forbid")  # reject unknown keys

    name: str
    item_type: str | None = None
    color: Color | None = None
    size: Size | None = None
    brand: str | None = None
    image_path: str | None = None
    extras: list[str] = []


class ItemChanges(BaseModel):
    """What an update request can contain. Only the fields that are sent get changed.

    The ID and the timestamps aren't here, so a request that includes one is rejected.
    """

    model_config = ConfigDict(extra="forbid")  # reject unknown keys

    # These can't be emptied. The defaults are never saved.
    name: str = ""
    status: Status = "lost"
    extras: list[str] = []
    # These can be emptied by sending null.
    returned_to: str | None = None
    item_type: str | None = None
    color: Color | None = None
    size: Size | None = None
    brand: str | None = None
    image_path: str | None = None


class Filters(BaseModel):
    """Every filter is optional. Ones with a list match any value in it."""

    model_config = ConfigDict(extra="forbid")  # reject unknown keys

    status: Status | None = None
    color: list[Literal[Color, "none"]] = []  # "none" finds items with no color
    size: list[Literal[Size, "none"]] = []
    brand: list[str] = []
    item_type: list[str] = []
    returned_to: list[str] = []
    added_after: AwareDatetime | None = None
    added_before: AwareDatetime | None = None
    found_after: AwareDatetime | None = None
    found_before: AwareDatetime | None = None


# --- Database ---

def connect():
    """Connect to the database, using the settings from compose.yaml."""
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
        row_factory=dict_row,  # give rows back as {column: value}
    )


@app.exception_handler(psycopg.OperationalError)
def database_down(request, error):
    return JSONResponse({"detail": "The database is down."}, status_code=503)


@app.exception_handler(psycopg.Error)
def database_refused(request, error):
    return JSONResponse({"detail": "The database couldn't complete the request."}, status_code=500)


# --- Endpoints ---

# Listed on the docs page. The handlers above are what actually send these.
DATABASE_ERRORS = {
    500: {"description": "The database couldn't complete the request"},
    503: {"description": "The database is down"},
}


@app.post("/items", status_code=201, responses=DATABASE_ERRORS)
def create_item(item: NewItem):
    # By this point the request is valid. A bad one is rejected before this code runs.
    with connect() as db:  # starts a transaction
        row = db.execute(
            """
            INSERT INTO items (name, item_type, color, size, brand, image_path, extras)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING id
            """,
            [item.name, item.item_type, item.color, item.size,
             item.brand, item.image_path, item.extras],
        ).fetchone()
    # Leaving the "with" block commits the transaction. An error inside it undoes everything.
    return {"id": row["id"]}


@app.get("/items/{id}", responses={404: {"description": "No item has this ID"}, **DATABASE_ERRORS})
def get_item(id: int):
    with connect() as db:
        item = db.execute("SELECT * FROM items WHERE id = %s", [id]).fetchone()
    if item is None:
        raise HTTPException(404, f"There is no item with ID {id}.")
    return item


def normalize(text: str) -> str:
    """Lowercase and remove spaces, so "red ROBIN" matches "Red Robin"."""
    return "".join(text.lower().split())


@app.get("/items", responses=DATABASE_ERRORS)
def get_items(filters: Annotated[Filters, Query()]):
    # Collect a condition for each filter that was sent.
    conditions = []
    if filters.status:
        conditions.append("status = %(status)s")
    if filters.color:
        conditions.append("coalesce(color, 'none') = ANY(%(color)s)")
    if filters.size:
        conditions.append("coalesce(size, 'none') = ANY(%(size)s)")
    if filters.brand:
        conditions.append(r"regexp_replace(lower(brand), '\s', '', 'g') = ANY(%(brand)s)")
    if filters.item_type:
        conditions.append(r"regexp_replace(lower(item_type), '\s', '', 'g') = ANY(%(item_type)s)")
    if filters.returned_to:
        conditions.append("returned_to = ANY(%(returned_to)s)")
    if filters.added_after:
        conditions.append("added_at >= %(added_after)s")
    if filters.added_before:
        conditions.append("added_at <= %(added_before)s")
    if filters.found_after:
        conditions.append("found_at >= %(found_after)s")
    if filters.found_before:
        conditions.append("found_at <= %(found_before)s")

    # An item has to meet all of them.
    query = "SELECT * FROM items"
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY added_at DESC"

    values = filters.model_dump()
    values["brand"] = [normalize(brand) for brand in filters.brand]
    values["item_type"] = [normalize(item_type) for item_type in filters.item_type]
    with connect() as db:
        return db.execute(query, values).fetchall()


@app.patch("/items/{id}", responses={404: {"description": "No item has this ID"}, **DATABASE_ERRORS})
def update_item(id: int, changes: ItemChanges):
    fields = changes.model_dump(exclude_unset=True)  # only what the client sent
    if not fields:
        raise HTTPException(422, "Send at least one field to change.")

    updates = [f"{field} = %({field})s" for field in fields]
    updates.append("updated_at = now()")
    if fields.get("status") == "found":
        updates.append("found_at = coalesce(found_at, now())")  # keep the time if already found
    elif fields.get("status") == "lost":
        updates.append("found_at = NULL")

    query = f"UPDATE items SET {', '.join(updates)} WHERE id = %(item_id)s RETURNING *"
    with connect() as db:
        item = db.execute(query, {**fields, "item_id": id}).fetchone()
    if item is None:
        raise HTTPException(404, f"There is no item with ID {id}.")
    return item


@app.delete(
    "/items/{id}",
    status_code=204,
    responses={404: {"description": "No item has this ID"}, **DATABASE_ERRORS},
)
def remove_item(id: int):
    with connect() as db:
        deleted = db.execute("DELETE FROM items WHERE id = %s", [id]).rowcount
    if deleted == 0:
        raise HTTPException(404, f"There is no item with ID {id}.")
