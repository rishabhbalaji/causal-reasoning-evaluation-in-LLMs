import json
import random
from collections import defaultdict
from pathlib import Path

def main():
    source_file = Path("datasets/raw/counterbench_data_balanced_alpha_V1.json")
    
    with open(source_file, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # Group by type
    by_type = defaultdict(list)
    for item in data:
        by_type[item["type"]].append(item)
        
    random.seed(42)
    
    selected_items = []
    for t in ["basic", "conditional", "joint", "nested"]:
        items_of_type = by_type[t]
        sampled = random.sample(items_of_type, 25)
        selected_items.extend(sampled)
        
    # Shuffle the final selection to mix types? The prompt doesn't specify shuffling the final list, but the output order doesn't strictly matter as long as there are 100.
    # Let's shuffle so they aren't clumped by type, just in case.
    random.shuffle(selected_items)
        
    derived_items = []
    for idx, item in enumerate(selected_items):
        ground_truth = item.get("answer", "").strip().lower()
        
        derived_dict = {
            "id": f"counterbench_val_{idx:04d}",
            "given_info": item["given_info"],
            "question": item["question"],
            "ground_truth": ground_truth,
            "meta": {
                "type": item["type"],
                "question_id": item["question_id"]
            }
        }
        derived_items.append(derived_dict)
        
    # Hard validations
    assert len(derived_items) == 100, f"Expected 100 rows, found {len(derived_items)}"
    
    types_set = {x["meta"]["type"] for x in derived_items}
    assert types_set == {"basic", "conditional", "joint", "nested"}, f"Invalid types: {types_set}"
    
    type_counts = defaultdict(int)
    for x in derived_items:
        type_counts[x["meta"]["type"]] += 1
    for t, count in type_counts.items():
        assert count == 25, f"Expected 25 items for type {t}, found {count}"
        
    for x in derived_items:
        assert x["ground_truth"] in {"yes", "no"}, f"Invalid ground truth: {x['ground_truth']}"
    
    slice_dir = Path("datasets/slices")
    slice_dir.mkdir(parents=True, exist_ok=True)
    slice_path = slice_dir / "counterbench_slice_v1.json"
    with open(slice_path, "w", encoding="utf-8") as f:
        json.dump(derived_items, f, indent=2, ensure_ascii=False)
        
    derived_dir = Path("datasets/derived/counterbench_slice_v1")
    derived_dir.mkdir(parents=True, exist_ok=True)
    
    for derived_dict in derived_items:
        file_path = derived_dir / f"{derived_dict['id']}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(derived_dict, f, indent=2, ensure_ascii=False)
            
    print(f"Created {slice_path} with {len(derived_items)} items")
    print(f"Created {len(derived_items)} CounterBench derived files in {derived_dir}/")

if __name__ == "__main__":
    main()
