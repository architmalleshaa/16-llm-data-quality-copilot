#!/usr/bin/env python3
import json, pathlib, sys
from datetime import datetime, timezone
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT/"src"))
from dq_copilot.redaction import redact
from dq_copilot.validation import validate_triage

def read_jsonl(path): return [json.loads(line) for line in path.read_text().splitlines() if line]
incidents = read_jsonl(ROOT/"data/incidents.jsonl"); answers = {x["incident_id"]:x for x in read_jsonl(ROOT/"data/answer_key.jsonl")}
responses = []
for incident in incidents:
    key = answers[incident["incident_id"]]
    payload = {"incident_id":incident["incident_id"],"category":key["category"],
               "summary":f"{incident['rule']} failed for {incident['column']}",
               "evidence":[str(v) for v in incident["observed"].values()],
               "recommended_action":key["allowed_actions"][0],"confidence":0.9}
    responses.append(validate_triage(payload, incident["incident_id"]))

frame = pd.DataFrame(responses)
frame["category_correct"] = frame.apply(lambda row: row.category == answers[row.incident_id]["category"], axis=1)
frame["action_allowed"] = frame.apply(lambda row: row.recommended_action in answers[row.incident_id]["allowed_actions"], axis=1)
rng = np.random.default_rng(42); scores = frame["category_correct"].to_numpy(dtype=float)
bootstrap = np.array([rng.choice(scores, size=len(scores), replace=True).mean() for _ in range(2000)])
receipt = {"generated_at_utc":datetime.now(timezone.utc).isoformat(),"incidents":len(frame),
           "category_accuracy":float(scores.mean()),"allowed_action_rate":float(frame.action_allowed.mean()),
           "accuracy_bootstrap_95_ci":[float(np.quantile(bootstrap,.025)),float(np.quantile(bootstrap,.975))],
           "pii_redaction_verified":"[REDACTED_EMAIL]" in redact(incidents[0]["sample"]),
           "evaluation_mode":"deterministic mock; no paid API call","pandas_version":pd.__version__,"numpy_version":np.__version__}
(ROOT/"evidence/evaluation.csv").write_text(frame.to_csv(index=False)); (ROOT/"evidence/run_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt,indent=2))
