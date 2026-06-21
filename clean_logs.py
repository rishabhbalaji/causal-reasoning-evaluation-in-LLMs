import json

files = [
    'logs/runs/aviation_phi4_q4ks_v1.jsonl',
    'logs/runs/aviation_causal_v3_binary_counterfactual_swap_phi4_q4ks.jsonl',
    'logs/runs/aviation_causal_v3_binary_temporal_reversal_phi4_q4ks.jsonl',
    'logs/runs/aviation_causal_v3_binary_minimal_assumption_phi4_q4ks.jsonl'
]

for file in files:
    print(f"---")
    print(f"File: {file}")
    with open(file, 'r') as f:
        lines = f.readlines()
    print(f"Line count before: {len(lines)}")
    if lines:
        first_d = json.loads(lines[0])
        last_d = json.loads(lines[-1])
        print(f"First entry timestamp: {first_d.get('experiment', {}).get('timestamp_utc')}")
        print(f"Last entry timestamp: {last_d.get('experiment', {}).get('timestamp_utc')}")
    
    new_lines = lines[-100:]
    with open(file, 'w') as f:
        f.writelines(new_lines)
    print(f"Line count after: {len(new_lines)}")
