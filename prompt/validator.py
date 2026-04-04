from pathlib import Path
from typing import Tuple

from .schema import PromptConfig

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ACTIVE_PROMPTS_DIR = PROJECT_ROOT / "prompts" / "active"

CONTEXT_TOKEN = "{{CONTEXT}}"
QUESTION_TOKEN = "{{QUESTION}}"
GIVEN_INFO_TOKEN = "{{GIVEN_INFO}}"


class PromptTemplateError(Exception):
    pass

def _validate_template_path(template_path: Path, active_root: Path) -> None:
    if not template_path.is_file():
        raise PromptTemplateError(f"Template file not found: {template_path}")

    resolved = template_path.resolve()
    resolved_active = active_root.resolve()

    if not resolved.is_relative_to(resolved_active):
        raise PromptTemplateError(
            f"Template must reside under {resolved_active}, but got {resolved}."
        )

def _validate_placeholders(template_str: str) -> None:
    context_count = template_str.count(CONTEXT_TOKEN)
    question_count = template_str.count(QUESTION_TOKEN)
    given_info_count = template_str.count(GIVEN_INFO_TOKEN)

    if question_count != 1:
        raise PromptTemplateError(
            f"{QUESTION_TOKEN} must appear exactly once (found {question_count})."
        )

    if context_count == 0 and given_info_count == 0:
        raise PromptTemplateError("Template must contain either {{CONTEXT}} or {{GIVEN_INFO}}")

    if context_count > 0 and given_info_count > 0:
        raise PromptTemplateError("Template cannot contain both {{CONTEXT}} and {{GIVEN_INFO}}")

    if context_count > 0 and context_count != 1:
        raise PromptTemplateError(
            f"{CONTEXT_TOKEN} must appear exactly once (found {context_count})."
        )

    if given_info_count > 0 and given_info_count != 1:
        raise PromptTemplateError(
            f"{GIVEN_INFO_TOKEN} must appear exactly once (found {given_info_count})."
        )


def load_and_validate_template(cfg: PromptConfig) -> str:
    _validate_template_path(cfg.template_path, cfg.active_root)

    template_bytes = cfg.template_path.read_bytes()
    template_str = template_bytes.decode("utf-8")

    _validate_placeholders(template_str)

    return template_str