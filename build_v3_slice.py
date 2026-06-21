import json
import os

candidates_path = 'datasets/derived/aviation_causal_llm_identified/causal_candidates.json'
raw_data_path = 'datasets/raw/aviation_qa_v1.1.json'
output_dir = 'datasets/derived/aviation_causal_v3/'

# 1. Load candidates
with open(candidates_path, 'r') as f:
    candidates = json.load(f)

# 2. Select first 100
if len(candidates) < 100:
    print(f"WARNING: Fewer than 100 causal questions found (found {len(candidates)}). Using all available.")
    selected = candidates
else:
    selected = candidates[:100]

selected_ids = {item['question_id'] for item in selected}
seen_ids = set()

# 3. Create output dir
os.makedirs(output_dir, exist_ok=True)

# 4. Load raw data to get context and event_category
print("Loading raw dataset to extract full context...")
with open(raw_data_path, 'r') as f:
    raw_data = json.load(f)

# 5. Extract and save
extracted_count = 0
for doc in raw_data.get('data', []):
    event_category = doc.get('event_category', '')
    for p in doc.get('paragraphs', []):
        context = p.get('context', '')
        for qa in p.get('qas', []):
            if qa['id'] in selected_ids and qa['id'] not in seen_ids:
                # Build slice item
                slice_item = {
                    "id": qa['id'],
                    "context": context,
                    "question": qa['question'],
                    "answers": qa['answers'],
                    "event_category": event_category
                }
                
                # Save to file
                out_path = os.path.join(output_dir, f"{qa['id']}.json")
                with open(out_path, 'w') as out_f:
                    json.dump(slice_item, out_f, indent=2)
                
                seen_ids.add(qa['id'])
                extracted_count += 1
                
                if extracted_count == len(selected_ids):
                    break
        if extracted_count == len(selected_ids):
            break
    if extracted_count == len(selected_ids):
        break

print(f"Confirmation: {extracted_count} items were successfully written to {output_dir}")
