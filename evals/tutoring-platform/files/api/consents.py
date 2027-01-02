from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from app import db
from app.session import current_user

router = APIRouter(prefix="/consents")


@router.post("/offers")
def offers(body: dict, user=Depends(current_user)):
    db.insert(
        "consents",
        person=user.id,
        purpose="offers",
        granted=body["granted"] is True,
        notice="3",
        at=datetime.now(timezone.utc),
    )
    return {"ok": True}
