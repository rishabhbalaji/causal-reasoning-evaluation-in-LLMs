#!/bin/bash

# Rerun commands for combinations where answer extraction previously failed completely (>90%).
# The underlying extraction issue (EOS tokens appearing immediately) indicates the model
# completely failed to generate an answer for these prompts. Re-running with the fixed
# pipeline will allow us to see if the new extractor can salvage anything, though
# prompt tuning may still be required.

echo "Re-running phi-4 × binary_baseline..."
python3 run_batch.py configs/experiments/aviation_phi4_q4ks_v1.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_counterfactual_swap..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_counterfactual_swap_phi4_q4ks.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_temporal_reversal..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_temporal_reversal_phi4_q4ks.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_minimal_assumption..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_minimal_assumption_phi4_q4ks.yaml datasets/derived/aviation_causal_v3

echo "All reruns completed."
