"""Every quarter. Dataset described in docs/partner-university.md"""
import csv
import hashlib

from app import db, sftp


def run(path: str = "/tmp/progress.csv") -> None:
    with open(path, "w", newline="") as fh:
        out = csv.writer(fh)
        out.writerow(["student", "birth_date", "postal_code", "grade", "subject", "score"])
        for r in db.all("SELECT s.cpf, s.birth_date, s.postal_code, s.grade, p.subject, p.score FROM students s JOIN scores p ON p.student_id = s.id"):
            out.writerow([hashlib.sha256(r.cpf.encode()).hexdigest(), r.birth_date, r.postal_code, r.grade, r.subject, r.score])
    sftp.put("university", path)
