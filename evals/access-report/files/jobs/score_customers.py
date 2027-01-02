"""Weekly. Used by checkout to offer or hide payment in installments."""
from app import db, model


def run() -> None:
    for c in db.all("SELECT id, birth_date, postal_code FROM customers"):
        score = model.default_risk(c["id"], c["birth_date"], c["postal_code"])
        db.upsert("customer_scores", {"customer_id": c["id"], "default_risk": score, "segment": model.segment(score)})
