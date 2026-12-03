# abstention-mistral

Researcher 3 workspace for the 12-week Ollama abstention study.

## Model Arm
- **Model:** Mistral 7B Instruct v0.3 (`mistral:7b-instruct`)
- **Digest / ID:** `6577803aa9a0` (`f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f`)
- **Quantization:** Q4_K_M (4.4 GB)
- **Serving:** Ollama 0.40.19 (local CPU execution via llama.cpp)

## Repository Structure
- `manifest.json`: Verified machine, software, and model configuration.
- `notes/`: Weekly reports, hardware logs, and pilot plans.
- `scratch/`: Scratch scripts for smoke testing and pilot analysis.
- `src/`: Production Mistral runner (`run_mistral.py`) reading frozen prompts and splits from `../abstention-core-`.
- `runs/`: Output logs for smoke tests, pilot, and calibration/test experiments.
- `audit/`: Model-specific scoring and audit logs.