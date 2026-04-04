#!/usr/bin/env python3

import sys
import yaml
import json
from pathlib import Path

from experiment.engine import run_experiment
from experiment.schema import ExperimentConfig
from experiment.adapters.aviation import AviationAdapter

adapter = AviationAdapter()  # later switch via config
input_data = adapter.build_input(derived_question)
prediction = adapter.parse_output(stdout_text)
score = adapter.evaluate(prediction, input_data["ground_truth"])

def load_yaml(path: Path) -> dict:
    try:
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except Exception as e:
        sys.exit(f"Failed to load YAML file: {path}\n{e}")

    if not isinstance(data, dict):
        sys.exit(f"YAML file is not a dictionary: {path}")

    return data


def build_config(
    experiment_yaml: dict,
    global_yaml: dict,
    project_root: Path,
) -> ExperimentConfig:

    model_cfg = experiment_yaml["model"]
    data_cfg = experiment_yaml["data"]
    prompt_cfg = experiment_yaml["prompt"]
    logging_cfg = experiment_yaml["logging"]

    runtime_cfg = global_yaml["runtime"]
    sampling_cfg = global_yaml["sampling"]

    return ExperimentConfig(
        experiment_name=experiment_yaml["experiment_name"],
        dataset_type=data_cfg["dataset_type"],
        dataset_path=project_root / data_cfg["derived_question_path"],
        derived_question_path=project_root / data_cfg["derived_question_path"],

        template_path=project_root / prompt_cfg["template_path"],

        active_prompt_root=project_root / "prompts" / "active",

        model_file_path=project_root / model_cfg["file"],

        llama_binary_path=project_root / runtime_cfg["llama_cpp_binary"],

        sampling_policy=sampling_cfg,

        threads=runtime_cfg["threads"],
        timeout_seconds=runtime_cfg["timeout_seconds"],

        n_gpu_layers=runtime_cfg.get("n_gpu_layers", 0),

        log_output_path=project_root / logging_cfg["output_dir"],
    )

def main():

    if len(sys.argv) != 2:
        sys.exit("Usage: run_experiment.py <experiment_config.yaml>")

    project_root = Path(__file__).resolve().parent

    experiment_config_path = Path(sys.argv[1]).resolve()
    global_config_path = project_root / "configs" / "global.yaml"

    if not experiment_config_path.is_file():
        sys.exit(f"Experiment config not found: {experiment_config_path}")

    if not global_config_path.is_file():
        sys.exit(f"Global config not found: {global_config_path}")

    experiment_yaml = load_yaml(experiment_config_path)
    global_yaml = load_yaml(global_config_path)

    cfg = build_config(
        experiment_yaml,
        global_yaml,
        project_root,
    )

    prompts_root = project_root / "prompts" / "active"

    result = run_experiment(
        cfg,
        prompts_root,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()