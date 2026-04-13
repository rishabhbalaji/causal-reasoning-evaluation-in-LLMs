import os
import sys
import glob
import json

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from experiment.metrics import f1_score
from bert_score import BERTScorer

def get_gold_aviation(item):
    try:
        answers = item.get("output", {}).get("derived_question", {}).get("answers", [])
        if answers and isinstance(answers, list) and len(answers) > 0:
            return answers[0].get("text", "")
        return ""
    except Exception:
        return ""

def main():
    print("Loading BERTScorer for Aviation (roberta-large)...")
    scorer = BERTScorer(lang="en", rescale_with_baseline=True, model_type="roberta-large")
    
    log_files = glob.glob("logs/runs/aviation_*.jsonl")
    
    for filepath in sorted(log_files):
        filename = os.path.basename(filepath)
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
                    
                gold = get_gold_aviation(item)
                
                cands.append(str(pred))
                refs.append(str(gold))
        
        if not items:
            continue

        valid_indices = []
        valid_cands = []
        valid_refs = []
        
        for i, (c, r) in enumerate(zip(cands, refs)):
            if c and c.strip():
                valid_indices.append(i)
                valid_cands.append(c)
                valid_refs.append(r if r and r.strip() else "empty")
                
        if valid_cands:
            P, R, F1 = scorer.score(valid_cands, valid_refs)
            bertscore_f1_scores = F1.tolist()
        else:
            bertscore_f1_scores = []
            
        f1_dict = dict(zip(valid_indices, bertscore_f1_scores))
        
        for i, item in enumerate(items):
            pred = cands[i]
            gold = refs[i]
            
            # Token F1
            token_f1 = f1_score(pred, gold)
            
            # BERTScore F1
            if not pred.strip():
                b_f1 = 0.0
            else:
                b_f1 = f1_dict.get(i, 0.0)
            
            score_block = item.get("evaluation", {}).get("score", {})
            if not isinstance(score_block, dict):
                em_val = int(score_block) if score_block is not None else 0
                score_block = {"em": em_val}
            
            score_block["token_f1"] = float(token_f1)
            score_block["f1"] = float(token_f1)  # Also update f1 for compatibility
            score_block["bertscore_f1"] = float(b_f1)
            
            if "evaluation" not in item:
                item["evaluation"] = {}
            item["evaluation"]["score"] = score_block

        with open(filepath, "w", encoding="utf-8") as f:
            for item in items:
                f.write(json.dumps(item) + "\n")
                
        print(f"Processed {filename}: updated Token F1 and BERTScore F1")

if __name__ == "__main__":
    main()
