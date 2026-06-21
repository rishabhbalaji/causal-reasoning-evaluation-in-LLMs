import json
import os
import random

input_dir = 'datasets/derived/aviation_causal_v3/'
files = sorted(os.listdir(input_dir))

# 1. Gather all ground truths
ground_truths = []
data_list = []
for f in files:
    if not f.endswith('.json'): continue
    path = os.path.join(input_dir, f)
    with open(path, 'r') as fp:
        data = json.load(fp)
        data_list.append((path, data))
        ans = data.get('answers', [])
        if ans:
            ground_truths.append(ans[0]['text'])

random.seed(42)

# 2. Rewrite each file
for path, data in data_list:
    old_q = data['question']
    old_ans = data.get('answers', [{'text': ''}])[0]['text']
    
    is_true = random.choice([True, False])
    
    if is_true:
        new_q = f"Is it true that the answer to '{old_q}' is '{old_ans}'?"
        new_ans = "Yes"
    else:
        # pick distractor
        distractors = [gt for gt in ground_truths if gt != old_ans]
        if distractors:
            distractor = random.choice(distractors)
        else:
            distractor = "an unrelated event"
        new_q = f"Is it true that the answer to '{old_q}' is '{distractor}'?"
        new_ans = "No"
        
    data['question'] = new_q
    data['answers'] = [{"text": new_ans, "answer_start": -1}]
    
    with open(path, 'w') as fp:
        json.dump(data, fp, indent=2)

print(f"Rewrote {len(data_list)} files in {input_dir} to binary format (Yes/No questions).")
