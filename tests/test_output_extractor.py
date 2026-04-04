import pytest
from output.extractor import extract

def test_raw_stdout_is_preserved():
    raw = "<|start_header_id|>assistant<|end_header_id|>\nHello<|eot_id|>[end of text]"
    result = extract(raw)
    assert result.raw_stdout == raw

def test_eot_id_stripped():
    raw = "Answer<|eot_id|>"
    result = extract(raw)
    assert result.stripped == "Answer"
    assert "<|eot_id|>" not in result.stripped

def test_end_of_text_stripped():
    raw = "Answer[end of text]"
    result = extract(raw)
    assert result.stripped == "Answer"
    assert "[end of text]" not in result.stripped

def test_header_block_stripped():
    raw = "<|start_header_id|>assistant<|end_header_id|>Answer"
    result = extract(raw)
    assert result.stripped == "Answer"
    assert "assistant" not in result.stripped

def test_only_strip_called_no_internal_whitespace_removed():
    raw = "  Line 1\n\nLine 2  "
    result = extract(raw)
    assert result.stripped == "Line 1\n\nLine 2"

def test_status_ok_when_content_remains():
    raw = "Relevant content"
    result = extract(raw)
    assert result.status == "ok"

def test_status_empty_when_only_artefacts():
    raw = "<|start_header_id|>system<|end_header_id|> <|eot_id|> [end of text] "
    result = extract(raw)
    assert result.stripped == ""
    assert result.status == "empty"

def test_multiple_artefacts_in_one_input():
    raw = "<|start_header_id|>user<|end_header_id|>Question<|eot_id|>Answer[end of text]"
    result = extract(raw)
    assert result.stripped == "QuestionAnswer"

def test_ambiguous_status_never_set_by_extractor():
    raw = "Something that might be ambiguous"
    result = extract(raw)
    assert result.status != "ambiguous"

def test_empty_string_input():
    raw = ""
    result = extract(raw)
    assert result.stripped == ""
    assert result.status == "empty"
