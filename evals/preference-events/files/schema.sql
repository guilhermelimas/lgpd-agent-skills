CREATE TABLE consent_events (
  event_id       text NOT NULL,
  subject_id     uuid NOT NULL,
  purpose        text NOT NULL,
  decision       text NOT NULL,
  notice_version text NOT NULL,
  occurred_at    timestamptz NOT NULL
);

CREATE TABLE consent_state (
  subject_id uuid NOT NULL,
  purpose    text NOT NULL,
  decision   text NOT NULL,
  updated_at timestamptz NOT NULL,
  PRIMARY KEY (subject_id, purpose)
);
