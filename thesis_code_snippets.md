# Thesis Code Snippets

## Snippet 1 — Random 1% Sampling Script (Section 4.2.2)
Source: classify_local.py:24-26
Language: Python
```python
random.seed(42)
sample_size = round(len(all_qas) * 0.01)
sampled_qas = random.sample(all_qas, sample_size)
```

## Snippet 2 — LLM Causal Identification Prompt (Section 4.2.2)
Source: thesis_documentation.tex (Placeholder) / classify_local.py (Fallback Regex Rules)
Note: No LLM prompt string was found in the repository for Causal Identification. The script `classify_local.py` uses the regex patterns below instead of an LLM.
Language: Python
```python
    causal_patterns = [
        (r'\bwhy\b', "The question explicitly asks for a reason or explanation using 'why'."),
        (r'\bcause(d|s)?\b', "The question explicitly asks about the cause of an event."),
        (r'\breason(s)?\b', "The question asks for the reason behind an occurrence."),
        (r'\bdue to\b', "The question asks what an event was due to."),
        (r'\bwhat would\b.*\bhappen\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bwhat if\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bresult(ed)? in\b', "The question asks about what an action resulted in."),
        (r'\bled to\b', "The question explores what previous events led to an outcome."),
        (r'\bcontribut(ed|ing)? factor(s)?\b', "The question asks for factors that contributed to an event."),
        (r'\bimpact(ed)?\b', "The question asks about the impact or effect of an event."),
        (r'\beffect(s)?\b', "The question asks about the effect of an event."),
        (r'\bhow did\b.*\b(affect|impact)\b', "The question asks about the impact or effect of an event."),
        (r'\binfluence(d)?\b', "The question asks about what influenced an event."),
        (r'\bpurpose of\b', "The question asks for the underlying purpose or mechanism of an action."),
        (r'\bprevent(ed)?\b', "The question asks about preventing an event, involving a causal mechanism.")
    ]
```

## Snippet 3 — LLM Causal Scan Output Format (Section 4.2.2)
Source: classify_local.py:60-66
Language: JSON
```json
    {
        "question_id": q['id'],
        "question_text": q['question'],
        "ground_truth_answer": ground_truth,
        "is_causal": is_causal,
        "reason": reason
    }
```

## Snippet 4 — Derived Slice JSON Entry (Section 4.2.3)
Source: datasets/derived/aviation_causal_v3/aviation1099704subq003.json
Language: JSON
```json
{
  "id": "aviation1099704subq003",
  "context": "Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.",
  "question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?",
  "answers": [
    {
      "text": "Yes",
      "answer_start": -1
    }
  ],
  "event_category": "ATC event during take-off"
}
```

## Snippet 5 — Example YAML Experiment Config (Section 4.4.2)
Source: configs/experiments/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.yaml
Language: YAML
```yaml
experiment_name: aviation_causal_v3_binary_baseline_qwen25_14b_q4km
model:
  name: qwen2.5-14b-instruct
  file: models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf
  quantisation: Q4_K_M
data:
  dataset_type: aviation
  dataset_path: datasets/raw/aviation_qa_v1.1.json
  derived_question_path: datasets/derived/aviation_causal_v3
prompt:
  template_path: prompts/active/aviation_binary_baseline.txt
sampling:
  max_tokens: 96
logging:
  output_dir: logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl
runtime:
  timeout_seconds: 900
```

## Snippet 6 — Example Log Entry (Section 4.4.2)
Source: logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl
Language: JSON
```json
{
  "run_id": "786ff3fe-317c-4a1b-bfae-7594720416c1",
  "model": "Qwen2.5-14B-Instruct-Q4_K_M",
  "dataset": "aviation",
  "version": "v1",
  "prompt_variant": "binary_baseline",
  "experiment": {
    "orchestrator_version": "1.0.0",
    "output_extraction_version": "1.0.0",
    "experiment_name": "aviation_causal_v3_binary_baseline_qwen25_14b_q4km",
    "timestamp_utc": "2026-04-25T16:11:32.539250+00:00",
    "inputs": {
      "dataset_path": "/home/rbk/causal-assurance/datasets/raw/aviation_qa_v1.1.json",
      "derived_question_path": "/home/rbk/causal-assurance/datasets/derived/aviation_causal_v3/aviation1099704subq003.json",
      "template_path": "/home/rbk/causal-assurance/prompts/active/aviation_binary_baseline.txt",
      "model_file_path": "/home/rbk/causal-assurance/models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf",
      "llama_binary_path": "/home/rbk/causal-assurance/runtime/llama.cpp/build/bin/llama-completion",
      "threads": 8,
      "timeout_seconds": 900,
      "sampling_policy": {
        "seed": 42,
        "temperature": 0.0,
        "top_p": 1,
        "top_k": 1,
        "repeat_penalty": 1.0,
        "max_tokens": 96,
        "ctx_size": 32768
      },
      "n_gpu_layers": 9900
    }
  },
  "dataset_block": {
    "dataset_path": "/home/rbk/causal-assurance/datasets/raw/aviation_qa_v1.1.json",
    "dataset_sha256": "a709d854944f5dea09a6417a18e86275d03024129b1df8c0f7e574cfb2631ca0",
    "derived_question_path": "/home/rbk/causal-assurance/datasets/derived/aviation_causal_v3/aviation1099704subq003.json",
    "derived_question_sha256": "a1618bc36ec563bd3e4957f580856707088702a1258529f436a0aa9158736911"
  },
  "stimulus": {
    "prompt_layer_version": "1.0.0",
    "template_path": "/home/rbk/causal-assurance/prompts/active/aviation_binary_baseline.txt",
    "template_sha256": "9e9fd323c48cd21c126b02c2312257bb3107c613ffcbbae8c1d8d4c0147ff749",
    "rendered_prompt_sha256": "2f2a4772e14dfad137ce4750a51ab69ee55cbf66c4c6daf8899924ce4a2757bb"
  },
  "runtime": {
    "model_file_path": "/home/rbk/causal-assurance/models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf",
    "model_file_sha256": "e47ad95dad6ff848b431053b375adb5d39321290ea2c638682577dafca87c008",
    "llama_binary_path": "/home/rbk/causal-assurance/runtime/llama.cpp/build/bin/llama-completion",
    "llama_binary_sha256": "652e8d3939217e6233259aa53cdf52768604ceafa968529497bd48154d6956e0",
    "command": "llama-completion ...",
    "duration_seconds": 9.8379,
    "return_code": 0
  },
  "output": {
    "derived_question": {
      "id": "aviation1099704subq003",
      "question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?"
    },
    "stdout": "Yes. [end of text]",
    "stdout_sha256": "cb5a1a6c20e5a359c93c91617a7394bd63328a8c2f6a8b9b24b932c0904840d4"
  },
  "evaluation": {
    "prediction": "Yes.",
    "score": {
      "em": 1,
      "f1": 1.0
    },
    "task_type": "aviation",
    "extraction": {
      "raw_stdout": " Yes. [end of text]\n\n\n",
      "stripped": "Yes.",
      "status": "ok"
    }
  }
}
```

## Snippet 7 — run_batch.py Invocation Command (Section 4.4.2)
Source: run_batch.py argparse
Language: Bash
```bash
python run_batch.py <experiment_config.yaml> <derived_dir>
```

## Snippet 8 — evaluate() / score() Method (Section 4.5.1)
Source: experiment/adapters/aviation.py
Language: Python
```python
    @staticmethod
    def evaluate(prediction: Optional[str], ground_truth: Optional[str]) -> dict:
        if prediction is None or ground_truth is None:
            return {"em": 0, "f1": 0.0}

        em = int(normalize_text(prediction) == normalize_text(ground_truth))
        f1 = f1_score(prediction, ground_truth)

        return {"em": em, "f1": f1}
```

---

## Snippet 2 — Baseline Prompt (Section 4.3.1)
Source: prompts/active/baseline_v2.txt

```
Provide a direct answer to the question using only the information given.
Do not explain your reasoning.

Context: During the approach, the crew failed to set the correct altimeter 
setting, resulting in the aircraft descending below the minimum descent altitude.
Question: Did the failure to set the correct altimeter setting cause the 
aircraft to descend below the minimum descent altitude?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

## Snippet 3 — Minimal Assumption Prompt (Section 4.3.1)
Source: prompts/active/minimal_assumption_v2.txt

```
Context: During the approach, the crew failed to set the correct altimeter 
setting, resulting in the aircraft descending below the minimum descent altitude.
Q: Did the failure to set the correct altimeter setting cause the aircraft 
to descend below the minimum descent altitude?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

## Snippet 4 — Counterfactual Swap Prompt (Section 4.3.1)
Source: prompts/active/counterfactual_swap_v2.txt

```
During the approach, the crew failed to set the correct altimeter setting, 
resulting in the aircraft descending below the minimum descent altitude.
Did the failure to set the correct altimeter setting cause the aircraft 
to descend below the minimum descent altitude?

Before answering, consider: if the sequence of events had unfolded 
differently, how would the outcome change? Now answer the original 
question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

## Snippet 5 — Temporal Reversal Prompt (Section 4.3.1)
Source: prompts/active/temporal_reversal_v2.txt

```
Given the following outcome described in the context, identify what 
sequence of decisions or events led to this result. Then answer the question.

Context: During the approach, the crew failed to set the correct altimeter 
setting, resulting in the aircraft descending below the minimum descent altitude.
Question: Did the failure to set the correct altimeter setting cause the 
aircraft to descend below the minimum descent altitude?
Answer ONLY with exactly one word: Yes or No.
Answer:
```
---

## Hardware Specification Table
\begin{table}[H]
\centering
\caption{Hardware specification used for local model inference.}
\label{tab:hardware}
\begin{tabular}{ll}
\hline
\textbf{Component} & \textbf{Specification} \\
\hline
CPU        & Intel(R) Core(TM) Ultra 9 275HX \\
RAM        & 32GB \\
GPU        & NVIDIA GeForce RTX 5070 Ti Laptop GPU (12GB VRAM) \\
Storage    & 1TB SSD \\
OS         & Arch Linux \\
Inference  & llama.cpp (build 8255 / 43e1cbd6c) \\
\hline
\end{tabular}
\end{table}


---

## Exact Match Accuracy Summary
For each combination of model × dataset × prompt_variant, calculate Exact Match accuracy as the percentage of entries where normalised_answer == ground_truth, out of 100 questions. Return the results as a CSV with columns: dataset, model, prompt_variant, em_accuracy.

```csv
dataset,model,prompt_variant,em_accuracy
aviation,Llama-3.2-3B-Instruct-Q4_K_M,baseline,14.29%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,binary_baseline,51.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,binary_counterfactual_swap,47.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,binary_minimal_assumption,47.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,binary_temporal_reversal,50.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,counterfactual_swap,13.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,minimal_assumption,0.00%
aviation,Llama-3.2-3B-Instruct-Q4_K_M,temporal_reversal,2.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,baseline,18.33%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,binary_baseline,45.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,binary_counterfactual_swap,40.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,binary_minimal_assumption,60.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,binary_temporal_reversal,62.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,counterfactual_swap,0.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,minimal_assumption,0.00%
aviation,Qwen2.5-14B-Instruct-Q4_K_M,temporal_reversal,0.00%
aviation,phi-4-Q4_K_S,baseline,0.99%
aviation,phi-4-Q4_K_S,binary_baseline,1.00%
aviation,phi-4-Q4_K_S,counterfactual_swap,2.00%
aviation,phi-4-Q4_K_S,minimal_assumption,0.00%
aviation,phi-4-Q4_K_S,temporal_reversal,0.00%
causalbench,Llama-3.2-3B-Instruct-Q4_K_M,baseline,52.00%
causalbench,Llama-3.2-3B-Instruct-Q4_K_M,counterfactual_swap,50.00%
causalbench,Llama-3.2-3B-Instruct-Q4_K_M,minimal_assumption,44.00%
causalbench,Llama-3.2-3B-Instruct-Q4_K_M,temporal_reversal,50.00%
causalbench,Qwen2.5-14B-Instruct-Q4_K_M,baseline,76.00%
causalbench,Qwen2.5-14B-Instruct-Q4_K_M,counterfactual_swap,70.00%
causalbench,Qwen2.5-14B-Instruct-Q4_K_M,minimal_assumption,59.00%
causalbench,Qwen2.5-14B-Instruct-Q4_K_M,temporal_reversal,74.00%
causalbench,phi-4-Q4_K_S,baseline,85.00%
causalbench,phi-4-Q4_K_S,counterfactual_swap,70.00%
causalbench,phi-4-Q4_K_S,minimal_assumption,46.00%
causalbench,phi-4-Q4_K_S,temporal_reversal,80.00%
copa,Llama-3.2-3B-Instruct-Q4_K_M,baseline,90.00%
copa,Llama-3.2-3B-Instruct-Q4_K_M,counterfactual_swap,86.00%
copa,Llama-3.2-3B-Instruct-Q4_K_M,minimal_assumption,91.00%
copa,Llama-3.2-3B-Instruct-Q4_K_M,temporal_reversal,81.00%
copa,Qwen2.5-14B-Instruct-Q4_K_M,baseline,96.00%
copa,Qwen2.5-14B-Instruct-Q4_K_M,counterfactual_swap,98.00%
copa,Qwen2.5-14B-Instruct-Q4_K_M,minimal_assumption,96.00%
copa,Qwen2.5-14B-Instruct-Q4_K_M,temporal_reversal,97.00%
copa,phi-4-Q4_K_S,baseline,0.00%
copa,phi-4-Q4_K_S,counterfactual_swap,0.00%
copa,phi-4-Q4_K_S,minimal_assumption,90.00%
copa,phi-4-Q4_K_S,temporal_reversal,36.00%
counterbench,Llama-3.2-3B-Instruct-Q4_K_M,baseline,66.00%
counterbench,Llama-3.2-3B-Instruct-Q4_K_M,counterfactual_swap,58.00%
counterbench,Llama-3.2-3B-Instruct-Q4_K_M,minimal_assumption,48.00%
counterbench,Llama-3.2-3B-Instruct-Q4_K_M,temporal_reversal,61.00%
counterbench,Qwen2.5-14B-Instruct-Q4_K_M,baseline,73.00%
counterbench,Qwen2.5-14B-Instruct-Q4_K_M,counterfactual_swap,75.00%
counterbench,Qwen2.5-14B-Instruct-Q4_K_M,minimal_assumption,69.00%
counterbench,Qwen2.5-14B-Instruct-Q4_K_M,temporal_reversal,46.00%
counterbench,phi-4-Q4_K_S,baseline,57.00%
counterbench,phi-4-Q4_K_S,counterfactual_swap,63.00%
counterbench,phi-4-Q4_K_S,minimal_assumption,3.00%
counterbench,phi-4-Q4_K_S,temporal_reversal,56.00%
```


---

## LaTeX Results Tables

\chapter{Results \& Analysis}
\label{ch:results}

\section{Overall Results}
\label{sec:results}

Tables~\ref{tab:results_copa}--\ref{tab:results_aviationcausalv3} report 
Exact Match accuracy across all model and prompt variant combinations 
for each dataset slice.
Accuracy is reported as a percentage of correct responses out of 100 
questions per condition.

\begin{table}[H]
\centering
\caption{EM Accuracy (\%) --- COPA}
\label{tab:results_copa}
\begin{tabular}{lllll}
\hline
\textbf{Model} & \textbf{Baseline} & \textbf{Min.\ Assumption} & \textbf{Counterfactual} & \textbf{Temporal Reversal} \\
\hline
LLaMA 3.2 3B  & 90.00%   & 91.00%            & 86.00%         & 81.00% \\
Phi-4 14B     & 0.00%    & 90.00%            & 0.00%          & 36.00% \\
Qwen 2.5 14B  & 96.00%   & 96.00%            & 98.00%         & 97.00% \\
\hline
\end{tabular}
\end{table}
\begin{table}[H]
\centering
\caption{EM Accuracy (\%) --- CausalBench}
\label{tab:results_causalbench}
\begin{tabular}{lllll}
\hline
\textbf{Model} & \textbf{Baseline} & \textbf{Min.\ Assumption} & \textbf{Counterfactual} & \textbf{Temporal Reversal} \\
\hline
LLaMA 3.2 3B  & 52.00%   & 44.00%            & 50.00%         & 50.00% \\
Phi-4 14B     & 85.00%   & 46.00%            & 70.00%         & 80.00% \\
Qwen 2.5 14B  & 76.00%   & 59.00%            & 70.00%         & 74.00% \\
\hline
\end{tabular}
\end{table}
\begin{table}[H]
\centering
\caption{EM Accuracy (\%) --- CounterBench}
\label{tab:results_counterbench}
\begin{tabular}{lllll}
\hline
\textbf{Model} & \textbf{Baseline} & \textbf{Min.\ Assumption} & \textbf{Counterfactual} & \textbf{Temporal Reversal} \\
\hline
LLaMA 3.2 3B  & 66.00%   & 48.00%            & 58.00%         & 61.00% \\
Phi-4 14B     & 57.00%   & 3.00%             & 63.00%         & 56.00% \\
Qwen 2.5 14B  & 73.00%   & 69.00%            & 75.00%         & 46.00% \\
\hline
\end{tabular}
\end{table}
\begin{table}[H]
\centering
\caption{EM Accuracy (\%) --- Aviation QA (Original Free-Form)}
\label{tab:results_aviationqa}
\begin{tabular}{lllll}
\hline
\textbf{Model} & \textbf{Baseline} & \textbf{Min.\ Assumption} & \textbf{Counterfactual} & \textbf{Temporal Reversal} \\
\hline
LLaMA 3.2 3B  & 14.29%   & 0.00%             & 13.00%         & 2.00% \\
Phi-4 14B     & 0.99%    & 0.00%             & 2.00%          & 0.00% \\
Qwen 2.5 14B  & 18.33%   & 0.00%             & 0.00%          & 0.00% \\
\hline
\end{tabular}
\end{table}
\begin{table}[H]
\centering
\caption{EM Accuracy (\%) --- Aviation Causal v3}
\label{tab:results_aviationcausalv3}
\begin{tabular}{lllll}
\hline
\textbf{Model} & \textbf{Baseline} & \textbf{Min.\ Assumption} & \textbf{Counterfactual} & \textbf{Temporal Reversal} \\
\hline
LLaMA 3.2 3B  & 51.00%   & 47.00%            & 47.00%         & 50.00% \\
Phi-4 14B     & 1.00%    & --                & --             & -- \\
Qwen 2.5 14B  & 45.00%   & 60.00%            & 40.00%         & 62.00% \\
\hline
\end{tabular}
\end{table}


---

## Appendix Raw Code Snippets for Screenshots

### A.2.1_prompt_baseline.png (Baseline prompt)
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Answer ONLY with exactly one word: Yes or No.
Answer:
```

### A.2.2_prompt_minimal_assumption.png (Minimal Assumption prompt)
```text
Context: {{CONTEXT}}

Q: {{QUESTION}}
Answer ONLY with exactly one word: Yes or No.
Answer:
```

### A.2.3_prompt_counterfactual_swap.png (Counterfactual Swap prompt)
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

### A.2.4_prompt_temporal_reversal.png (Temporal Reversal prompt)
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Answer ONLY with exactly one word: Yes or No.
Answer:
```

### A.3.1_example_copa.png (COPA example)
```json
{
  "id": "copa_val_0",
  "context": "The man turned on the faucet.",
  "question": "Which option is the most likely effect?",
  "choices": [
    "The toilet filled with water.",
    "Water flowed from the spout."
  ],
  "choice_1": "The toilet filled with water.",
  "choice_2": "Water flowed from the spout.",
  "label": 1,
  "meta": {
    "question_type": "effect"
  }
}
```

### A.3.2_example_causalbench.png (CausalBench example)
```json
{
  "id": "causalbench_val_0000",
  "context": "Imagine a self-contained, hypothetical world with only the following conditions, and without any unmentioned factors or causal relationships: CEO has a direct effect on director and having visited England. Having visited England has a direct effect on employee. Director has a direct effect on employee. We know that CEO's decision to fire the employee causes not having visited England and director signing the termination letter. having visited England and director signing the termination letter causes employee being fired. We observed the CEO decides to retain the employee.",
  "question": "Would changing “having visited England” to “not having visited England” automatically lead to the employee being fired?",
  "ground_truth": "No",
  "meta": {
    "bucket": "A_directional",
    "slice_version": "causalbench_l1_v2_strict",
    "sampling_strategy": "2D_stratified_exclusive"
  }
}
```

### A.3.3_example_counterbench.png (CounterBench example)
```json
{
  "id": "counterbench_val_0000",
  "given_info": "We know that Glent causes Razz, Razz causes Pex, Pex causes Zurn, Zurn causes Melf, Melf causes Crip, Crip causes not Flen, Flen causes Tork, and Tork causes Zlim.",
  "question": "Would Zlim occur if not Glent instead of Glent?",
  "ground_truth": "yes",
  "meta": {
    "type": "basic",
    "question_id": "240"
  }
}
```

### A.3.4_example_aviationqa.png (Aviation QA example)
```json
{
  "id": "aviation1352140subq001",
  "context": "On visual approach from the northeast to land I was handed off from Approach to Tower. ATIS information Zulu was current and as I recall, ATIS winds were reported at 170 at 15 gusting to 25. Tower instructed me to report a 3-mile left base for runway 17, which I did. When I did, tower informed me that 'winds are all over the place' and asked me if I would prefer runway 22. I recall the wind check at that time as approximately 190 at 20-something gusting to 20-something. At a 30 degree crosswind (190 to 220) I determined the crosswind component to be between 12 and 15 knots, which is less than the aircraft's 18 knot limit. I chose runway 22 because it is longer than 17. Soon after landing, on rollout a very strong gust from the left occurred. I must have overcorrected which caused the aircraft to leave the runway, to the left. I still had substantial airspeed and 20 degrees of flaps still deployed, so I chose to apply full power, take off, and do a go around. Tower asked if I thought there was any aircraft damage and I replied that I didn't think so. Tower then reported that the winds were variable and 'back and forth' - 180 at 20-ish gusting to 25 at the moment, so I chose runway 17, then landed normally. I discovered the passenger side front side window had been broken in the upper-rear corner. No other damage was apparent, and there were no injuries. Tower phone called me about 1/2 hour later to inform me that on rollout I had collided or ran over one runway edge light (this is possibly what broke the window). In hindsight, when initially offered the choice of runway 22 or 17, and while on final approach, I should have requested several wind checks because the wind was variable and shearing slightly. Due to the gusting conditions I stopped flap deployment at 20 degrees and added 1/2 of the gust factor (which was about 25/2=12 knots). My approach speed was about 80 knots which was probably too fast and caused more float than desired, and made the rollout more lengthy and difficult to control. On the other hand, with less speed upon leaving the runway, I would have been too slow to add power and get airborne again. The resulting rollout off the runway may have resulted in possible injuries and substantially more aircraft damage.Perhaps I should have just gone around initially, in hopes of lesser wind on a subsequent approach, however, my initial landing itself was reasonable, it was the gust at a higher-than-desirable rollout speed that caused the problem. This emphasizes the importance of appropriate, stable final approach speeds during very windy conditions, and maintaining high vigilance and crosswind corrections AFTER touchdown and on rollout and taxi.Other nearby airports were reporting equally strong and gusty wind conditions, so diverting to any of them may not have resulted in any better outcome.",
  "question": "Why did the pilot abort the landing?",
  "answers": [
    {
      "text": "a very strong gust from the left occurred. I must have overcorrected which caused the aircraft to leave the runway, to the left",
      "answer_start": 709
    }
  ],
  "event_category": "Aircraft encounters wind shear during approach or landing"
}
```

### A.3.5_example_aviationcausalv3.png (Aviation Causal v3 example)
```json
{
  "id": "aviation1099704subq003",
  "context": "Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.",
  "question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?",
  "answers": [
    {
      "text": "Yes",
      "answer_start": -1
    }
  ],
  "event_category": "ATC event during take-off"
}
```

### A.4.1_yaml_full_config.png (YAML full config)
```yaml
experiment_name: aviation_causal_v3_binary_baseline_qwen25_14b_q4km
model:
  name: qwen2.5-14b-instruct
  file: models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf
  quantisation: Q4_K_M
data:
  dataset_type: aviation
  dataset_path: datasets/raw/aviation_qa_v1.1.json
  derived_question_path: datasets/derived/aviation_causal_v3
prompt:
  template_path: prompts/active/aviation_binary_baseline.txt
sampling:
  max_tokens: 96
logging:
  output_dir: logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl
runtime:
  timeout_seconds: 900
```

### A.5.1_system_dashboard.png (System dashboard)
```bash
watch -n1 'python3 -c "
import glob, json, os
files = glob.glob(\"logs/runs/*.jsonl\")
if not files:
    print(\"No logs found.\")
    exit(0)
progress, latest, accuracy = [], [], []
for f in sorted(files):
    fname = os.path.basename(f)
    name = fname.replace(\".jsonl\", \"\")
    with open(f, \"r\", encoding=\"utf-8\") as file:
        lines = [l.strip() for l in file if l.strip()]

    c = len(lines)
    progress.append(f\"{c}/100  {fname}\")

    if c > 0:
        # Latest EM
        last_d = json.loads(lines[-1])
        score = last_d.get(\"evaluation\", {}).get(\"score\")
        em = score.get(\"em\", \"?\") if isinstance(score, dict) else score
        latest.append(f\"em={em}  {name}\")

        # Complete Accuracy
        s = 0
        for l in lines:
            sc = json.loads(l).get(\"evaluation\", {}).get(\"score\")
            s += sc.get(\"em\", 0) if isinstance(sc, dict) else (int(sc) if sc is not None else 0)
        accuracy.append(f\"{s}/{c} ({s/c:.1%})  {name}\")
print(\"=== Progress ===\\n\" + \"\\n\".join(progress))
print(\"\\n=== Latest EM scores ===\\n\" + \"\\n\".join(latest))
print(\"\\n=== Complete EM Accuracy ===\\n\" + \"\\n\".join(accuracy))
"'
```

### A.6.1_llm_causal_identification_prompt.png (Causal ID regex rules)
```python
def classify_causal(q_text):
    text = q_text.lower()
    
    # Causal patterns
    causal_patterns = [
        (r'\bwhy\b', "The question explicitly asks for a reason or explanation using 'why'."),
        (r'\bcause(d|s)?\b', "The question explicitly asks about the cause of an event."),
        (r'\breason(s)?\b', "The question asks for the reason behind an occurrence."),
        (r'\bdue to\b', "The question asks what an event was due to."),
        (r'\bwhat would\b.*\bhappen\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bwhat if\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\bresult(ed)? in\b', "The question asks about what an action resulted in."),
        (r'\bled to\b', "The question explores what previous events led to an outcome."),
        (r'\bcontribut(ed|ing)? factor(s)?\b', "The question asks for factors that contributed to an event."),
        (r'\bimpact(ed)?\b', "The question asks about the impact or effect of an event."),
        (r'\beffect(s)?\b', "The question asks about the effect of an event."),
        (r'\bhow did\b.*\b(affect|impact)\b', "The question asks about the impact or effect of an event."),
        (r'\binfluence(d)?\b', "The question asks about what influenced an event."),
        (r'\bpurpose of\b', "The question asks for the underlying purpose or mechanism of an action."),
        (r'\bprevent(ed)?\b', "The question asks about preventing an event, involving a causal mechanism.")
    ]
    
    for pattern, reason in causal_patterns:
        if re.search(pattern, text):
            return True, reason
            
    return False, "The question asks for a factual detail rather than a causal mechanism." 
```

