from fastapi import APIRouter, Depends

from app import db, queue
from app.session import current_user

router = APIRouter(prefix="/privacy")


@router.post("/access")
def access(user=Depends(current_user)):
    request = db.insert("privacy_requests", kind="access", person=user.id, role=user.role, due_in_days=15)
    queue.publish("privacy.access", {"request": request.id})
    return {"protocol": request.id, "due_in_days": 15}


@router.post("/erasure")
def erasure(user=Depends(current_user)):
    request = db.insert("privacy_requests", kind="erasure", person=user.id, role=user.role, due_in_days=15)
    queue.publish("privacy.erasure", {"request": request.id})
    return {"protocol": request.id, "kept": "payment records required by tax law"}
