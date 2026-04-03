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
        return {
            "premise": item["context"],
            "question": item["question"],  # already mapped: cause/effect
            "choices": item["choices"],
            "label": item["label"],  # 0 or 1
        }

    # -------------------------
    # Prompt Helper (IMPORTANT)
    # -------------------------

    @staticmethod
    def format_for_prompt(data: Dict[str, Any]) -> str:
        """
        Converts COPA structure into a deterministic prompt string.

        NOTE: This bypasses {{CONTEXT}}/{{QUESTION}} template constraint.
        You should create COPA-specific templates later if needed.
        """

        return (
            f"Premise:\n{data['premise']}\n\n"
            f"Question:\nWhich is the most likely {data['question']}?\n\n"
            f"Options:\n"
            f"1. {data['choices'][0]}\n"
            f"2. {data['choices'][1]}\n\n"
            f"Answer (1 or 2):"
        )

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