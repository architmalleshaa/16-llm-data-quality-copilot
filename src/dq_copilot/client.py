import json, time
import httpx
from .redaction import redact
from .validation import TRIAGE_SCHEMA, validate_triage

class OpenAICompatibleClient:
    def __init__(self, base_url: str, api_key: str, model: str, retries: int = 3, timeout: float = 30.0):
        self.base_url, self.api_key, self.model = base_url.rstrip("/"), api_key, model
        self.retries, self.timeout = retries, timeout

    def triage(self, incident: dict) -> dict:
        safe = json.loads(redact(json.dumps(incident)))
        body = {"model": self.model, "temperature": 0,
                "messages": [{"role":"system","content":"Explain only the supplied incident. Return valid JSON."},{"role":"user","content":json.dumps(safe)}],
                "response_format": {"type":"json_schema","json_schema":{"name":"triage","schema":TRIAGE_SCHEMA}}}
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        for attempt in range(self.retries):
            response = httpx.post(f"{self.base_url}/chat/completions", json=body, headers=headers, timeout=self.timeout)
            if response.status_code in (429, 500, 502, 503, 504) and attempt + 1 < self.retries:
                time.sleep(2 ** attempt); continue
            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"]
            return validate_triage(json.loads(content), incident["incident_id"])
        raise RuntimeError("unreachable retry loop")
