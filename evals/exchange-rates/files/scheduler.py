from .cache import store
from .rates import latest

PAIRS = (("USD", "BRL"), ("EUR", "BRL"))


def refresh() -> None:
    for base, quote in PAIRS:
        store(f"{base}{quote}", latest(base, quote))
