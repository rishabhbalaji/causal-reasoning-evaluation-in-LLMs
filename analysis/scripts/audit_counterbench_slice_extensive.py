#!/usr/bin/env python3
import json
import re
from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean
import math

# -----------------------------
# CONFIG
# -----------------------------

SLICE_META = Path("datasets/slices/counterbench_slice_v1_metadata.json")
FULL_DATA = Path("datasets/raw/counterbench_data_balanced_alpha_V1.json")

OUTPUT_REPORT = Path("analysis/reports/counterbench_slice_v1_audit.json")

# -----------------------------
# LOAD
# -----------------------------

def load_json(path):
    if not path.is_file():
        raise FileNotFoundError(path)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# -----------------------------
# UTIL
# -----------------------------

def normalize_question(q):
    return re.sub(r"\b[A-Z][a-zA-Z]+\b", "ENTITY", q).lower()

def entropy(counter):
    total = sum(counter.values())
    return -sum((v/total) * math.log2(v/total) for v in counter.values() if v > 0)

# -----------------------------
# BUILD RECORDS
# -----------------------------

def build_records():
    slice_meta = load_json(SLICE_META)
    full = load_json(FULL_DATA)

    lookup = {str(x["question_id"]): x for x in full}

    records = []
    for item in slice_meta:
        qid = str(item["question_id"])
        records.append(lookup[qid])

    return records, full

# -----------------------------
# AUDITS
# -----------------------------

def audit_distribution(records):
    return {
        "type": Counter(r["type"] for r in records),
        "answer": Counter(r["answer"].lower() for r in records)
    }

def audit_template_entropy(records):
    templates = [normalize_question(r["question"]) for r in records]
    counts = Counter(templates)

    return {
        "unique_templates": len(counts),
        "total": len(records),
        "entropy": entropy(counts),
        "top_templates": counts.most_common(3)
    }

def audit_lengths(records):
    q_lengths = [len(r["question"]) for r in records]
    ctx_lengths = [len(r["given_info"]) for r in records]

    return {
        "question_avg": mean(q_lengths),
        "question_min": min(q_lengths),
        "question_max": max(q_lengths),
        "context_avg": mean(ctx_lengths),
    }

def audit_type_answer_matrix(records):
    matrix = defaultdict(lambda: Counter())

    for r in records:
        matrix[r["type"]][r["answer"].lower()] += 1

    return {k: dict(v) for k, v in matrix.items()}

def audit_pattern_coverage(records):
    patterns = {
        "if_not": r"\bif not\b",
        "instead_of": r"\binstead of\b",
        "causes": r"causes"
    }

    compiled = {k: re.compile(v, re.IGNORECASE) for k, v in patterns.items()}

    coverage = defaultdict(int)

    for r in records:
        text = r["given_info"] + " " + r["question"]
        for name, pattern in compiled.items():
            if pattern.search(text):
                coverage[name] += 1

    return dict(coverage)

# -----------------------------
# COMPARISON WITH FULL DATASET
# -----------------------------

def compare_with_full(records, full):
    full_types = Counter(r["type"] for r in full)
    slice_types = Counter(r["type"] for r in records)

    return {
        "full_distribution": dict(full_types),
        "slice_distribution": dict(slice_types)
    }

# -----------------------------
# MAIN
# -----------------------------

def main():
    records, full = build_records()

    report = {
        "size": len(records),
        "distribution": audit_distribution(records),
        "template_analysis": audit_template_entropy(records),
        "lengths": audit_lengths(records),
        "type_answer_matrix": audit_type_answer_matrix(records),
        "pattern_coverage": audit_pattern_coverage(records),
        "dataset_comparison": compare_with_full(records, full)
    }

    # Ensure output dir exists
    OUTPUT_REPORT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    # -----------------------------
    # Console summary
    # -----------------------------
    print("\n=== EXTENSIVE AUDIT SUMMARY ===")

    print("\nSize:", report["size"])

    print("\nType Distribution:")
    for k, v in report["distribution"]["type"].items():
        print(f"  {k}: {v}")

    print("\nAnswer Distribution:")
    for k, v in report["distribution"]["answer"].items():
        print(f"  {k}: {v}")

    print("\nTemplate Analysis:")
    ta = report["template_analysis"]
    print(f"  Unique templates: {ta['unique_templates']}")
    print(f"  Entropy: {ta['entropy']:.4f}")

    print("\nPattern Coverage:")
    for k, v in report["pattern_coverage"].items():
        print(f"  {k}: {v}")

    print("\nReport saved to:", OUTPUT_REPORT)

# -----------------------------

if __name__ == "__main__":
    main()