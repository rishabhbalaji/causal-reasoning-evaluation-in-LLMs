# tests/test_duplicate_detection.py
import json
from pathlib import Path

import pytest

from extraction.exceptions import DuplicateIDError
from extraction.locator import locate_question


def test_duplicate_ids_raise_duplicate_error(tmp_path: Path) -> None:
    qid = "duplicate-id"

    dataset = {
        "data": [
            {
                "event_category": "test_event",
                "paragraphs": [
                    {
                        "context": "First context.",
                        "qas": [
                            {
                                "id": qid,
                                "question": "First occurrence.",
                                "answers": [{"text": "A1", "answer_start": 0}],
                            }
                        ],
                    },
                    {
                        "context": "Second context.",
                        "qas": [
                            {
                                "id": qid,
                                "question": "Second occurrence.",
                                "answers": [{"text": "A2", "answer_start": 1}],
                            }
                        ],
                    },
                ],
            }
        ]
    }

    dataset_path = tmp_path / "dataset_with_duplicates.json"
    dataset_path.write_text(
        json.dumps(dataset, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )

    with dataset_path.open("r", encoding="utf-8") as f:
        loaded = json.load(f)

    with pytest.raises(DuplicateIDError):
        locate_question(loaded, qid)
