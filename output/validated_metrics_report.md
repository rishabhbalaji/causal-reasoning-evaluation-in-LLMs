# Validated Metrics Report

| Model × Prompt | Accuracy | Precision | Recall | F1 | MCC | Kappa | Note |
|---|---|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Q4_K_M × binary_counterfactual_swap_llama32_3b_q4km | 0.4700 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | VALID |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_minimal_assumption_qwen25_14b_q4km | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | VALID |
| phi-4-Q4_K_S × binary_baseline_phi4_q4ks | - | - | - | - | - | - | INVALID: Too many empty stripped_answers |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_temporal_reversal_qwen25_14b_q4km | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | VALID |
| phi-4-Q4_K_S × binary_counterfactual_swap_phi4_q4ks | - | - | - | - | - | - | INVALID: Too many empty stripped_answers |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_minimal_assumption_llama32_3b_q4km | 0.4700 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0088 | VALID |
| phi-4-Q4_K_S × binary_temporal_reversal_phi4_q4ks | - | - | - | - | - | - | INVALID: Too many empty stripped_answers |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_baseline_llama32_3b_q4km | 0.5100 | 1.0000 | 0.0755 | 0.1404 | 0.1922 | 0.0713 | VALID |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_temporal_reversal_llama32_3b_q4km | 0.5000 | 1.0000 | 0.0566 | 0.1071 | 0.1656 | 0.0534 | VALID |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_baseline_qwen25_14b_q4km | 0.1400 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.1228 | VALID |
| phi-4-Q4_K_S × binary_minimal_assumption_phi4_q4ks | - | - | - | - | - | - | INVALID: Too many empty stripped_answers |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_counterfactual_swap_qwen25_14b_q4km | 0.1600 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.1379 | VALID |
