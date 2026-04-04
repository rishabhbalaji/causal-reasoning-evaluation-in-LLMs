# tests/test_experiment_dataset_boundary.py

import json
from pathlib import Path

import pytest

from experiment.engine import (
    prepare_experiment_inputs,
    build_dataset_provenance,
    ExperimentInputError,
)
from experiment.schema import ExperimentConfig


# ---------- Helpers ----------

def make_valid_config(tmp_path: Path) -> ExperimentConfig:
    dataset_file = tmp_path / "dataset.json"
    dataset_file.write_text(json.dumps({"dummy": True}))

    derived_file = tmp_path / "derived.json"
    derived_payload = {
        "id": "q1",
        "question": "What is 2+2?",
        "context": "Basic arithmetic",
    }
    derived_file.write_text(json.dumps(derived_payload))

    template_file = tmp_path / "template.txt"
    template_file.write_text(
        "Context:\n{{CONTEXT}}\n\nQuestion:\n{{QUESTION}}\n\nAnswer:"
    )

    model_file = tmp_path / "model.gguf"
    model_file.write_text("fake-model")

    llama_binary = tmp_path / "llama"
    llama_binary.write_text("binary")

    return ExperimentConfig(
        experiment_name="test",
        dataset_path=dataset_file,
        derived_question_path=derived_file,
        template_path=template_file,
        model_file_path=model_file,
        llama_binary_path=llama_binary,
        threads=1,
        timeout_seconds=10,
        sampling_policy={"temperature": 0},
        dataset_type="aviation",
    )


# ---------- 1. Missing files ----------

@pytest.mark.parametrize(
    "field",
    [
        "dataset_path",
        "derived_question_path",
        "template_path",
        "model_file_path",
        "llama_binary_path",
    ],
)
def test_missing_files_raise(tmp_path: Path, field: str):
    from dataclasses import replace

    cfg = make_valid_config(tmp_path)

    cfg = replace(cfg, **{field: Path("non_existent_file")})

    with pytest.raises(ExperimentInputError):
        prepare_experiment_inputs(cfg)


# ---------- 2. Corrupt derived JSON ----------

def test_corrupt_derived_json(tmp_path: Path):
    cfg = make_valid_config(tmp_path)

    cfg.derived_question_path.write_text("{ invalid json")

    inputs = prepare_experiment_inputs(cfg)

    with pytest.raises(json.JSONDecodeError):
        build_dataset_provenance(inputs)


# ---------- 3. Missing required keys ----------

@pytest.mark.parametrize("missing_key", ["context", "question"])
def test_missing_required_keys(tmp_path: Path, missing_key: str):
    cfg = make_valid_config(tmp_path)

    data = {
        "id": "q1",
        "context": "text",
        "question": "What?",
    }
    data.pop(missing_key)

    cfg.derived_question_path.write_text(json.dumps(data))

    inputs = prepare_experiment_inputs(cfg)
    derived, _ = build_dataset_provenance(inputs)

    assert missing_key not in derived


# ---------- 4. Hash stability ----------

def test_dataset_hash_stability(tmp_path: Path):
    cfg = make_valid_config(tmp_path)

    inputs = prepare_experiment_inputs(cfg)

    _, block1 = build_dataset_provenance(inputs)
    _, block2 = build_dataset_provenance(inputs)

    assert block1["dataset_sha256"] == block2["dataset_sha256"]
    assert block1["derived_question_sha256"] == block2["derived_question_sha256"]


# ---------- 5. Hash sensitivity ----------

def test_dataset_hash_changes_on_mutation(tmp_path: Path):
    cfg = make_valid_config(tmp_path)

    inputs = prepare_experiment_inputs(cfg)

    _, before = build_dataset_provenance(inputs)

    # mutate derived file
    cfg.derived_question_path.write_text(
        json.dumps(
            {
                "id": "q1",
                "question": "Different question",
                "context": "Changed",
            }
        )
    )

    inputs = prepare_experiment_inputs(cfg)
    _, after = build_dataset_provenance(inputs)

    assert before["derived_question_sha256"] != after["derived_question_sha256"]

# ---------- 6. CounterBench Hash Stability ----------

def make_counterbench_config(tmp_path: Path) -> ExperimentConfig:
    dataset_file = tmp_path / "dataset.json"
    dataset_file.write_text(json.dumps({"dummy": True}))

    derived_file = tmp_path / "derived.json"
    derived_payload = {
        "id": "q1",
        "question": "What is the effect?",
        "given_info": "The switch was flipped.",
    }
    derived_file.write_text(json.dumps(derived_payload))

    template_file = tmp_path / "template.txt"
    template_file.write_text(
        "Given:\n{{GIVEN_INFO}}\n\nQuestion:\n{{QUESTION}}\n\nAnswer:"
    )

    model_file = tmp_path / "model.gguf"
    model_file.write_text("fake-model")

    llama_binary = tmp_path / "llama"
    llama_binary.write_text("binary")

    return ExperimentConfig(
        experiment_name="test-counter",
        dataset_path=dataset_file,
        derived_question_path=derived_file,
        template_path=template_file,
        model_file_path=model_file,
        llama_binary_path=llama_binary,
        threads=1,
        timeout_seconds=10,
        sampling_policy={"temperature": 0},
        dataset_type="counterbench",
    )

def test_counterbench_derived_hash_stability(tmp_path: Path):
    cfg = make_counterbench_config(tmp_path)
    inputs = prepare_experiment_inputs(cfg)

    _, block1 = build_dataset_provenance(inputs)
    _, block2 = build_dataset_provenance(inputs)

    assert block1["dataset_sha256"] == block2["dataset_sha256"]
    assert block1["derived_question_sha256"] == block2["derived_question_sha256"]