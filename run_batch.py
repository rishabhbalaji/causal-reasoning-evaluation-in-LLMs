#!/usr/bin/env python3

import sys
import yaml
import json
from pathlib import Path
from dataclasses import replace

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
) -> ExperimentConfig:

    model_cfg = experiment_yaml["model"]
    data_cfg = experiment_yaml["data"]
    prompt_cfg = experiment_yaml["prompt"]
    logging_cfg = experiment_yaml["logging"]

    runtime_cfg = {**global_yaml["runtime"], **experiment_yaml.get("runtime", {})}
    sampling_cfg = {**global_yaml["sampling"], **experiment_yaml.get("sampling", {})}

    # Use log_output_path from logging_cfg if present, otherwise default
    log_path = project_root / logging_cfg.get("output_dir", "logs/output.log")
    if log_path.is_dir():
        log_path = log_path / "results.jsonl"

    return ExperimentConfig(
        experiment_name=experiment_yaml["experiment_name"],
        dataset_type=data_cfg["dataset_type"],
        dataset_path=project_root / data_cfg["dataset_path"],
        derived_question_path=project_root / data_cfg.get("derived_question_path", data_cfg.get("derived_question_dir", "")),

        template_path=project_root / prompt_cfg["template_path"],

        active_prompt_root=project_root / "prompts" / "active",

        model_file_path=project_root / model_cfg["file"],

        llama_binary_path=project_root / runtime_cfg["llama_cpp_binary"],

        sampling_policy=sampling_cfg,

        threads=runtime_cfg["threads"],
        timeout_seconds=runtime_cfg["timeout_seconds"],

        n_gpu_layers=runtime_cfg.get("n_gpu_layers", 0),

        log_output_path=log_path,
    )

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: run_batch.py <experiment_config.yaml> <derived_dir>")

    project_root = Path(__file__).resolve().parent

    experiment_config_path = Path(sys.argv[1]).resolve()
    derived_dir = Path(sys.argv[2]).resolve()
    global_config_path = project_root / "configs" / "global.yaml"

    if not experiment_config_path.is_file():
        sys.exit(f"Experiment config not found: {experiment_config_path}")

    if not derived_dir.is_dir():
        sys.exit(f"Derived directory not found: {derived_dir}")

    if not global_config_path.is_file():
        sys.exit(f"Global config not found: {global_config_path}")

    experiment_yaml = load_yaml(experiment_config_path)
    global_yaml = load_yaml(global_config_path)

    base_cfg = build_config(
        experiment_yaml,
        global_yaml,
        project_root,
    )

    prompts_root = project_root / "prompts" / "active"

    # Get sorted list of .json files
    json_files = sorted([f for f in derived_dir.glob("*.json") if f.name != "inverted_questions.json" and f.name != "causal_audit.json"])
    total_items = len(json_files)

    if total_items == 0:
        print(f"No .json files found in {derived_dir}")
        return

    succeeded = 0
    failed = 0
    correct = 0

    print(f"Starting batch experiment: {base_cfg.experiment_name}")
    print(f"Found {total_items} items in {derived_dir}")
    print("--------------------------------------------------")

    for i, file_path in enumerate(json_files, 1):
        item_id = file_path.stem
        
        # Override derived_question_path
        cfg = replace(base_cfg, derived_question_path=file_path)
        
        try:
            result = run_experiment(cfg, prompts_root)
            
            score = result["evaluation"]["score"]
            if score is not None:
                em = score["em"] if isinstance(score, dict) else int(score)
                correct += em
            
            succeeded += 1
            em_display = score["em"] if isinstance(score, dict) else score
            print(f"[{i}/{total_items}] {item_id} — em: {em_display}")
            
        except Exception as e:
            failed += 1
            import traceback
            traceback.print_exc()
            print(f"[{i}/{total_items}] {item_id} — FAILED: {e}")

    # Final summary
    print("--------------------------------------------------")
    print("Batch Complete Summary:")
    print(f"Total Attempted: {total_items}")
    print(f"Succeeded:       {succeeded}")
    print(f"Failed:          {failed}")
    
    accuracy = (correct / succeeded) if succeeded > 0 else 0.0
    print(f"Accuracy (EM):   {accuracy:.2%}")
    print("--------------------------------------------------")

if __name__ == "__main__":
    main()
