# tests/test_determinism.py
import json
from pathlib import Path

import pytest

from extraction.engine import run_extraction
from extraction.hashing import sha256_file_bytes
from extraction.schema import ExtractionConfig


@pytest.fixture
def minimal_dataset(tmp_path: Path) -> Path:
    """
    Create a tiny but structurally valid dataset file for determinism testing.
    """
    qid = "determinism-test-id"

    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Test context for determinism.",
                        "qas": [
                            {
                                "id": qid,
                                "question": "What is determinism?",
                                "answers": [
                                    {
                                        "text": "A property of the extraction engine.",
                                        "answer_start": 0,
                                    }
                                ],
                            }
                        ],
                    }
                ],
            }
        ]
    }

    dataset_path = tmp_path / "dataset.json"
    dataset_path.write_text(
        json.dumps(dataset, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    return dataset_path


def test_extraction_is_deterministic(tmp_path: Path, minimal_dataset: Path) -> None:
    """
    Running extraction twice with the same inputs must:
    - produce identical artefact bytes
    - produce identical artefact SHA256
    - produce manifest entries that differ only by timestamp_utc
    - keep dataset_sha256 stable
    - produce a structurally correct artefact
    """
    qid = "determinism-test-id"

    dataset_path = minimal_dataset
    out_dir = tmp_path / "artefacts"
    manifest_path = tmp_path / "manifest.jsonl"

    # First run
    cfg1 = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id=qid,
        force=False,
    )
    artefact_path_1, manifest_record_1 = run_extraction(cfg1)

    # Second run (force overwrite to exercise overwrite path)
    cfg2 = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id=qid,
        force=True,
    )
    artefact_path_2, manifest_record_2 = run_extraction(cfg2)

    # Paths must be identical
    assert artefact_path_1 == artefact_path_2

    # Byte-level equality of artefact files
    artefact_bytes_1 = artefact_path_1.read_bytes()
    artefact_bytes_2 = artefact_path_2.read_bytes()
    assert artefact_bytes_1 == artefact_bytes_2

    # Structural sanity of artefact content (deterministic, but also correct)
    parsed_artefact = json.loads(artefact_bytes_1.decode("utf-8"))
    assert parsed_artefact["id"] == qid
    assert parsed_artefact["context"] == "Test context for determinism."
    assert parsed_artefact["question"] == "What is determinism?"
    assert parsed_artefact["answers"][0]["text"] == "A property of the extraction engine."

    # Hash-level equality (defensive check on top of raw bytes)
    sha1 = sha256_file_bytes(artefact_path_1)
    sha2 = sha256_file_bytes(artefact_path_2)
    assert sha1 == sha2

    # Manifest records: timestamp_utc is intentionally non-deterministic.
    m1 = dict(manifest_record_1)
    m2 = dict(manifest_record_2)

    ts1 = m1.pop("timestamp_utc", None)
    ts2 = m2.pop("timestamp_utc", None)
    # Require presence and “string-likeness”, but not inequality to avoid
    # flakiness if both runs land in the same clock tick.
    assert isinstance(ts1, str)
    assert isinstance(ts2, str)

    # Explicitly assert dataset hash stability.
    assert m1["dataset_sha256"] == m2["dataset_sha256"]

    # Remaining fields must be exactly equal.
    assert m1 == m2

    # Manifest file itself: two lines, both valid JSON, matching the two runs.
    contents = manifest_path.read_text(encoding="utf-8")
    lines = contents.splitlines()
    assert len(lines) == 2

    parsed_line_1 = json.loads(lines[0])
    parsed_line_2 = json.loads(lines[1])

    # Sanity: loaded lines should at least have the same deterministic fields
    # as the in-memory records (minus timestamp_utc).
    for key in m1.keys():
        assert parsed_line_1[key] == m1[key]
        assert parsed_line_2[key] == m2[key]

    # And both lines should carry a timestamp_utc field.
    assert isinstance(parsed_line_1.get("timestamp_utc"), str)
    assert isinstance(parsed_line_2.get("timestamp_utc"), str)
