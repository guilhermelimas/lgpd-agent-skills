from fastapi import HTTPException, Request

from app import store

COOKIE = {"key": "sid", "httponly": True, "secure": True, "samesite": "lax", "max_age": 60 * 60 * 12}


def current_user(request: Request):
    user = store.get(request.cookies.get("sid", ""))
    if user is None:
        raise HTTPException(401)
    return user
