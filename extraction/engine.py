# extraction/engine.py
import json
from pathlib import Path
from typing import Any, Dict, Tuple

from .hashing import sha256_file_bytes
from .locator import locate_question
from .manifest import append_manifest, build_manifest_record
from .projector import project_question
from .persistence import write_artefact
from .schema import ExtractionConfig


def run_extraction(cfg: ExtractionConfig) -> Tuple[Path, Dict[str, Any]]:
    dataset_path = cfg.dataset_path
    output_dir = cfg.output_dir
    manifest_path = cfg.manifest_path

    if not dataset_path.is_file():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    dataset_sha = sha256_file_bytes(dataset_path)

    with dataset_path.open("r", encoding="utf-8") as f:
        dataset = json.load(f)

    event_category, context, raw_qa = locate_question(dataset, cfg.question_id)
    derived = project_question(event_category, context, raw_qa)

    output_dir.mkdir(parents=True, exist_ok=True)
    artefact_path = output_dir / f"{cfg.question_id}.json"

    write_artefact(artefact_path, derived, cfg.force)

    artefact_sha = sha256_file_bytes(artefact_path)

    manifest_record = build_manifest_record(cfg, dataset_sha, artefact_sha)
    append_manifest(manifest_path, manifest_record)

    return artefact_path, manifest_record
