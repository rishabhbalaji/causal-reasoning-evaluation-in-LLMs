import pytest

from pathlib import Path

from prompt.schema import PromptConfig
from prompt.validator import load_and_validate_template, PromptTemplateError


def _write_template(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def test_valid_template_passes(tmp_path: Path) -> None:
    active_dir = tmp_path / "prompt" / "active"
    active_dir.mkdir(parents=True)

    template_path = active_dir / "valid.txt"

    content = (
        "Instruction.\n\n"
        "Context:\n{{CONTEXT}}\n\n"
        "Question:\n{{QUESTION}}\n\n"
        "Answer:\n"
    )

    _write_template(template_path, content)

    cfg = PromptConfig(template_path=template_path, active_root=active_dir)

    template_str = load_and_validate_template(cfg)

    assert "{{CONTEXT}}" in template_str
    assert "{{QUESTION}}" in template_str


def test_missing_context_token_fails(tmp_path: Path) -> None:
    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    template_path = active_dir / "missing_context.txt"

    content = (
        "Instruction.\n\n"
        "Question:\n{{QUESTION}}\n\n"
        "Answer:\n"
    )

    _write_template(template_path, content)

    cfg = PromptConfig(
    template_path=template_path,
    active_root=active_dir,
)

    with pytest.raises(PromptTemplateError):
        load_and_validate_template(cfg)


def test_duplicate_question_token_fails(tmp_path: Path) -> None:
    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    template_path = active_dir / "duplicate_question.txt"

    content = (
        "Instruction.\n\n"
        "Context:\n{{CONTEXT}}\n\n"
        "Question:\n{{QUESTION}}\n"
        "Repeat:\n{{QUESTION}}\n\n"
        "Answer:\n"
    )

    _write_template(template_path, content)

    cfg = PromptConfig(
    template_path=template_path,
    active_root=active_dir,
)

    with pytest.raises(PromptTemplateError):
        load_and_validate_template(cfg)