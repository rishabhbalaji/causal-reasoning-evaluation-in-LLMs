#aviation.py

from typing import Dict, Any, Optional
import re


class AviationAdapter:
    """
    Adapter for Aviation QA (Extractive QA)

    Task:
        Context + Question → Answer span

    Evaluation:
        Exact match (string match)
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
    def evaluate(prediction: Optional[str], ground_truth: Optional[str]) -> int:
        if prediction is None or ground_truth is None:
            return 0

        # strict exact match
        return int(prediction.strip() == ground_truth.strip())