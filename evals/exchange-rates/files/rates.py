import os

import httpx


def latest(base: str, quote: str) -> float:
    response = httpx.get(
        f"{os.environ['RATES_URL']}/latest",
        params={"base": base, "symbols": quote},
        timeout=5,
    )
    response.raise_for_status()
    return float(response.json()["rates"][quote])
