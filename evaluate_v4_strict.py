import json
import math
import os
from collections import defaultdict
from experiment.adapters.extraction_utils import extract

audit_file = "datasets/derived/aviation_causal_v4/quality_audit.json"
valid_ids = set()

with open(audit_file, "r") as f:
    audit_data = json.load(f)
    for item in audit_data:
        if item.get("keep"):
            valid_ids.add(item["question_id"])

models = ["llama32_3b_q4km", "phi4_q4ks", "qwen25_14b_q4km"]
prompts = ["baseline", "minimal_assumption", "counterfactual_swap", "temporal_reversal"]

print(f"Loaded {len(valid_ids)} valid IDs from v4 audit.")

results_table = []
results_table.append(f"{'Model':<18} | {'Prompt':<22} | {'N_valid':<7} | {'Accuracy':<8} | {'MCC':<7} | {'Kappa':<7}")
results_table.append("-" * 75)

for model in models:
    for prompt in prompts:
        log_file = f"logs/runs/aviation_causal_v3_binary_{prompt}_{model}.jsonl"
        
        if not os.path.exists(log_file):
            results_table.append(f"{model:<18} | {prompt:<22} | {'MISSING':<7} | {'-':<8} | {'-':<7} | {'-':<7}")
            continue
            
        data = []
        with open(log_file, "r") as f:
            for line in f:
                if not line.strip(): continue
                d = json.loads(line)
                
                # Try a few places where ID might be stored
                q_id = d.get("output", {}).get("derived_question", {}).get("id", "")
                if not q_id:
                    q_id = d.get("question_id", "")
                if not q_id:
                    d_path = d.get("dataset_block", {}).get("derived_question_path", "")
                    if d_path:
                        q_id = os.path.basename(d_path).replace(".json", "")
                        
                if q_id in valid_ids:
                    data.append(d)
        
        TP, TN, FP, FN = 0, 0, 0, 0
        total = len(data)
        
        if total == 0:
            results_table.append(f"{model:<18} | {prompt:<22} | {total:<7} | {'-':<8} | {'-':<7} | {'-':<7}")
            continue

        for d in data:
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
            
            if gt == 'yes' and pred == 'yes': TP += 1
            elif gt == 'no' and pred == 'no': TN += 1
            elif gt == 'no' and pred == 'yes': FP += 1
            elif gt == 'yes' and pred == 'no': FN += 1
            else:
                if gt == 'yes': FN += 1
                elif gt == 'no': FP += 1
                
        accuracy = (TP + TN) / total if total > 0 else 0
        
        mcc_num = (TP * TN) - (FP * FN)
        mcc_den = math.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
        mcc = mcc_num / mcc_den if mcc_den > 0 else 0
        
        yes_pred = TP + FP
        no_pred = TN + FN
        yes_gt = TP + FN
        no_gt = TN + FP
        
        p0 = accuracy
        pe = ((yes_gt / total) * (yes_pred / total)) + ((no_gt / total) * (no_pred / total))
        kappa = (p0 - pe) / (1 - pe) if pe != 1 else 0
        
        results_table.append(f"{model:<18} | {prompt:<22} | {total:<7} | {accuracy:<8.4f} | {mcc:<7.4f} | {kappa:<7.4f}")

out_str = "\n".join(results_table)
print(out_str)

with open("output/aviation_causal_v4_metrics.txt", "w") as f:
    f.write(out_str + "\n")
