CREATE TABLE candidates (
  id          uuid PRIMARY KEY,
  job_id      uuid NOT NULL REFERENCES jobs (id),
  job_title   text NOT NULL,
  full_name   text NOT NULL,
  email       text NOT NULL,
  resume_text text NOT NULL,
  status      text NOT NULL,
  closed_at   timestamptz,
  updated_at  timestamptz NOT NULL DEFAULT now()
);
