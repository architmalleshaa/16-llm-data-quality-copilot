.PHONY: help setup run live-provider compare-providers status evidence test

help:
	@echo 'status   Show evidence state'
	@echo 'evidence Verify resume claim gate'
	@echo 'test     Run unit tests'
	@echo 'run      Run deterministic evaluation'

setup:
	/opt/homebrew/bin/python3.13 -m venv .venv
	.venv/bin/pip install -r requirements.txt

run:
	PYTHONPATH=src .venv/bin/python scripts/run_evaluation.py

live-provider:
	PYTHONPATH=src .venv/bin/python scripts/run_live_provider.py

compare-providers:
	PYTHONPATH=src .venv/bin/python scripts/compare_provider_receipts.py gemini_live_provider_receipt.json openai_live_provider_receipt.json

status:
	@python3 scripts/evidence_gate.py

evidence:
	@python3 scripts/evidence_gate.py

test:
	PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
