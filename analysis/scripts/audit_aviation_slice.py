#!/usr/bin/env python3
import json
import random
from collections import Counter
from pathlib import Path

INPUT_META = Path("datasets/slices/aviation_slice_v2_metadata.json")

def classify_linguistic(question: str) -> str:
    q = question.lower().strip()
    if q.startswith("why"):
        return "why"
    elif q.startswith("what"):
        return "what"
    elif q.startswith("how"):
        return "how"
    elif q.startswith("where"):
        return "where"
    return "other"

def main():
    if not INPUT_META.is_file():
        print(f"Error: Could not find {INPUT_META}")
        return

    with INPUT_META.open("r", encoding="utf-8") as f:
        dataset = json.load(f)

    print(f"Loaded {len(dataset)} QA pairs for auditing.\n")

    # -----------------------------
    # Audit 1: Answer Length Distribution
    # -----------------------------
    lengths = [len(a["text"]) for qa in dataset for a in qa.get("answers", [])]
    
    if lengths:
        avg_len = sum(lengths) / len(lengths)
        print("=== AUDIT 1: ANSWER LENGTH ===")
        print(f"Target Sweet Spot: ~20 - 120 chars")
        print(f"Average length: {avg_len:.1f} chars")
        print(f"Minimum length: {min(lengths)} chars")
        print(f"Maximum length: {max(lengths)} chars\n")
    else:
        print("=== AUDIT 1: ANSWER LENGTH ===")
        print("Error: No answers found in dataset.\n")

    # -----------------------------
    # Audit 2: Linguistic Question Type Breakdown
    # -----------------------------
    linguistic_types = [classify_linguistic(qa["question"]) for qa in dataset]
    type_counts = Counter(linguistic_types)
    
    print("=== AUDIT 2: QUESTION TYPE BREAKDOWN ===")
    print("Warning Threshold: >60% 'what' indicates span retrieval risk.")
    
    for q_type, count in type_counts.most_common():
        percentage = (count / len(dataset)) * 100
        warning = " ⚠️ HIGH RISK" if q_type == "what" and percentage > 60 else ""
        print(f"{q_type.capitalize():<6}: {count:>3} ({percentage:>4.1f}%){warning}")
    print()

    # -----------------------------
    # Audit 3: Context Dependency Check
    # -----------------------------
    print("=== AUDIT 3: CONTEXT DEPENDENCY (MANUAL REVIEW) ===")
    print("Ask yourself: Can this be answered WITHOUT reading the context?\n")
    
    random.seed(42)
    samples = random.sample(dataset, min(10, len(dataset)))
    
    for i, s in enumerate(samples, 1):
        q = s["question"]
        a = s["answers"][0]["text"] if s.get("answers") else "N/A"
        print(f"Sample {i} [ID: {s['id']}]")
        print(f"Q: {q}")
        print(f"A: {a}")
        print("-" * 40)

if __name__ == "__main__":
    main()