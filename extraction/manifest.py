# extraction/manifest.py
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from .schema import ExtractionConfig
from .version import EXTRACTION_VERSION


def append_manifest(manifest_path: Path, record: Dict[str, Any]) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("a", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False)
        f.write("\n")


def build_manifest_record(
    cfg: ExtractionConfig,
    dataset_sha: str,
    artefact_sha: str,
) -> Dict[str, Any]:
    timestamp = datetime.now(timezone.utc).isoformat()
    return {
        "extraction_version": EXTRACTION_VERSION,
        "question_id": cfg.question_id,
        "dataset_path": str(cfg.dataset_path),
        "dataset_sha256": dataset_sha,
        "artefact_path": str(cfg.output_dir / f"{cfg.question_id}.json"),
        "artefact_sha256": artefact_sha,
        "timestamp_utc": timestamp,
    }
