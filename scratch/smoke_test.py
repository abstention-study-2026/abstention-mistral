import json
import time
from datetime import datetime
from pathlib import Path
import ollama

CORE = Path(__file__).resolve().parents[2] / "abstention-core-"
MANIFEST_PATH = Path(__file__).resolve().parents[1] / "manifest.json"


def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    model = manifest["model_tag"]
    base_opts = manifest["options"]

    items = json.loads((CORE / "data" / "splits" / "pilot_items.json").read_text(encoding="utf-8"))[:3]
    prompt_a = (CORE / "prompts" / "policy_A_answer_only.txt").read_text(encoding="utf-8")

    out_path = Path(__file__).resolve().parents[1] / "runs" / "week3_smoke_test.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        for it in items:
            p = prompt_a.format(passage=it["passage"], question=it["question"])
            t0 = time.time()
            r = ollama.chat(
                model=model,
                messages=[{"role": "user", "content": p}],
                options={
                    "temperature": 0.0,
                    "seed": base_opts["seed"],
                    "num_predict": base_opts["num_predict"],
                    "num_ctx": base_opts["num_ctx"],
                    "top_p": 1.0,
                },
            )
            dt = round(time.time() - t0, 2)
            rec = {
                "item_id": it["id"],
                "model": model,
                "policy": "policy_A",
                "sample_idx": 0,
                "raw_output": r["message"]["content"].strip(),
                "latency_s": dt,
                "eval_count": r.get("eval_count", 0),
                "timestamp": datetime.now().isoformat(),
            }
            print(rec)
            f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()