# extraction/persistence.py
import json
from pathlib import Path

from .exceptions import ArtefactExistsError
from .schema import DerivedQuestion


def write_artefact(artefact_path: Path, question: DerivedQuestion, force: bool) -> None:
    if artefact_path.exists() and not force:
        raise ArtefactExistsError(f"Artefact already exists: {artefact_path}")

    with artefact_path.open("w", encoding="utf-8") as f:
        json.dump(
            question,
            f,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,  # ensure deterministic key ordering
        )
        f.write("\n")
