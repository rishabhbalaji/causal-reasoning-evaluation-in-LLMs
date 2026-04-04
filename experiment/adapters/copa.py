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
        Extract model choice (1 or 2)

        Robust to messy outputs like:
        - "Answer: 1"
        - "The answer is 2"
        - "Option 1"
        """

        # Look for explicit 1 or 2
        match = re.search(r"\b([12])\b", stdout)
        if match:
            return int(match.group(1)) - 1  # convert to 0/1

        # Fallback: try matching option text (risky but useful)
        return None

    # -------------------------
    # Evaluation
    # -------------------------

    @staticmethod
    def evaluate(prediction: Optional[int], label: int) -> int:
        if prediction is None:
            return 0
        return int(prediction == label)