from __future__ import annotations
from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class ExtractionResult:
    raw_stdout: str
    stripped: str
    status: Literal["ok", "empty", "ambiguous"]