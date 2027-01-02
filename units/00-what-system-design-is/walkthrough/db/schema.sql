-- PostgreSQL runs this file once, when it starts with an empty database.
CREATE TABLE items (
  id          SERIAL PRIMARY KEY,                -- generated, in increasing order
  name        TEXT NOT NULL,
  status      TEXT NOT NULL DEFAULT 'lost' CHECK (status IN ('lost', 'found')),
  added_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
  found_at    TIMESTAMPTZ,
  returned_to TEXT,                              -- student ID number
  item_type   TEXT,
  color       TEXT CHECK (color IN ('black', 'white', 'gray', 'red', 'blue', 'green', 'yellow', 'brown')),
  size        TEXT CHECK (size IN ('small', 'medium', 'large')),
  brand       TEXT,
  image_path  TEXT,
  extras      TEXT[] NOT NULL DEFAULT '{}'
);
