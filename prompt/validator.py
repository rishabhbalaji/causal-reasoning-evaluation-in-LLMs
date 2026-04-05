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
    # Relax validation for templates that might use different placeholders (like COPA)
    # or ensure that at least some known tokens are present.
    # For now, we'll check if it's a "standard" template or a "special" one.
    
    context_count = template_str.upper().count(CONTEXT_TOKEN)
    question_count = template_str.upper().count(QUESTION_TOKEN)
    given_info_count = template_str.upper().count(GIVEN_INFO_TOKEN)

    # If it has none of the standard tokens, it might be a custom template (like COPA)
    # We'll allow it if it has some double-curly-brace placeholders
    import re
    if not (context_count or question_count or given_info_count):
        if re.search(r"\{\{.*?\}\}", template_str):
            return
        raise PromptTemplateError("Template must contain at least one {{PLACEHOLDER}}")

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