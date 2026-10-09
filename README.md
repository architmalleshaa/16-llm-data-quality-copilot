# LLM-Assisted Data-Quality Incident Triage

An independent portfolio project built with public or generated data to develop
hands-on skills. It is not employer work and contains no employer data.

**Status:** Planned. Scaffold and evidence gates created on 2026-10-08.
Nothing in this repository is resume-ready until evidence.json marks the
corresponding claim verified.

## Purpose

Use Gemini and OpenAI-compatible APIs to explain deterministic data-quality failures, with structured output validation, redaction, evaluation and cost tracking.

## Intended deliverables

- Deterministic incident fixtures and human-written answer key
- Provider-neutral structured-generation client
- JSON-schema validation, retry and redaction tests
- pandas and NumPy evaluation harness
- Measured accuracy, latency, token or cost and failure report

## Evidence status

| Intended claim | Status | Completion requirements |
|---|---|---|
| LLMs_GenAI | planned | real API calls recorded with secrets redacted, structured generation validated, failure modes evaluated |
| Gemini_OpenAI_compatible_APIs | planned | provider-neutral client tested, rate limits and retries handled, provider behavior compared |
| pandas_NumPy | planned | evaluation dataset processed, quality metrics and confidence intervals calculated |
| LLM_evaluation | planned | human answer key exists, accuracy and groundedness rubric applied, error analysis saved |
| responsible_AI | planned | PII redaction tested, deterministic rules remain authoritative, unsupported-output fallback verified |

Run make status to display the evidence state. Make evidence must remain closed
until implementation, tests, measurements and evidence paths are complete.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
