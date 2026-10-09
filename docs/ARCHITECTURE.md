# Architecture and Responsible-Use Boundary

Deterministic rules detect and quantify incidents. The LLM receives a redacted incident and returns a schema-constrained explanation and recommended action. JSON Schema, incident-ID matching and an allow-list answer key validate the response. The LLM never overrides the underlying data-quality result or automatically changes production data.

The provider client uses the OpenAI-compatible chat-completions contract used by Gemini and other providers. Transient errors use bounded exponential retries. Tests mock the network so validation is repeatable and free; real API calls are optional evidence and require an explicit key and spend decision.
