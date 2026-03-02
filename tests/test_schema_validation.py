# tests/test_schema_validation.py
import json
from pathlib import Path

import pytest

from extraction.exceptions import DatasetSchemaError
from extraction.locator import locate_question


def _write_dataset(path: Path, payload: dict) -> None:
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )


def test_missing_paragraphs_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                # paragraphs key intentionally missing
            }
        ]
    }
    dataset_path = tmp_path / "dataset_missing_paragraphs.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "some-id")


def test_missing_qas_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Context without qas.",
                        # "qas" missing
                    }
                ],
            }
        ]
    }
    dataset_path = tmp_path / "dataset_missing_qas.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "some-id")


def test_missing_answers_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Context without answers.",
                        "qas": [
                            {
                                "id": "qid-1",
                                "question": "Q with no answers.",
                                # "answers" missing
                            }
                        ],
                    }
                ],
            }
        ]
    }
    dataset_path = tmp_path / "dataset_missing_answers.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "qid-1")


def test_invalid_event_category_type_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": 123,  # invalid type
                "paragraphs": [
                    {
                        "context": "Context.",
                        "qas": [
                            {
                                "id": "qid-1",
                                "question": "Q",
                                "answers": [{"text": "A", "answer_start": 0}],
                            }
                        ],
                    }
                ],
            }
        ]
    }
    dataset_path = tmp_path / "dataset_bad_event_category.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "qid-1")


def test_invalid_answer_start_type_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Context.",
                        "qas": [
                            {
                                "id": "qid-1",
                                "question": "Q",
                                "answers": [
                                    {
                                        "text": "A",
                                        "answer_start": "0",  # wrong type: str not int
                                    }
                                ],
                            }
                        ],
                    }
                ],
            }
        ]
    }
    dataset_path = tmp_path / "dataset_bad_answer_start.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "qid-1")


def test_invalid_answer_text_type_is_rejected(tmp_path: Path) -> None:
    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "Context.",
                        "qas": [
                            {
                                "id": "qid-1",
                                "question": "Q",
                                "answers": [
                                    {
                                        "text": 123,  # wrong type: int not str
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
    dataset_path = tmp_path / "dataset_bad_answer_text.json"
    _write_dataset(dataset_path, dataset)

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DatasetSchemaError):
        locate_question(loaded, "qid-1")
