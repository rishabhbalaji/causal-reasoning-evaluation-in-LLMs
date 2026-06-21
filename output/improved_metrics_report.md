# Improved Metrics Report

| Model × Prompt | Accuracy | Precision | Recall | F1 | MCC | Kappa | Note |
|---|---|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Q4_K_M × binary_counterfactual_swap | 0.4700 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |
| phi-4-Q4_K_S × binary_baseline | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |
| phi-4-Q4_K_S × binary_counterfactual_swap | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_minimal_assumption | 0.4747 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |
| phi-4-Q4_K_S × binary_temporal_reversal | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |  |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_baseline | 0.5100 | 1.0000 | 0.0755 | 0.1404 | 0.1922 | 0.0713 |  |
| Llama-3.2-3B-Instruct-Q4_K_M × binary_temporal_reversal | 0.5000 | 1.0000 | 0.0566 | 0.1071 | 0.1656 | 0.0534 |  |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_baseline | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |
| phi-4-Q4_K_S × binary_minimal_assumption | 0.9512 | 0.9524 | 0.9524 | 0.9524 | 0.9024 | 0.9024 |  |
| Qwen2.5-14B-Instruct-Q4_K_M × binary_counterfactual_swap | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | EFFECTIVELY_RANDOM |

**Highest MCC Overall:** phi-4-Q4_K_S × binary_temporal_reversal (1.0000)
