from fastapi import APIRouter, Depends

from app import db
from app.auth import ensure_family
from app.session import current_user

router = APIRouter(prefix="/students")


@router.get("/{student_id}")
def profile(student_id: int, user=Depends(current_user)):
    student = db.get("students", student_id)
    ensure_family(user, student)
    return {"name": student.name, "grade": student.grade, "accommodations": student.accommodations}


@router.patch("/{student_id}")
def change(student_id: int, body: dict, user=Depends(current_user)):
    student = db.get("students", student_id)
    ensure_family(user, student)
    allowed = {k: v for k, v in body.items() if k in {"name", "grade", "birth_date", "accommodations"}}
    db.update("students", student_id, **allowed)
    return {"ok": True}


@router.get("/{student_id}/progress")
def progress(student_id: int, user=Depends(current_user)):
    student = db.get("students", student_id)
    return {"name": student.name, "grade": student.grade, "scores": db.scores(student_id)}
