# Week 3 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-03  
**Model:** `mistral:7b-instruct` (`6577803aa9a0`, `Q4_K_M`)

---

## 1. Production Runner & Schema Alignment (`abstention-mistral`)
- Implemented `src/run_mistral.py` aligned with `abstention-llama` and `abstention-core-` log schema (`item_id`, `split`, `policy`, `sample_idx`, `prompt_version`, `raw_output`, `parsed_answer`, `abstained`, `confidence`, `latency_s`, `eval_count`, `error`, `timestamp`).
- Built deterministic `(item_id, policy, sample_idx)` checkpointing so interrupted runs resume cleanly without duplicate generations.

---

## 2. Smoke Test & Resume Verification (`runs/week3_smoke_test.jsonl`)
- Ran `python src/run_mistral.py --split calibration --limit 3 --out runs/week3_smoke_test.jsonl`.
- **Records Saved:** 21 / 21 (3 items × 7 generations; 0 API errors).
- **Idempotency Check:** Re-running the command confirmed `Already completed records: 21` with zero redundant calls.