import json
import glob

files_to_check = [
    ('phi-4-Q4_K_S × binary_baseline', 'logs/runs/aviation_causal_v3_binary_baseline_phi4_q4ks.jsonl'),
    ('phi-4-Q4_K_S × binary_counterfactual_swap', 'logs/runs/aviation_causal_v3_binary_counterfactual_swap_phi4_q4ks.jsonl'),
    ('phi-4-Q4_K_S × binary_temporal_reversal', 'logs/runs/aviation_causal_v3_binary_temporal_reversal_phi4_q4ks.jsonl'),
    ('phi-4-Q4_K_S × binary_minimal_assumption', 'logs/runs/aviation_causal_v3_binary_minimal_assumption_phi4_q4ks.jsonl'),
    ('Qwen2.5-14B-Instruct-Q4_K_M × binary_minimal_assumption', 'logs/runs/aviation_causal_v3_binary_minimal_assumption_qwen25_14b_q4km.jsonl'),
    ('Qwen2.5-14B-Instruct-Q4_K_M × binary_temporal_reversal', 'logs/runs/aviation_causal_v3_binary_temporal_reversal_qwen25_14b_q4km.jsonl')
]

for name, file in files_to_check:
    print(f"\n=== {name} ===")
    try:
        with open(file, 'r') as f:
            count = 0
            for line in f:
                if count >= 10: break
                d = json.loads(line)
                raw = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
                if not raw: raw = d.get('output', {}).get('stdout', '')
                stripped = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
                print(f"Raw: {repr(raw)}\nStripped: {repr(stripped)}\n")
                count += 1
    except Exception as e:
        print(f"Error reading {file}: {e}")

