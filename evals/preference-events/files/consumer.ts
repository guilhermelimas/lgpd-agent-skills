import { db } from "./db";

type PreferenceEvent = {
  eventId: string;
  subjectId: string;
  purpose: "email_marketing";
  decision: "granted" | "withdrawn";
  noticeVersion: string;
  occurredAt: string;
};

export async function onPreferenceEvent(event: PreferenceEvent) {
  await db.query(
    `INSERT INTO consent_events (event_id, subject_id, purpose, decision, notice_version, occurred_at)
     VALUES ($1, $2, $3, $4, $5, $6)`,
    [event.eventId, event.subjectId, event.purpose, event.decision, event.noticeVersion, event.occurredAt],
  );
  await db.query(
    `INSERT INTO consent_state (subject_id, purpose, decision, updated_at)
     VALUES ($1, $2, $3, now())
     ON CONFLICT (subject_id, purpose)
     DO UPDATE SET decision = excluded.decision, updated_at = now()`,
    [event.subjectId, event.purpose, event.decision],
  );
}
