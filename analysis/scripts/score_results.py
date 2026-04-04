import json
import sys
from pathlib import Path
from collections import Counter

def main():
    if len(sys.argv) != 2:
        print("Usage: python score_results.py <results.jsonl>")
        sys.exit(1)

    log_path = Path(sys.argv[1])
    if not log_path.is_file():
        print(f"Error: File not found: {log_path}")
        sys.exit(1)

    results = []
    with log_path.open("r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                results.append(json.loads(line))
            except json.JSONDecodeError:
                print(f"Warning: Skipping malformed JSON on line {line_num}")

    if not results:
        print("Error: No valid results found in file.")
        sys.exit(1)

    first_item = results[0]
    experiment_name = first_item.get("experiment", {}).get("experiment_name", "Unknown")

    total_items = len(results)
    status_counter = Counter()
    total_scored = 0
    correct_count = 0
    none_predictions = 0

    for item in results:
        eval_block = item.get("evaluation", {})
        
        # Extraction status
        status = eval_block.get("extraction", {}).get("status", "unknown")
        status_counter[status] += 1
        
        # Prediction check
        prediction = eval_block.get("prediction")
        if prediction is None:
            none_predictions += 1
            
        # Score check
        score = eval_block.get("score")
        if score is not None:
            total_scored += 1
            correct_count += int(score)

    accuracy = (correct_count / total_scored) if total_scored > 0 else 0.0

    print("==================================================")
    print(f"Experiment Results Summary")
    print("==================================================")
    print(f"Experiment Name:    {experiment_name}")
    print(f"Total Items:        {total_items}")
    print("--------------------------------------------------")
    print("Extraction Status Breakdown:")
    for status, count in sorted(status_counter.items()):
        print(f"  - {status}: {count}")
    print("--------------------------------------------------")
    print(f"Exact Match Accuracy: {accuracy:.2%} ({correct_count}/{total_scored})")
    print(f"None Predictions:     {none_predictions}")
    print("==================================================")

if __name__ == "__main__":
    main()
