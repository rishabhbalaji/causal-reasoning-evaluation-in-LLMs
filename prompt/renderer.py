from .validator import CONTEXT_TOKEN, QUESTION_TOKEN


def render_prompt(
    template: str,
    context: str,
    question: str,
) -> str:
    """
    Deterministic placeholder substitution.
    No stripping, no normalization.
    """

    rendered = template.replace(CONTEXT_TOKEN, context)
    rendered = rendered.replace(QUESTION_TOKEN, question)

    return rendered