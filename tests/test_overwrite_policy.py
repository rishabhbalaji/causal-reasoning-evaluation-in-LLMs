# tests/test_overwrite_policy.py
import json
from pathlib import Path

import pytest

from extraction.engine import run_extraction
from extraction.exceptions import ArtefactExistsError
from extraction.schema import ExtractionConfig


def _write_minimal_dataset(path: Path, qid: str) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Overwrite policy context.",
                        "qas": [
                            {
                                "id": qid,
                                "question": "Q?",
                                "answers": [{"text": "A", "answer_start": 0}],
                            }
                        ],
                    }
                ],
            }
        ]
    }
    path.write_text(
        json.dumps(dataset, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )


def test_existing_artefact_blocks_overwrite_without_force(tmp_path: Path) -> None:
    qid = "overwrite-test-id"

    dataset_path = tmp_path / "dataset.json"
    out_dir = tmp_path / "artefacts"
    manifest_path = tmp_path / "manifest.jsonl"

    _write_minimal_dataset(dataset_path, qid)

    cfg = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id=qid,
        force=False,
    )

    # First run creates the artefact.
    artefact_path, _ = run_extraction(cfg)
    assert artefact_path.is_file()

    # Second run with the same config and force=False must raise.
    with pytest.raises(ArtefactExistsError):
        run_extraction(cfg)


def test_force_true_allows_overwrite(tmp_path: Path) -> None:
    qid = "overwrite-force-id"

    dataset_path = tmp_path / "dataset_force.json"
    out_dir = tmp_path / "artefacts_force"
    manifest_path = tmp_path / "manifest_force.jsonl"

    _write_minimal_dataset(dataset_path, qid)

    cfg_no_force = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id=qid,
        force=False,
    )
    cfg_force = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id=qid,
        force=True,
    )

    # First run
    artefact_path_1, _ = run_extraction(cfg_no_force)
    before_bytes = artefact_path_1.read_bytes()

    # Mutate the dataset to ensure overwrite actually writes different bytes.
    mutated_dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Overwrite policy context MUTATED.",
                        "qas": [
                            {
                                "id": qid,
                                "question": "Q?",
                                "answers": [{"text": "A", "answer_start": 0}],
                            }
                        ],
                    }
                ],
            }
        ]
    }
    dataset_path.write_text(
        json.dumps(mutated_dataset, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )

    # Second run with force=True should succeed and update the artefact bytes.
    artefact_path_2, _ = run_extraction(cfg_force)
    after_bytes = artefact_path_2.read_bytes()

    assert artefact_path_1 == artefact_path_2
    assert before_bytes != after_bytes
