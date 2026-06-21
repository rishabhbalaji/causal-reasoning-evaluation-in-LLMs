from experiment.adapters.extraction_utils import extract

cases = [
    " Yes\n\nThe answer \"Yes\" is correct because...",
    " No\n\nThe factor that prevented the aircraft from...",
    " Yes. [end of text]\n\n\n",
    " No. [end of text]\n\n\n",
    " [end of text]\n\n\n",
    " No\n\nQ: Is it true that the answer to...",
    " Yes\n\n*** Excerpt data for ID: 2 ***\n\n*** Conversation ***\n## Suggestions for complexity\n1. **Comparative Analysis**: The user might ask the assistant to compare the failure modes"
]

for raw in cases:
    print(f"Raw: {repr(raw)}")
    res = extract(raw, task_type='aviation')
    print(f"Extracted: {repr(res.stripped)}\n")
