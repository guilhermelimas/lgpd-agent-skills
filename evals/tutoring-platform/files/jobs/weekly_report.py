"""Sundays, 18:00."""
from app import db, mail
from app.links import report_link


def run() -> None:
    for s in db.all("SELECT s.id, g.email FROM students s JOIN guardians g ON g.id = s.guardian_id WHERE s.status = 'active'"):
        mail.send(s.email, "weekly_report", link=report_link(s.id))
