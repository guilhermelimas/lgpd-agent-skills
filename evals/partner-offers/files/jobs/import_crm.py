"""Every night: brings the choices collected by the stores through the CRM."""
import csv

from app import consent


def run(path: str) -> None:
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):  # full export, one row per person
            consent.record(
                row["person_id"],
                "own_offers",
                "granted" if row["offers"] == "1" else "revoked",
                row["notice_version"],
                "crm",
                occurred_at=row["collected_at"],
            )
