import json
import glob
import math
from collections import defaultdict

log_files = glob.glob('logs/runs/aviation_causal_v3_*.jsonl')

v3_files = glob.glob('datasets/derived/aviation_causal_v3/*.json')
all_ids = set()
for vf in v3_files:
    try:
        v_data = json.load(open(vf))
        if isinstance(v_data, list):
            for item in v_data:
                all_ids.add(item.get('id'))
        elif isinstance(v_data, dict):
            all_ids.add(v_data.get('id'))
    except Exception as e:
        print(f"Error loading {vf}: {e}")

results = defaultdict(list)

for file in log_files:
    with open(file, 'r') as f:
        for line in f:
            if not line.strip(): continue
            d = json.loads(line)
            model = d.get('model', 'unknown')
            prompt = d.get('experiment', {}).get('experiment_name', '').replace('aviation_causal_v3_', '').replace(f'_{model.replace("-", "").replace(".", "").lower()}', '')
            if not prompt: prompt = d.get('prompt_variant', 'unknown')
            combo = f"{model} × {prompt}"
            results[combo].append(d)

# 1. Class Distribution Audit
with open('output/class_distribution_audit.txt', 'w') as f_out:
    for combo, data in results.items():
        f_out.write(f"=== {combo} ===\n")
        f_out.write(f"1. Total log entries: {len(data)}\n")
        
        gt_yes = 0
        gt_no = 0
        pred_yes = 0
        pred_no = 0
        empty_ans = 0
        present_ids = set()
        
        for d in data:
            q_id = d.get('output', {}).get('derived_question', {}).get('id')
            if q_id: present_ids.add(q_id)
            ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
            gt = ""
            if ans_objs:
                gt = ans_objs[0].get('text', '').strip().lower()
                if gt.endswith('.'): gt = gt[:-1]
                
            pred = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
            if pred is None: pred = ""
            pred = pred.strip().lower()
            if pred.endswith('.'): pred = pred[:-1]
            
            if gt == 'yes': gt_yes += 1
            if gt == 'no': gt_no += 1
            if pred == 'yes': pred_yes += 1
            if pred == 'no': pred_no += 1
            if not pred: empty_ans += 1
            
        f_out.write(f"2. GT Yes: {gt_yes} | GT No: {gt_no}\n")
        f_out.write(f"3. Model Yes: {pred_yes} | Model No: {pred_no}\n")
        f_out.write(f"4. Empty/Null Answers: {empty_ans}\n")
        
        if len(data) < 100:
            missing = all_ids - present_ids
            f_out.write(f"5. Missing question_ids (sample of up to 10): {list(missing)[:10]}\n")
        else:
            f_out.write(f"5. Missing question_ids: None\n")
        f_out.write("\n")

# 2. Investigate phi-4 × binary_temporal_reversal
print("=== INVESTIGATING phi-4 × binary_temporal_reversal ===")
for combo, data in results.items():
    if 'phi-4' in combo.lower() and 'temporal_reversal' in combo.lower():
        print(f"\nInvestigating {combo}")
        print(f"Total entries: {len(data)}")
        
        gts = set()
        for d in data:
            ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
            if ans_objs:
                gt = ans_objs[0].get('text', '').strip().lower()
                if gt.endswith('.'): gt = gt[:-1]
                gts.add(gt)
        print(f"All ground truths the same value? {'Yes' if len(gts) == 1 else 'No'} ({gts})")
        
        print("\n--- FIRST 10 ENTRIES ---")
        for idx, d in enumerate(data[:10]):
            ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
            gt = ans_objs[0].get('text', '') if ans_objs else ''
            pred = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
            raw_stdout = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
            if not raw_stdout: raw_stdout = d.get('output', {}).get('stdout', '')
            rendered_prompt = d.get('output', {}).get('rendered_prompt', '')
            
            print(f"\nEntry {idx+1}:")
            print(f"Context: {d.get('output', {}).get('derived_question', {}).get('context', '')[:100]}...")
            print(f"Question: {d.get('output', {}).get('derived_question', {}).get('question', '')}")
            print(f"GT: {gt}")
            print(f"Rendered Prompt (snippet): {rendered_prompt[:100]}... [contains GT? {gt.lower() in rendered_prompt.lower()}]")
            print(f"Raw Output: {repr(raw_stdout)}")
            print(f"Stripped Answer: {repr(pred)}")
            
            if gt.lower() in rendered_prompt.lower():
                print(">>> FLAG: Ground truth is visible in rendered_prompt!")
                
        print("\n--- STRIPPING CHECK (5 examples) ---")
        for idx, d in enumerate(data[:5]):
            pred = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
            raw_stdout = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
            if not raw_stdout: raw_stdout = d.get('output', {}).get('stdout', '')
            print(f"Raw: {repr(raw_stdout)} -> Stripped: {repr(pred)}")
            
        dataset_overlap = set([d.get('dataset') for d in data])
        print(f"\nDatasets in log: {dataset_overlap}")

# 3. Validated Metrics Report
with open('output/validated_metrics_report.md', 'w') as f_out:
    f_out.write("# Validated Metrics Report\n\n")
    f_out.write("| Model × Prompt | Accuracy | Precision | Recall | F1 | MCC | Kappa | Note |\n")
    f_out.write("|---|---|---|---|---|---|---|---|\n")

    for combo, data in results.items():
        TP, TN, FP, FN = 0, 0, 0, 0
        total = len(data)
        non_empty = 0
        gts = set()
        
        print(f"\nConfusion Matrix for {combo}:")
        for d in data:
            ans_objs = d.get('output', {}).get('derived_question', {}).get('answers', [])
            gt = ""
            if ans_objs:
                gt = ans_objs[0].get('text', '').strip().lower()
                if gt.endswith('.'): gt = gt[:-1]
                gts.add(gt)
                
            pred = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
            if pred is None: pred = ""
            pred = pred.strip().lower()
            if pred.endswith('.'): pred = pred[:-1]
            
            if pred: non_empty += 1
            
            if gt == 'yes' and pred == 'yes': TP += 1
            if gt == 'no' and pred == 'no': TN += 1
            if gt == 'no' and pred == 'yes': FP += 1
            if gt == 'yes' and pred == 'no': FN += 1
            
        print(f"TP: {TP}, TN: {TN}, FP: {FP}, FN: {FN}")
        
        valid = True
        reason = []
        if total != 100:
            valid = False
            reason.append(f"N={total} != 100")
        if len(gts) < 2:
            valid = False
            reason.append("Single-class ground truth")
        if total > 0 and non_empty / total < 0.9:
            valid = False
            reason.append("Too many empty stripped_answers")
            
        note = ", ".join(reason) if reason else "VALID"
        if not valid:
            f_out.write(f"| {combo} | - | - | - | - | - | - | INVALID: {note} |\n")
            continue
            
        accuracy = (TP + TN) / total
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
        
        f_out.write(f"| {combo} | {accuracy:.4f} | {precision:.4f} | {recall:.4f} | {f1:.4f} | {mcc:.4f} | {kappa:.4f} | {note} |\n")

