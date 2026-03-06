from datetime import datetime, timezone
from pathlib import Path

from .schema import ExperimentConfig
from .version import ORCHESTRATOR_VERSION
from prompt.schema import PromptConfig
from prompt.validator import load_and_validate_template
from prompt.renderer import render_prompt

from extraction.hashing import sha256_bytes


class ExperimentInputError(Exception):
    pass


def _ensure_file_exists(path: Path, label: str) -> None:
    if not path.is_file():
        raise ExperimentInputError(f"{label} not found: {path}")


def prepare_experiment_inputs(cfg: ExperimentConfig) -> dict:

    # Validate critical file paths
    _ensure_file_exists(cfg.dataset_path, "Dataset file")
    _ensure_file_exists(cfg.derived_question_path, "Derived question file")
    _ensure_file_exists(cfg.template_path, "Template file")
    _ensure_file_exists(cfg.model_file_path, "Model file")
    _ensure_file_exists(cfg.llama_binary_path, "LLaMA binary")

    # Freeze timestamp at input boundary
    timestamp_utc = datetime.now(timezone.utc).isoformat()

    return {
        "orchestrator_version": ORCHESTRATOR_VERSION,
        "experiment_name": cfg.experiment_name,
        "timestamp_utc": timestamp_utc,
        "inputs": {
            "dataset_path": str(cfg.dataset_path.resolve()),
            "derived_question_path": str(cfg.derived_question_path.resolve()),
            "template_path": str(cfg.template_path.resolve()),
            "model_file_path": str(cfg.model_file_path.resolve()),
            "llama_binary_path": str(cfg.llama_binary_path.resolve()),
            "threads": cfg.threads,
            "timeout_seconds": cfg.timeout_seconds,
            "sampling_policy": cfg.sampling_policy,
        },
    }

import json

from extraction.hashing import sha256_file_bytes


def build_dataset_provenance(experiment_inputs: dict) -> tuple[dict, dict]:
    """
    Phase 1 — Dataset Provenance
    """

    dataset_path = Path(experiment_inputs["inputs"]["dataset_path"])
    derived_path = Path(experiment_inputs["inputs"]["derived_question_path"])

    dataset_sha = sha256_file_bytes(dataset_path)
    derived_sha = sha256_file_bytes(derived_path)

    with derived_path.open("r", encoding="utf-8") as f:
        derived_question = json.load(f)

    dataset_block = {
        "dataset_path": str(dataset_path),
        "dataset_sha256": dataset_sha,
        "derived_question_path": str(derived_path),
        "derived_question_sha256": derived_sha,
    }

    return derived_question, dataset_block

def build_stimulus_block(
    derived_question: dict,
    experiment_inputs: dict,
    prompts_root: Path,
) -> tuple[str, dict]:
    """
    Phase 2 — Stimulus Construction
    """

    template_path = Path(experiment_inputs["inputs"]["template_path"])

    context = derived_question["context"]
    question = derived_question["question"]

    cfg = PromptConfig(
        template_path=template_path,
        active_root=prompts_root,
    )

    template_str = load_and_validate_template(cfg)

    template_sha = sha256_file_bytes(template_path)

    rendered_prompt = render_prompt(
        template_str=template_str,
        context=context,
        question=question,
    )

    rendered_sha = sha256_bytes(
        rendered_prompt.encode("utf-8")
    )

    stimulus_block = {
        "template_path": str(template_path),
        "template_sha256": template_sha,
        "rendered_prompt_sha256": rendered_sha,
    }

    return rendered_prompt, stimulus_block