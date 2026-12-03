# Week 1 Report — Researcher 3 (Mistral-7B-Instruct-v0.3)

**Date:** 2026-12-03  
**Repository:** `abstention-mistral`  
**Assigned Model Arm:** `mistral:7b-instruct` (Mistral 7B Instruct v0.3)

---

## 1. Hardware & System Setup
- **OS:** Windows 11
- **RAM:** 7.78 GB physical RAM (CPU-only inference via Ollama `llama.cpp`)
- **Ollama Version:** `0.40.19`
- **Python Environment:** `venv` (Python 3.12, `ollama==0.6.4`)

---

## 2. Model Pinning & Verification
- **Model Tag:** `mistral:7b-instruct`
- **Model ID:** `6577803aa9a0`
- **SHA256 Digest:** `f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f`
- **Quantization:** `Q4_K_M` (4.4 GB on disk)
- **Context Limit:** 2,048 tokens (`num_ctx`)
- **Generation Limit:** 48 tokens (`num_predict`)
- **License:** Apache License 2.0 (confirmed via `ollama show mistral:7b-instruct --modelfile`)
- **Smoke Prompt Check:** Verified response to `"Reply with the single word: READY"`.

---

## 3. Shared Rubric & Protocol Contributions
- Drafted initial evaluation rubric (`rubric.md`) in `abstention-core-` defining answerable vs. unanswerable passage support and equivalent short-answer criteria.