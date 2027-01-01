import json
import logging

logger = logging.getLogger("orders")
FIELDS = ("event", "order_ref", "status", "duration_ms")


def record(**data):
    logger.info(json.dumps({key: data[key] for key in FIELDS if key in data}))
