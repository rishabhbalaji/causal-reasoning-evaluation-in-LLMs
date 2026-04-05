from .validator import CONTEXT_TOKEN, QUESTION_TOKEN, GIVEN_INFO_TOKEN


def render_prompt(
    template: str,
    context: str = "",
    question: str = "",
    given_info: str = "",
    **kwargs,
) -> str:
    rendered = template

    # Standard tokens
    rendered = rendered.replace(CONTEXT_TOKEN, context)
    rendered = rendered.replace(GIVEN_INFO_TOKEN, given_info)
    rendered = rendered.replace(QUESTION_TOKEN, question)

    # Handle lowercase/jinja2-style placeholders for the standard fields if they exist
    # (Optional: the user's template used {{ context }} and {{ question }})
    standard_map = {
        "context": context,
        "question": question,
        "given_info": given_info,
    }

    # Add any extra keyword arguments
    all_kwargs = {**standard_map, **kwargs}

    for k, v in all_kwargs.items():
        # Support both {{key}} and {{ key }}
        rendered = rendered.replace(f"{{{{{k}}}}}", str(v))
        rendered = rendered.replace(f"{{{{ {k} }}}}", str(v))

    return rendered