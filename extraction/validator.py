# extraction/validator.py
from typing import Any, Dict, List

from .exceptions import DatasetSchemaError


def _ensure_list(obj: Any, path: str) -> List[Any]:
    if not isinstance(obj, list):
        raise DatasetSchemaError(f"'{path}' must be a list.")
    return obj


def validate_dataset_schema(dataset: Dict[str, Any]) -> None:
    data_list = dataset.get("data")
    if data_list is None or not isinstance(data_list, list):
        raise DatasetSchemaError("Top-level 'data' must be a list.")

    for data_idx, data_entry in enumerate(data_list):
        if not isinstance(data_entry, dict):
            raise DatasetSchemaError(f"data[{data_idx}] must be an object.")

        # event_category: optional, but if present must be str or None.
        if "event_category" in data_entry:
            ec = data_entry["event_category"]
            if ec is not None and not isinstance(ec, str):
                raise DatasetSchemaError(
                    f"data[{data_idx}].event_category must be a string or null."
                )

        # paragraphs: required and must be a list.
        if "paragraphs" not in data_entry:
            raise DatasetSchemaError(f"data[{data_idx}].paragraphs is required.")
        paragraphs = _ensure_list(
            data_entry["paragraphs"], f"data[{data_idx}].paragraphs"
        )

        for para_idx, para in enumerate(paragraphs):
            if not isinstance(para, dict):
                raise DatasetSchemaError(
                    f"data[{data_idx}].paragraphs[{para_idx}] must be an object."
                )

            if "context" not in para:
                raise DatasetSchemaError(
                    f"data[{data_idx}].paragraphs[{para_idx}].context is required."
                )
            context = para["context"]
            if not isinstance(context, str):
                raise DatasetSchemaError(
                    f"data[{data_idx}].paragraphs[{para_idx}].context must be a string."
                )

            # qas: required and must be a list.
            if "qas" not in para:
                raise DatasetSchemaError(
                    f"data[{data_idx}].paragraphs[{para_idx}].qas is required."
                )
            qas_list = _ensure_list(
                para["qas"], f"data[{data_idx}].paragraphs[{para_idx}].qas"
            )

            for qa_idx, qa in enumerate(qas_list):
                if not isinstance(qa, dict):
                    raise DatasetSchemaError(
                        f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}] must be an object."
                    )

                if "id" not in qa or not isinstance(qa["id"], str):
                    raise DatasetSchemaError(
                        f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].id must be a string."
                    )

                question = qa.get("question")
                if not isinstance(question, str):
                    raise DatasetSchemaError(
                        f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].question must be a string."
                    )

                # answers: required and must be a list.
                if "answers" not in qa:
                    raise DatasetSchemaError(
                        f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].answers is required."
                    )
                answers = _ensure_list(
                    qa["answers"],
                    f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].answers",
                )

                for ans_idx, ans in enumerate(answers):
                    if not isinstance(ans, dict):
                        raise DatasetSchemaError(
                            f"answers[{ans_idx}] in data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}] "
                            "must be an object."
                        )

                    if "text" not in ans or "answer_start" not in ans:
                        raise DatasetSchemaError(
                            "Each answer must contain 'text' and 'answer_start'."
                        )

                    if not isinstance(ans["text"], str):
                        raise DatasetSchemaError(
                            f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].answers[{ans_idx}].text "
                            "must be a string."
                        )

                    if not isinstance(ans["answer_start"], int):
                        raise DatasetSchemaError(
                            f"data[{data_idx}].paragraphs[{para_idx}].qas[{qa_idx}].answers[{ans_idx}].answer_start "
                            "must be an integer."
                        )