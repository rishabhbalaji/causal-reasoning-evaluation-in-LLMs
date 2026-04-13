import pytest
from unittest.mock import patch
from pathlib import Path
from experiment.engine import evaluate_output, prepare_experiment_inputs
from experiment.schema import ExperimentConfig
from experiment.version import OUTPUT_EXTRACTION_VERSION
from output.schema import ExtractionResult

# Minimal aviation derived_question for tests 1-4
AVIATION_DQ = {
    "question": "Which factor contributed to the incident?",
    "context": "An aircraft experienced a dual engine flameout.",
    "answers": [{"text": "Pilot error"}]
}

def test_extraction_raw_stdout_is_original():
    stdout_text = "Answer: Pilot error[end of text]"
    result = evaluate_output("aviation", AVIATION_DQ, stdout_text)
    assert result["extraction"]["raw_stdout"] == stdout_text

def test_extraction_stripped_has_artefacts_removed():
    stdout_text = "Answer: Pilot error<|eot_id|>"
    result = evaluate_output("aviation", AVIATION_DQ, stdout_text)
    assert "<|eot_id|>" not in result["extraction"]["stripped"]
    assert result["extraction"]["stripped"] == "Answer: Pilot error"

def test_adapter_receives_stripped_not_raw():
    # Mock extract to return a fake ExtractionResult where stripped is "Answer: A"
    # and raw_stdout is something the adapter might misinterpret if not stripped.
    # We want to prove the adapter sees "Answer: A".
    fake_result = ExtractionResult(
        raw_stdout="<|eot_id|>Answer: A",
        stripped="Answer: A",
        status="ok"
    )
    
    with patch("experiment.engine.extract", return_value=fake_result):
        result = evaluate_output("aviation", AVIATION_DQ, "<|eot_id|>Answer: A")
        # AviationAdapter.parse_output("Answer: A") should return "A"
        assert result["prediction"] == "A"

def test_extraction_status_present_in_result():
    stdout_text = "Answer"
    result = evaluate_output("aviation", AVIATION_DQ, stdout_text)
    assert result["extraction"]["status"] in ["ok", "empty"]

def test_output_extraction_version_in_experiment_inputs(tmp_path):
    # Create dummy files for Path fields
    d_path = tmp_path / "dataset.csv"
    dq_path = tmp_path / "dq.json"
    t_path = tmp_path / "prompts" / "aviation_baseline.txt"
    m_path = tmp_path / "model.gguf"
    l_path = tmp_path / "llama"
    prompts_root = tmp_path / "prompts"
    
    # Create all necessary files and directories
    d_path.write_text("dummy")
    dq_path.write_text("dummy")
    prompts_root.mkdir(exist_ok=True)
    t_path.write_text("dummy")
    m_path.write_text("dummy")
    l_path.write_text("dummy")

    cfg = ExperimentConfig(
        experiment_name="test_exp",
        dataset_path=d_path,
        derived_question_path=dq_path,
        template_path=t_path,
        model_file_path=m_path,
        llama_binary_path=l_path,
        sampling_policy={"temp": 0.0},
        threads=1,
        timeout_seconds=10,
        dataset_type="aviation",
        active_prompt_root=prompts_root
    )
    
    inputs = prepare_experiment_inputs(cfg, prompts_root)
    assert "output_extraction_version" in inputs
    assert inputs["output_extraction_version"] == OUTPUT_EXTRACTION_VERSION
