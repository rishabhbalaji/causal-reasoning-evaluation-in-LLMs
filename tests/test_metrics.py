import pytest
from experiment.metrics import normalize_text, f1_score
from experiment.adapters.aviation import AviationAdapter
from experiment.adapters.causalbench import CausalBenchAdapter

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

def test_causalbench_evaluate_lowercase_matches():
    """Test that CausalBench evaluation is case-insensitive."""
    adapter = CausalBenchAdapter()
    
    # Test lowercase prediction vs capitalized ground truth
    result1 = adapter.evaluate("yes", "Yes")
    assert result1["em"] == 1, "yes should match Yes"
    
    result2 = adapter.evaluate("no", "No")
    assert result2["em"] == 1, "no should match No"
    
    # Test mixed casing
    result3 = adapter.evaluate("YES", "yes")
    assert result3["em"] == 1, "YES should match yes"
    
    result4 = adapter.evaluate("No", "NO")
    assert result4["em"] == 1, "No should match NO"
    
    # Test mismatches still fail
    result5 = adapter.evaluate("yes", "No")
    assert result5["em"] == 0, "yes should not match No"

def test_causalbench_parse_output_returns_lowercase():
    """Test that CausalBench parse_output returns lowercase for consistency."""
    adapter = CausalBenchAdapter()
    
    # Test uppercase in output
    result1 = adapter.parse_output("Answer: YES")
    assert result1 == "yes", "parse_output should return lowercase"
    
    # Test mixed case
    result2 = adapter.parse_output("Answer: No")
    assert result2 == "no", "parse_output should return lowercase"
    
    # Test lowercase in output
    result3 = adapter.parse_output("Answer: yes")
    assert result3 == "yes", "parse_output should return lowercase"
