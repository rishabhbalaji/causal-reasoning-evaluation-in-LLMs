import yaml
import os

models = {
    "llama32_3b_q4km": {
        "name": "llama-3.2-3b-instruct",
        "file": "models/gguf/Llama-3.2-3B-Instruct-Q4_K_M.gguf",
        "quantisation": "Q4_K_M",
        "timeout": None
    },
    "phi4_q4ks": {
        "name": "phi-4",
        "file": "models/gguf/phi-4-Q4_K_S.gguf",
        "quantisation": "Q4_K_S",
        "timeout": 900
    },
    "qwen25_14b_q4km": {
        "name": "qwen2.5-14b-instruct",
        "file": "models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf",
        "quantisation": "Q4_K_M",
        "timeout": 900
    }
}

prompt_types = [
    "binary_baseline",
    "binary_counterfactual_swap",
    "binary_minimal_assumption",
    "binary_temporal_reversal"
]

out_dir = "configs/experiments"
os.makedirs(out_dir, exist_ok=True)

for prompt_type in prompt_types:
    for model_key, model_info in models.items():
        exp_name = f"aviation_causal_v3_{prompt_type}_{model_key}"
        
        config = {
            "experiment_name": exp_name,
            "model": {
                "name": model_info["name"],
                "file": model_info["file"],
                "quantisation": model_info["quantisation"]
            },
            "data": {
                "dataset_type": "aviation",
                "dataset_path": "datasets/raw/aviation_qa_v1.1.json",
                "derived_question_path": "datasets/derived/aviation_causal_v3"
            },
            "prompt": {
                "template_path": f"prompts/active/aviation_{prompt_type}.txt"
            },
            "sampling": {
                "max_tokens": 96
            },
            "logging": {
                "output_dir": f"logs/runs/{exp_name}.jsonl"
            }
        }
        
        if model_info["timeout"] is not None:
            config["runtime"] = {"timeout_seconds": model_info["timeout"]}
            
        out_path = os.path.join(out_dir, f"{exp_name}.yaml")
        
        # Writing with custom sort order is nice but default is okay
        with open(out_path, "w") as f:
            yaml.dump(config, f, sort_keys=False)

print("Created 12 YAML files.")
