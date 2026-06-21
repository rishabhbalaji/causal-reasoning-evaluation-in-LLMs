import json
import glob

files_to_check = [
    ('Llama-3.2-3B-Instruct-Q4_K_M × binary_counterfactual_swap', 'logs/runs/aviation_causal_v3_binary_counterfactual_swap_llama32_3b_q4km.jsonl'),
    ('Llama-3.2-3B-Instruct-Q4_K_M × binary_minimal_assumption', 'logs/runs/aviation_causal_v3_binary_minimal_assumption_llama32_3b_q4km.jsonl'),
    ('Qwen2.5-14B-Instruct-Q4_K_M × binary_baseline', 'logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl')
]

for name, file in files_to_check:
    print(f"\n=== {name} ===")
    try:
        with open(file, 'r') as f:
            count = 0
            for line in f:
                if count >= 10: break
                d = json.loads(line)
                rendered_prompt = d.get('output', {}).get('rendered_prompt', '')
                raw = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
                if not raw: raw = d.get('output', {}).get('stdout', '')
                stripped = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
                print(f"Rendered Prompt:\n{rendered_prompt}")
                print(f"Raw Output:\n{repr(raw)}")
                print(f"Stripped Answer: {repr(stripped)}\n")
                print("-" * 40)
                count += 1
    except Exception as e:
        print(f"Error reading {file}: {e}")
