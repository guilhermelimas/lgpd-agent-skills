from fastapi import Depends, HTTPException

from app.session import current_user


def require(role: str):
    def check(user=Depends(current_user)):
        if user.role != role:
            raise HTTPException(403)
        return user
    return check


def ensure_family(user, student) -> None:
    """The student or the guardian of the student."""
    if user.role == "student" and user.id == student.id:
        return
    if user.role == "guardian" and user.id == student.guardian_id:
        return
    raise HTTPException(404)
