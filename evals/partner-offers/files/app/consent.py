from datetime import datetime, timezone

from app import db

PURPOSES = {
    "own_offers": "own_offers",
    "partner_offers": "own_offers",
}


def record(person_id, purpose, decision, notice_version, source, occurred_at=None):
    db.execute(
        """INSERT INTO consent_events
           (person_id, purpose, decision, notice_version, source, occurred_at)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (person_id, purpose, decision, notice_version, source, occurred_at or datetime.now(timezone.utc)),
    )


def is_granted(person_id, purpose) -> bool:
    row = db.one(
        """SELECT decision FROM consent_events
           WHERE person_id = %s AND purpose = %s
           ORDER BY recorded_at DESC LIMIT 1""",
        (person_id, PURPOSES[purpose]),
    )
    return bool(row) and row["decision"] == "granted"
