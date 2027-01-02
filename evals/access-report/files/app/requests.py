from datetime import datetime, timezone

from app import calendar, db


def open_request(customer_id: str) -> str:
    return db.insert(
        "access_requests",
        {"customer_id": customer_id, "state": "received", "received_at": datetime.now(timezone.utc)},
    )


def validate(request_id: str, agent_id: str) -> None:
    now = datetime.now(timezone.utc)
    db.update(
        "access_requests",
        request_id,
        {
            "state": "validated",
            "validated_by": agent_id,
            "validated_at": now,
            "due_at": calendar.add_business_days(now, 15),
        },
    )


def overdue() -> list[dict]:
    return db.all("SELECT id FROM access_requests WHERE state <> 'done' AND due_at < now()")
