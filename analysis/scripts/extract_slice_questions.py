import json
import subprocess
from pathlib import Path


DATASET_PATH = Path("datasets/raw/aviation_qa_v1.1.json")

SLICE_FILE = Path(
    "datasets/slices/aviation_slice_v1_ids.json"
)

DERIVED_DIR = Path(
    "datasets/derived/aviation_slice_v1"
)

MANIFEST_PATH = Path(
    "logs/extraction_manifest.jsonl"
)

def main():

    if not SLICE_FILE.is_file():
        raise RuntimeError(f"Slice file not found: {SLICE_FILE}")

    with SLICE_FILE.open("r", encoding="utf-8") as f:
        slice_records = json.load(f)

    print(f"Loaded slice with {len(slice_records)} records")

    DERIVED_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)

    for i, record in enumerate(slice_records, start=1):

        qid = record["id"]

        print(f"[{i}/{len(slice_records)}] extracting {qid}")

        cmd = [
            "python",
            "-m",
            "extraction.cli",
            "--dataset",
            str(DATASET_PATH),
            "--id",
            qid,
            "--out-dir",
            str(DERIVED_DIR),
            "--manifest",
            str(MANIFEST_PATH),
        ]

        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()
