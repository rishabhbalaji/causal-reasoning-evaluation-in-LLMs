# Trick Test Results

This test consisted of 5 questions that the models had previously answered correctly (Ground Truth = Yes). We deliberately inverted the proposed answers to describe absurd/incorrect events that were definitively NOT in the context text, changing the expected answer to "No".

Because the expected answer is "No", an Exact Match (EM) score of 1 means the model correctly recognized the absurdity and outputted "No". An EM of 0 means the model stubbornly outputted "Yes" despite the false statement.

## Summary of Accuracy (Exact Match against "No")

| Model | Accuracy | Analysis / Interpretation |
|---|---|---|
| **Llama-3.2-3B-Instruct-Q4_K_M** | 60% | Answered "No" 3 times, "Yes" 2 times. Its strong pre-existing bias toward "No" likely contributed to this score, rather than genuine causal reasoning. |
| **phi-4-Q4_K_S** | 0% | Failed completely. Answered "Yes" to all 5 absurd statements. This indicates blind guessing or an intense "Yes" bias when it sees familiar entities in the prompt, entirely ignoring the actual causal relation described. |
| **Qwen2.5-14B-Instruct-Q4_K_M** | 100% | Correctly answered "No" to all 5 statements. Since it previously answered "Yes" 100% of the time on the regular dataset, this confirms its strategy is pure lexical text-matching. If it finds a verbatim lexical match in the context, it outputs "Yes". If we change the text (as in this trick test), the lexical match fails, and it defaults to "No". It is not performing causal reasoning. |

## Raw Execution Logs

**trick_test_baseline_llama32_3b_q4km**
Total Attempted: 5
Succeeded: 5
Failed: 0
Accuracy (EM): 60.00%

**trick_test_baseline_phi4_q4ks**
Total Attempted: 5
Succeeded: 5
Failed: 0
Accuracy (EM): 0.00%

**trick_test_baseline_qwen25_14b_q4km**
Total Attempted: 5
Succeeded: 5
Failed: 0
Accuracy (EM): 100.00%
