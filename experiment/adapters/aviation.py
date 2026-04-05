from typing import Dict, Any, Optional
import re
from experiment.metrics import normalize_text, f1_score


class AviationAdapter:
    """
    Adapter for Aviation QA (Extractive QA)

    Task:
        Context + Question → Answer span

    Evaluation:
        Normalised exact match
    """

    # -------------------------
    # Input Construction
    # -------------------------

    @staticmethod
    def build_input(derived_question: Dict[str, Any]) -> Dict[str, str]:
        return {
            "context": derived_question["context"],
            "question": derived_question["question"],
            "ground_truth": AviationAdapter._get_ground_truth(derived_question),
        }

    @staticmethod
    def _get_ground_truth(derived_question: Dict[str, Any]) -> Optional[str]:
        answers = derived_question.get("answers", [])
        if not answers:
            return None
        return answers[0].get("text")

    # -------------------------
    # Output Parsing
    # -------------------------

    @staticmethod
    def parse_output(stdout: str) -> Optional[str]:
        """
        Extract answer after last 'Answer:' occurrence.
        """
        matches = list(re.finditer(r"Answer:\s*", stdout))
        if not matches:
            return None

        last = matches[-1]
        answer_raw = stdout[last.end():]

        answer_clean = re.sub(r"\[end of text\].*", "", answer_raw, flags=re.DOTALL)
        answer_clean = answer_clean.strip()

        return answer_clean if answer_clean else None

    # -------------------------
    # Evaluation
    # -------------------------

    @staticmethod
    def evaluate(prediction: Optional[str], ground_truth: Optional[str]) -> dict:
        if prediction is None or ground_truth is None:
            return {"em": 0, "f1": 0.0}

        em = int(normalize_text(prediction) == normalize_text(ground_truth))
        f1 = f1_score(prediction, ground_truth)

        return {"em": em, "f1": f1}