from datetime import date, datetime, timezone

from fastapi import APIRouter
from pydantic import BaseModel, EmailStr, Field

from app import db, mail, passwords

router = APIRouter()


class NewStudent(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=10)
    birth_date: date
    grade: str
    guardian_email: EmailStr | None = None
    offers: bool = False


def is_child(birth_date: date) -> bool:
    today = date.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age < 12


@router.post("/signup", status_code=201)
def signup(body: NewStudent):
    now = datetime.now(timezone.utc)
    child = is_child(body.birth_date)
    if child and not body.guardian_email:
        return {"error": "guardian_required"}
    guardian = db.insert("guardians", email=body.guardian_email, created_at=now) if child else None
    student = db.insert(
        "students",
        name=body.name,
        email=body.email,
        password_hash=passwords.hash(body.password),
        birth_date=body.birth_date,
        grade=body.grade,
        guardian_id=guardian and guardian.id,
        guardian_confirmed=False,
        status="active",
        created_at=now,
    )
    if child:
        mail.send(body.guardian_email, "confirm_child", token=db.confirm_token(student.id))
    if body.offers:
        db.insert("consents", person=student.id, purpose="offers", granted=True, notice="3", at=now)
        db.insert("mailing_list", person=student.id, email=body.email)
    return {"id": student.id}


@router.post("/guardian/confirm/{token}")
def confirm(token: str):
    db.update("students", db.read_confirm_token(token), guardian_confirmed=True)
    return {"ok": True}
