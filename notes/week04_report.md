# Week 4 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-03  
**Model:** `mistral:7b-instruct` (`6577803aa9a0`, `Q4_K_M`)

---

## 1. Pre-Freeze Verification & Parity Check
- Verified `manifest.json` pins exact Ollama tag (`mistral:7b-instruct`), model ID (`6577803aa9a0`), SHA256 digest (`f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f`), and decoding parameters (`num_ctx=2048`, `num_predict=48`, `seed=42`) matching `abstention-llama`.
- Confirmed `src/run_mistral.py` reads directly from frozen `abstention-core-/data/splits/` and `abstention-core-/prompts/`.
- Held-out `test_items.json` (300 items) remains completely untouched prior to Week 8 threshold lock.

---

## 2. Next Step (Week 5 Gate)
- Execute `python src/run_mistral.py --split calibration` (200 items) to validate calibration-split logging and threshold selection with the team.