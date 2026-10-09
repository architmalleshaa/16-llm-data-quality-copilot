#!/usr/bin/env python3
"""Compare two secret-free live-provider receipts."""
from __future__ import annotations

import argparse
import json
import pathlib
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_receipt(name: str) -> dict:
    path = pathlib.Path(name)
    if not path.is_absolute():
        path = ROOT / "evidence" / path
    data = json.loads(path.read_text())
    if not data.get("real_provider_calls"):
        raise SystemExit(f"{path} is not a live-provider receipt")
    return data


parser = argparse.ArgumentParser()
parser.add_argument("left")
parser.add_argument("right")
parser.add_argument("--output", default="provider_comparison_receipt.json")
args = parser.parse_args()

left = load_receipt(args.left)
right = load_receipt(args.right)
if pathlib.Path(args.output).name != args.output or not args.output.endswith(".json"):
    raise SystemExit("--output must be a simple .json filename")


def metrics(receipt: dict) -> dict:
    return {
        "provider": receipt["provider"],
        "model": receipt["model"],
        "calls": receipt["real_provider_calls"],
        "median_latency_ms": receipt["latency_ms"]["median"],
        "total_tokens": receipt["usage"]["total_tokens"],
        "retry_count": receipt["retry_count"],
        "category_accuracy": receipt["category_accuracy"],
        "allowed_action_rate": receipt["allowed_action_rate"],
        "estimated_cost_usd": receipt.get("estimated_cost_usd"),
    }


comparison = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "live_receipts_verified": True,
    "left": metrics(left),
    "right": metrics(right),
    "delta_right_minus_left": {
        "median_latency_ms": round(right["latency_ms"]["median"] - left["latency_ms"]["median"], 2),
        "total_tokens": right["usage"]["total_tokens"] - left["usage"]["total_tokens"],
        "retry_count": right["retry_count"] - left["retry_count"],
        "category_accuracy": round(right["category_accuracy"] - left["category_accuracy"], 6),
        "allowed_action_rate": round(right["allowed_action_rate"] - left["allowed_action_rate"], 6),
    },
    "note": "Provider billing dashboards remain authoritative for final cost.",
}
left_cost = left.get("estimated_cost_usd")
right_cost = right.get("estimated_cost_usd")
if left_cost is not None and right_cost is not None:
    comparison["delta_right_minus_left"]["estimated_cost_usd"] = round(right_cost - left_cost, 8)

path = ROOT / "evidence" / args.output
path.write_text(json.dumps(comparison, indent=2) + "\n")
print(json.dumps(comparison, indent=2))
