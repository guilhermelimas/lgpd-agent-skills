from fastapi import APIRouter

from app import db
from app.links import read_report_link

router = APIRouter()


@router.get("/r/{token}")
def weekly_report(token: str):
    """Opened from the weekly e-mail, without login."""
    student = db.get("students", read_report_link(token))
    return {
        "student": student.name,
        "grade": student.grade,
        "scores": db.scores(student.id),
        "teacher_comments": db.comments(student.id),
    }
