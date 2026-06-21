#!/usr/bin/env python3
"""
Batch experiment runner for causal assurance evaluation.

This script orchestrates systematic evaluation across multiple datasets, models,
and prompt variants, maintaining checkpoint state and providing real-time
exact-match accuracy feedback for interactive monitoring.

Usage:
    python scripts/run_all_batches.py

Output:
    - JSONL evaluation logs per experiment: logs/runs/{dataset}_{model}_{variant}_v1.jsonl
    - Terminal display showing EM score after each evaluation
    - Summary table upon completion
"""

import sys
import json
import logging
import yaml
from pathlib import Path
from dataclasses import replace
from typing import Dict, List, Tuple, Optional
import glob

# Ensure we can import experiment
sys.path.append(str(Path(__file__).resolve().parent.parent))

from experiment.engine import run_experiment
from experiment.schema import ExperimentConfig

# Configure logging for academic rigor
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


def load_yaml(path: Path) -> Dict:
    """
    Load YAML configuration file with error handling.
    
    Args:
        path: Path to YAML file.
        
    Returns:
        Parsed YAML dictionary.
        
    Raises:
        FileNotFoundError: If path does not exist.
        yaml.YAMLError: If YAML parsing fails.
    """
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def extract_em_score(log_path: Path) -> Optional[float]:
    """
    Extract exact-match score from the most recent log entry.
    
    Args:
        log_path: Path to JSONL log file.
        
    Returns:
        EM score as float (0.0 or 1.0) or None if unavailable.
    """
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f if l.strip()]
        
        if not lines:
            return None
        
        last_entry = json.loads(lines[-1])
        score_data = last_entry.get("evaluation", {}).get("score")
        
        if isinstance(score_data, dict):
            em = score_data.get("em")
        else:
            em = score_data
        
        return float(em) if em is not None else None
    except (json.JSONDecodeError, KeyError, ValueError, TypeError):
        return None


def build_base_config(
    experiment_yaml: Dict,
    global_yaml: Dict,
    project_root: Path,
) -> ExperimentConfig:
    """
    Construct base experiment configuration from YAML specifications.
    
    Merges experiment-specific and global configuration, resolving relative
    paths against the project root.
    
    Args:
        experiment_yaml: Experiment-specific YAML configuration.
        global_yaml: Global runtime and sampling configuration.
        project_root: Root directory of the project.
        
    Returns:
        Fully resolved ExperimentConfig object.
    """
    model_cfg = experiment_yaml["model"]
    data_cfg = experiment_yaml["data"]
    runtime_cfg = {**global_yaml["runtime"], **experiment_yaml.get("runtime", {})}
    sampling_cfg = {**global_yaml["sampling"], **experiment_yaml.get("sampling", {})}

    return ExperimentConfig(
        experiment_name=experiment_yaml["experiment_name"],
        dataset_type=data_cfg["dataset_type"],
        dataset_path=project_root / data_cfg.get("dataset_path", data_cfg.get("derived_question_path", "")),
        derived_question_path=project_root / data_cfg.get("derived_question_path", ""),
        template_path=project_root / "prompts" / "active" / "dummy.txt", 
        active_prompt_root=project_root / "prompts" / "active",
        model_file_path=project_root / model_cfg["file"],
        llama_binary_path=project_root / runtime_cfg["llama_cpp_binary"],
        sampling_policy=sampling_cfg,
        threads=runtime_cfg["threads"],
        timeout_seconds=runtime_cfg["timeout_seconds"],
        n_gpu_layers=runtime_cfg.get("n_gpu_layers", 0),
        log_output_path=project_root / "logs" / "dummy.log",
    )



def resolve_derived_directory(derived_path_raw: str, project_root: Path) -> Optional[Path]:
    """
    Resolve derived question directory with fallback patterns.
    
    Args:
        derived_path_raw: Raw path from configuration (possibly relative).
        project_root: Project root for relative path resolution.
        
    Returns:
        Resolved absolute directory path, or None if unresolvable.
    """
    derived_dir = Path(derived_path_raw)
    if not derived_dir.is_absolute():
        derived_dir = project_root / derived_dir
    
    # If path points to a single file, use its parent directory
    if derived_dir.is_file():
        derived_dir = derived_dir.parent
    
    return derived_dir if derived_dir.is_dir() else None


def run_batch_experiment(
    dataset: str,
    model: str,
    variant: str,
    run_idx: int,
    total_runs: int,
    base_cfg: ExperimentConfig,
    json_files: List[Path],
    out_log_path: Path,
    n_items: int,
    prompts_root: Path,
) -> Tuple[int, str]:
    """
    Execute a single batch experiment with checkpoint resumption.
    
    Processes items sequentially, extracting and displaying EM scores in
    real-time. Supports resume from incomplete batches.
    
    Args:
        dataset: Dataset name.
        model: Model identifier.
        variant: Prompt variant name.
        run_idx: Current run index (for progress display).
        total_runs: Total number of runs scheduled.
        base_cfg: Base experiment configuration.
        json_files: List of input JSON file paths.
        out_log_path: Output JSONL log file path.
        n_items: Maximum items to process.
        prompts_root: Root directory for prompt templates.
        
    Returns:
        Tuple of (items_completed, status_string).
    """
    completed_items = 0
    
    # Checkpoint recovery: check existing log
    if out_log_path.exists():
        with open(out_log_path, "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f if l.strip()]
        completed_items = len(lines)
        
        if completed_items >= n_items:
            logger.info(
                f"[{run_idx}/{total_runs}] Skipped {dataset} × {model} × {variant} "
                f"(checkpoint: {n_items}/{n_items} items)"
            )
            return n_items, "skipped"
        else:
            logger.info(
                f"[{run_idx}/{total_runs}] Resuming {dataset} × {model} × {variant} "
                f"from checkpoint: {completed_items}/{n_items} items"
            )
    else:
        logger.info(
            f"[{run_idx}/{total_runs}] Initializing {dataset} × {model} × {variant}"
        )
        out_log_path.parent.mkdir(parents=True, exist_ok=True)
    
    status = "done"
    try:
        for i, file_path in enumerate(json_files[completed_items:], start=completed_items):
            actual_variant = f"binary_{variant}" if dataset == "aviation_causal_v3" else variant
            cfg = replace(
                base_cfg,
                derived_question_path=file_path,
                prompt_variant=actual_variant,
                log_output_path=out_log_path
            )
            run_experiment(cfg, prompts_root)
            
            # Extract and display EM score
            em_score = extract_em_score(out_log_path)
            em_display = f"{em_score:.1%}" if em_score is not None else "N/A"
            
            logger.info(
                f"  [{i+1:3d}/{len(json_files):3d}] EM={em_display} | "
                f"{dataset} × {model} × {variant}"
            )
            
    except Exception as e:
        logger.error(
            f"[{run_idx}/{total_runs}] Exception in {dataset} × {model} × {variant}: {e}",
            exc_info=True
        )
        status = "error"
    
    return len(json_files), status


def main():
    """
    Orchestrate systematic batch evaluation across experimental grid.
    
    Iterates over cartesian product of datasets × models × variants,
    executing experiments with checkpointing and real-time EM reporting.
    """
    project_root = Path(__file__).resolve().parent.parent
    global_config_path = project_root / "configs" / "global.yaml"
    global_yaml = load_yaml(global_config_path)

    # Experimental factors (cartesian product)
    MODELS: List[str] = [
        "llama32_3b_q4km",
        "phi4_q4ks",
        "qwen25_14b_q4km"
    ]
    DATASETS: List[str] = ["aviation", "copa", "causalbench", "counterbench", "aviation_causal_v3"]
    VARIANTS: List[str] = [
        "minimal_assumption", 
        "baseline", 
        "counterfactual_swap",
        "temporal_reversal"
    ]
    N_ITEMS: int = 100

    total_runs = len(MODELS) * len(DATASETS) * len(VARIANTS)
    run_idx = 0
    results_table: List[Tuple[str, str, str, int, str]] = []
    prompts_root = project_root / "prompts" / "active"

    logger.info(f"Starting batch evaluation: {total_runs} experiment(s) scheduled")

    for dataset in DATASETS:
        for model in MODELS:
            for variant in VARIANTS:
                run_idx += 1
                
                # Configuration discovery
                if dataset == "aviation_causal_v3":
                    config_patterns = [
                        f"configs/experiments/{dataset}_binary_{variant}_{model}.yaml"
                    ]
                else:
                    config_patterns = [
                        f"configs/experiments/{dataset}_{model}_v*.yaml",
                        f"configs/experiments/{dataset}_{model}.yaml"
                    ]
                config_file = None
                for pattern in config_patterns:
                    matches = glob.glob(str(project_root / pattern))
                    if matches:
                        config_file = matches[0]
                        break
                
                if not config_file:
                    logger.error(
                        f"[{run_idx}/{total_runs}] Configuration not found for "
                        f"{dataset} × {model}"
                    )
                    results_table.append((dataset, model, variant, 0, "error (no config)"))
                    continue

                experiment_yaml = load_yaml(Path(config_file))
                base_cfg = build_base_config(experiment_yaml, global_yaml, project_root)
                
                # Derived question directory resolution
                derived_path_raw = experiment_yaml["data"].get("derived_question_path", "")
                if not derived_path_raw:
                    derived_path_raw = experiment_yaml["data"].get("derived_question_dir", "")

                derived_dir = resolve_derived_directory(derived_path_raw, project_root)
                if not derived_dir:
                    logger.error(
                        f"[{run_idx}/{total_runs}] Derived directory not found for "
                        f"{dataset} × {model}"
                    )
                    results_table.append(
                        (dataset, model, variant, 0, "error (slice dir missing)")
                    )
                    continue

                # Input files enumeration
                json_files = sorted(list(derived_dir.glob("*.json")))[:N_ITEMS]
                if len(json_files) == 0:
                    logger.error(
                        f"[{run_idx}/{total_runs}] No input files in {derived_dir}"
                    )
                    results_table.append(
                        (dataset, model, variant, 0, "error (empty slice dir)")
                    )
                    continue

                actual_items = len(json_files)
                if dataset == "aviation_causal_v3":
                    out_log_name = f"{dataset}_binary_{variant}_{model}.jsonl"
                else:
                    out_log_name = f"{dataset}_{model}_{variant}_v1.jsonl"
                out_log_path = project_root / "logs" / "runs" / out_log_name
                
                # Execute batch
                n_completed, status = run_batch_experiment(
                    dataset=dataset,
                    model=model,
                    variant=variant,
                    run_idx=run_idx,
                    total_runs=total_runs,
                    base_cfg=base_cfg,
                    json_files=json_files,
                    out_log_path=out_log_path,
                    n_items=N_ITEMS,
                    prompts_root=prompts_root,
                )
                
                results_table.append((dataset, model, variant, actual_items, status))

    # Summary statistics
    logger.info("\n" + "=" * 80)
    logger.info("Batch Evaluation Summary")
    logger.info("=" * 80)
    
    print("\n| dataset | model | variant | n_items | status |")
    print("|---------|-------|---------|---------|--------|")
    for row in results_table:
        print(f"| {row[0]:<7} | {row[1]:<5} | {row[2]:<7} | {row[3]:>7} | {row[4]:<6} |")
    
    logger.info("Batch evaluation complete.")

if __name__ == "__main__":
    main()