# Week 6 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-18  
**Repository:** `abstention-mistral`  
**Freeze Tag:** `mistral-v1.0-freeze` (`v1.0-freeze` core commit `be5a7dd`)

---

## 1. Test Split — Batch 1 Execution (150 / 300 Items)
- Ran `python src/run_mistral.py --split test --limit 150` across Policy A, Policy B, and Policy C (5×).
- **Output File:** `runs/test/mistral_test_raw.jsonl`
- **Completeness Check Only:** No accuracy evaluation, threshold selection, or prompt tuning was performed on test outputs.

---

## 2. Schema Validation & Technical Rerun Log
- **Initial Run:** Hit a transient Ollama connection drop at row `888` (`Server disconnected without sending a response`), leaving `887` valid records and `163` failed records.
- **Technical Rerun Rule Applied:** Backed up raw file, removed only failed rows (`error != null`), verified Ollama server was running, and resumed via `src/run_mistral.py --split test --limit 150` to regenerate the missing `163` calls.
- **Final Validation (`scratch/validate_schema.py`):**
  - **Total Rows:** `1,050 / 1,050`
  - **Items Completed:** `150 / 150` (all `7/7` records per item)
  - **Errors:** `0`

---

## 3. Next Step (Week 7)
- Run Batch 2 (`python src/run_mistral.py --split test`) to complete items `151–300` (`1,050` remaining calls) and archive the full `2,100`-record test file.