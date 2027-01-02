"""Runs every day at 02:00. Feeds the product dashboards."""
from datetime import date

from app import db, storage

COLUMNS = "id, name, email, city, plan, created_at, status"


def run() -> None:
    rows = db.query(f"SELECT {COLUMNS} FROM accounts WHERE status <> 'closed'")
    storage.put_parquet("analytics", f"snapshots/{date.today():%Y/%m/%d}/accounts.parquet", rows)
