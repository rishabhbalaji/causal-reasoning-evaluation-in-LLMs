#!/usr/bin/env python3
import argparse
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, TypedDict, Tuple

EXTRACTION_VERSION = "1.0.0"


# ---------- Exceptions ----------

class QuestionNotFoundError(Exception):
    pass


class DuplicateIDError(Exception):
    pass


class ArtefactExistsError(Exception):
    pass


class DatasetSchemaError(Exception):
    pass


# ---------- Schema-Locked Types ----------

class DerivedQuestion(TypedDict):
    id: str
    event_category: str | None
    context: str
    question: str
    answers: List[Dict[str, Any]]


@dataclass(frozen=True)
class ExtractionConfig:
    dataset_path: Path
    output_dir: Path
    manifest_path: Path
    question_id: str
    force: bool


# ---------- Utility ----------

def sha256_file_bytes(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------- Traversal (Deterministic, Full Walk) ----------

def validate_dataset_schema(dataset: Dict[str, Any]) -> None:
    if "data" not in dataset or not isinstance(dataset["data"], list):
        raise DatasetSchemaError("Top-level 'data' must be a list.")
    # Further checks can be added here if you want a tighter lock without interpretation.


def iter_qas(dataset: Dict[str, Any]):
    """
    Deterministic traversal:
    - Walk full dataset in the concrete order of lists.
    - Yield every qas entry with its surrounding context.
    """
    data_list = dataset.get("data", [])
    if not isinstance(data_list, list):
        raise DatasetSchemaError("'data' field must be a list.")

    for data_entry in data_list:
        event_category = data_entry.get("event_category")
        paragraphs = data_entry.get("paragraphs", [])
        if not isinstance(paragraphs, list):
            raise DatasetSchemaError("'paragraphs' must be a list.")
        for para in paragraphs:
            context = para.get("context")
            qas_list = para.get("qas", [])
            if not isinstance(qas_list, list):
                raise DatasetSchemaError("'qas' must be a list.")
            for qa in qas_list:
                yield event_category, context, qa


def find_question(dataset: Dict[str, Any], qid: str) -> DerivedQuestion:
    """
    Deterministic full walk:
    - Scan entire dataset.
    - Record first exact ID match.
    - If another match with same ID appears later → DuplicateIDError.
    - If no match → QuestionNotFoundError.
    """
    validate_dataset_schema(dataset)

    found: DerivedQuestion | None = None
    for event_category, context, qa in iter_qas(dataset):
        qa_id = qa.get("id")
        if qa_id is None:
            continue

        if qa_id == qid:
            # Projection only, no interpretation:
            # - no strip()
            # - no lower()
            # - no answer filtering/reordering
            # - no newline normalization
            dq: DerivedQuestion = {
                "id": qa_id,
                "event_category": event_category,
                "context": context,
                "question": qa.get("question"),
                "answers": qa.get("answers", []),
            }
            if found is None:
                found = dq
            else:
                # We have a second match → fail hard.
                raise DuplicateIDError(f"Duplicate ID encountered during traversal: {qid}")

    if found is None:
        raise QuestionNotFoundError(f"Question ID not found: {qid}")

    return found


# ---------- Artefact + Manifest ----------

def write_artefact(artefact_path: Path, question: DerivedQuestion, force: bool) -> None:
    if artefact_path.exists() and not force:
        raise ArtefactExistsError(f"Artefact already exists: {artefact_path}")

    # Deterministic JSON formatting, no interpretation or modification of fields.
    with artefact_path.open("w", encoding="utf-8") as f:
        json.dump(question, f, ensure_ascii=False, indent=2)
        f.write("\n")


def append_manifest(manifest_path: Path, record: Dict[str, Any]) -> None:
    """
    Manifest is append-only JSONL:
    - open in append mode
    - write one JSON object per line
    - never rewrite or truncate
    """
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("a", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False)
        f.write("\n")


def build_manifest_record(
    cfg: ExtractionConfig,
    dataset_sha: str,
    artefact_sha: str,
) -> Dict[str, Any]:
    return {
        "extraction_version": EXTRACTION_VERSION,
        "question_id": cfg.question_id,
        "dataset_path": str(cfg.dataset_path),
        "dataset_sha256": dataset_sha,
        "artefact_path": str((cfg.output_dir / f"{cfg.question_id}.json")),
        "artefact_sha256": artefact_sha,
    }


def run_extraction(cfg: ExtractionConfig) -> Tuple[Path, Dict[str, Any]]:
    dataset_path = cfg.dataset_path
    output_dir = cfg.output_dir
    manifest_path = cfg.manifest_path

    if not dataset_path.is_file():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    # Hash raw dataset bytes before parsing.
    dataset_sha = sha256_file_bytes(dataset_path)

    with dataset_path.open("r", encoding="utf-8") as f:
        dataset = json.load(f)

    question = find_question(dataset, cfg.question_id)

    output_dir.mkdir(parents=True, exist_ok=True)
    artefact_path = output_dir / f"{cfg.question_id}.json"

    write_artefact(artefact_path, question, cfg.force)

    # Hash derived artefact bytes after writing.
    artefact_sha = sha256_file_bytes(artefact_path)

    manifest_record = build_manifest_record(cfg, dataset_sha, artefact_sha)
    append_manifest(manifest_path, manifest_record)

    return artefact_path, manifest_record


# ---------- CLI ----------

def parse_args() -> ExtractionConfig:
    p = argparse.ArgumentParser(
        description="Extract a single SQuAD-style question by ID into a standalone artefact."
    )
    p.add_argument("--dataset", required=True, help="Path to SQuAD-mode dataset JSON.")
    p.add_argument("--id", dest="qid", required=True, help="Question ID (qas.id) to extract.")
    p.add_argument("--out-dir", required=True, help="Directory for per-ID artefacts.")
    p.add_argument("--manifest", required=True, help="Path to append-only JSONL manifest.")
    p.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing artefact file for this ID.",
    )

    args = p.parse_args()
    return ExtractionConfig(
        dataset_path=Path(args.dataset),
        output_dir=Path(args.out_dir),
        manifest_path=Path(args.manifest),
        question_id=args.qid,
        force=bool(args.force),
    )


def main() -> None:
    cfg = parse_args()
    run_extraction(cfg)

if __name__ == "__main__":
    main()

