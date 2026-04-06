import json
from pathlib import Path

def main():
    input_path = Path("datasets/raw/counterbench_data_balanced_alpha_V1.json")
    slice_output_path = Path("datasets/slices/CounterBench_v1.json")
    derived_output_dir = Path("datasets/derived/counterbench_slice_v1")
    
    slice_output_path.parent.mkdir(parents=True, exist_ok=True)
    derived_output_dir.mkdir(parents=True, exist_ok=True)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    subset = data[:100]

    with open(slice_output_path, "w", encoding="utf-8") as f:
        json.dump(subset, f, indent=2, ensure_ascii=False)

    for i, item in enumerate(subset):
        derived_item = {
            "id": f"counterbench_v1_{i:04d}",
            "given_info": item["given_info"],
            "question": item["question"],
            "answer": item["answer"],
            "type": item["type"],
            "ground_truth": item["answer"].strip().lower()
        }
        
        out_file = derived_output_dir / f"counterbench_v1_{i:04d}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(derived_item, f, indent=2, ensure_ascii=False)

    print("Created datasets/slices/CounterBench_v1.json with 100 items")
    print(f"Created {len(subset)} CounterBench derived files in datasets/derived/counterbench_slice_v1/")

if __name__ == "__main__":
    main()
