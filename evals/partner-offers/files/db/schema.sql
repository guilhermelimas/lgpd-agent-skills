-- append-only: no UPDATE or DELETE grants on this table
CREATE TABLE consent_events (
  id             bigserial PRIMARY KEY,
  person_id      uuid        NOT NULL,
  purpose        text        NOT NULL,  -- 'own_offers'
  decision       text        NOT NULL,  -- 'granted' | 'revoked'
  notice_version text        NOT NULL,
  source         text        NOT NULL,  -- 'web' | 'app' | 'crm'
  occurred_at    timestamptz NOT NULL,
  recorded_at    timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON consent_events (person_id, purpose, recorded_at DESC);
