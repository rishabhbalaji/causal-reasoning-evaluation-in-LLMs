from pathlib import Path
from typing import Tuple

from .schema import PromptConfig

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ACTIVE_PROMPTS_DIR = PROJECT_ROOT / "prompts" / "active"

CONTEXT_TOKEN = "{{CONTEXT}}"
QUESTION_TOKEN = "{{QUESTION}}"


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

    if context_count != 1:
        raise PromptTemplateError(
            f"{CONTEXT_TOKEN} must appear exactly once (found {context_count})."
        )

    if question_count != 1:
        raise PromptTemplateError(
            f"{QUESTION_TOKEN} must appear exactly once (found {question_count})."
        )


def load_and_validate_template(cfg: PromptConfig) -> str:
    _validate_template_path(cfg.template_path, cfg.active_root)

    template_bytes = cfg.template_path.read_bytes()
    template_str = template_bytes.decode("utf-8")

    _validate_placeholders(template_str)

    return template_str