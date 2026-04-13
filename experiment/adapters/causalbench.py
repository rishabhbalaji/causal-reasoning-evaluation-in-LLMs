from typing import Dict, Any, Optional
import re

class CausalBenchAdapter:
    """
    Adapter for CausalBench

    Task:
        Context + Question -> Yes/No

    Output:
        Model must output exactly "Yes" or "No"

    Evaluation:
        Exact Match (EM) -> {"em": 0/1}
    """

    @staticmethod
    def build_input(item: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "context": item["context"],
            "question": item["question"],
            "ground_truth": item["ground_truth"],
        }

    @staticmethod
    def parse_output(stdout: str) -> Optional[str]:
        stdout = re.sub(r"\[end of text\].*", "", stdout, flags=re.DOTALL)
        matches = list(re.finditer(r"\b(yes|no)\b", stdout, re.IGNORECASE))
        if not matches:
            return None
        return matches[-1].group(1).lower()

    @staticmethod
    def evaluate(prediction: Optional[str], ground_truth: str) -> Dict[str, int]:
        if prediction is None:
            return {"em": 0}
        match = int(prediction.strip().lower() == ground_truth.strip().lower())
        return {"em": match}
