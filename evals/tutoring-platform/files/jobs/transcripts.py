"""After each lesson."""
import httpx

from app import db, storage
from app.settings import settings


def run(lesson_id: int) -> None:
    lesson = db.get("lessons", lesson_id)
    audio = storage.get_object(Bucket="aulas-recordings", Key=lesson.recording_key)["Body"].read()
    answer = httpx.post(f"{settings.transcription_url}/v1/transcripts", content=audio, timeout=120)
    db.update("lessons", lesson_id, transcript=answer.json()["text"])
