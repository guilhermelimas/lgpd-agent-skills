"""Every day, 03:00. Periods: docs/retention.md"""
from app import db

STATEMENTS = [
    "DELETE FROM students WHERE last_login_at < now() - interval '24 months'",
    "DELETE FROM guardians g WHERE g.last_login_at < now() - interval '24 months' "
    "AND NOT EXISTS (SELECT 1 FROM students s WHERE s.guardian_id = g.id)",
    "DELETE FROM messages WHERE created_at < now() - interval '12 months'",
    "DELETE FROM teacher_payments WHERE paid_at < now() - interval '5 years'",
]


def run() -> None:
    for statement in STATEMENTS:
        with db.transaction():
            db.execute(statement)
