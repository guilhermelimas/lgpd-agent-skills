CREATE TABLE members (
  id            uuid PRIMARY KEY,
  unit_id       uuid NOT NULL,
  name          text NOT NULL,
  email         text NOT NULL,
  plan          text NOT NULL,
  turnstile_ref vector(512),
  coach_notes   text
);
