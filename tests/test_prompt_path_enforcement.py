import pytest
from pathlib import Path

from prompt.schema import PromptConfig
from prompt.validator import load_and_validate_template, PromptTemplateError


def _write_template(path: Path) -> None:
    path.write_text(
        "Context:\n{{CONTEXT}}\n\nQuestion:\n{{QUESTION}}\n\nAnswer:\n",
        encoding="utf-8",
    )


def test_template_outside_active_rejected(tmp_path: Path) -> None:
    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    legacy_dir = tmp_path/"prompts"/ "legacy"
    legacy_dir.mkdir(parents=True)

    template_path = legacy_dir / "legacy.txt"
    _write_template(template_path)

    cfg = PromptConfig(template_path=template_path, active_root=active_dir)

    with pytest.raises(PromptTemplateError):
        load_and_validate_template(cfg)


def test_template_inside_active_allowed(tmp_path: Path) -> None:
    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    template_path = active_dir / "active.txt"
    _write_template(template_path)

    cfg = PromptConfig(template_path=template_path, active_root=active_dir)

    template_str = load_and_validate_template(cfg)

    assert "{{CONTEXT}}" in template_str