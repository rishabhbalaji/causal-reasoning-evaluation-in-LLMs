# tests/test_experiment_dataset_boundary.py

import json
from pathlib import Path

import pytest

from run_experiment import (
    build_provenance_boundary,
    ExperimentDatasetBoundaryError,
)


# ---------- Helpers ----------

def minimal_valid_configs(tmp_path: Path):
    """
    Create a minimal but valid set of configs and return:
    (global_config_path, experiment_config_path, derived_questions_path).
    """
    root = tmp_path

    # global config (YAML)
    global_cfg = root / "global.yaml"
    global_cfg.write_text(
        "\n".join(
            [
                "data_root: ./data",
                "derived_questions_root: ./derived",
            ]
        )
    )

    # derived questions file (JSONL: one JSON object per line)
    derived_dir = root / "derived"
    derived_dir.mkdir()
    derived_file = derived_dir / "questions.jsonl"
    derived_payload = [
        {"id": "q1", "question": "What is 2+2?"},
        {"id": "q2", "question": "What is the capital of France?"},
    ]
    derived_file.write_text("\n".join(json.dumps(row) for row in derived_payload))

    # experiment config (JSON)
    exp_cfg = root / "experiment.json"
    exp_cfg_content = {
        "model": {"name": "dummy-model"},
        "data": {"source": "dummy"},
        "prompt": {"template": "Answer the question"},
        "logging": {"level": "INFO"},
        "derived_questions_path": str(derived_file),
    }
    exp_cfg.write_text(json.dumps(exp_cfg_content))

    return global_cfg, exp_cfg, derived_file


# ---------- 1. Missing Global Config ----------

def test_missing_global_config(tmp_path: Path):
    global_cfg, exp_cfg, _ = minimal_valid_configs(tmp_path)

    # delete global.yaml
    global_cfg.unlink()

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(exp_cfg),
        )


# ---------- 2. Missing Experiment Config ----------

def test_missing_experiment_config(tmp_path: Path):
    global_cfg, exp_cfg, _ = minimal_valid_configs(tmp_path)

    missing_exp_cfg = exp_cfg.with_name("does_not_exist.json")
    assert not missing_exp_cfg.exists()

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(missing_exp_cfg),
        )


# ---------- 3. Missing Required Top-Level Keys (parametrized) ----------

@pytest.mark.parametrize("missing_key", ["model", "data", "prompt", "logging"])
def test_missing_required_experiment_key(tmp_path: Path, missing_key: str):
    global_cfg, exp_cfg, _ = minimal_valid_configs(tmp_path)

    exp_data = json.loads(exp_cfg.read_text())
    exp_data.pop(missing_key, None)
    exp_cfg.write_text(json.dumps(exp_data))

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(exp_cfg),
        )


# ---------- 4. Missing Derived Question File ----------

def test_missing_derived_question_file(tmp_path: Path):
    global_cfg, exp_cfg, derived = minimal_valid_configs(tmp_path)

    derived.unlink()

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(exp_cfg),
        )


# ---------- 5. Corrupt JSON in Derived Question ----------

def test_corrupt_derived_question_json(tmp_path: Path):
    global_cfg, exp_cfg, derived = minimal_valid_configs(tmp_path)

    # invalid JSON
    derived.write_text("{ this is: not valid json }")

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(exp_cfg),
        )


# ---------- 6. Missing Required JSON Keys (id, question) ----------

@pytest.mark.parametrize("missing_key", ["id", "question"])
def test_missing_required_derived_question_key(tmp_path: Path, missing_key: str):
    global_cfg, exp_cfg, derived = minimal_valid_configs(tmp_path)

    rows = [
        {"id": "q1", "question": "What is 2+2?"},
    ]
    for row in rows:
        row.pop(missing_key, None)

    derived.write_text("\n".join(json.dumps(row) for row in rows))

    with pytest.raises(ExperimentDatasetBoundaryError):
        build_provenance_boundary(
            global_config_path=str(global_cfg),
            experiment_config_path=str(exp_cfg),
        )


# ---------- 7. Hash Stability ----------

def test_boundary_hash_stability(tmp_path: Path):
    global_cfg, exp_cfg, _ = minimal_valid_configs(tmp_path)

    boundary_1 = build_provenance_boundary(
        global_config_path=str(global_cfg),
        experiment_config_path=str(exp_cfg),
    )
    boundary_2 = build_provenance_boundary(
        global_config_path=str(global_cfg),
        experiment_config_path=str(exp_cfg),
    )

    # Assuming boundary object has a .hash attribute (str or bytes)
    assert boundary_1.hash == boundary_2.hash


# ---------- 8. Hash Sensitivity ----------

def test_boundary_hash_sensitivity_to_file_mutation(tmp_path: Path):
    global_cfg, exp_cfg, derived = minimal_valid_configs(tmp_path)

    boundary_before = build_provenance_boundary(
        global_config_path=str(global_cfg),
        experiment_config_path=str(exp_cfg),
    )
    hash_before = boundary_before.hash

    # mutate derived questions file
    rows = [
        {"id": "q1", "question": "What is 2+2?"},
        {"id": "q2", "question": "What is the capital of France?"},
        {"id": "q3", "question": "New extra question that should change the hash"},
    ]
    derived.write_text("\n".join(json.dumps(row) for row in rows))

    boundary_after = build_provenance_boundary(
        global_config_path=str(global_cfg),
        experiment_config_path=str(exp_cfg),
    )
    hash_after = boundary_after.hash

    assert hash_before != hash_after
