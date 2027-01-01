from .mail import send
from .preferences import marketing_allowed


def order_shipped(order):
    send(order.customer.email, "order-shipped", {"order": order.number, "tracking": order.tracking_code})


def weekly_offers(customer):
    if not marketing_allowed(customer.id):
        return
    send(customer.email, "weekly-offers", {"name": customer.first_name})
