"""Day 5 of each month."""
from app import db, payments


def run() -> None:
    for t in db.all("SELECT id, name, cpf, pix_key FROM teachers WHERE balance > 0"):
        payments.transfer(name=t.name, cpf=t.cpf, pix_key=t.pix_key, amount=db.balance(t.id))
