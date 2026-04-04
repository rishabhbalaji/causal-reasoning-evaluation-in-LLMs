#!/usr/bin/env python3
import json
import logging
from pathlib import Path
from collections import defaultdict

# -----------------------------
# Configuration (FROZEN)
# -----------------------------

INPUT_DATASET = Path("datasets/raw/counterbench_data_balanced_alpha_V1.json")

OUTPUT_IDS = Path("datasets/slices/counterbench_slice_v1_ids.json")
OUTPUT_META = Path("datasets/slices/counterbench_slice_v1_metadata.json")

TARGET_SIZE = 100

# Exact distribution (based on dataset structure)
TYPE_DISTRIBUTION = {
    "basic": 25,
    "conditional": 25,
    "joint": 25,
    "nested": 25,
}

# -----------------------------
# Logging
# -----------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -----------------------------
# Load Dataset
# -----------------------------

def load_dataset(path: Path):
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    logging.info(f"Loaded {len(data)} samples.")
    return data

# -----------------------------
# Group by Type
# -----------------------------

def group_by_type(data):
    groups = defaultdict(list)

    for item in data:
        q_type = item.get("type")
        if q_type not in TYPE_DISTRIBUTION:
            continue
        groups[q_type].append(item)

    return groups

# -----------------------------
# Deterministic Selection
# -----------------------------

def select_slice(groups):
    selected = []

    for q_type, target_count in TYPE_DISTRIBUTION.items():
        items = groups[q_type]

        # Deterministic ordering
        items_sorted = sorted(items, key=lambda x: str(x["question_id"]))

        if len(items_sorted) < target_count:
            raise ValueError(f"Not enough samples for type: {q_type}")

        selected.extend(items_sorted[:target_count])

    return selected

# -----------------------------
# Output Writers
# -----------------------------

def write_outputs(selected):
    OUTPUT_IDS.parent.mkdir(parents=True, exist_ok=True)

    ids = [item["question_id"] for item in selected]

    metadata = [
        {
            "question_id": item["question_id"],
            "type": item["type"],
            "answer": item["answer"],
        }
        for item in selected
    ]

    with OUTPUT_IDS.open("w", encoding="utf-8") as f:
        json.dump(ids, f, indent=2)

    with OUTPUT_META.open("w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    logging.info(f"Saved {len(ids)} IDs → {OUTPUT_IDS}")
    logging.info(f"Saved metadata → {OUTPUT_META}")

# -----------------------------
# Main
# -----------------------------

def main():
    data = load_dataset(INPUT_DATASET)

    groups = group_by_type(data)

    for k in TYPE_DISTRIBUTION:
        logging.info(f"{k}: {len(groups[k])} available")

    selected = select_slice(groups)
    audit_slice(selected)

    if len(selected) != TARGET_SIZE:
        raise AssertionError("Final slice size mismatch.")

    write_outputs(selected)

    logging.info("Slice generation complete.")

# -----------------------------


def audit_slice(selected):
    from collections import Counter

    print("\n=== SLICE AUDIT ===")

    # -----------------------------
    # Type distribution
    # -----------------------------
    types = [item["type"] for item in selected]
    type_counts = Counter(types)

    print("\nType distribution:")
    for k, v in sorted(type_counts.items()):
        print(f"  {k}: {v}")

    # -----------------------------
    # Answer distribution
    # -----------------------------
    answers = [item["answer"].lower() for item in selected]
    answer_counts = Counter(answers)

    print("\nAnswer distribution:")
    for k, v in sorted(answer_counts.items()):
        print(f"  {k}: {v} ({v/len(selected)*100:.2f}%)")

    # -----------------------------
    # Determinism check
    # -----------------------------
    ids = [str(item["question_id"]) for item in selected]

    print("\nDeterminism check:")
    print(f"  First 5 IDs: {ids[:5]}")
    print(f"  Last 5 IDs : {ids[-5:]}")

    # -----------------------------
    # Sample preview
    # -----------------------------
    print("\nSample preview:")
    for item in selected[:3]:
        print(f"\nID: {item['question_id']}")
        print(f"Type: {item['type']}")
        print(f"Q: {item['question']}")
        print(f"A: {item['answer']}")

if __name__ == "__main__":
    main()