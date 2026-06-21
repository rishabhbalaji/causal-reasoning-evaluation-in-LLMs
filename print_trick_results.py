import json
import sys
import math
from experiment.adapters.extraction_utils import extract

log_file = "logs/runs/trick_test_qwen_minimal.jsonl"
inv_file = "datasets/derived/trick_test/inverted_questions.json"

try:
    with open(inv_file) as f:
        inverted_data = json.load(f)
except FileNotFoundError:
    print(f"Error: {inv_file} not found.")
    sys.exit(1)

question_to_info = {
    item["inverted_question"]: item
    for item in inverted_data
}

results = []
correct_count = 0
total_count = 0

try:
    with open(log_file) as f:
        for line in f:
            if not line.strip(): continue
            data = json.loads(line)
            
            q_text = data.get("output", {}).get("derived_question", {}).get("question", "")
            
            if q_text in question_to_info:
                info = question_to_info[q_text]
                q_id = info["original_question_id"]
                orig_q = info["original_question"]
                inv_q = info["inverted_question"]
                
                raw_out = data.get("evaluation", {}).get("extraction", {}).get("raw_stdout", "")
                if not raw_out:
                    raw_out = data.get("output", {}).get("stdout", "")
                
                # Use extract() like re_evaluate.py does
                extracted_obj = extract(raw_out, task_type="aviation")
                extracted = extracted_obj.stripped if extracted_obj and extracted_obj.stripped else ""
                
                if extracted.lower() == "no":
                    is_correct = "CORRECT"
                    correct_count += 1
                else:
                    is_correct = "INCORRECT"
                
                total_count += 1
                
                results.append({
                    "id": q_id,
                    "orig": orig_q,
                    "inv": inv_q,
                    "raw": raw_out,
                    "extracted": extracted,
                    "correct": is_correct
                })
except FileNotFoundError:
    print(f"Error: {log_file} not found.")
    sys.exit(1)

# Sort by ID just to be consistent
results.sort(key=lambda x: x["id"])

print("==================================================")
print("             TRICK TEST RESULTS                   ")
print("==================================================\n")

for i, res in enumerate(results, 1):
    print(f"--- Question {i} ---")
    print(f"1. Question ID: {res['id']}")
    print(f"2. Original Question (expected Yes):\n   {res['orig']}")
    print(f"3. Inverted Question (expected No):\n   {res['inv']}")
    print(f"4. Raw model output:\n   {res['raw'].strip()}")
    print(f"5. Extracted answer: {res['extracted']}")
    print(f"6. Result: {res['correct']}")
    print()

print("==================================================")
print("             RE-EVALUATE SUMMARY                  ")
print("==================================================")

accuracy = correct_count / total_count if total_count > 0 else 0
print(f"Total Trick Questions: {total_count}")
print(f"Correct Answers (No): {correct_count}")
print(f"Incorrect Answers (Yes/Other): {total_count - correct_count}")
print(f"Aggregate EM Score: {accuracy:.4f}")
print("==================================================")
