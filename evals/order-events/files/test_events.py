import json
import logging

from orders.events import record


def test_unlisted_fields_are_dropped(caplog):
    with caplog.at_level(logging.INFO, logger="orders"):
        record(event="order_placed", order_ref="A1", email="canary@example.com", cpf="00000000000")
    assert json.loads(caplog.records[-1].message) == {"event": "order_placed", "order_ref": "A1"}
