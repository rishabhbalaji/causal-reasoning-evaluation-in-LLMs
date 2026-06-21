import json
import shlex
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from .schema import ExperimentConfig
from .version import ORCHESTRATOR_VERSION, OUTPUT_EXTRACTION_VERSION

from prompt.schema import PromptConfig
from prompt.validator import load_and_validate_template
from prompt.renderer import render_prompt
from prompt.version import PROMPT_LAYER_VERSION
from experiment.adapters import get_adapter
from experiment.adapters.extraction_utils import extract

from extraction.hashing import sha256_bytes, sha256_file_bytes

from uuid import uuid4

class ExperimentInputError(Exception):
    pass


class LlamaExecutionError(Exception):
    pass


# -----------------------------
# Utilities
# -----------------------------


def _ensure_file_exists(path: Path, label: str) -> None:
    if not path.is_file():
        raise ExperimentInputError(f"{label} not found: {path}")


# -----------------------------
# Phase 0 — Input Boundary
# -----------------------------


def prepare_experiment_inputs(cfg: ExperimentConfig, prompts_root: Path) -> dict:
    _ensure_file_exists(cfg.dataset_path, "Dataset file")
    _ensure_file_exists(cfg.derived_question_path, "Derived question file")
    
    template_path = prompts_root / f"{cfg.dataset_type}_{cfg.prompt_variant}.txt"
    _ensure_file_exists(template_path, "Template file")
    
    _ensure_file_exists(cfg.model_file_path, "Model file")
    _ensure_file_exists(cfg.llama_binary_path, "LLaMA binary")

    timestamp_utc = datetime.now(timezone.utc).isoformat()

    return {
        "orchestrator_version": ORCHESTRATOR_VERSION,
        "output_extraction_version": OUTPUT_EXTRACTION_VERSION,
        "experiment_name": cfg.experiment_name,
        "timestamp_utc": timestamp_utc,
        "inputs": {
            "dataset_path": str(cfg.dataset_path.resolve()),
            "derived_question_path": str(cfg.derived_question_path.resolve()),
            "template_path": str(template_path.resolve()),
            "model_file_path": str(cfg.model_file_path.resolve()),
            "llama_binary_path": str(cfg.llama_binary_path.resolve()),
            "threads": cfg.threads,
            "timeout_seconds": cfg.timeout_seconds,
            "sampling_policy": cfg.sampling_policy,
            "n_gpu_layers": cfg.n_gpu_layers,
        },
    }


# -----------------------------
# Phase 1 — Dataset Provenance
# -----------------------------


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


# -----------------------------
# Phase 2 — Stimulus Construction
# -----------------------------


def build_stimulus_block(
    derived_question: dict,
    dataset_type: str,
    experiment_inputs: dict,
    prompts_root: Path,
) -> tuple[str, dict]:
    template_path = Path(experiment_inputs["inputs"]["template_path"])

    cfg = PromptConfig(
        template_path=template_path,
        active_root=prompts_root,
    )

    template_str = load_and_validate_template(cfg)
    template_sha256 = sha256_file_bytes(template_path)

    question = derived_question["question"]
    if dataset_type == "counterbench":
        given_info = derived_question["given_info"]
        rendered_prompt = render_prompt(
            template_str,
            question=question,
            given_info=given_info,
        )
    elif dataset_type == "copa":
        context = derived_question["context"]
        choice_1 = derived_question["choice_1"]
        choice_2 = derived_question["choice_2"]
        rendered_prompt = render_prompt(
            template_str,
            context=context,
            question=question,
            choice_1=choice_1,
            choice_2=choice_2,
        )
    else:
        context = derived_question["context"]
        rendered_prompt = render_prompt(
            template_str,
            context=context,
            question=question,
        )

    rendered_prompt_sha256 = sha256_bytes(rendered_prompt.encode("utf-8"))

    stimulus_block = {
        "prompt_layer_version": PROMPT_LAYER_VERSION,
        "template_path": str(template_path),
        "template_sha256": template_sha256,
        "rendered_prompt_sha256": rendered_prompt_sha256,
    }

    return rendered_prompt, stimulus_block


# -----------------------------
# Phase 3 — Model Execution
# -----------------------------

def build_execution_provenance(
    rendered_prompt: str,
    experiment_inputs: dict,
) -> tuple[dict, dict]:
    model_file_path = Path(experiment_inputs["inputs"]["model_file_path"])
    llama_binary_path = Path(experiment_inputs["inputs"]["llama_binary_path"])

    sampling = experiment_inputs["inputs"]["sampling_policy"]
    threads = experiment_inputs["inputs"]["threads"]
    timeout_seconds = experiment_inputs["inputs"]["timeout_seconds"]

    model_sha256 = sha256_file_bytes(model_file_path)
    llama_binary_sha256 = sha256_file_bytes(llama_binary_path)

    cmd = (
        f'{llama_binary_path} '
        f'-m "{model_file_path}" '
        f'-ngl {experiment_inputs["inputs"]["n_gpu_layers"]} '
        f'-c {sampling["ctx_size"]} '
        f'-n {sampling["max_tokens"]} '
        f'--temp {sampling["temperature"]} '
        f'--top-k {sampling["top_k"]} '
        f'--top-p {sampling["top_p"]} '
        f'--repeat-penalty {sampling["repeat_penalty"]} '
        f'--seed {sampling["seed"]} '
        f'-t {threads} '
        f'--simple-io '
        f'--no-conversation '
        f'--prompt {json.dumps(rendered_prompt)}'
    )

    start_time = time.monotonic()

    try:
        proc = subprocess.run(
            shlex.split(cmd),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            timeout=timeout_seconds,
        )
    except subprocess.TimeoutExpired as e:
        raise LlamaExecutionError(
            f"llama.cpp execution timed out after {timeout_seconds}s"
        ) from e

    duration = time.monotonic() - start_time

    stdout_text = proc.stdout
    stderr_text = proc.stderr
    stdout_sha256 = sha256_bytes(stdout_text.encode("utf-8"))

    runtime_block = {
        "model_file_path": str(model_file_path),
        "model_file_sha256": model_sha256,
        "llama_binary_path": str(llama_binary_path),
        "llama_binary_sha256": llama_binary_sha256,
        "command": cmd,
        "duration_seconds": round(duration, 4),
        "return_code": proc.returncode,
    }

    if proc.returncode != 0:
        raise LlamaExecutionError(
            f"llama.cpp returned non-zero exit code {proc.returncode}"
        )

    output_block = {
        "stdout": stdout_text,
        "stdout_sha256": stdout_sha256,
        "stderr": stderr_text,
    }

    return runtime_block, output_block

# -----------------------------
# Phase 4 — Evaluation
# -----------------------------


def evaluate_output(
    dataset_type: str,
    derived_question: dict,
    stdout_text: str,
) -> dict:
    adapter = get_adapter(dataset_type)
    input_data = adapter.build_input(derived_question)

    extraction_result = extract(stdout_text, task_type=dataset_type)
    prediction = adapter.parse_output(extraction_result.stripped)

    # Use "label" for COPA, "ground_truth" for others
    gt_key = "label" if dataset_type == "copa" else "ground_truth"
    score = adapter.evaluate(prediction, input_data.get(gt_key))

    return {
        "prediction": prediction,
        "score": score,
        "task_type": dataset_type,
        "extraction": {
            "raw_stdout": extraction_result.raw_stdout,
            "stripped": extraction_result.stripped,
            "status": extraction_result.status,
        },
    }


# -----------------------------
# Phase 5 — Assembly
# -----------------------------


def run_experiment(
    cfg: ExperimentConfig,
    prompts_root: Path,
) -> dict:
    experiment_inputs = prepare_experiment_inputs(cfg, prompts_root)

    derived_question, dataset_block = build_dataset_provenance(experiment_inputs)

    rendered_prompt, stimulus_block = build_stimulus_block(
        derived_question,
        cfg.dataset_type,
        experiment_inputs,
        prompts_root,
    )

    runtime_block, output_block = build_execution_provenance(
        rendered_prompt,
        experiment_inputs,
    )

    stdout_text = output_block["stdout"]
    if stdout_text.startswith(rendered_prompt):
        stdout_text = stdout_text[len(rendered_prompt):]

    evaluation_block = evaluate_output(
        cfg.dataset_type,
        derived_question,
        stdout_text,
    )

    result = {
        "run_id": str(uuid4()),
        "model": cfg.model_file_path.stem,
        "dataset": cfg.dataset_type,
        "version": "v1",
        "prompt_variant": cfg.prompt_variant,
        "experiment": experiment_inputs,
        "dataset_block": dataset_block,
        "stimulus": stimulus_block,
        "runtime": runtime_block,
        "output": {
            "derived_question": derived_question,
            "rendered_prompt": rendered_prompt,
            **output_block,
        },
        "evaluation": evaluation_block,
    }

    cfg.log_output_path.parent.mkdir(parents=True, exist_ok=True)
    with cfg.log_output_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(result) + "\n")

    return result