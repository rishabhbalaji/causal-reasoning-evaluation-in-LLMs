#!/usr/bin/env python3

import sys
import yaml
import json
from pathlib import Path
import argparse

from experiment.engine import run_experiment
from experiment.schema import ExperimentConfig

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
    item_override: str = None,
) -> ExperimentConfig:

    model_cfg = experiment_yaml["model"]
    data_cfg = experiment_yaml["data"]
    prompt_cfg = experiment_yaml["prompt"]
    logging_cfg = experiment_yaml["logging"]

    runtime_cfg = global_yaml["runtime"]
    sampling_cfg = global_yaml["sampling"]

    if item_override:
        derived_question_path = project_root / data_cfg["derived_question_dir"] / f"{item_override}.json"
    else:
        derived_question_path = project_root / data_cfg.get("derived_question_path", data_cfg.get("derived_question_dir", ""))

    dataset_path_str = data_cfg.get("dataset_path", data_cfg.get("derived_question_path", ""))
    dataset_path = project_root / dataset_path_str

    return ExperimentConfig(
        experiment_name=experiment_yaml["experiment_name"],
        dataset_type=data_cfg["dataset_type"],
        dataset_path=dataset_path,
        derived_question_path=derived_question_path,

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
    parser = argparse.ArgumentParser(description="Run a single experiment.")
    parser.add_argument("config", help="Path to experiment_config.yaml")
    parser.add_argument("--item", help="Optional item ID to run", default=None)
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent

    experiment_config_path = Path(args.config).resolve()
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
        args.item,
    )

    prompts_root = project_root / "prompts" / "active"

    result = run_experiment(
        cfg,
        prompts_root,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
