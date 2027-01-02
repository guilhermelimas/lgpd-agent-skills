import argparse

from app import db, queue, search, storage


@queue.subscribe("account.closed", max_retries=10, dead_letter="erase.dlq")
def erase(event: dict) -> None:
    account_id = event["account_id"]
    storage.delete_prefix("avatars", f"{account_id}/")
    storage.delete_prefix("documents", f"{account_id}/")
    search.delete("accounts", account_id)
    with db.transaction():
        db.execute("DELETE FROM addresses WHERE account_id = %s", (account_id,))
        db.execute("DELETE FROM devices WHERE account_id = %s", (account_id,))
        db.execute(
            "UPDATE accounts SET name = NULL, email = NULL, phone = NULL, erased_at = now() WHERE id = %s",
            (account_id,),
        )
    # invoices stay: docs/policy.md


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", required=True)
    erase({"account_id": parser.parse_args().account})
