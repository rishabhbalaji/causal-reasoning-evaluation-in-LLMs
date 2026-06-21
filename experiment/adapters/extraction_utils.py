import re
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

def extract_yes_no(text: str) -> str | None:
    """Extracts a definitive Yes/No from the beginning of the text."""
    text = text.strip()
    if not text:
        return None
        
    # Match Yes or No at the beginning of the string, case-insensitive,
    # optionally followed by punctuation, whitespace, or end of string.
    match = re.match(r'^(yes|no)(?:\b|[\W_])', text, re.IGNORECASE)
    if match:
        return match.group(1).capitalize()
    return None

def extract(raw_stdout: str, task_type: str = "copa") -> ExtractionResult:
    # 1. Clean up common EOS tokens immediately to prevent them from interfering
    cleaned_stdout = raw_stdout.replace("[end of text]", "").replace("<|eot_id|>", "")
    cleaned_stdout = re.sub(r"<\|start_header_id\|>.*?<\|end_header_id\|>", "", cleaned_stdout, flags=re.DOTALL)
    cleaned_stdout = cleaned_stdout.strip()
    
    stripped = ""
    
    # 2. Try extraction after the last 'Answer:' marker first
    after_answer = _extract_after_answer_marker(raw_stdout)
    if after_answer:
        # Additional cleaning for the extracted part
        after_answer = after_answer.replace("[end of text]", "").replace("<|eot_id|>", "")
        after_answer = re.sub(r"<\|start_header_id\|>.*?<\|end_header_id\|>", "", after_answer, flags=re.DOTALL).strip()
        
        if task_type == "aviation":
            # Aviation is yes/no binary classification
            yes_no = extract_yes_no(after_answer)
            if yes_no:
                stripped = yes_no
            else:
                # Fallback to the whole string if it doesn't clearly start with yes/no (unlikely but safe)
                stripped = after_answer
        else:
            # Copa or other tasks
            tokens = after_answer.split()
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
                    stripped = after_answer
    
    # 3. If marker failed or resulted in empty string, process the whole cleaned output
    if not stripped:
        if task_type == "aviation":
            # For aviation, just look for Yes/No at the start of the output
            yes_no = extract_yes_no(cleaned_stdout)
            if yes_no:
                stripped = yes_no
            else:
                # If all else fails, take the whole string but try to remove prompts
                stripped = cleaned_stdout
                if len(stripped) > 20 and "\nQ:" in stripped[20:]:
                    if "\n\nQ:" in stripped:
                        stripped = stripped.split("\n\nQ:")[0]
                    else:
                        stripped = stripped[:20] + stripped[20:].split("\nQ:")[0]
                    stripped = stripped.strip()
        else:
            # Copa fallback
            stripped = cleaned_stdout
            if len(stripped) > 20 and "\nQ:" in stripped[20:]:
                if "\n\nQ:" in stripped:
                    stripped = stripped.split("\n\nQ:")[0]
                else:
                    stripped = stripped[:20] + stripped[20:].split("\nQ:")[0]
                stripped = stripped.strip()

    status = "empty" if not stripped else "ok"

    return ExtractionResult(
        raw_stdout=raw_stdout,
        stripped=stripped,
        status=status
    )
