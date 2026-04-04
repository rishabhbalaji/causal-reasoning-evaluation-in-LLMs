from .validator import CONTEXT_TOKEN, QUESTION_TOKEN, GIVEN_INFO_TOKEN


def render_prompt(
    template: str,
    context: str = "",
    question: str = "",
    given_info: str = "",
) -> str:

    rendered = template.replace(CONTEXT_TOKEN, context)
    rendered = rendered.replace(GIVEN_INFO_TOKEN, given_info)
    rendered = rendered.replace(QUESTION_TOKEN, question)

    return rendered