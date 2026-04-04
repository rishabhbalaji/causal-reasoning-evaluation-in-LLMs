import pytest
from pathlib import Path
from prompt.validator import (
    load_and_validate_template,
    PromptTemplateError,
    CONTEXT_TOKEN,
    QUESTION_TOKEN,
    GIVEN_INFO_TOKEN
)
from prompt.schema import PromptConfig

def _write_template(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def test_valid_template_passes(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "valid.txt"
    content = f"{CONTEXT_TOKEN}\n{QUESTION_TOKEN}"
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    result = load_and_validate_template(cfg)
    assert result == content
    assert CONTEXT_TOKEN in result
    assert QUESTION_TOKEN in result

def test_missing_context_token_fails(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "invalid.txt"
    content = f"Just the {QUESTION_TOKEN} here."
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    with pytest.raises(PromptTemplateError, match="must contain either {{CONTEXT}} or {{GIVEN_INFO}}"):
        load_and_validate_template(cfg)

def test_duplicate_question_token_fails(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "invalid.txt"
    content = f"{CONTEXT_TOKEN}\n{QUESTION_TOKEN}\n{QUESTION_TOKEN}"
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    with pytest.raises(PromptTemplateError, match=f"\\{QUESTION_TOKEN} must appear exactly once"):
        load_and_validate_template(cfg)

def test_given_info_template_passes(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "valid_given.txt"
    content = f"{GIVEN_INFO_TOKEN}\n{QUESTION_TOKEN}"
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    result = load_and_validate_template(cfg)
    assert result == content
    assert GIVEN_INFO_TOKEN in result
    assert QUESTION_TOKEN in result

def test_both_context_and_given_info_fails(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "invalid_both.txt"
    content = f"{CONTEXT_TOKEN}\n{GIVEN_INFO_TOKEN}\n{QUESTION_TOKEN}"
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    with pytest.raises(PromptTemplateError, match="Template cannot contain both {{CONTEXT}} and {{GIVEN_INFO}}"):
        load_and_validate_template(cfg)

def test_given_info_without_question_fails(tmp_path):
    active_dir = tmp_path / "prompts" / "active"
    template_path = active_dir / "invalid_no_q.txt"
    content = f"{GIVEN_INFO_TOKEN}\nJust info, no question."
    _write_template(template_path, content)

    cfg = PromptConfig(
        template_path=template_path,
        active_root=active_dir
    )

    with pytest.raises(PromptTemplateError, match=f"\\{QUESTION_TOKEN} must appear exactly once"):
        load_and_validate_template(cfg)
