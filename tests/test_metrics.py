import pytest
from experiment.metrics import normalize_text, f1_score
from experiment.adapters.aviation import AviationAdapter

def test_normalize_text_lowercases():
    assert normalize_text("Hello World") == "hello world"

def test_normalize_text_strips_punctuation():
    assert normalize_text("Substantial damage.") == "substantial damage"

def test_normalize_text_collapses_spaces():
    assert normalize_text("foo  bar") == "foo bar"

def test_normalize_text_none_returns_empty():
    assert normalize_text(None) == ""

def test_f1_exact_match():
    assert f1_score("the cat sat", "the cat sat") == 1.0

def test_f1_partial_match():
    # p = 2/2 = 1.0
    # r = 2/3 = 0.666...
    # f1 = 2 * 1 * (2/3) / (1 + 2/3) = (4/3) / (5/3) = 4/5 = 0.8
    assert f1_score("the cat", "the cat sat") == pytest.approx(0.8)

def test_f1_no_match():
    assert f1_score("dog", "cat") == 0.0

def test_f1_none_prediction():
    assert f1_score(None, "cat") == 0.0

def test_f1_none_ground_truth():
    assert f1_score("cat", None) == 0.0

def test_aviation_evaluate_returns_dict():
    adapter = AviationAdapter()
    prediction = "Substantial damage"
    ground_truth = "substantial damage to the airplane"
    result = adapter.evaluate(prediction, ground_truth)
    
    assert isinstance(result, dict)
    assert "em" in result
    assert "f1" in result
    assert result["em"] == 0
    assert result["f1"] > 0.5
