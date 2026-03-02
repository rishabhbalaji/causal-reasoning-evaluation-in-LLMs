# extraction/schema.py
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, TypedDict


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
