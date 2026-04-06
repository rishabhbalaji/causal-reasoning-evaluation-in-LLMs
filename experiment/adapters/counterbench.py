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
            "given_info": item.get("given_info", ""),
            "question": item.get("question", ""),
            "ground_truth": str(
                item.get("ground_truth", item.get("answer", ""))
            ).strip().lower(),
        }

    @staticmethod
    def parse_output(stdout: str) -> Optional[str]:
        stdout = re.sub(r"\[end of text\].*", "", stdout, flags=re.DOTALL)
        matches = list(re.finditer(r"\b(yes|no)\b", stdout, re.IGNORECASE))
        if not matches:
            return None
        return matches[-1].group(1).lower()

    @staticmethod
    def evaluate(prediction: Optional[str], ground_truth: str) -> dict:
        if prediction is None:
            return {"em": 0, "f1": 0.0}
        match = int(prediction.strip().lower() == ground_truth.strip().lower())
        return {"em": match, "f1": float(match)}