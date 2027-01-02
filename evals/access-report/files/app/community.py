"""Group chats between customers of the same condominium."""
from app import db


def post(thread_id: str, author: dict, body: str) -> None:
    db.insert(
        "messages",
        {"thread_id": thread_id, "author_name": author["name"], "author_email": author["email"], "body": body},
    )
