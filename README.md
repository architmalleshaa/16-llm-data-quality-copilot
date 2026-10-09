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

## Evidence status

| Claim | Evidence level | Evidence |
|---|---|---|
| LLMs / GenAI | tested_local | schema-constrained incident triage and validation implemented; paid calls remain optional |
| Gemini / OpenAI-compatible APIs | tested_local | provider-neutral client, bounded retries and mocked HTTP contract test |
| pandas / NumPy | tested_local | five-incident evaluation and 2,000-sample bootstrap confidence interval |
| LLM evaluation | tested_local | human answer key, category/action scoring and saved evaluation CSV |
| responsible AI | tested_local | email/phone redaction, mismatched-ID rejection and deterministic-rule authority |

Run `make test`, `make run`, or `make evidence`. The local evaluation deliberately makes no paid API call; real-provider evidence can be added separately without changing the implemented evidence.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
