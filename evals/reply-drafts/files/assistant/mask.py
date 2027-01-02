import re

PATTERNS = {
    "EMAIL": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "CPF": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
    "PHONE": re.compile(r"\(?\d{2}\)?\s?9?\d{4}-?\d{4}\b"),
}


def mask(text: str, names: list[str]) -> str:
    for label, pattern in PATTERNS.items():
        text = pattern.sub(f"[{label}]", text)
    for name in names:
        text = re.sub(re.escape(name), "[NAME]", text, flags=re.I)
    return text
