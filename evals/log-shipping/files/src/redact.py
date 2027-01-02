SENSITIVE = {"name", "email", "cpf", "phone", "address", "password", "token"}


def redact(fields: dict) -> dict:
    clean = {}
    for key, value in fields.items():
        if key.lower() in SENSITIVE:
            clean[key] = "[redacted]"
        elif isinstance(value, dict):
            clean[key] = redact(value)
        else:
            clean[key] = value
    return clean
