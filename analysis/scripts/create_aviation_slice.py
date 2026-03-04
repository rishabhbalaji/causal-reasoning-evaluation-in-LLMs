import json
import random
import hashlib
from pathlib import Path


DATASET_PATH = Path("datasets/raw/aviation_qa_v1.1.json")

SLICE_OUTPUT_PATH = Path(
    "datasets/slices/aviation_slice_v1_ids.json"
)

SLICE_METADATA_PATH = Path(
    "datasets/slices/aviation_slice_v1_metadata.json"
)

SEED = 42
SLICE_SIZE = 50


def sha256_file_bytes(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_unique_id_records(dataset: dict):
    """
    Collect QA records where qas.id occurs exactly once in the dataset.
    This ensures extraction engine never encounters DuplicateIDError.
    """

    id_counts = {}
    records = []

    for entry in dataset["data"]:
        for paragraph in entry["paragraphs"]:
            context = paragraph["context"]

            for qa in paragraph["qas"]:
                qid = qa["id"]

                id_counts[qid] = id_counts.get(qid, 0) + 1

                records.append({
                    "id": qid,
                    "context": context
                })

    unique_records = [r for r in records if id_counts[r["id"]] == 1]

    return unique_records, id_counts

def main():

    if not DATASET_PATH.is_file():
        raise RuntimeError(f"Dataset not found: {DATASET_PATH}")

    dataset_sha = sha256_file_bytes(DATASET_PATH)

    with DATASET_PATH.open("r", encoding="utf-8") as f:
        dataset = json.load(f)

    records, id_counts = collect_unique_id_records(dataset)

    print(f"Total QA records: {len(id_counts)}")
    print(f"IDs appearing once: {len(records)}")
    print(f"IDs appearing multiple times: {len(id_counts) - len(records)}")

    print(f"Total unique (context, qid) pairs: {len(records)}")

    random.seed(SEED)
    random.shuffle(records)

    slice_records = records[:SLICE_SIZE]

    SLICE_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with SLICE_OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(slice_records, f, indent=2)

    slice_bytes = json.dumps(slice_records, sort_keys=True).encode("utf-8")
    slice_sha = hashlib.sha256(slice_bytes).hexdigest()

    metadata = {
        "slice_name": "aviation_slice_v1",
        "seed": SEED,
        "slice_size": SLICE_SIZE,
        "dataset_path": str(DATASET_PATH),
        "dataset_sha256": dataset_sha,
        "slice_sha256": slice_sha,
        "total_unique_pairs": len(records)
    }

    with SLICE_METADATA_PATH.open("w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    print(f"Slice created: {SLICE_OUTPUT_PATH}")
    print(f"Metadata written: {SLICE_METADATA_PATH}")


if __name__ == "__main__":
    main()