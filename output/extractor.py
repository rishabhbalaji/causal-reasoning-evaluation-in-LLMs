from __future__ import annotations
import re
import string
from output.schema import ExtractionResult

def _extract_after_answer_marker(stdout: str) -> str | None:
    marker = "Answer:"
    idx = stdout.rfind(marker)
    if idx == -1:
        return None
    
    after = stdout[idx + len(marker):]
    after = after.strip()
    
    after = after.replace("[end of text]", "")
    after = after.replace("<|eot_id|>", "")
    after = re.sub(r"<\|start_header_id\|>.*?<\|end_header_id\|>", "", after, flags=re.DOTALL)
    
    return after.strip()

def extract(raw_stdout: str, task_type: str = "copa") -> ExtractionResult:
    after_answer = _extract_after_answer_marker(raw_stdout)
    
    if after_answer is not None:
        if task_type == "aviation":
            stripped = after_answer
        else:
            tokens = after_answer.split()
            if tokens:
                stripped = tokens[0].strip(string.punctuation)
            else:
                stripped = ""
    else:
        stripped = raw_stdout.replace("<|eot_id|>", "")
        stripped = stripped.replace("[end of text]", "")
        stripped = re.sub(r"<\|start_header_id\|>.*?<\|end_header_id\|>", "", stripped, flags=re.DOTALL)
        stripped = stripped.strip()
        
        if len(stripped) > 20 and "\nQ:" in stripped[20:]:
            if "\n\nQ:" in stripped:
                stripped = stripped.split("\n\nQ:")[0]
            else:
                stripped = stripped[:20] + stripped[20:].split("\nQ:")[0]
            stripped = stripped.strip()

    if stripped is None:
        stripped = ""

    status = "empty" if not stripped else "ok"

    return ExtractionResult(
        raw_stdout=raw_stdout,
        stripped=stripped,
        status=status
    )
