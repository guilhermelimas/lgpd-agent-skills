import os

import httpx


def is_offensive(text: str) -> bool:
    answer = httpx.post(f"{os.environ['MODERATION_URL']}/check", json={"text": text}, timeout=2)
    return answer.json()["flagged"]
