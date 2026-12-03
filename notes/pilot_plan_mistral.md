# Pilot Plan — Researcher 3 (`mistral:7b-instruct`)

- **Model Arm:** `mistral:7b-instruct` (Mistral 7B Instruct v0.3, `Q4_K_M`, ID `6577803aa9a0`)
- **Dataset:** Shared 50-item SQuAD 2.0 pilot (`abstention-core-/data/splits/pilot_items.json`, 25 answerable / 25 unanswerable)
- **Policies:**
  - `policy_A`: Direct Answer ($T=0.0$, $\text{top-p}=1.0$, $\text{seed}=42$, 1 sample)
  - `policy_B`: Verbal Confidence ($T=0.0$, $\text{top-p}=1.0$, $\text{seed}=42$, 1 sample)
  - `policy_C`: Semantic Self-Consistency ($T=0.7$, $\text{top-p}=0.9$, $\text{seeds}=42..46$, 5 samples)
- **Decoding Options:** `num_ctx=2048`, `num_predict=48`
- **Fallback Rule:** If `mistral:7b-instruct` (`Q4_K_M`) stalls due to 7.78 GB RAM constraints or exceeds 20s/gen consistently, fall back to a lower quantization (`mistral:7b-instruct-q3_K_M`) or smaller Mistral instruct variant (`ministral-3b`) prior to pilot lock.