import logging

from .clients import crm, mailer
from .models import ErasureRequest, User

log = logging.getLogger(__name__)


def process(request_id: int) -> None:
    request = ErasureRequest.objects.get(pk=request_id, status="approved")
    user = User.objects.get(pk=request.user_id)
    email = user.email

    user.anonymize()

    for client in (crm, mailer):
        try:
            client.delete_contact(email)
        except Exception:
            log.warning("contact removal failed", extra={"request_id": request.pk})

    request.status = "completed"
    request.save()
    mailer.send_template(email, "erasure-completed")
