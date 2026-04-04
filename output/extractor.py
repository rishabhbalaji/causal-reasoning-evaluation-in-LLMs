from __future__ import annotations
import re
from output.schema import ExtractionResult

def extract(raw_stdout: str) -> ExtractionResult:
    stripped = raw_stdout.replace("<|eot_id|>", "")

    stripped = stripped.replace("[end of text]", "")


    stripped = re.sub(r"<\|start_header_id\|>.*?<\|end_header_id\|>", "", stripped, flags=re.DOTALL)


    stripped = stripped.strip()


    status = "empty" if not stripped else "ok"

    return ExtractionResult(
        raw_stdout=raw_stdout,
        stripped=stripped,
        status=status
    )