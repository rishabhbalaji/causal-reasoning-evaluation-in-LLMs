from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any


@dataclass(frozen=True)
class ExperimentConfig:
    experiment_name: str

    dataset_path: Path
    derived_question_path: Path

    template_path: Path
    active_prompt_root: Path

    model_file_path: Path
    llama_binary_path: Path

    sampling_policy: Dict[str, Any]

    threads: int
    timeout_seconds: int

    log_output_path: Path
    
    n_gpu_layers: int = 99