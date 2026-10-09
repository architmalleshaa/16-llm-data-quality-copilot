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
- Optional real-provider runs that record latency, usage tokens, status codes and retries without storing API keys
- Receipt-to-receipt Gemini versus OpenAI comparison for accuracy, allowed actions, latency, tokens, retries and estimated cost

## Evidence status

| Claim | Evidence level | Evidence |
|---|---|---|
| LLMs / GenAI | tested_local | schema-constrained incident triage and validation implemented; paid calls remain optional |
| Gemini / OpenAI-compatible APIs | tested_local | provider-neutral client, bounded retries, usage/latency instrumentation and a mocked 429-to-200 retry test |
| pandas / NumPy | tested_local | five-incident evaluation and 2,000-sample bootstrap confidence interval |
| LLM evaluation | tested_local | human answer key, category/action scoring and saved evaluation CSV |
| responsible AI | tested_local | email/phone redaction, mismatched-ID rejection and deterministic-rule authority |

Run `make test`, `make run`, `make live-provider`, `make compare-providers`, or `make evidence`. Each live target saves a provider-specific receipt without storing the API key. The comparison command refuses mocked receipts. Live calls are only run with explicit approval because they send three synthetic incidents to the configured provider and may consume paid credits.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
