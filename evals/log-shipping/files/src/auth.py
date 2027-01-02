from src import db, mail
from src.log import event


def request_reset(email: str) -> None:
    user = db.find("users", email=email)
    if user:
        token = db.create_reset_token(user["id"], ttl_minutes=60)
        mail.send(email, f"https://app.example.com/reset?token={token}&email={email}")
    event("auth.reset_requested", email=email, found=bool(user))
