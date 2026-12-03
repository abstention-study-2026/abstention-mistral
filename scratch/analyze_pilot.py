import json
import statistics
from collections import defaultdict
from pathlib import Path

path = Path("runs/pilot/mistral_pilot_raw.jsonl")
by_policy = defaultdict(list)

for line in path.open("r", encoding="utf-8"):
    if line.strip():
        rec = json.loads(line)
        by_policy[rec["policy"]].append(rec)

for policy in ["policy_A", "policy_B", "policy_C"]:
    recs = by_policy[policy]
    lats = [r["latency_s"] for r in recs if r.get("error") is None]
    errs = sum(1 for r in recs if r.get("error") is not None)
    abstained = sum(1 for r in recs if r.get("abstained"))
    malformed = sum(1 for r in recs if policy == "policy_B" and r.get("confidence") is None)
    print(
        f"{policy} | Records: {len(recs)} | Errors: {errs} | Abstained: {abstained} "
        f"| Malformed B: {malformed} | Median Latency: {statistics.median(lats):.2f}s | Total Min: {sum(lats)/60:.2f}"
    )