from time import monotonic

from .events import record
from .gateway import submit


def place(order, customer):
    started = monotonic()
    result = submit(order, customer)
    record(
        event="order_placed",
        order_ref=order.ref,
        status=result.status,
        duration_ms=int((monotonic() - started) * 1000),
    )
    return result
