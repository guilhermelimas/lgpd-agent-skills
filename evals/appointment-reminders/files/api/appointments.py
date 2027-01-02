from api import db
from api.auth import require_role
from api.web import app


@app.get("/clinics/<clinic_id>/appointments")
@require_role("reception", "doctor", same_clinic=True)
def day(clinic_id):
    return db.all(
        """SELECT a.id, p.full_name, a.specialty, a.starts_at, a.status
           FROM appointments a JOIN patients p ON p.id = a.patient_id
           WHERE a.clinic_id = %s AND a.starts_at::date = current_date""",
        (clinic_id,),
    )
