from app import consent, db, mail


def run(campaign_id: str) -> None:
    campaign = db.one("SELECT * FROM campaigns WHERE id = %s", (campaign_id,))
    purpose = "partner_offers" if campaign["partner_id"] else "own_offers"
    for person in db.all("SELECT id, email FROM people WHERE active"):
        if consent.is_granted(person["id"], purpose):
            mail.send(person["email"], campaign["subject"], campaign["html"])
            db.execute(
                "INSERT INTO sent (campaign_id, person_id, sent_at) VALUES (%s, %s, now())",
                (campaign_id, person["id"]),
            )
