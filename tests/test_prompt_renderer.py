from prompt.renderer import render_prompt
from prompt.validator import PromptTemplateError, load_and_validate_template
from pathlib import Path
from prompt.schema import PromptConfig
import pytest

def test_renderer_substitutes_exactly() -> None:
    template = (
        "Intro.\n\n"
        "Context:\n{{CONTEXT}}\n\n"
        "Question:\n{{QUESTION}}\n\n"
        "Answer:\n"
    )

    context = "Line1\nLine2\n"
    question = "Why?"

    rendered = render_prompt(template, context, question)

    expected = (
        "Intro.\n\n"
        "Context:\nLine1\nLine2\n\n\n"
        "Question:\nWhy?\n\n"
        "Answer:\n"
    )

    assert rendered == expected

def test_renderer_does_not_strip_whitespace() -> None:
    template = "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n"

    context = "  padded context  "
    question = "  padded question  "

    rendered = render_prompt(template, context, question)

    assert "  padded context  " in rendered
    assert "  padded question  " in rendered

def test_renderer_leaves_unmatched_tokens() -> None:
    template = "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n{{UNUSED}}"

    context = "Some context"
    question = "Some question"

    rendered = render_prompt(template, context, question)

    assert "{{UNUSED}}" in rendered

def test_renderer_is_pure_and_idempotent():
    template = "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n"
    context = "A"
    question = "B"

    rendered1 = render_prompt(template, context, question)
    rendered2 = render_prompt(template, context, question)

    assert rendered1 == rendered2
    assert rendered1 != template
    assert rendered1 != context
    assert rendered1 != question

def test_renderer_handles_empty_strings():
    template = "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n"
    context = ""
    question = ""

    rendered = render_prompt(template, context, question)

    expected = "Context:\n\nQuestion:\n\nAnswer:\n"

    assert rendered == expected

def test_template_outside_root_rejected(tmp_path: Path):
    outside_template = tmp_path / "random.txt"
    outside_template.write_text(
        "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n",
        encoding="utf-8"
    )

    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    cfg = PromptConfig(
        template_path=outside_template,
        active_root=active_dir
    )

    with pytest.raises(PromptTemplateError):
        load_and_validate_template(cfg)

def test_template_inside_root_accepted(tmp_path: Path):
    active_dir = tmp_path / "prompts" / "active"
    active_dir.mkdir(parents=True)

    inside_template = active_dir / "inside.txt"
    inside_template.write_text(
        "Context:\n{{CONTEXT}}\nQuestion:\n{{QUESTION}}\nAnswer:\n",
        encoding="utf-8"
    )

    cfg = PromptConfig(
        template_path=inside_template,
        active_root=active_dir
    )

    template_str = load_and_validate_template(cfg)

    assert "{{CONTEXT}}" in template_str
    assert "{{QUESTION}}" in template_str

def test_renderer_substitutes_given_info():
    template = "Given info:\n{{GIVEN_INFO}}\nQuestion:\n{{QUESTION}}"
    given_info = "Some fact."
    question = "Why?"

    rendered = render_prompt(template, given_info=given_info, question=question)

    assert "Some fact." in rendered
    assert "Why?" in rendered
    assert "{{GIVEN_INFO}}" not in rendered
    assert "{{QUESTION}}" not in rendered
