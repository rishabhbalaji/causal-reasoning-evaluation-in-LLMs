import csv
import json
from pathlib import Path

def main():
    source_file = Path("datasets/derived/CausalBench_Cleaned_Balanced.csv")
    
    with open(source_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
    assert len(rows) == 100, f"Expected 100 rows, found {len(rows)}"
    
    derived_items = []
    yes_count = 0
    no_count = 0
    
    for idx, row in enumerate(rows):
        ground_truth = row["Ground Truth"].strip()
        assert ground_truth in {"Yes", "No"}, f"Invalid ground truth: {ground_truth}"
        
        if ground_truth == "Yes":
            yes_count += 1
        else:
            no_count += 1
            
        derived_dict = {
            "id": f"causalbench_val_{idx:04d}",
            "context": row["Scenario"],
            "question": row["Question"],
            "ground_truth": ground_truth,
            "meta": {
                "bucket": row["bucket"],
                "slice_version": row["slice_version"],
                "sampling_strategy": row["sampling_strategy"]
            }
        }
        derived_items.append(derived_dict)
        
    assert yes_count == 50, f"Expected 50 Yes, found {yes_count}"
    assert no_count == 50, f"Expected 50 No, found {no_count}"
    
    slice_dir = Path("datasets/slices")
    slice_dir.mkdir(parents=True, exist_ok=True)
    slice_path = slice_dir / "causalbench_slice_v1.json"
    with open(slice_path, "w", encoding="utf-8") as f:
        json.dump(derived_items, f, indent=2, ensure_ascii=False)
        
    derived_dir = Path("datasets/derived/causalbench_slice_v1")
    derived_dir.mkdir(parents=True, exist_ok=True)
    
    for derived_dict in derived_items:
        file_path = derived_dir / f"{derived_dict['id']}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(derived_dict, f, indent=2, ensure_ascii=False)
            
    print(f"Created {slice_path} with {len(derived_items)} items")
    print(f"Created {len(derived_items)} CausalBench derived files in {derived_dir}/")
    print(json.dumps(derived_items[0], indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
