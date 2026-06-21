import json
from experiment.adapters.extraction_utils import extract_yes_no

log_file = 'logs/runs/aviation_causal_v3_binary_minimal_assumption_qwen25_14b_q4km.jsonl'
tps = []

with open(log_file, 'r') as f:
    for line in f:
        if not line.strip(): continue
        d = json.loads(line)
        gt = d.get('output', {}).get('derived_question', {}).get('answers', [{}])[0].get('text', '').strip().lower().rstrip('.')
        
        raw_stdout = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
        if not raw_stdout: raw_stdout = d.get('output', {}).get('stdout', '')
        pred = extract_yes_no(raw_stdout)
        if pred:
            pred = pred.lower()
        else:
            pred = ""
            
        if gt == 'yes' and pred == 'yes':
            tps.append(d)
            if len(tps) >= 5:
                break

for i, d in enumerate(tps):
    q = d['output']['derived_question']
    print(f"ID: {q['id']}")
    print(f"Q: {q['question']}")
    print(f"Context snippet: {q['context'][:300]}...")
    print("-" * 40)
