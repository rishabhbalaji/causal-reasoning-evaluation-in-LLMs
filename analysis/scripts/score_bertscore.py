import os
import sys
import glob
import json
import re
import csv

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from experiment.adapters import get_adapter
import analysis.scripts.aggregate_results as ag
from bert_score import BERTScorer

PATTERN = re.compile(
    r"^(?P<dataset>aviation|copa|causalbench|counterbench)"
    r"_(?P<model>llama32_3b_q4km|phi4_q4ks|qwen25_14b_q4km)"
    r"(?:_q\d+)?"
    r"_(?P<variant>baseline|counterfactual_swap|minimal_assumption|temporal_reversal)"
    r"_(?P<version>v\d+)"
    r"\.jsonl$"
)

def get_gold(dataset, derived_question):
    try:
        adapter = get_adapter(dataset)
        input_data = adapter.build_input(derived_question)
        gt_key = "label" if dataset == "copa" else "ground_truth"
        gold = input_data.get(gt_key)
        if isinstance(gold, list):
            if len(gold) > 0 and isinstance(gold[0], dict) and "text" in gold[0]:
                return gold[0]["text"]
            return str(gold[0])
        return str(gold)
    except Exception:
        return str(derived_question.get("label", derived_question.get("ground_truth", "")))

def main():
    print("Loading BERTScorer...")
    scorer = BERTScorer(model_type="distilbert-base-uncased", rescale_with_baseline=True, lang="en")
    
    log_files = glob.glob("logs/runs/*.jsonl")
    
    summary_data = []

    for filepath in sorted(log_files):
        filename = os.path.basename(filepath)
        match = PATTERN.match(filename)
        if not match:
            continue
        
        dataset = match.group("dataset")
        model = match.group("model")
        variant = match.group("variant")
        
        items = []
        cands = []
        refs = []
        
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip(): continue
                item = json.loads(line)
                items.append(item)
                
                pred = item.get("evaluation", {}).get("prediction", "")
                if pred is None:
                    pred = ""
                    
                gold = get_gold(dataset, item.get("output", {}).get("derived_question", {}))
                
                cands.append(str(pred))
                refs.append(str(gold))
        
        if not items:
            continue

        # Prevent empty string crashes in BERTScore
        safe_cands = []
        for c in cands:
            if not c.strip():
                safe_cands.append("empty")
            else:
                safe_cands.append(c)
                
        safe_refs = []
        for r in refs:
            if not r.strip():
                safe_refs.append("empty")
            else:
                safe_refs.append(r)

        P, R, F1 = scorer.score(safe_cands, safe_refs)
        f1_scores = F1.tolist()
        
        total_em = 0
        file_f1_sum = 0.0
        
        for i, item in enumerate(items):
            pred = item.get("evaluation", {}).get("prediction", "")
            if not pred:
                f1_val = 0.0
            else:
                f1_val = f1_scores[i]
            
            score_block = item.get("evaluation", {}).get("score", {})
            if dataset == "copa":
                em_val = int(score_block) if score_block is not None else 0
                if "evaluation" not in item:
                    item["evaluation"] = {}
                item["evaluation"]["bertscore_f1"] = float(f1_val)
                total_em += em_val
            else:
                if not isinstance(score_block, dict):
                    em_val = int(score_block) if score_block is not None else 0
                    score_block = {"em": em_val}
                
                score_block["bertscore_f1"] = float(f1_val)
                if "evaluation" not in item:
                    item["evaluation"] = {}
                item["evaluation"]["score"] = score_block
                
                total_em += score_block.get("em", 0)
                
            file_f1_sum += f1_val

        mean_f1 = file_f1_sum / len(items)
        mean_em = total_em / len(items)

        print(f"Scored {filename}: mean BERTScore F1 = {mean_f1:.4f}")
        
        summary_data.append({
            "dataset": dataset,
            "model": model,
            "variant": variant,
            "mean_em": mean_em,
            "mean_bertscore_f1": mean_f1
        })

        with open(filepath, "w", encoding="utf-8") as f:
            for item in items:
                f.write(json.dumps(item) + "\n")

    print("\nFinal Summary Table:")
    print(f"{'dataset':<15} | {'model':<20} | {'variant':<20} | {'mean_em':<7} | {'mean_bertscore_f1':<17}")
    print("-" * 85)
    for row in summary_data:
        print(f"{row['dataset']:<15} | {row['model']:<20} | {row['variant']:<20} | {row['mean_em']:<7.4f} | {row['mean_bertscore_f1']:<17.4f}")

    print("\nRegenerating summary.csv...")
    ag.main()
    
    # Now append the mean_bertscore_f1 to summary.csv
    csv_path = "analysis/results/summary.csv"
    if os.path.exists(csv_path):
        rows = []
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            if "mean_bertscore_f1" not in fieldnames:
                fieldnames.append("mean_bertscore_f1")
            for row in reader:
                ds = row["dataset"]
                md = row["model"]
                var = row["prompt_variant"]
                
                match = next((x for x in summary_data if x["dataset"] == ds and x["model"] == md and x["variant"] == var), None)
                if match:
                    row["mean_bertscore_f1"] = f"{match['mean_bertscore_f1']:.4f}"
                else:
                    row["mean_bertscore_f1"] = ""
                rows.append(row)
                
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        
    print("Done.")

if __name__ == "__main__":
    main()
