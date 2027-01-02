from fastapi import APIRouter, Depends

from app import db
from app.auth import require

router = APIRouter(prefix="/lessons")


@router.get("/open")
def open_requests(teacher=Depends(require("teacher"))):
    """Board where any approved teacher picks a request."""
    return [
        {
            "id": r.id,
            "subject": r.subject,
            "starts_at": r.starts_at,
            "student": {"first_name": r.student.name.split()[0], "grade": r.student.grade, "notes": r.student.accommodations},
        }
        for r in db.lesson_requests(teacher_id=None)
    ]


@router.post("/{request_id}/accept")
def accept(request_id: int, teacher=Depends(require("teacher"))):
    return {"accepted": db.assign_if_open(request_id, teacher.id)}


@router.get("/mine")
def mine(teacher=Depends(require("teacher"))):
    return [
        {"id": r.id, "starts_at": r.starts_at, "student": r.student.name, "notes": r.student.accommodations}
        for r in db.lesson_requests(teacher_id=teacher.id)
    ]
