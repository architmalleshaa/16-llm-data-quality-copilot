from jsonschema import validate

TRIAGE_SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["incident_id", "category", "summary", "evidence", "recommended_action", "confidence"],
    "properties": {
        "incident_id": {"type": "string"}, "category": {"type": "string"},
        "summary": {"type": "string", "minLength": 1},
        "evidence": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        "recommended_action": {"type": "string", "minLength": 1},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1}
    }
}

def validate_triage(payload: dict, incident_id: str) -> dict:
    validate(payload, TRIAGE_SCHEMA)
    if payload["incident_id"] != incident_id:
        raise ValueError("response incident_id does not match request")
    return payload
