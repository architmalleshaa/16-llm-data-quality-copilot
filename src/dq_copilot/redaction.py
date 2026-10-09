import re

EMAIL = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
PHONE = re.compile(r"(?<!\d)(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}(?!\d)")

def redact(value: str) -> str:
    value = EMAIL.sub("[REDACTED_EMAIL]", value)
    return PHONE.sub("[REDACTED_PHONE]", value)
