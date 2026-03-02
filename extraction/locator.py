# extraction/locator.py
from typing import Any, Dict, Iterator, Tuple

from .exceptions import DatasetSchemaError, DuplicateIDError, QuestionNotFoundError
from .validator import validate_dataset_schema


def iter_qas(dataset: Dict[str, Any]) -> Iterator[Tuple[str | None, str, Dict[str, Any]]]:
    """
    Deterministic traversal:
    - Walk full dataset in concrete list order.
    - Yield (event_category, context, qa_dict).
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


def locate_question(dataset: Dict[str, Any], qid: str) -> Tuple[str | None, str, Dict[str, Any]]:
    """
    Deterministic full walk:
    - Validate schema.
    - Locate first QA with matching id.
    - If a second match appears → DuplicateIDError.
    - If none → QuestionNotFoundError.
    Returns (event_category, context, raw_qa_dict).
    """
    validate_dataset_schema(dataset)

    found: Tuple[str | None, str, Dict[str, Any]] | None = None

    for event_category, context, qa in iter_qas(dataset):
        qa_id = qa.get("id")
        if qa_id is None:
            continue

        if qa_id == qid:
            if found is None:
                found = (event_category, context, qa)
            else:
                raise DuplicateIDError(f"Duplicate ID encountered during traversal: {qid}")

    if found is None:
        raise QuestionNotFoundError(f"Question ID not found: {qid}")

    return found