from .validator import CONTEXT_TOKEN, QUESTION_TOKEN, GIVEN_INFO_TOKEN


def render_prompt(
    template: str,
    context: str = "",
    question: str = "",
    given_info: str = "",
    choice_1: str = "",
    choice_2: str = "",
) -> str:

    rendered = template.replace(CONTEXT_TOKEN, context)
    rendered = rendered.replace(GIVEN_INFO_TOKEN, given_info)
    rendered = rendered.replace(QUESTION_TOKEN, question)
    rendered = rendered.replace("{{ choice_1 }}", choice_1)
    rendered = rendered.replace("{{ choice_2 }}", choice_2)

    return rendered