from dataclasses import dataclass

from .billing import issue_nfe
from .mailer import send_receipt


@dataclass(frozen=True)
class Checkout:
    full_name: str
    email: str
    cpf: str
    billing_address: str
    phone: str | None = None


def complete(order_id: str, data: Checkout) -> None:
    issue_nfe(
        order_id,
        name=data.full_name,
        document=data.cpf,
        address=data.billing_address,
    )
    send_receipt(data.email, order_id)
