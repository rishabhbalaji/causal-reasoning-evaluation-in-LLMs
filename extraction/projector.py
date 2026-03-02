# extraction/projector.py
from typing import Any, Dict, List

from .schema import DerivedQuestion


def project_question(
    event_category: str | None,
    context: str,
    qa: Dict[str, Any],
) -> DerivedQuestion:
    """
    Projection only, no interpretation:
    - No strip()
    - No lower()
    - No answer filtering/reordering
    - No newline normalization
    """
    # Types and shapes should already be guaranteed by validator.
    answers: List[Dict[str, Any]] = qa.get("answers", [])
    return DerivedQuestion(
        id=qa["id"],
        event_category=event_category,
        context=context,
        question=qa["question"],
        answers=answers,
    )
