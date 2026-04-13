from __future__ import annotations
import re
import string
from output.schema import ExtractionResult

def _extract_after_answer_marker(stdout: str) -> str | None:
    matches = list(re.finditer(r'Answer[^:]*:', stdout))
    if not matches:
        return None
    
    last_match = matches[-1]
    after = stdout[last_match.end():]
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
            after_answer_stripped = after_answer.strip()
            tokens = after_answer_stripped.split()
            if tokens:
                first_token = tokens[0].rstrip(".,")
                first_token_lower = first_token.lower()
                if first_token_lower in ("1", "2"):
                    stripped = first_token_lower
                elif first_token_lower == "yes":
                    stripped = "Yes"
                elif first_token_lower == "no":
                    stripped = "No"
                else:
                    stripped = after_answer_stripped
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
