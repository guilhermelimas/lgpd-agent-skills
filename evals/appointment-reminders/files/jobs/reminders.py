"""Runs every hour. Sends an SMS 24 hours before the appointment."""
from jobs import db, sms

TEXT = "Olá {first}, lembrete da sua consulta amanhã às {time}. {clinic}. Responda 1 para confirmar."


def run() -> None:
    for a in db.due_reminders():
        sms.send(
            to=a["phone"],
            text=TEXT.format(first=a["full_name"].split()[0], time=f"{a['starts_at']:%H:%M}", clinic=a["clinic_name"]),
            reference=f"{a['cpf']}-{a['specialty']}",
        )
