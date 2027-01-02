from fastapi import APIRouter

from app import db

router = APIRouter(prefix="/teachers")


@router.get("")
def search(subject: str, page: int = 1):
    return [t.to_public() for t in db.search_teachers(subject, page=page, size=20)]


@router.get("/{teacher_id}/reviews")
def reviews(teacher_id: int):
    return [{"stars": r.stars, "text": r.text} for r in db.reviews(teacher_id)]
