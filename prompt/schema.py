from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PromptConfig:
    """
    Configuration for prompt rendering.
    Only template path is required.
    """
    template_path: Path
    active_root: Path