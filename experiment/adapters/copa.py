#copa.py

from typing import Dict, Any, Optional
import re


class CopaAdapter:
    """
    Adapter for COPA (Choice of Plausible Alternatives)

    Task:
        Premise + (cause/effect) + 2 choices → select best choice

    Output:
        Model must select either choice1 or choice2

    Evaluation:
        Accuracy (0/1)
    """

    # -------------------------
    # Input Construction
    # -------------------------

    @staticmethod
    def build_input(item: Dict[str, Any]) -> Dict[str, Any]:
        qtype = item.get("meta", {}).get("question_type", item.get("question", ""))
        if qtype == "cause":
            question = "Which is the most likely cause?"
        else:
            question = "Which is the most likely effect?"
        return {
            "context": item["context"],
            "question": question,
            "choice_1": item["choices"][0],
            "choice_2": item["choices"][1],
            "label": item["label"],
        }

    # -------------------------
    # Output Parsing
    # -------------------------

    @staticmethod
    def parse_output(stdout: str) -> Optional[int]:
        """
        Extract model choice (1 or 2) from the text AFTER the last
        'Answer' marker in stdout.
        Converts to 0-indexed label: "1" -> 0, "2" -> 1.
        """
        # The COPA template ends with "Answer (write only 1 or 2):"
        # We split on this to get what follows.
        marker = "Answer (write only 1 or 2):"
        if marker in stdout:
            parts = stdout.split(marker)
            after_answer = parts[-1].strip()
            first_token = after_answer.split()[0] if after_answer.split() else ""
            if first_token == "1":
                return 0
            elif first_token == "2":
                return 1

        # Fallback for other potential markers
        parts = re.split(r"Answer.*?:?\s*", stdout)
        if len(parts) >= 2:
            after_answer = parts[-1].strip()
            first_token = after_answer.split()[0] if after_answer.split() else ""
            if first_token == "1":
                return 0
            elif first_token == "2":
                return 1

        return None

    # -------------------------
    # Evaluation
    # -------------------------

    @staticmethod
    def evaluate(prediction: Optional[int], label: int) -> int:
        if prediction is None:
            return 0
        return int(prediction == label)