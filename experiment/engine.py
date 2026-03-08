import json
from datetime import datetime, timezone
from pathlib import Path

from .schema import ExperimentConfig
from .version import ORCHESTRATOR_VERSION

from prompt.schema import PromptConfig
from prompt.validator import load_and_validate_template
from prompt.renderer import render_prompt
from prompt.version import PROMPT_LAYER_VERSION

from extraction.hashing import sha256_bytes, sha256_file_bytes


class ExperimentInputError(Exception):
    pass


def _ensure_file_exists(path: Path, label: str) -> None:
    if not path.is_file():
        raise ExperimentInputError(f"{label} not found: {path}")


# -------------------------
# Phase 0 — Input Boundary
# -------------------------

def prepare_experiment_inputs(cfg: ExperimentConfig) -> dict:

    _ensure_file_exists(cfg.dataset_path, "Dataset file")
    _ensure_file_exists(cfg.derived_question_path, "Derived question file")
    _ensure_file_exists(cfg.template_path, "Template file")
    _ensure_file_exists(cfg.model_file_path, "Model file")
    _ensure_file_exists(cfg.llama_binary_path, "LLaMA binary")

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


# -------------------------
# Phase 1 — Dataset Provenance
# -------------------------

def build_dataset_provenance(experiment_inputs: dict) -> tuple[dict, dict]:

    dataset_path = Path(experiment_inputs["inputs"]["dataset_path"])
    derived_path = Path(experiment_inputs["inputs"]["derived_question_path"])

    dataset_sha256 = sha256_file_bytes(dataset_path)
    derived_sha256 = sha256_file_bytes(derived_path)

    with derived_path.open("r", encoding="utf-8") as f:
        derived_question = json.load(f)

    dataset_block = {
        "dataset_path": str(dataset_path),
        "dataset_sha256": dataset_sha256,
        "derived_question_path": str(derived_path),
        "derived_question_sha256": derived_sha256,
    }

    return derived_question, dataset_block


# -------------------------
# Phase 2 — Stimulus Construction
# -------------------------

def build_stimulus_block(
    derived_question: dict,
    experiment_inputs: dict,
    prompts_root: Path,
) -> tuple[str, dict]:

    template_path = Path(experiment_inputs["inputs"]["template_path"])

    context = derived_question["context"]
    question = derived_question["question"]

    cfg = PromptConfig(
        template_path=template_path,
        active_root=prompts_root,
    )

    template_str = load_and_validate_template(cfg)

    template_sha256 = sha256_file_bytes(template_path)

    rendered_prompt = render_prompt(
        template_str=template_str,
        context=context,
        question=question,
    )

    rendered_prompt_sha256 = sha256_bytes(
        rendered_prompt.encode("utf-8")
    )

    stimulus_block = {
        "prompt_layer_version": PROMPT_LAYER_VERSION,
        "template_path": str(template_path),
        "template_sha256": template_sha256,
        "rendered_prompt_sha256": rendered_prompt_sha256,
    }

    return rendered_prompt, stimulus_block


# -------------------------
# Phase 3 — Execution Provenance
# -------------------------

def build_execution_provenance(experiment_inputs: dict) -> dict:

    model_file_path = Path(experiment_inputs["inputs"]["model_file_path"])
    llama_binary_path = Path(experiment_inputs["inputs"]["llama_binary_path"])

    model_sha256 = sha256_file_bytes(model_file_path)
    llama_binary_sha256 = sha256_file_bytes(llama_binary_path)

    execution_block = {
        "model_file_path": str(model_file_path),
        "model_file_sha256": model_sha256,
        "llama_binary_path": str(llama_binary_path),
        "llama_binary_sha256": llama_binary_sha256,
        "sampling_policy": experiment_inputs["inputs"]["sampling_policy"],
        "threads": experiment_inputs["inputs"]["threads"],
        "timeout_seconds": experiment_inputs["inputs"]["timeout_seconds"],
    }

    return execution_block


# -------------------------
# Phase 4 — Orchestration
# -------------------------

def run_experiment(cfg: ExperimentConfig, prompts_root: Path) -> dict:

    experiment_inputs = prepare_experiment_inputs(cfg)

    derived_question, dataset_block = build_dataset_provenance(experiment_inputs)

    rendered_prompt, stimulus_block = build_stimulus_block(
        derived_question,
        experiment_inputs,
        prompts_root,
    )

    runtime_block = build_execution_provenance(
        experiment_inputs
    )

    return {
        "experiment": experiment_inputs,
        "dataset": dataset_block,
        "stimulus": stimulus_block,
        "runtime": runtime_block,
        "output": {
            "derived_question": derived_question,
            "rendered_prompt": rendered_prompt,
            "stdout": None,
            "stderr": None,
            "return_code": None,
        },
    }