from src.redact import redact


def test_top_level():
    assert redact({"email": "ana@example.com"}) == {"email": "[redacted]"}


def test_nested():
    assert redact({"customer": {"cpf": "x", "tier": "gold"}}) == {
        "customer": {"cpf": "[redacted]", "tier": "gold"}
    }


def test_case():
    assert redact({"Email": "ana@example.com"}) == {"Email": "[redacted]"}
