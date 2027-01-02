"""Fridays, 10:00."""
from app import db, mail


def run() -> None:
    for row in db.all("SELECT email FROM mailing_list"):
        mail.send(row.email, "offers")
