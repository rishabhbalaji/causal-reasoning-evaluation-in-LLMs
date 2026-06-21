import glob
import json
from collections import defaultdict

files = glob.glob('logs/runs/*.jsonl')
stats = defaultdict(lambda: {'correct': 0, 'total': 0})

for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    dataset = data.get('dataset', 'unknown')
                    model = data.get('model', 'unknown')
                    prompt = data.get('prompt_variant', 'unknown')
                    
                    score = data.get('evaluation', {}).get('score', {})
                    if isinstance(score, dict):
                        em = score.get('em', 0)
                    else:
                        em = score if score is not None else 0
                        
                    key = (dataset, model, prompt)
                    stats[key]['total'] += 1
                    stats[key]['correct'] += int(em)
                except json.JSONDecodeError:
                    pass
    except Exception as e:
        print(f'Error reading {f}: {e}')

csv_output = []
for key, val in sorted(stats.items()):
    acc = val['correct'] / val['total'] if val['total'] > 0 else 0
    csv_output.append(f"{key[0]},{key[1]},{key[2]},{acc*100:.2f}%")

with open('thesis_code_snippets.md', 'a') as f:
    f.write('\n\n---\n\n## Exact Match Accuracy Summary\n')
    f.write('For each combination of model × dataset × prompt_variant, calculate Exact Match accuracy as the percentage of entries where normalised_answer == ground_truth, out of 100 questions. Return the results as a CSV with columns: dataset, model, prompt_variant, em_accuracy.\n')
    f.write('\n```csv\n')
    f.write('dataset,model,prompt_variant,em_accuracy\n')
    for line in csv_output:
        f.write(line + '\n')
    f.write('```\n')

print('Done.')
