import json
import os
import glob
from experiment.adapters.extraction_utils import extract

valid_ids = set()
for f in glob.glob("datasets/derived/aviation_causal_v4/*.json"):
    name = os.path.basename(f)
    if name != "quality_audit.json":
        valid_ids.add(name.replace(".json", ""))

prompts = ["baseline", "minimal_assumption", "counterfactual_swap", "temporal_reversal"]
model = "qwen25_14b_q4km"

results = {qid: {} for qid in valid_ids}

for prompt in prompts:
    log_file = f"logs/runs/aviation_causal_v3_binary_{prompt}_{model}.jsonl"
    if not os.path.exists(log_file):
        continue
        
    with open(log_file, "r") as f:
        for line in f:
            if not line.strip(): continue
            d = json.loads(line)
            
            q_id = d.get("output", {}).get("derived_question", {}).get("id", "")
            if not q_id:
                q_id = d.get("question_id", "")
            if not q_id:
                d_path = d.get("dataset_block", {}).get("derived_question_path", "")
                if d_path:
                    q_id = os.path.basename(d_path).replace(".json", "")
                    
            if q_id in valid_ids:
                ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
                gt = ""
                if ans_objs:
                    gt = ans_objs[0].get('text', '').strip().lower()
                    if gt.endswith('.'): gt = gt[:-1]
                if not gt:
                    gt = str(d.get("ground_truth", "")).strip().lower()
                
                raw_stdout = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
                if not raw_stdout: 
                    raw_stdout = d.get('output', {}).get('stdout', '')
                
                extracted = extract(raw_stdout, task_type='aviation')
                pred = extracted.stripped if extracted and extracted.stripped else ""
                pred = pred.strip().lower()
                if pred.endswith('.'): pred = pred[:-1]
                
                is_correct = "C" if (gt == pred and gt in ['yes', 'no']) else "X"
                results[q_id][prompt] = is_correct

print(f"{'Question ID':<30} | {'Baseline':<9} | {'Minimal':<8} | {'Counter':<13} | {'Temporal':<8}")
print("-" * 78)

for q_id in sorted(valid_ids):
    b = results[q_id].get("baseline", "-")
    m = results[q_id].get("minimal_assumption", "-")
    c = results[q_id].get("counterfactual_swap", "-")
    t = results[q_id].get("temporal_reversal", "-")
    print(f"{q_id:<30} | {b:<9} | {m:<8} | {c:<13} | {t:<8}")
