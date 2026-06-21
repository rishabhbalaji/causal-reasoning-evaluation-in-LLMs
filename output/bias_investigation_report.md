# Bias Investigation Report

## Analysis of Extraction Failures and Model Behaviors

The raw output logs show a consistent pattern where models output reasoning strings even when instructed to answer only "Yes" or "No". 

### 1. Phi-4 Extraction Issue
Phi-4 frequently outputs:
`' [end of text]\n\n\n'` 
This indicates it is predicting an empty string before immediately emitting the End of Sequence (EOS) token. This happens especially on prompts like `counterfactual_swap` and `minimal_assumption` which are grammatically or logically complex. For `temporal_reversal`, when it does output a word, it outputs `Yes.` or `Yes\n\n[reasoning]`.

### 2. Qwen2.5 Extraction Issue
Qwen2.5 outputs:
`' Yes\n\nThe answer "Yes" is correct because...'`
`' No\n\nThe factor that prevented...'`
It outputs the target word, but immediately breaks the "one word only" rule to provide a multi-paragraph chain-of-thought. The old extractor grabbed the entire string instead of just the leading "Yes" or "No".

## Analysis of Prompt Bias

### 1. Llama-3.2-3B "No" Bias (Counterfactual Swap & Minimal Assumption)
**Prompt Structure:** 
`Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly. Answer ONLY with exactly one word: Yes or No.`

**Analysis:** 
The instruction "if the sequence of events had unfolded differently" introduces a conditional hypothetical. The 3B model lacks the reasoning capacity to hold the hypothetical in memory while answering the original objective question. The cognitive load causes it to default to a conservative "No" rejection of the premise. The complex framing overwhelms the instruction to answer the original question.

### 2. Qwen2.5-14B "Yes" Bias (Baseline)
**Prompt Structure:**
`Question: Is it true that the answer to 'X' is 'Y'?`
`Answer ONLY with exactly one word: Yes or No.`

**Analysis:**
Qwen is performing pure lexical matching. If 'Y' appears in the context, it outputs "Yes". Because the baseline dataset is heavily weighted with correct 'Y's, it correctly answers "Yes". When we ran the Trick Test, we inverted 'Y', the lexical match failed, and it flipped completely to answering "No". The "bias" is actually an artifact of its text-matching heuristic combined with the distribution of the dataset, rather than a linguistic preference.

### Suggested Prompt Modifications
1. **Simplify the Framing:** Instead of `Is it true that the answer to 'X' is 'Y'?`, use direct confirmation:
   `Question: {question_text}`
   `Proposed Answer: {proposed_answer}`
   `Is the proposed answer correct based on the context? Answer Yes or No.`
2. **Remove Mid-Prompt Reasoning Directives:** Do not tell the model to "consider" hypotheticals right before asking for a binary output. If Chain-of-Thought is required, ask it to output `<reasoning>` tags before `<answer>`.
