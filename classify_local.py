import json
import random
import os
import re

print("Loading dataset...")
with open('datasets/raw/aviation_qa_v1.1.json', 'r') as f:
    raw_data = json.load(f)

all_qas = []
for doc in raw_data.get('data', []):
    for p in doc.get('paragraphs', []):
        for qa in p.get('qas', []):
            qa_dict = {
                'id': qa['id'],
                'question': qa['question'],
                'answers': qa['answers']
            }
            all_qas.append(qa_dict)

print(f"Total questions: {len(all_qas)}")

all_qas.sort(key=lambda x: x['id'])
random.seed(42)
sample_size = round(len(all_qas) * 0.01)
sampled_qas = random.sample(all_qas, sample_size)

def classify_causal(q_text):
    text = q_text.lower()
    
    # Causal patterns
    causal_patterns = [
        (r'\bwhy\b', "The question explicitly asks for a reason or explanation using 'why'."),
        (r'\bcause(d|s)?\b', "The question explicitly asks about the cause of an event."),
        (r'\breason(s)?\b', "The question asks for the reason behind an occurrence."),
        (r'\bdue to\b', "The question asks what an event was due to."),
        (r'\bwhat would\b.*\bhappen\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bwhat if\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bresult(ed)? in\b', "The question asks about what an action resulted in."),
        (r'\bled to\b', "The question explores what previous events led to an outcome."),
        (r'\bcontribut(ed|ing)? factor(s)?\b', "The question asks for factors that contributed to an event."),
        (r'\bimpact(ed)?\b', "The question asks about the impact or effect of an event."),
        (r'\beffect(s)?\b', "The question asks about the effect of an event."),
        (r'\bhow did\b.*\b(affect|impact)\b', "The question asks about the impact or effect of an event."),
        (r'\binfluence(d)?\b', "The question asks about what influenced an event."),
        (r'\bpurpose of\b', "The question asks for the underlying purpose or mechanism of an action."),
        (r'\bprevent(ed)?\b', "The question asks about preventing an event, involving a causal mechanism.")
    ]
    
    for pattern, reason in causal_patterns:
        if re.search(pattern, text):
            return True, reason
            
    return False, "The question asks for a factual detail rather than a causal mechanism."

results = []
for q in sampled_qas:
    is_causal, reason = classify_causal(q['question'])
    ground_truth = q['answers'][0]['text'] if q.get('answers') else ""
    results.append({
        "question_id": q['id'],
        "question_text": q['question'],
        "ground_truth_answer": ground_truth,
        "is_causal": is_causal,
        "reason": reason
    })

os.makedirs('datasets/derived/aviation_causal_llm_identified', exist_ok=True)

out_all = 'datasets/derived/aviation_causal_llm_identified/llm_causal_scan.json'
out_filtered = 'datasets/derived/aviation_causal_llm_identified/causal_candidates.json'

with open(out_all, 'w') as f:
    json.dump(results, f, indent=2)

causal_only = [r for r in results if r['is_causal']]
with open(out_filtered, 'w') as f:
    json.dump(causal_only, f, indent=2)

print(f"Summary:")
print(f"Total sampled: {len(results)}")
print(f"Total causal: {len(causal_only)}")
print(f"Total not causal: {len(results) - len(causal_only)}")
