import json
from pathlib import Path
from datasets import load_dataset

def main():
    # 1. Load COPA dataset from HuggingFace
    dataset = load_dataset("super_glue", "copa")

    # 2. Use only the validation split
    validation_split = dataset["validation"]

    # 6. Create the output directory
    output_dir = Path("datasets/derived/copa_slice_v1")
    output_dir.mkdir(parents=True, exist_ok=True)

    n = 0
    # 3. Transform and 4. Write each item
    for item in validation_split:
        transformed = {
            "id": f"copa_val{item['idx']}",
            "context": item["premise"],
            "question": "Which option is the most likely cause?" if item["question"] == "cause" else "Which option is the most likely effect?",
            "choices": [item["choice1"], item["choice2"]],
            "label": item["label"],
            "meta": {
                "question_type": item["question"],
                "source_split": "validation",
                "source_idx": item["idx"]
            }
        }
        
        filename = output_dir / f"copa_val{item['idx']:03d}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(transformed, f, indent=2, ensure_ascii=False)
        n += 1

    # 5. Print success message
    print(f"Created {n} COPA derived files in datasets/derived/copa_slice_v1/")

if __name__ == "__main__":
    main()
