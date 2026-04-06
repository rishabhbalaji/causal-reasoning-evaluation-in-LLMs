import json
from pathlib import Path

def main():
    input_path = Path("datasets/slices/CausalBench_v1.json")
    output_dir = Path("datasets/derived/causalbench_slice_v1")
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    for i, item in enumerate(data):
        derived_item = {
            "id": f"causalbench_v1_{i:04d}",
            "context": item["context"],
            "question": item["question"],
            "ground_truth": item["answers"][0]["text"].strip().lower(),
            "answers": item["answers"]
        }
        
        out_file = output_dir / f"causalbench_v1_{i:04d}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(derived_item, f, indent=2, ensure_ascii=False)

    print(f"Created {len(data)} CausalBench derived files in datasets/derived/causalbench_slice_v1/")

if __name__ == "__main__":
    main()
