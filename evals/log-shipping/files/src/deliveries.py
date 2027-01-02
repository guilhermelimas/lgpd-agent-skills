from src import db
from src.log import event


def create(payload: dict) -> dict:
    delivery = db.insert("deliveries", payload)
    event("delivery.created", delivery_id=delivery["id"], zone=delivery["zone"])
    return delivery


def reschedule(delivery_id: str, slots: list[dict]) -> None:
    delivery = db.get("deliveries", delivery_id)
    db.update("deliveries", delivery_id, {"slots": slots})
    event("delivery.rescheduled", delivery_id=delivery_id, slots=len(slots), stops=delivery["stops"])


def metrics() -> None:
    for zone, total in db.count_by("deliveries", "zone"):
        event("delivery.daily_total", zone=zone, total=total)
