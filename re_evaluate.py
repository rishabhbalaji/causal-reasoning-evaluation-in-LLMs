import json
from experiment.adapters.extraction_utils import extract
import math
from collections import defaultdict

files_to_reeval = [
    'logs/runs/aviation_phi4_q4ks_v1.jsonl',
    'logs/runs/aviation_causal_v3_binary_counterfactual_swap_phi4_q4ks.jsonl',
    'logs/runs/aviation_causal_v3_binary_temporal_reversal_phi4_q4ks.jsonl',
    'logs/runs/aviation_causal_v3_binary_minimal_assumption_phi4_q4ks.jsonl'
]

results = defaultdict(list)

for file in files_to_reeval:
    with open(file, 'r') as f:
        for line in f:
            if not line.strip(): continue
            d = json.loads(line)
            model = d.get('model', 'unknown')
            prompt = d.get('experiment', {}).get('experiment_name', '').replace('aviation_causal_v3_', '').replace(f'_{model.replace("-", "").replace(".", "").lower()}', '')
            if not prompt: prompt = d.get('prompt_variant', 'unknown')
            combo = f"{model} × {prompt}"
            
            raw_stdout = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
            if not raw_stdout: raw_stdout = d.get('output', {}).get('stdout', '')
            
            extracted = extract(raw_stdout, task_type='aviation')
            d['evaluation']['extraction']['stripped'] = extracted.stripped
            
            results[combo].append(d)

print("=== RE-EVALUATED METRICS ===")
for combo, data in results.items():
    TP, TN, FP, FN = 0, 0, 0, 0
    total = len(data)
    non_empty = 0
    
    for d in data:
        ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
        gt = ""
        if ans_objs:
            gt = ans_objs[0].get('text', '').strip().lower()
            if gt.endswith('.'): gt = gt[:-1]
            
        pred = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
        if pred is None: pred = ""
        pred = pred.strip().lower()
        if pred.endswith('.'): pred = pred[:-1]
        
        if pred: non_empty += 1
        
        if gt == 'yes' and pred == 'yes': TP += 1
        if gt == 'no' and pred == 'no': TN += 1
        if gt == 'no' and pred == 'yes': FP += 1
        if gt == 'yes' and pred == 'no': FN += 1
        
    print(f"\n{combo}")
    print(f"TP: {TP}, TN: {TN}, FP: {FP}, FN: {FN}")
    print(f"Non-empty answers: {non_empty}/{total}")
    
    accuracy = (TP + TN) / total if total > 0 else 0
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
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
    
    print(f"Accuracy: {accuracy:.4f}, Precision: {precision:.4f}, Recall: {recall:.4f}, F1: {f1:.4f}, MCC: {mcc:.4f}, Kappa: {kappa:.4f}")
