import urllib.request
import urllib.parse
import json
import sys
import os
import glob

def generate_carbon(code, num, lang):
    url = 'https://carbonara.solopov.dev/api/cook'
    data = {
        "code": code,
        "theme": "one-dark",
        "language": lang,
        "fontFamily": "JetBrains Mono",
        "fontSize": "14px",
        "lineNumbers": True,
        "backgroundColor": "#1a1a2e"
    }
    
    req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers={'Content-Type': 'application/json'})
    filename = f"carbon_snippet_{num}.png"
    
    try:
        with urllib.request.urlopen(req) as response:
            with open(filename, 'wb') as out_file:
                out_file.write(response.read())
                
        if os.path.exists(filename) and os.path.getsize(filename) > 1024:
            print(f"Snippet {num}: SUCCESS")
        else:
            print(f"Snippet {num}: FAILED")
    except Exception as e:
        print(f"Snippet {num}: FAILED - {e}")


# Snippet 1
code1 = """random.seed(42)
sample_size = round(len(all_qas) * 0.01)
sampled_qas = random.sample(all_qas, sample_size)"""
generate_carbon(code1, "1_sampling", "python")

# Snippet 2
code2 = """# Prompt not found in repository. Fallback: classify_local.py regex patterns.
causal_patterns = [
    (r'\\bwhy\\b', "The question explicitly asks for a reason or explanation using 'why'."),
    (r'\\bcause(d|s)?\\b', "The question explicitly asks about the cause of an event."),
    (r'\\breason(s)?\\b', "The question asks for the reason behind an occurrence."),
    (r'\\bdue to\\b', "The question asks what an event was due to."),
    (r'\\bwhat would\\b.*\\bhappen\\b', "The question poses a counterfactual or hypothetical scenario."),
    (r'\\bwhat if\\b', "The question poses a counterfactual or hypothetical scenario."),
    (r'\\bresult(ed)? in\\b', "The question asks about what an action resulted in."),
    (r'\\bled to\\b', "The question explores what previous events led to an outcome.")
]"""
generate_carbon(code2, "2_llm_prompt", "python")

# Snippet 3
code3 = """{
    "question_id": q['id'],
    "question_text": q['question'],
    "ground_truth_answer": ground_truth,
    "is_causal": is_causal,
    "reason": reason
}"""
generate_carbon(code3, "3_scan_format", "json")

# Snippet 4
with open('datasets/derived/aviation_causal_v3/aviation1099704subq003.json', 'r') as f:
    code4 = f.read()
generate_carbon(code4, "4_json_entry", "json")

# Snippet 5
with open('configs/experiments/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.yaml', 'r') as f:
    code5 = f.read()
generate_carbon(code5, "5_yaml_config", "yaml")

# Snippet 6
log_file = 'logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl'
with open(log_file, 'r') as f:
    first_line = f.readline()
code6 = json.dumps(json.loads(first_line), indent=2)
generate_carbon(code6, "6_log_entry", "json")

# Snippet 7
code7 = "python run_batch.py <experiment_config.yaml> <derived_dir>"
generate_carbon(code7, "7_run_batch", "bash")

# Snippet 8
code8 = """@staticmethod
def evaluate(prediction: Optional[str], ground_truth: Optional[str]) -> dict:
    if prediction is None or ground_truth is None:
        return {"em": 0, "f1": 0.0}

    em = int(normalize_text(prediction) == normalize_text(ground_truth))
    f1 = f1_score(prediction, ground_truth)

    return {"em": em, "f1": f1}"""
generate_carbon(code8, "8_evaluate", "python")
