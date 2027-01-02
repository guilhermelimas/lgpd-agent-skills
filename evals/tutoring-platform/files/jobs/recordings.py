"""Every day, 04:00. Deletes recordings 90 days after the lesson."""
from datetime import date, timedelta

from app import db, storage


def run() -> None:
    limit = date.today() - timedelta(days=90)
    for lesson in db.all("SELECT id, recording_key FROM lessons WHERE day < :limit AND recording_key IS NOT NULL", limit=limit):
        storage.delete_object(Bucket="aulas-recordings", Key=lesson.recording_key)
        db.execute("UPDATE lessons SET recording_key = NULL WHERE id = :id", id=lesson.id)
