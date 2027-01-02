import os

from itsdangerous import URLSafeSerializer

signer = URLSafeSerializer(os.environ["LINK_SECRET"], salt="report")


def report_link(student_id: int) -> str:
    return f"https://aulas.example.com/r/{signer.dumps({'student': student_id})}"


def read_report_link(token: str) -> int:
    return signer.loads(token)["student"]
