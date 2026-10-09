# LLM-Assisted Data-Quality Incident Triage

An independent portfolio project built with public or generated data to develop
hands-on skills. It is not employer work and contains no employer data.

**Status:** Provider-neutral client, structured validation, redaction and pandas/NumPy evaluation implemented and tested locally.

## Purpose

Use Gemini and OpenAI-compatible APIs to explain deterministic data-quality failures, with structured output validation, redaction, evaluation and cost tracking.

## Delivered

- Deterministic incident fixtures and human-written answer key
- Provider-neutral structured-generation client
- JSON-schema validation, retry and redaction tests
- pandas and NumPy evaluation harness
- Measured accuracy, latency, token or cost and failure report
- Optional real-provider run that records latency, usage tokens, status codes and retries without storing the API key

## Evidence status

| Claim | Evidence level | Evidence |
|---|---|---|
| LLMs / GenAI | tested_local | schema-constrained incident triage and validation implemented; paid calls remain optional |
| Gemini / OpenAI-compatible APIs | tested_local | provider-neutral client, bounded retries, usage/latency instrumentation and a mocked 429-to-200 retry test |
| pandas / NumPy | tested_local | five-incident evaluation and 2,000-sample bootstrap confidence interval |
| LLM evaluation | tested_local | human answer key, category/action scoring and saved evaluation CSV |
| responsible AI | tested_local | email/phone redaction, mismatched-ID rejection and deterministic-rule authority |

Run `make test`, `make run`, `make live-provider`, or `make evidence`. The live target saves status, latency and token usage without storing the API key; it is only run with explicit approval because it sends three synthetic incidents to the configured provider and can incur a small charge.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
