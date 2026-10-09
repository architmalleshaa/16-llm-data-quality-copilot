# Project Plan: LLM-Assisted Data-Quality Incident Triage

## Problem

Use Gemini and OpenAI-compatible APIs to explain deterministic data-quality failures, with structured output validation, redaction, evaluation and cost tracking.

## Completion standard

1. A clean environment runs the documented setup, data, run and test flow.
2. Functional, failure-path and reproducibility tests pass.
3. Measurements are generated from saved runs rather than estimates.
4. The evidence ledger links every claim to code, tests and measured artifacts.
5. Archit completes the exercises and can explain architecture, trade-offs,
   failures and limitations.
6. Evidence is labeled planned, implemented, tested_local or verified_live without blocking accurate implementation wording.

## Deliverables

- Deterministic incident fixtures and human-written answer key
- Provider-neutral structured-generation client
- JSON-schema validation, retry and redaction tests
- pandas and NumPy evaluation harness
- Measured accuracy, latency, token or cost and failure report

## First sprint

- Define incident JSON schema and five deterministic failure cases
- Write the human answer key before model calls
- Implement the provider interface with mocked tests
- Add redaction and malformed-response rejection

## Explicit non-claims

- The scaffold is not a completed project.
- No employer, production or team-Scrum experience is created by this work.
- No result may be stated until its measurement artifact is saved.
