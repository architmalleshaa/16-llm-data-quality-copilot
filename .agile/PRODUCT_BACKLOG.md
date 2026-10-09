# Product Backlog: LLM-Assisted Data-Quality Incident Triage

## Ordered work

1. **Story 1:** Define incident JSON schema and five deterministic failure cases.
   - Acceptance: implementation exists, its failure path is tested, and evidence is linked.
2. **Story 2:** Write the human answer key before model calls.
   - Acceptance: implementation exists, its failure path is tested, and evidence is linked.
3. **Story 3:** Implement the provider interface with mocked tests.
   - Acceptance: implementation exists, its failure path is tested, and evidence is linked.
4. **Story 4:** Add redaction and malformed-response rejection.
   - Acceptance: implementation exists, its failure path is tested, and evidence is linked.

## Later work

- Add scale and performance measurement on a fixed dataset.
- Add recovery and reproducibility tests.
- Document trade-offs and the 100-times scale design.
- Complete the evidence ledger and interview explanations.
