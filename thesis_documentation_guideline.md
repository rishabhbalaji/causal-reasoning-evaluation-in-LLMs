# Thesis Documentation Timeline and Writing Pack

This document extends the approved thesis documentation plan and adds a granular chronological record of the work completed so far. It is designed to be handed to Gemini as a structured source document for generating the final LaTeX thesis draft. Code snippets will be added separately using Carbon.sh, and the Literature Review plus Appendices will be completed afterwards. The approved chapter structure, working title, and planned coverage come from the supervisor-approved documentation plan.[file:129]

## Working title

Evaluating Causal Reasoning in Large Language Models Using Structured Benchmark Datasets.[file:129]

## Scope reminder

The approved thesis plan defines the project around causal reasoning in LLMs, prompt strategy comparison, model comparison, question-selection methodology, and relevance to safety-critical domains such as aviation.[file:129]

The approved structure contains seven chapters: Introduction, Literature Review, Background and Related Work, Methodology, Results and Analysis, Discussion, and Conclusion, with appendices covering prompts, results, configuration examples, monitoring outputs, and selection prompts.[file:129]

## Approved chapter plan

### Chapter 1 — Introduction

- 1.1 Motivation
- 1.2 Research Questions
- 1.3 Contributions
- 1.4 Thesis Structure

Planned content from the approved plan:
- Why causal reasoning matters in NLP and AI.[file:129]
- Gap in existing LLM evaluation literature.[file:129]
- Relevance to safety-critical domains such as aviation.[file:129]
- Research questions on prompt strategies, question selection methodology, and model size or architecture.[file:129]

### Chapter 2 — Literature Review

- 2.1 Educational Institutions Researching Causal Reasoning in LLMs
- 2.2 Industry Players (Airbus Competitors) Researching Causal Reasoning in LLMs
- 2.3 Summary and Research Gap

Planned content from the approved plan:
- Universities and research groups publishing on causal reasoning evaluation in LLMs, including example institutions such as MIT, Stanford, CMU, ETH Zurich, UCL, and Cardiff University.[file:129]
- Industry players including Boeing, Lockheed Martin, Raytheon, Rolls-Royce, Safran, BAE Systems, Google DeepMind, IBM Research, and Microsoft Research.[file:129]
- Academic versus industry comparison table and explicit identification of the gap filled by this thesis.[file:129]

### Chapter 3 — Background & Related Work

- 3.1 Causal Reasoning in NLP
- 3.2 Existing Benchmarks
- 3.3 Large Language Models
- 3.4 Prompt Engineering for Reasoning
- 3.5 Evaluation Metrics

Planned content from the approved plan:
- Causality versus correlation, Pearl's causal hierarchy, and benchmark overviews including COPA, CausalBench, CounterBench, and Aviation QA.[file:129]
- Model overview for LLaMA 3.2 3B, Phi-4, and Qwen 2.5 14B, including local quantised deployment choices.[file:129]
- Evaluation metrics including Exact Match and BERTScore, plus a pipeline diagram and technology stack overview.[file:129]

### Chapter 4 — Methodology

- 4.1 System Architecture Overview
- 4.2 Dataset Preparation
- 4.2.1 Dataset Overview
- 4.2.2 Aviation QA — Causal Question Identification
- 4.2.3 Derived Slice Format
- 4.3 Prompt Design
- 4.3.1 Four Prompt Variants
- 4.3.2 Aviation-Specific Prompt Adaptations
- 4.4 Experimental Setup
- 4.4.1 Models Used
- 4.4.2 Batch Execution Pipeline
- 4.4.3 Scale of Experiment
- 4.5 Evaluation
- 4.5.1 Exact Match Scoring
- 4.5.2 BERTScore (supplementary)
- 4.5.3 Why EM Was Unsuitable for Raw Aviation QA

Key approved inclusions:
- Dataset table with COPA, CausalBench, CounterBench, Aviation QA original, and Aviation Causal v3.[file:129]
- Aviation QA causal-question identification process using random sampling, LLM classification, manual validation, and slice construction.[file:129]
- Four prompt variants: baseline, minimal assumption, counterfactual swap, and temporal reversal.[file:129]
- Model table with LLaMA 3.2, Phi-4, and Qwen 2.5, including quantisation and context window details.[file:129]
- 6,000-log experiment scale and local hardware description.[file:129]

### Chapter 5 — Results & Analysis

- 5.1 Overall Results Table
- 5.2 Results by Dataset
- 5.2.1 COPA
- 5.2.2 CausalBench
- 5.2.3 CounterBench
- 5.2.4 Aviation QA (Original Slice)
- 5.2.5 Aviation Causal v3 (New Slice)
- 5.3 Results by Prompt Variant
n- 5.4 Results by Model
- 5.5 Notable Anomalies & Discussion

The approved plan already includes the original 15-row results matrix and notes on dataset-level findings, anomalies, prompt effects, and metric incompatibility for raw Aviation QA.[file:129]

### Chapter 6 — Discussion

- 6.1 Answering the Research Questions
- 6.2 Limitations
- 6.3 Threats to Validity

Planned content from the approved plan:
- Interpretation of model reasoning capability, effect of question-selection methodology, and effect of model size.[file:129]
- Limitations including quantised models, 100-question sample size, validation bias risk, limited metrics, seed dependence, prompt sensitivity, and hardware constraints.[file:129]

### Chapter 7 — Conclusion

- 7.1 Summary of Findings
- 7.2 Future Work

Planned future work from the approved plan:
- Larger sample sizes, comparison with frontier models, human annotation, fine-tuning on causal datasets, and extension beyond aviation.[file:129]

### Appendices

- Appendix A — Full Results Summary (all 6,000 logs)
- Appendix B — Prompt Templates (all 4 variants, full text)
- Appendix C — Dataset Slice Examples (sample inputs/outputs per dataset)
- Appendix D — YAML Config Structure (example experiment config)
- Appendix E — System Monitoring Dashboard Output (batch run screenshot)
- Appendix F — LLM Causal Identification Prompt (used for Aviation QA v3 selection)[file:129]

## Code snippet checklist

The approved plan identifies the following required code insertions, which will be rendered separately using Carbon.sh:[file:129]

- 4.2.2 — Random 1% sampling script with fixed seed 42.[file:129]
- 4.2.2 — LLM prompt used for causal question identification.[file:129]
- 4.2.2 — Output format for `llm_causal_scan.json`.[file:129]
- 4.2.3 — Example derived slice JSON entry from `aviation_causal_v3`.[file:129]
- 4.4.2 — Example YAML experiment config file.[file:129]
- 4.4.2 — Example log entry as JSON.[file:129]
- 4.4.2 — `run_batch.py` invocation command.[file:129]
- 4.5.1 — `evaluate()` or `score()` method from the experiment adapter.[file:129]

## Writing order

The approved recommendation is to write Chapter 4 first, then Chapter 5, then Chapter 3, then Chapter 2, then Chapter 1, followed by Chapter 6, Chapter 7, and appendices as work progresses.[file:129]

The approved deadline is 22 May 2026.[file:129]

## Granular project timeline

This timeline is intended to give Gemini a precise record of what happened, in what order, what changed, and what should be written into the thesis narrative.

### Phase 1 — Project framing and approved documentation structure

1. The thesis scope was formalised under the working title "Evaluating Causal Reasoning in Large Language Models Using Structured Benchmark Datasets."[file:129]
2. The research focus was approved around causal reasoning evaluation, prompt strategy comparison, question-selection validity, model comparison, and safety-critical aviation relevance.[file:129]
3. A seven-chapter thesis structure plus appendices was approved by supervisors.[file:129]
4. The methodology chapter was planned as the most original chapter and therefore the first writing priority.[file:129]

### Phase 2 — Experimental framework setup

1. A local batch evaluation framework was prepared using Python, `llama-cli`, YAML configurations, and JSON log files.[file:129]
2. Three locally run quantised models were selected for comparison: LLaMA 3.2 3B Q4KM, Phi-4 Q4KS, and Qwen 2.5 14B Q4KM.[file:129]
3. Four prompt variants were defined for binary yes or no evaluation: baseline, minimal assumption, counterfactual swap, and temporal reversal.[file:129]
4. The initial benchmark suite comprised COPA, CausalBench, CounterBench, the original Aviation QA slice, and Aviation Causal v3.[file:129]
5. The experiment scale was planned as 5 dataset slices × 3 models × 4 prompts × 100 questions = 6,000 total logs on local hardware over approximately three days.[file:129]

### Phase 3 — Aviation QA issue recognised

1. The original Aviation QA slice used free-form answers while the rest of the evaluation framework relied on Exact Match scoring.[file:129]
2. This created near-zero Exact Match results across models and prompts for raw Aviation QA, not because the models necessarily failed, but because the metric was mismatched to the task design.[file:129]
3. BERTScore was introduced as a supplementary metric for the raw Aviation QA setting, but binary comparability remained the methodological goal.[file:129]
4. A decision was made to derive a binary Aviation causal slice so that Aviation could be compared fairly against COPA, CausalBench, and CounterBench.[file:129]

### Phase 4 — Aviation causal question identification workflow

1. The original WH-word heuristic for identifying causal questions in Aviation QA was found to be too weak because it admitted many non-causal factual questions such as damage, injuries, or action descriptions.[file:129]
2. A revised identification workflow was designed: random 1% sampling, LLM classification, manual validation, and slice construction.[file:129]
3. The sampling process used a fixed random seed of 42 for reproducibility, as documented in the approved plan.[file:129]
4. The LLM-assisted scan produced structured outputs intended for a file such as `llm_causal_scan.json`, with fields including id, context, question, ground truth, and metadata.[file:129]
5. A new binary slice, Aviation Causal v3, was created from this process and formatted as a yes or no task.[file:129]

### Phase 5 — Full multi-dataset experiments executed

1. Full batch runs were executed across the benchmark suite using all three models and four prompt variants.[file:129]
2. The original planned 15-row results matrix was populated for aviation, COPA, CausalBench, CounterBench, and Aviation Causal v3.[file:129]
3. Early headline results looked superficially promising in some places, especially for COPA and some Qwen combinations, while Aviation results remained difficult to interpret.[file:129]
4. The original plan still reflected the earlier Aviation Causal v3 scores of roughly 40–62%, before the deeper re-evaluation and anomaly investigation described below.[file:129]

### Phase 6 — Supervisor challenge triggered deeper audit

1. Supervisor feedback explicitly challenged the meaning of 40–62% binary accuracy because coin-flip performance would already achieve roughly 50% in a balanced binary task.
2. A deeper investigation was therefore launched into whether the models were genuinely reasoning causally or merely benefiting from chance, bias, or evaluation artefacts.
3. This triggered a full re-analysis of the aviation results, especially Aviation Causal v3.

### Phase 7 — Re-evaluation methodology added

1. Matthews Correlation Coefficient and Cohen's Kappa were brought into the analysis to assess whether apparent accuracy reflected meaningful signal rather than random binary behaviour.
2. This re-analysis quickly showed that some combinations that looked reasonable under raw accuracy were in fact near-random or invalid once bias and abstention behaviour were considered.
3. Precision and recall were also examined, especially where models displayed extreme yes-bias, no-bias, or selective answering.

### Phase 8 — Qwen extraction issue discovered

1. During re-evaluation, Qwen outputs were found to often contain valid yes or no decisions embedded in longer reasoning text rather than as a clean single-token final answer.
2. The original extraction logic was too brittle and failed whenever outputs included punctuation, leading words, chain-of-thought style continuation, or appended text.
3. A robust yes or no extractor was therefore designed to recover the intended binary answer from noisy generations.
4. Once applied to Qwen results, this substantially changed the interpretation of several combinations.
5. For Qwen on Aviation Causal v3 after corrected extraction, the minimal assumption prompt achieved Accuracy 0.7900, Precision 1.0000, Recall 0.6038, F1 0.7529, MCC 0.6460, and Kappa 0.5889 on 100 non-empty answers.
6. For Qwen on Aviation Causal v3 after corrected extraction, the temporal reversal prompt achieved Accuracy 0.7800, Precision 1.0000, Recall 0.5849, F1 0.7381, MCC 0.6312, and Kappa 0.5698 on 100 non-empty answers.
7. These two corrected Qwen combinations became the strongest valid results on the 100-question v3 slice.

### Phase 9 — Phi-4 anomaly investigation

1. Phi-4 initially produced highly suspicious behaviour on Aviation Causal v3, including repeated near-zero or inconsistent scores across prompt variants.
2. It first appeared possible that inference had not rerun properly and that old log files were being reused or cached.
3. A manual audit showed that reruns were in fact writing new timestamps to the log files, so caching was not the explanation.
4. The experiment runner was found to append to existing JSONL logs using append mode rather than overwrite mode, which bloated files with old and new entries combined.
5. This meant downstream evaluation could accidentally read stale historical results mixed with newer outputs.
6. A second issue was then identified: the newly written robust extractor existed on disk but had not yet been wired into the actual evaluation pipeline.
7. Both `experiment/adapters/aviation.py` and `experiment/engine.py` were updated so the pipeline used the fixed `extract_yes_no` logic consistently.
8. The affected Phi-4 log files were truncated back to the latest 100 entries each so that re-evaluation used only the most recent runs.
9. A sanity check on a known valid example confirmed that the old extractor returned the full noisy output, while the new extractor correctly isolated `Yes` from text beginning `Yes.` and then continuing into irrelevant generated content.
10. Re-evaluation of cleaned Phi-4 Aviation Causal v3 logs showed that the model had produced non-empty answers for only 8 out of 100 questions per prompt variant.
11. The resulting Phi-4 metrics on the 100-question v3 slice were Accuracy 0.0400, Precision 1.0000, Recall 0.6667, F1 0.8000, MCC 0.6667, and Kappa 0.0388, but only over 8 non-empty answers.
12. This established that Phi-4 was not being scored unfairly by caching; instead it was mostly abstaining or failing to answer in the intended binary format on this dataset.
13. The correct interpretation for the thesis is therefore that Phi-4 Q4KS was unusable for Aviation Causal v3 under the deployed setup because of extreme abstention and unstable binary compliance.

### Phase 10 — Model shortcut and robustness testing

1. Supervisor feedback also requested inspection for shortcuts rather than genuine understanding.
2. A random sample of correct LLaMA predictions on Aviation Causal v3 showed that LLaMA was heavily biased toward answering `No`, meaning many correct predictions occurred only when the gold label was also `No`.
3. This suggested conservative rejection bias rather than causal understanding.
4. A focused trick test was then designed for the best-performing Qwen setting: Qwen 2.5 14B with the minimal assumption prompt.
5. Five questions that Qwen had originally answered correctly with `Yes` were selected.
6. Each question was inverted so that the proposed answer became clearly false while the original context remained unchanged.
7. These inverted questions were saved as a trick-test dataset and executed without changing context, only the proposed answer.
8. For all five inverted questions, Qwen answered `No` correctly.
9. The aggregate trick-test Exact Match score was 1.0000 across all 5 items.
10. The raw outputs showed Qwen explicitly contrasting the false injected claim against the true context in each case.
11. The thesis interpretation is that, at least on this small targeted robustness test, Qwen did not fall for superficial lexical overlap and instead verified the claim against the report content.

### Phase 11 — Strict causal audit and Aviation Causal v4

1. Even after the improvements above, concern remained that the 100-question Aviation Causal v3 slice still included many questions that were not truly causal.
2. A strict audit was therefore run over all 100 questions in Aviation Causal v3.
3. The retention rule became much stricter: a question was kept only if it explicitly asked why something happened, what caused an event, what factor prevented an outcome, or used a clear counterfactual causal framing.
4. Questions asking about damage, injuries, effects, crew actions, event descriptions, or factual consequences were rejected as non-causal, even if they used words such as `effect` or `impact`.
5. The audit retained only 30 of the 100 questions.
6. The remaining 70 were rejected with explicit reasons and saved into a quality audit report for traceability.
7. This produced a stricter slice named Aviation Causal v4.
8. A major thesis finding emerges here: simple automated question-generation pipelines can strongly overproduce consequence-oriented or factual questions, even when the intended target is causal reasoning.

### Phase 12 — Aviation Causal v4 evaluation

1. Existing logs were filtered down to the 30 valid question IDs in Aviation Causal v4 without rerunning all inference.
2. This allowed all previously executed model and prompt combinations to be re-scored directly on the stricter causal subset.
3. On Aviation Causal v4, LLaMA 3.2 3B scored Accuracy 0.5000, MCC 0.0000, and Kappa 0.0000 across all four prompt variants.
4. This means LLaMA was effectively random on the strict causal subset.
5. On Aviation Causal v4, Phi-4 baseline scored Accuracy 0.0000, MCC -1.0000, and Kappa -1.0000, while the other Phi-4 prompt variants scored Accuracy 0.0333 with MCC about -0.9354 and Kappa about -0.9333.
6. This means Phi-4 was systematically worse than random on the strict causal subset.
7. On Aviation Causal v4, Qwen 2.5 14B scored Accuracy 0.6667, MCC 0.4472, and Kappa 0.3333 on all four prompt variants.
8. This means Qwen was the only model showing stable above-chance signal on genuinely causal aviation questions, but with performance lower than the earlier corrected v3 interpretation.
9. The drop from the more optimistic v3 interpretation to the stricter v4 interpretation is itself important and should be discussed as evidence that question-selection methodology materially affects evaluation validity.

### Phase 13 — Prompt invariance finding on v4

1. Because Qwen obtained exactly the same aggregate v4 score across all four prompts, a per-question audit was run.
2. The audit compared whether each of the 30 retained questions was answered correctly or incorrectly under baseline, minimal assumption, counterfactual swap, and temporal reversal.
3. For 29 of the 30 questions, Qwen's correctness pattern was identical across all four prompt variants.
4. Only one question differed, where the temporal reversal prompt flipped a previously correct answer to incorrect.
5. The main conclusion is therefore that prompt framing had negligible impact on Qwen's performance on the strict causal aviation subset.
6. In thesis terms, the model either resolved the causal relation from the context or it did not; the prompt style rarely changed the outcome.

### Phase 14 — Consolidated thesis conclusions available before writing

1. The thesis now has a strong methodology narrative: dataset curation and evaluation design mattered at least as much as prompt engineering.
2. The original Aviation QA free-form setup was not directly comparable under Exact Match and needed redesign.
3. The first causal slice, Aviation Causal v3, improved comparability but still contained many non-causal questions.
4. The strict audit producing Aviation Causal v4 demonstrated that only 30% of the previous slice genuinely measured causal reasoning.
5. On the strict causal subset, Qwen 2.5 14B was the only model showing meaningful above-chance performance.
6. LLaMA 3.2 3B was effectively random, and Phi-4 Q4KS performed worse than random or abstained heavily depending on which evaluation layer was considered.
7. Prompt variants had negligible effect on Qwen's final causal performance on the strict subset.
8. The trick test provided small but useful evidence that Qwen's correct answers were not simply due to keyword matching.
9. Therefore the project can be presented as complete in terms of experiments, with remaining writing work focused on documentation, literature review, polished figures and tables, appendices, and code snippet insertion.

## How to narrate the project in the thesis

### Methodology narrative

The thesis should present the project as moving from a broad benchmark comparison into a methodological correction exercise in which the Aviation domain exposed weaknesses in both metric selection and question selection. The important story is not just "which model scored highest," but how evaluation validity changed once the task was made genuinely causal and the scoring pipeline was fixed.

### Results narrative

The results chapter should distinguish clearly between:
- Original raw Aviation QA free-form EM results, which were not meaningful because of metric mismatch.
- Aviation Causal v3 results, which improved comparability but still contained question-selection noise and extraction issues.
- Aviation Causal v4 results, which represent the strictest and most defensible causal evaluation subset.

### Discussion narrative

The discussion should emphasise three main findings:
- Question-selection methodology strongly affects any claim about causal reasoning performance.
- Prompt engineering had much less effect than expected on the strict aviation causal subset.
- Model family and deployment setup mattered greatly, with Qwen showing the only reliable signal in the final strict setting.

## What Gemini should produce from this file

Gemini should use this file as the high-level content plan for generating a thesis LaTeX draft with the following assumptions:

1. Follow the approved seven-chapter structure from the supervisor-approved documentation plan.[file:129]
2. Treat the timeline above as the authoritative sequence of project events and corrections.
3. Keep placeholders where Carbon.sh code snippets will later be inserted.
4. Leave the Literature Review chapter as structured prose placeholders plus subsection skeletons, because that section still requires fresh external research.[file:129]
5. Leave the appendices partially scaffolded, especially for full results logs, prompt templates, sample slices, and monitoring outputs.[file:129]
6. Present Aviation Causal v4 as the final strict evaluation subset for the strongest conclusions.
7. Mention Aviation Causal v3 historically as an intermediate slice used before strict auditing.
8. Preserve space for tables, figures, and screenshots to be inserted later.

## Remaining tasks after LaTeX generation

- Insert Carbon.sh code snippets in the marked methodology and evaluation sections.
- Write the full Literature Review chapter.
- Populate appendices with full prompt templates, configuration examples, example logs, and monitoring screenshots.
- Add polished tables and figures for v3 versus v4 comparisons, trick-test examples, and the benchmark overview.
- Perform final proofreading and formatting before submission.
