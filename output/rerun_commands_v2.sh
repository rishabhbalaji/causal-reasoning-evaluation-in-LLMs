#!/bin/bash

echo "Re-running phi-4 × binary_baseline..."
python3 run_batch.py configs/experiments/aviation_phi4_q4ks_v1.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_counterfactual_swap..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_counterfactual_swap_phi4_q4ks.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_temporal_reversal..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_temporal_reversal_phi4_q4ks.yaml datasets/derived/aviation_causal_v3

echo "Re-running phi-4 × binary_minimal_assumption..."
python3 run_batch.py configs/experiments/aviation_causal_v3_binary_minimal_assumption_phi4_q4ks.yaml datasets/derived/aviation_causal_v3
