# Week 2 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-03  
**Repository:** `abstention-mistral`  
**Assigned Model Arm:** `mistral:7b-instruct` (`Q4_K_M`, `6577803aa9a0`)

---

## 1. Pilot Execution Summary
Executed the shared 50-item pilot (`abstention-core-/data/splits/pilot_items.json`) across Policy A (50 calls), Policy B (50 calls), and Policy C (250 calls) for 350 total generations.

---

## 2. Quantitative Results & Runtime Benchmark
From `scratch/analyze_pilot.py` on `runs/pilot/mistral_pilot_raw.jsonl`:

| Policy | Records | Errors | Abstained | Malformed B | Median Latency (s) | Total Time (min) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Policy A** | 50 | [PASTE] | [PASTE] | — | [PASTE] | [PASTE] |
| **Policy B** | 50 | [PASTE] | [PASTE] | [PASTE] | [PASTE] | [PASTE] |
| **Policy C (5×)** | 250 | [PASTE] | [PASTE] | — | [PASTE] | [PASTE] |

---

## 3. Main Run (500 Items) Feasibility Projection
- **Total Pilot Runtime (50 items):** `[PASTE_TOTAL_MIN]` minutes (`[PASTE_AVG_PER_ITEM]` seconds per item across 7 calls).
- **Projected 500-Item Main Run (200 calibration + 300 test):** `~[PASTE_HOURS]` hours, executed in batched sessions using checkpoint/resume in `src/run_mistral.py`.