-- For databases created before updated_at was added to schema.sql.
BEGIN;
ALTER TABLE items ADD COLUMN updated_at TIMESTAMPTZ NOT NULL DEFAULT now();
UPDATE items SET updated_at = added_at;  -- rule for existing items: unchanged since they were added
COMMIT;
