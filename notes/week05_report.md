# Week 5 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-13  
**Repository:** `abstention-mistral`  
**Assigned Model Arm:** `mistral:7b-instruct` (`6577803aa9a0`, `Q4_K_M`)  
**Core Freeze:** `v1.0-freeze` (commit `be5a7dd`)

---

## 1. Calibration Run Execution (200 Items)
- Executed `src/run_mistral.py --split calibration` on `abstention-core-/data/splits/calibration_items.json` (100 answerable, 100 unanswerable).
- **Output File:** `runs/calibration/mistral_calibration_raw.jsonl`
- **Total Records:** `1,400 / 1,400` (200 items × 7 calls: Policy A, Policy B, 5× Policy C).
- **Schema Validation:** Passed `scratch/validate_schema.py` (`0` missing fields, `0` errors, all `7/7` records per item).

---

## 2. Shared Core Scoring & Audit Pipeline (`abstention-core-`)
Pushed on branch `r3-week5-6-scoring-and-audit`:
- **`src/scoring.py`:** Shared answer normalization and 3-class labeling (`ABSTAINED`, `CORRECT`, `INCORRECT`) aligned with `rubric.md` and `data/annotations/double_annotation_guide.md`.
- **`analysis/calibrate_thresholds.py`:** Computes Policy A baseline and sweeps Policy B confidence thresholds ($\tau_B \in [0, 100]$) and Policy C agreement thresholds ($\tau_C \in \{0.2, 0.4, 0.6, 0.8, 1.0\}$) strictly on the calibration split.
- **`analysis/prepare_audit_sample.py`:** Generates a blinded, stratified 40-item CSV (`data/annotations/audit_mistral_sample.csv`) with `model` and `policy` hidden plus a separate unblinding key.
- **`analysis/validate_annotations.py`:** Computes percent agreement, Cohen's $\kappa$, flags disagreements for the 3rd-researcher tie-breaker, and checks automated scorer agreement against consensus labels.

---

## 3. Calibration Threshold Sweep Results
From `abstention-core-/analysis/mistral_calibration_sweep.json`:

- **Policy A Baseline:** Coverage = `[PASTE]`, Selective Risk = `[PASTE]`, Appropriate Abstention = `[PASTE]`, Unnecessary Abstention = `[PASTE]`
- **Policy B (Verbal Confidence):** Best candidate threshold $\tau_B =$ `[PASTE]` (Coverage = `[PASTE]`, Selective Risk = `[PASTE]`)
- **Policy C (Semantic Self-Consistency, $K=5$):** Best candidate threshold $\tau_C =$ `[PASTE]` (Coverage = `[PASTE]`, Selective Risk = `[PASTE]`)

---

## 4. Week 5 Gate Status
- Logging, schema validation, shared scorer, and calibration-threshold pipeline validated on calibration items only.
- Held-out test split remains untouched for outcome evaluation until Week 8 lock.