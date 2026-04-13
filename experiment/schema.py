#schema.py
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Any


@dataclass(frozen=True)
class ExperimentConfig:
    # -------------------------
    # Required fields
    # -------------------------
    experiment_name: str

    dataset_path: Path
    derived_question_path: Path

    template_path: Path

    model_file_path: Path
    llama_binary_path: Path

    sampling_policy: Dict[str, Any]

    threads: int
    timeout_seconds: int

    dataset_type: str  # "aviation" | "copa" | "causalbench" | "counterbench"
    prompt_variant: str = "baseline"

    active_prompt_root: Path = field(default_factory=lambda: Path("."))
    log_output_path: Path = field(default_factory=lambda: Path("logs/output.log"))
    n_gpu_layers: int = 99