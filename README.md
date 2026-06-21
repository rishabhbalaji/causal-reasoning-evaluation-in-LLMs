# Causal Assurance: Evaluating LLM Causal Reasoning

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Local Inference: llama.cpp](https://img.shields.io/badge/Inference-llama.cpp-orange.svg)](https://github.com/ggerganov/llama.cpp)

**Causal Assurance** is a locally-executed, configuration-driven Python framework designed to benchmark and evaluate the true **causal reasoning capabilities** of Large Language Models (LLMs) locally. 

By testing models under systematic prompt perturbations (such as counterfactual swaps and temporal reversals), the framework exposes the difference between **genuine causal understanding** and **rote statistical association (memorization)**.

This repository contains the complete source code, evaluation pipeline, analysis scripts, and experimental results developed for my university dissertation. The full compiled academic paper is available directly in the repository as [final_documentation.pdf](file:///home/rbk/projects/source%20code/final_documentation.pdf).

---

## 🎯 The Core Problem

Standard NLP benchmarks often overestimate an LLM's intelligence because models memorize associative patterns in their massive training datasets. For instance, if variables $A$ and $B$ frequently appear together in the training data, the model will correctly predict their relationship. However, if the causal direction is inverted or a counterfactual scenario is introduced:
* Do the models understand the underlying logic?
* Or do they hallucinate/default back to their memorized training patterns?

**Causal Assurance** resolves this by subjecting local LLMs to systematic prompts designed to probe their sensitivity to causal directionality, context removal, and temporal sequencing.

---

## ✨ Key Features

* 🏠 **Local-First & Privacy-Focused:** Out-of-the-box integration with `llama.cpp` using GGUF formats (e.g., Llama 3.2 3B, Phi-4, Qwen 2.5 14B). No API keys, zero network data leakage, and 100% reproducible environments.
* 🔄 **Prompt Engineering & Perturbation Suite:** Programmatically evaluates models across four distinct reasoning variants:
  1. **Baseline:** Standard causal formulation.
  2. **Counterfactual Swaps:** Reversing the variables to test logical flexibility.
  3. **Minimal Assumption:** Stripping context to test pure logical inference.
  4. **Temporal Reversals:** Reasoning backward from effect to cause.
* 📚 **Multi-Benchmark Support:** Built-in adapters for:
  * **COPA (Choice of Plausible Alternatives):** Commonsense causal reasoning.
  * **CausalBench:** Complex structural causal graphs.
  * **CounterBench:** Counterfactual scenarios.
  * **Aviation QA (Causal Slice):** Real-world safety-critical accident reports.
* ⚙️ **Strict Extraction & Schema Validation Engine:** A robust parser that extracts structured answers (`Yes`/`No`, multichoice, etc.) out of free-form generated text using regular expressions and validator schemas.
* 📊 **Automated Reporting:** Generates detailed metric logs, summary CSVs, exact match (EM) statistics, and BERTScore figures.

---

## 🏗 System Architecture

The framework is highly modular, separating the configuration of the LLM runs from the validation and metric collection logic.

```mermaid
graph TD
    A[global.yaml / Experiment Configs] --> B[Experiment Orchestrator]
    B --> C[Dataset Adapters]
    B --> D[Prompt Template Engine]
    C --> E[llama.cpp local runner]
    D --> E
    E --> F[Raw Completion Output]
    F --> G[Extraction Engine]
    G --> H[Schema Validator]
    H --> I[Metric Evaluator EM / BERTScore]
    I --> J[JSONL Logs / Figures]
```

* **`experiment/`**: Coordinates batch execution, model loading, and dataset iteration.
* **`prompt/`**: Manages template variants and context injections.
* **`extraction/`**: Handles post-processing, regex anchor locators, and answer normalization.
* **`configs/`**: Declares YAML settings for models, sample sizes, and quantization.

---

## 📊 Summary of Key Research Findings

> [!IMPORTANT]
> The experiments run on this framework revealed a crucial safety vulnerability in smaller LLMs:

* **Smaller Models (e.g., LLaMA 3.2 3B):** Showed high performance on standard Baseline prompts but suffered a **severe drop in accuracy (up to 40%)** under Counterfactual Swaps, proving they rely primarily on surface-level associations.
* **Larger/Instruction-tuned Models (e.g., Qwen 2.5 14B):** Maintained stable causal reasoning scores under prompt perturbations, demonstrating a much stronger semantic and logical foundation.
* Detailed analysis reports and figures are stored in the [output/](file:///home/rbk/projects/source%20code/output) directory.

---

## 🚀 Getting Started

### 📋 Prerequisites
* Python 3.10 or higher
* CMake / C++ compilation tools (for building local `llama.cpp` bindings if not precompiled)

### ⚙️ Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/causal-assurance.git
   cd causal-assurance
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 🏃 Running Experiments
1. Configure your hardware setup and parameters in [configs/global.yaml](file:///home/rbk/projects/source%20code/configs/global.yaml).
2. Choose one of the experiment configs inside [configs/experiments/](file:///home/rbk/projects/source%20code/configs/experiments/) and execute:
   ```bash
   python run_batch.py --config configs/experiments/aviation_causal_v3_binary_baseline_llama32_3b_q4km.yaml
   ```
3. Monitor active runs and view throughput details:
   ```bash
   ./monitor_runs.sh
   ```

---

## 📈 Methodology & Technical Artifacts

If you want to dive deeper into the methodology, refer to the following local assets:
* **Writing Timeline & Chapter Coverage:** See [thesis_documentation_guideline.md](file:///home/rbk/projects/source%20code/thesis_documentation_guideline.md).
* **Reference Code Snippets:** See [thesis_code_snippets.md](file:///home/rbk/projects/source%20code/thesis_code_snippets.md).
* **Detailed Metric Reports:** Located under the [output/](file:///home/rbk/projects/source%20code/output) directory (e.g., [shortcut_analysis_report.md](file:///home/rbk/projects/source%20code/output/shortcut_analysis_report.md)).
* **Plots and Figures:** View charts showing model degradation under perturbations in [Images for documentation/](file:///home/rbk/projects/source%20code/Images%20for%20documentation).

---

## 📄 License
This project is licensed under the MIT License - see the `LICENSE` file for details.