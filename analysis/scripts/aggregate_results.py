import glob
import json
import csv
from pathlib import Path
import re

PATTERN = re.compile(
    r"^(?P<dataset>aviation|copa|causalbench|counterbench)"
    r"_(?P<model>llama32_3b_q4km|phi4_q4ks|qwen25_14b_q4km)"
    r"(?:_q\d+)?"          # skip optional question-ID segment (e.g. _q001)
    r"_(?P<variant>baseline|counterfactual_swap|minimal_assumption|temporal_reversal)"
    r"_(?P<version>v\d+)"
    r"\.jsonl$"
)

def main():
    log_files = glob.glob("logs/runs/*.jsonl")
    
    rows = []
    
    for log_path in log_files:
        path = Path(log_path)
        filename = path.name
        
        match = PATTERN.match(filename)
        if not match:
            continue
            
        dataset = match.group("dataset")
        model = match.group("model")
        variant = match.group("variant")
        version = match.group("version")
        
        n_items = 0
        em_correct = 0
        f1_values = []
        bertscore_f1_values = []
        null_predictions = 0
        
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    record = json.loads(line)
                    if not isinstance(record, dict):
                        continue
                except json.JSONDecodeError:
                    continue
                n_items += 1
                
                eval_block = record.get("evaluation", {})
                if eval_block.get("prediction") is None:
                    null_predictions += 1
                
                score = eval_block.get("score")
                if dataset == "copa":
                    em = int(score) if score is not None else 0
                    f1 = None
                    bertscore_f1 = eval_block.get("bertscore_f1", None)
                else:
                    em = score.get("em", 0) if isinstance(score, dict) else 0
                    f1 = score.get("f1", None) if isinstance(score, dict) else None
                    bertscore_f1 = score.get("bertscore_f1", None) if isinstance(score, dict) else None
                
                em_correct += em
                if f1 is not None:
                    f1_values.append(f1)
                if bertscore_f1 is not None:
                    bertscore_f1_values.append(bertscore_f1)

        if n_items == 0:
            continue
        
        em_accuracy = em_correct / n_items if n_items > 0 else 0.0
        
        if f1_values:
            mean_f1 = sum(f1_values) / len(f1_values)
            mean_f1_str = f"{mean_f1:.4f}"
        else:
            mean_f1_str = ""
            
        if bertscore_f1_values:
            mean_bertscore_f1 = sum(bertscore_f1_values) / len(bertscore_f1_values)
            mean_bertscore_f1_str = f"{mean_bertscore_f1:.4f}"
        else:
            mean_bertscore_f1_str = ""
            
        rows.append({
            "dataset": dataset,
            "model": model,
            "prompt_variant": variant,
            "version": version,
            "n_items": n_items,
            "em_correct": em_correct,
            "em_accuracy": f"{em_accuracy:.4f}",
            "mean_f1": mean_f1_str,
            "mean_bertscore_f1": mean_bertscore_f1_str,
            "null_predictions": null_predictions
        })

    rows.sort(key=lambda x: (x["dataset"], x["model"], x["prompt_variant"], x["version"]))
    
    out_dir = Path("analysis/results")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "summary.csv"
    
    fieldnames = ["dataset", "model", "prompt_variant", "version", "n_items", "em_correct", "em_accuracy", "mean_f1", "mean_bertscore_f1", "null_predictions"]
    
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

if __name__ == "__main__":
    main()
