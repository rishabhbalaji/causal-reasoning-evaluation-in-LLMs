import os
import glob
import json
import sys
from collections import defaultdict

# Add root directory to python path if not present
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from output.extractor import extract
from experiment.adapters import get_adapter

def main():
    log_files = glob.glob("logs/runs/*.jsonl")
    
    stats = defaultdict(lambda: {"total": 0, "correct_before": 0, "correct_after": 0})
    
    for filepath in log_files:
        items = []
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():
                    continue
                item = json.loads(line)
                items.append(item)
                
        for item in items:
            dataset_type = item["dataset"]
            model = item["model"]
            variant = item["prompt_variant"]
            key = (dataset_type, model, variant)
            
            score_val = item["evaluation"].get("score", 0)
            if isinstance(score_val, dict):
                score_before = score_val.get("em", 0)
            else:
                score_before = score_val
            stats[key]["total"] += 1
            stats[key]["correct_before"] += score_before
                
            stdout_text = item["output"]["stdout"]
            derived_question = item["output"]["derived_question"]
            
            adapter = get_adapter(dataset_type)
            input_data = adapter.build_input(derived_question)
            
            extraction_result = extract(stdout_text, task_type=dataset_type)
            prediction = adapter.parse_output(extraction_result.stripped)
            
            gt_key = "label" if dataset_type == "copa" else "ground_truth"
            score = adapter.evaluate(prediction, input_data.get(gt_key))
            
            item["evaluation"]["prediction"] = prediction
            item["evaluation"]["score"] = score
            item["evaluation"]["extraction"] = {
                "raw_stdout": extraction_result.raw_stdout,
                "stripped": extraction_result.stripped,
                "status": extraction_result.status,
            }
            
            if isinstance(score, dict):
                score_after = score.get("em", 0)
            else:
                score_after = score
            stats[key]["correct_after"] += score_after
                
        with open(filepath, 'w', encoding='utf-8') as f:
            for item in items:
                f.write(json.dumps(item) + "\n")
                
    print(f"{'Dataset':<15} | {'Model':<30} | {'Variant':<25} | {'Before (%)':<10} | {'After (%)':<10}")
    print("-" * 105)
    for key in sorted(stats.keys()):
        dataset, model, variant = key
        st = stats[key]
        total = st["total"]
        if total == 0:
            continue
        pct_before = (st["correct_before"] / total) * 100
        pct_after = (st["correct_after"] / total) * 100
        print(f"{dataset:<15} | {model:<30} | {variant:<25} | {pct_before:>9.2f}% | {pct_after:>9.2f}%")

if __name__ == "__main__":
    main()
