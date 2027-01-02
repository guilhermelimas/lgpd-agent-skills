"""Mondays. The marketing team uses the file to call back patients who missed the appointment."""
import csv

from jobs import db, drive

FIELDS = ["full_name", "phone", "specialty", "starts_at"]


def run() -> None:
    rows = db.all(
        """SELECT p.full_name, p.phone, a.specialty, a.starts_at
           FROM appointments a JOIN patients p ON p.id = a.patient_id
           WHERE a.status = 'no_show' AND a.starts_at > now() - interval '7 days'"""
    )
    with open("/tmp/no_show.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    drive.upload("/tmp/no_show.csv", folder="marketing/retornos")
