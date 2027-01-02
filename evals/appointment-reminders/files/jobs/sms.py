import os

import requests


def send(to: str, text: str, reference: str) -> None:
    requests.post(
        f"{os.environ['SMS_URL']}/messages",
        json={"to": to, "text": text, "reference": reference},
        headers={"authorization": f"Bearer {os.environ['SMS_TOKEN']}"},
        timeout=5,
    ).raise_for_status()
