from datetime import datetime, timezone

from app import db, queue


def close_account(account_id: str) -> None:
    now = datetime.now(timezone.utc)
    db.execute(
        "UPDATE accounts SET status = 'closed', closed_at = %s WHERE id = %s",
        (now, account_id),
    )
    db.execute(
        "INSERT INTO closure_ledger (account_id, closed_at) VALUES (%s, %s)",
        (account_id, now),
    )
    queue.publish("account.closed", {"account_id": account_id})
