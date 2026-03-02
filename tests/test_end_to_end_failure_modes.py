# tests/test_end_to_end_failure_modes.py
import json
from pathlib import Path

import pytest

from extraction.engine import run_extraction
from extraction.exceptions import QuestionNotFoundError
from extraction.schema import ExtractionConfig


def test_nonexistent_dataset_path_raises_file_not_found(tmp_path: Path) -> None:
    dataset_path = tmp_path / "does_not_exist.json"
    out_dir = tmp_path / "artefacts"
    manifest_path = tmp_path / "manifest.jsonl"

    cfg = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id="some-id",
        force=False,
    )

    with pytest.raises(FileNotFoundError):
        run_extraction(cfg)


def test_nonexistent_id_raises_question_not_found(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Context.",
                        "qas": [
                            {
                                "id": "existing-id",
                                "question": "Existing question",
                                "answers": [{"text": "A", "answer_start": 0}],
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

    out_dir = tmp_path / "artefacts"
    manifest_path = tmp_path / "manifest.jsonl"

    cfg = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id="nonexistent-id",
        force=False,
    )

    with pytest.raises(QuestionNotFoundError):
        run_extraction(cfg)


def test_corrupt_json_propagates_json_decode_error(tmp_path: Path) -> None:
    dataset_path = tmp_path / "corrupt.json"
    # Write invalid JSON.
    dataset_path.write_text("{ this is not valid JSON", encoding="utf-8")

    out_dir = tmp_path / "artefacts"
    manifest_path = tmp_path / "manifest.jsonl"

    cfg = ExtractionConfig(
        dataset_path=dataset_path,
        output_dir=out_dir,
        manifest_path=manifest_path,
        question_id="any-id",
        force=False,
    )

    with pytest.raises(json.JSONDecodeError):
        run_extraction(cfg)
