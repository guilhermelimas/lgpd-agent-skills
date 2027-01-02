from fastapi import APIRouter, Depends, HTTPException

from app import db
from app.moderation import is_offensive
from app.session import current_user

router = APIRouter(prefix="/threads")


@router.post("/{thread_id}")
def post(thread_id: int, body: dict, user=Depends(current_user)):
    if not db.is_member(thread_id, user.role, user.id):
        raise HTTPException(404)
    if is_offensive(body["text"]):
        raise HTTPException(422, "offensive")
    db.insert("messages", thread_id=thread_id, author_role=user.role, author_id=user.id, text=body["text"])
    return {"ok": True}


@router.get("/{thread_id}")
def read(thread_id: int, user=Depends(current_user)):
    if not db.is_member(thread_id, user.role, user.id):
        raise HTTPException(404)
    return db.messages(thread_id)
