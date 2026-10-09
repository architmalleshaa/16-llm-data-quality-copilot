#!/usr/bin/env python3
"""Run a small, redacted real-provider evaluation and save a secret-free receipt."""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import statistics
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from dq_copilot.client import OpenAICompatibleClient


def read_jsonl(path: pathlib.Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line]


parser = argparse.ArgumentParser()
parser.add_argument("--provider", default=os.environ.get("LLM_PROVIDER", "google"))
parser.add_argument("--model", default=os.environ.get("LLM_MODEL", "gemini-3.8-flash").strip("'\""))
parser.add_argument("--base-url", default=os.environ.get("LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai"))
parser.add_argument("--limit", type=int, default=3)
parser.add_argument("--input-price-per-million", type=float)
parser.add_argument("--output-price-per-million", type=float)
parser.add_argument("--receipt-name")
args = parser.parse_args()

key = os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not key:
    raise SystemExit("Set GEMINI_API_KEY or OPENAI_API_KEY; the key is never written to evidence.")

incidents = read_jsonl(ROOT / "data/incidents.jsonl")[: args.limit]
answers = {item["incident_id"]: item for item in read_jsonl(ROOT / "data/answer_key.jsonl")}
client = OpenAICompatibleClient(args.base_url, key, args.model, retries=3, timeout=60)
rows = []
for incident in incidents:
    output, call = client.triage_with_receipt(incident)
    expected = answers[incident["incident_id"]]
    rows.append({
        "incident_id": incident["incident_id"],
        "category_correct": output["category"] == expected["category"],
        "action_allowed": output["recommended_action"] in expected["allowed_actions"],
        **call,
    })

status_codes = [attempt["status_code"] for row in rows for attempt in row["attempts"]]
prompt_tokens = sum((row["usage"].get("prompt_tokens") or 0) for row in rows)
completion_tokens = sum((row["usage"].get("completion_tokens") or 0) for row in rows)
total_tokens = sum((row["usage"].get("total_tokens") or 0) for row in rows)
input_price = args.input_price_per_million
output_price = args.output_price_per_million
pricing_source = None
pricing_effective = None
if args.model == "gemini-3.8-flash" and input_price is None and output_price is None:
    input_price, output_price = 0.75, 3.75
    pricing_source = "https://ai.google.dev/gemini-api/docs/pricing"
    pricing_effective = "introductory standard paid-tier pricing through 2026-12-31"
estimated_cost = None
if input_price is not None and output_price is not None:
    estimated_cost = round(prompt_tokens * input_price / 1_000_000 + completion_tokens * output_price / 1_000_000, 8)
receipt = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "provider": args.provider,
    "base_url": args.base_url,
    "model": args.model,
    "real_provider_calls": len(rows),
    "status_codes": status_codes,
    "retry_count": sum(max(0, len(row["attempts"]) - 1) for row in rows),
    "latency_ms": {
        "per_call": [row["total_latency_ms"] for row in rows],
        "median": round(statistics.median(row["total_latency_ms"] for row in rows), 2),
    },
    "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens, "total_tokens": total_tokens},
    "category_accuracy": sum(row["category_correct"] for row in rows) / len(rows),
    "allowed_action_rate": sum(row["action_allowed"] for row in rows) / len(rows),
    "pricing": {"input_usd_per_million_tokens": input_price, "output_usd_per_million_tokens": output_price,
                "source": pricing_source, "effective_period": pricing_effective},
    "estimated_cost_usd": estimated_cost,
    "cost_note": "Estimate from reported API usage; the provider billing page remains authoritative.",
    "secret_redaction": "API key omitted",
    "calls": rows,
}
receipt_name = args.receipt_name or f"{args.provider.lower().replace(' ', '_')}_live_provider_receipt.json"
if pathlib.Path(receipt_name).name != receipt_name or not receipt_name.endswith(".json"):
    raise SystemExit("--receipt-name must be a simple .json filename")
path = ROOT / "evidence" / receipt_name
path.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({key: value for key, value in receipt.items() if key != "calls"}, indent=2))
