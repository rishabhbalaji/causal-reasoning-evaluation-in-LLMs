from typing import Dict, Any, Optional
import re


class CounterBenchAdapter:
    """
    Adapter for CounterBench (Level-3: Counterfactual Reasoning)

    Task:
        given_info (causal graph) + question → Yes/No

    Evaluation:
        Normalised exact match (case-insensitive)
    """

    @staticmethod
    def build_input(item: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "given_info": item["given_info"],
            "question": item["question"],
            "ground_truth": item["answer"].strip().lower(),
        }

    @staticmethod
    def parse_output(stdout: str) -> Optional[str]:
        stdout = re.sub(r"\[end of text\].*", "", stdout, flags=re.DOTALL)
        matches = list(re.finditer(r"\b(yes|no)\b", stdout, re.IGNORECASE))
        if not matches:
            return None
        return matches[-1].group(1).lower()

    @staticmethod
    def evaluate(prediction: Optional[str], ground_truth: str) -> int:
        if prediction is None:
            return 0
        return int(prediction.strip().lower() == ground_truth.strip().lower())