#!/usr/bin/env python3

import sys
import os
import yaml
import hashlib
import json
import subprocess
import datetime
import time
import tempfile


def main():
    # Check only 1 argument is provided
    if len(sys.argv) != 2:
        print("Usage: python run_experiment.py <path_to_experiment_config>")
        sys.exit(1)

    # Determine project root based on runner location
    project_root = os.path.dirname(os.path.abspath(__file__))

    # Global policy file path
    global_config_path = os.path.join(project_root, "configs", "global.yaml")

    if not os.path.isfile(global_config_path):
        print(f"Error: Global config file '{global_config_path}' does not exist.")
        sys.exit(1)

    # Resolve experiment config path
    config_path = os.path.abspath(sys.argv[1])

    if not os.path.isfile(config_path):
        print(f"Error: Config file '{config_path}' does not exist.")
        sys.exit(1)

    # Load configs
    with open(config_path, "r") as f:
        experiment_config = yaml.safe_load(f)

    with open(global_config_path, "r") as f:
        global_config = yaml.safe_load(f)

    if not isinstance(experiment_config, dict):
        print("Error: Experiment config is not a valid YAML dictionary.")
        sys.exit(1)

    if not isinstance(global_config, dict):
        print("Error: Global config is not a valid YAML dictionary.")
        sys.exit(1)

    # ---- Validate top-level keys ----

    required_experiment_keys = ["experiment_name", "model", "data", "prompt", "logging"]
    for key in required_experiment_keys:
        if key not in experiment_config:
            print(f"Error: Missing required key '{key}' in experiment config.")
            sys.exit(1)

    required_global_keys = ["runtime", "sampling"]
    for key in required_global_keys:
        if key not in global_config:
            print(f"Error: Missing required key '{key}' in global config.")
            sys.exit(1)

    # ---- Validate nested experiment sections ----

    model_config = experiment_config.get("model")
    if not isinstance(model_config, dict):
        print("Error: 'model' section in experiment config is not a dictionary.")
        sys.exit(1)

    required_model_keys = ["name", "file", "quantisation"]
    for key in required_model_keys:
        if key not in model_config:
            print(f"Error: Missing required key 'model.{key}'.")
            sys.exit(1)

    if os.path.isabs(model_config["file"]):
        print("Error: Absolute paths are not allowed in experiment config.")
        sys.exit(1)

    data_config = experiment_config.get("data")
    if not isinstance(data_config, dict):
        print("Error: 'data' section in experiment config is not a dictionary.")
        sys.exit(1)

    if "derived_question_path" not in data_config:
        print("Error: Missing required key 'data.derived_question_path'.")
        sys.exit(1)

    prompt_config = experiment_config.get("prompt")
    if not isinstance(prompt_config, dict):
        print("Error: 'prompt' section in experiment config is not a dictionary.")
        sys.exit(1)

    if "template_path" not in prompt_config:
        print("Error: Missing required key 'prompt.template_path'.")
        sys.exit(1)

    logging_config = experiment_config.get("logging")
    if not isinstance(logging_config, dict):
        print("Error: 'logging' section in experiment config is not a dictionary.")
        sys.exit(1)

    if "output_dir" not in logging_config:
        print("Error: Missing required key 'logging.output_dir'.")
        sys.exit(1)

    # ---- Validate nested global sections ----

    runtime_config = global_config.get("runtime")
    if not isinstance(runtime_config, dict):
        print("Error: 'runtime' section in global config is not a dictionary.")
        sys.exit(1)

    if "llama_cpp_binary" not in runtime_config:
        print("Error: Missing required key 'runtime.llama_cpp_binary'.")
        sys.exit(1)

    if "timeout_seconds" not in runtime_config:
        sys.exit("Missing runtime.timeout_seconds")

    if "threads" not in runtime_config:
        sys.exit("Missing runtime.threads")

    timeout = runtime_config["timeout_seconds"]

    sampling_config = global_config.get("sampling")
    if not isinstance(sampling_config, dict):
        print("Error: 'sampling' section in global config is not a dictionary.")
        sys.exit(1)

    required_sampling_keys = [
        "seed",
        "temperature",
        "top_p",
        "top_k",
        "repeat_penalty",
        "max_tokens",
        "ctx_size"
    ]

    for key in required_sampling_keys:
        if key not in sampling_config:
            print(f"Error: Missing required key 'sampling.{key}'.")
            sys.exit(1)

    # ---- Resolve and verify paths ----

    model_file_path = os.path.abspath(os.path.join(project_root, model_config["file"]))
    if not os.path.isfile(model_file_path):
        print(f"Error: Model file not found: {model_file_path}")
        sys.exit(1)

    derived_question_path = os.path.abspath(os.path.join(project_root, data_config["derived_question_path"]))
    if not os.path.isfile(derived_question_path):
        print(f"Error: Derived question file not found: {derived_question_path}")
        sys.exit(1)

    template_path = os.path.abspath(os.path.join(project_root, prompt_config["template_path"]))
    if not os.path.isfile(template_path):
        print(f"Error: Prompt template file not found: {template_path}")
        sys.exit(1)

    llama_binary_path = os.path.abspath(os.path.join(project_root, runtime_config["llama_cpp_binary"]))
    if not os.access(llama_binary_path, os.X_OK):
        print(f"Error: llama.cpp binary not found: {llama_binary_path}")
        sys.exit(1)

    log_dir = os.path.abspath(os.path.join(project_root, logging_config["output_dir"]))
    if not os.path.isdir(log_dir):
        try:
            os.makedirs(log_dir, exist_ok=True)
        except Exception as e:
            print(f"Error: Could not create log directory: {log_dir}")
            print(str(e))
            sys.exit(1)

    # ---- Compute SHA256 hashes for immutable artifacts ----

    def compute_file_hash(filepath):
        """Compute SHA256 hash of a file."""
        sha256_hash = hashlib.sha256()
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()

    config_hash = compute_file_hash(config_path)
    global_config_hash = compute_file_hash(global_config_path)
    model_file_hash = compute_file_hash(model_file_path)
    derived_question_hash = compute_file_hash(derived_question_path)
    template_hash = compute_file_hash(template_path)
    llama_binary_hash = compute_file_hash(llama_binary_path)

    # ---- Load derived question JSON ----

    try:
        with open(derived_question_path, "r") as f:
            question_data = json.load(f)
    except Exception as e:
        print(f"Error: Failed to load derived question JSON: {derived_question_path}")
        print(str(e))
        sys.exit(1)

    if not isinstance(question_data, dict):
        print("Error: Derived question JSON is not a dictionary.")
        sys.exit(1)

    if "id" not in question_data:
        print("Error: Derived question JSON missing required key 'id'.")
        sys.exit(1)

    if "question" not in question_data:
        print("Error: Derived question JSON missing required key 'question'.")
        sys.exit(1)

    question_id = question_data["id"]
    question_text = question_data["question"]

    if not isinstance(question_text, str):
        print("Error: 'question' field is not a string.")
        sys.exit(1)

    # ---- Load and validate prompt template ----

    try:
        with open(template_path, "r") as f:
            prompt_template = f.read()
    except Exception as e:
        print(f"Error: Failed to load prompt template: {template_path}")
        print(str(e))
        sys.exit(1)

    if not isinstance(prompt_template, str):
        print("Error: Prompt template content is invalid.")
        sys.exit(1)

    if "{{question}}" not in prompt_template:
        print("Error: Prompt template does not contain required placeholder '{{question}}'.")
        sys.exit(1)

    # ---- Perform deterministic substitution ----

    rendered_prompt = prompt_template.replace("{{question}}", question_text)

    # Perform a sanity check on the rendered prompt
    if question_text not in rendered_prompt:
        print("Error: Rendered prompt does not contain the question text after substitution.")
        sys.exit(1)

    # Compute hash of the rendered prompt for traceability
    rendered_prompt_hash = hashlib.sha256(rendered_prompt.encode()).hexdigest()

    print(f"Loaded experiment: {experiment_config['experiment_name']}")
    print("All configuration and filesystem checks passed.")
    print(f"SHA256 hashes:")
    print(f"  config_path: {config_hash}")
    print(f"  global_config_path: {global_config_hash}")
    print(f"  model_file_path: {model_file_hash}")
    print(f"  derived_question_path: {derived_question_hash}")
    print(f"  template_path: {template_hash}")
    print(f"  rendered_prompt_hash: {rendered_prompt_hash}")

    # ---- Create temporary prompt file, run inference, and guarantee cleanup ----

    prompt_file_path = None
    try:
        try:
            with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as tmp:
                tmp.write(rendered_prompt)
                prompt_file_path = tmp.name
        except Exception as e:
            print(f"Error: Failed to create temporary prompt file")
            print(str(e))
            sys.exit(1)

        # ---- Construct llama.cpp command (explicit threads + GPU layers) ----

        command = [
            llama_binary_path,
            "-m", model_file_path,
            "--prompt", rendered_prompt,
            "-n", str(sampling_config["max_tokens"]),
            "-c", str(sampling_config["ctx_size"]),
            "--seed", str(sampling_config["seed"]),
            "--temp", str(sampling_config["temperature"]),
            "--top-p", str(sampling_config["top_p"]),
            "--top-k", str(sampling_config["top_k"]),
            "--repeat-penalty", str(sampling_config["repeat_penalty"]),

            "--no-jinja"
        ]

        command.extend(["-t", str(runtime_config["threads"]), "-ngl", "all"])

        # ---- Execute llama.cpp and capture output ----

        print(f"\nStarting model inference with question ID: {question_id}")
        start_time = time.time()

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=False,
                timeout=timeout,
            )
            execution_time = time.time() - start_time
            stdout_output = result.stdout.strip()
            stderr_output = result.stderr.strip()
            duration_seconds = execution_time
            return_code = result.returncode

            # ---- Enforce non-zero return code ----

            if return_code != 0:
                print(f"Error: Model inference failed with return code {return_code}")
                if stderr_output:
                    print(f"stderr: {stderr_output}")
                sys.exit(1)

            # ---- Collect runtime metadata ----

            from datetime import datetime, UTC
            timestamp_utc = datetime.now(UTC).isoformat()

            runtime_metadata = {
                "python_version": sys.version,
                "platform": sys.platform
            }

            # ---- Log llama.cpp version/commit ----

            try:
                version_result = subprocess.run(
                    [llama_binary_path, "--version"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if version_result.returncode == 0:
                    runtime_metadata["llama_cpp_version"] = version_result.stdout.strip()
            except Exception:
                pass

            # ---- Optionally log CUDA version ----

            try:
                cuda_result = subprocess.run(
                    ["nvidia-smi", "--query-gpu=driver_version,compute_cap", "--format=csv,noheader"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if cuda_result.returncode == 0:
                    runtime_metadata["cuda_info"] = cuda_result.stdout.strip()
            except Exception:
                pass

            # ---- Build structured log entry (use config-provided relative paths) ----

            log_entry = {
                "experiment_name": experiment_config["experiment_name"],
                "question_id": question_id,
                "timestamp_utc": timestamp_utc,
                "duration_seconds": duration_seconds,
                "return_code": return_code,

                "config_hash": config_hash,
                "global_config_hash": global_config_hash,
                "model_file_hash": model_file_hash,
                "dataset_hash": derived_question_hash,
                "template_hash": template_hash,
                "llama_binary_hash": llama_binary_hash,
                "rendered_prompt_hash": rendered_prompt_hash,

                "sampling_policy": sampling_config,

                "paths": {
                    "model_file": model_config["file"],
                    "dataset_file": data_config["derived_question_path"],
                    "template_file": prompt_config["template_path"],
                    "llama_binary": runtime_config["llama_cpp_binary"]
                },

                "runtime_metadata": runtime_metadata,

                "rendered_prompt": rendered_prompt,
                "stdout": stdout_output,
                "stderr": stderr_output,

                "experiment_config_snapshot": experiment_config,
                "global_config_snapshot": global_config
            }

            # ---- Append to JSONL log file ----

            log_file_path = os.path.join(
                log_dir,
                f"{experiment_config['experiment_name']}.jsonl"
            )

            try:
                with open(log_file_path, "a") as log_file:
                    log_file.write(json.dumps(log_entry))
                    log_file.write("\n")
            except Exception as e:
                print("Error: Failed to write log entry.")
                print(str(e))
                sys.exit(1)

            print(f"Execution complete. Log appended to: {log_file_path}")

        except subprocess.TimeoutExpired:
            print(f"Error: Model inference timed out after {timeout} seconds.")
            sys.exit(1)
        except Exception as e:
            print(f"Error: Failed to execute llama.cpp binary: {llama_binary_path}")
            print(str(e))
            sys.exit(1)

    finally:
        # Guarantee temporary prompt file cleanup to avoid orphan files/log pollution
        if prompt_file_path and os.path.exists(prompt_file_path):
            try:
                os.remove(prompt_file_path)
            except Exception:
                pass


if __name__ == "__main__":
    main()