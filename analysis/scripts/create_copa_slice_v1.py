import json
from pathlib import Path
from datasets import load_dataset

def main():
    dataset = load_dataset("super_glue", "copa")
    split = dataset["validation"]  # 100 items

    derived_items = []
    for item in split:
        derived_dict = {
            "id": f"copa_val_{item['idx']}",
            "context": item["premise"],
            "question": "Which option is the most likely cause?" if item["question"] == "cause" else "Which option is the most likely effect?",
            "choices": [item["choice1"], item["choice2"]],
            "choice_1": item["choice1"],
            "choice_2": item["choice2"],
            "label": item["label"],
            "meta": {"question_type": item["question"]}
        }
        derived_items.append(derived_dict)

    slice_dir = Path("datasets/slices")
    slice_dir.mkdir(parents=True, exist_ok=True)
    slice_path = slice_dir / "copa_slice_v1.json"
    with open(slice_path, "w", encoding="utf-8") as f:
        json.dump(derived_items, f, indent=2, ensure_ascii=False)

    derived_dir = Path("datasets/derived/copa_slice_v1")
    derived_dir.mkdir(parents=True, exist_ok=True)

    for item, derived_dict in zip(split, derived_items):
        file_path = derived_dir / f"copa_val_{item['idx']:04d}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(derived_dict, f, indent=2, ensure_ascii=False)

    n = len(derived_items)
    print(f"Created datasets/slices/copa_slice_v1.json with {n} items")
    print(f"Created {n} COPA derived files in datasets/derived/copa_slice_v1/")
    print(json.dumps(derived_items[0], indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()