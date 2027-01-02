import json
import logging

from src.redact import redact

logger = logging.getLogger("entregas")


def event(name: str, **fields) -> None:
    logger.info(json.dumps({"event": name, **redact(fields)}, default=str))
