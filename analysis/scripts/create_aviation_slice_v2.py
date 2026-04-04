#!/usr/bin/env python3
import json
import re
import logging
import random
from pathlib import Path
from typing import List, Dict, Any, Tuple

INPUT_DATASET = Path("datasets/raw/aviation_qa_v1.1.json")
OUTPUT_IDS = Path("datasets/slices/aviation_slice_v2_ids.json")
OUTPUT_META = Path("datasets/slices/aviation_slice_v2_metadata.json")

TARGET_SIZE = 100
MAX_PER_EVENT = 10
MAX_PER_CONTEXT = 1
MIN_Q_SIGNAL = 1

RAW_WHY = [r"\bwhy\b", r"\bcause\b", r"\breason\b", r"\blead\b", r"\bled\b", r"\bbecause\b", r"\bdue to\b"]
RAW_CONTEXT = [r"\bbecause\b", r"\bdue to\b", r"\bled to\b", r"\bresulted in\b", r"\bcaused\b", r"\bas a result\b"]

WHY_PATTERNS = [re.compile(p, re.IGNORECASE) for p in RAW_WHY]
CONTEXT_PATTERNS = [re.compile(p, re.IGNORECASE) for p in RAW_CONTEXT]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def is_trivial_answer(answer_text: str, context: str) -> bool:
    answer = answer_text.lower()
    context = context.lower()
    return any(
        phrase in context and phrase in answer
        for phrase in ["because", "due to", "as a result"]
    )

def classify_question(question: str) -> str:
    q = question.lower()
    if "why" in q:
        return "why"
    if any(k in q for k in ["cause", "reason", "led", "result", "due"]):
        return "causal"
    return "other"

def regex_count(text: str, compiled_patterns: List[re.Pattern]) -> int:
    if not text:
        return 0
    return sum(len(p.findall(text)) for p in compiled_patterns)

def score_qa(question: str, context: str, answers: List[Dict[str, Any]]) -> Dict[str, float]:
    q_signal = regex_count(question, WHY_PATTERNS)
    c_signal = regex_count(context, CONTEXT_PATTERNS)

    if answers:
        avg_len = sum(len(a.get("text", "")) for a in answers) / len(answers)
    else:
        avg_len = 100

    length_penalty = min(avg_len / 200.0, 0.2)
    score = (2.0 * q_signal) + (1.0 * c_signal) - length_penalty

    return {
        "score": score,
        "q_signal": q_signal,
        "c_signal": c_signal,
        "length_penalty": length_penalty,
    }

def iter_qas(dataset: Dict[str, Any]):
    for entry in dataset.get("data", []):
        event_category = entry.get("event_category", "unknown")
        for para in entry.get("paragraphs", []):
            context = para.get("context", "")
            for qa in para.get("qas", []):
                yield {
                    "id": qa.get("id"),
                    "question": qa.get("question", ""),
                    "context": context,
                    "answers": qa.get("answers", []),
                    "event_category": event_category,
                }

def main():
    if not INPUT_DATASET.is_file():
        logging.error(f"Input file not found: {INPUT_DATASET}")
        return

    logging.info(f"Loading dataset from {INPUT_DATASET}...")
    with INPUT_DATASET.open("r", encoding="utf-8") as f:
        dataset = json.load(f)

    logging.info("Scoring QA pairs. This may take a moment for ~364k items...")
    scored: List[Tuple[float, Dict[str, Any]]] = []

    for qa in iter_qas(dataset):
        metrics = score_qa(qa["question"], qa["context"], qa["answers"])
        qa_record = {**qa, **metrics}
        scored.append((metrics["score"], qa_record))

    logging.info(f"Successfully scored {len(scored)} QA pairs. Sorting deterministically...")
    scored.sort(key=lambda x: (-x[0], str(x[1]["id"])))

    TARGET_DISTRIBUTION = {
        "why": 30,
        "causal": 40,
        "other": 30,
    }

    logging.info("Applying diversity and quality constraints...")
    bucket_counts = {"why": 0, "causal": 0, "other": 0}
    selected = []
    per_event_count: Dict[str, int] = {}
    per_context_count: Dict[str, int] = {}

    for score, qa in scored:
        bucket = classify_question(qa["question"])
        
        if bucket_counts[bucket] >= TARGET_DISTRIBUTION[bucket]:
            continue

        if bucket in ["why", "causal"] and qa["q_signal"] < MIN_Q_SIGNAL:
            continue

        if bucket == "other" and qa["c_signal"] > 2:
            continue

        answers = qa["answers"]
        context = qa["context"]
        
        if answers and any(is_trivial_answer(a.get("text", ""), context) for a in answers):
            continue

        event = qa["event_category"]
        if per_event_count.get(event, 0) >= MAX_PER_EVENT:
            continue

        if per_context_count.get(context, 0) >= MAX_PER_CONTEXT:
            continue

        selected.append((score, {**qa, "bucket": bucket}))
        bucket_counts[bucket] += 1
        per_event_count[event] = per_event_count.get(event, 0) + 1
        per_context_count[context] = per_context_count.get(context, 0) + 1

        if len(selected) == sum(TARGET_DISTRIBUTION.values()):
            break

    random.seed(42)
    baseline_sample = random.sample(scored, TARGET_SIZE)

    baseline_avg_score = sum(s for s, _ in baseline_sample) / TARGET_SIZE
    selected_avg_score = sum(s for s, _ in selected) / len(selected)

    logging.info(f"Baseline avg score: {baseline_avg_score:.3f}")
    logging.info(f"Selected avg score: {selected_avg_score:.3f}")

    why_questions = [qa for _, qa in selected if "why" in qa["question"].lower()]
    logging.info(f"Explicit 'Why' questions in slice: {len(why_questions)}/{TARGET_SIZE}")

    scores = [score for score, _ in selected]
    logging.info(f"Score range: min={min(scores):.2f}, max={max(scores):.2f}")
    logging.info(f"Final bucket distribution: {bucket_counts}")

    logging.info("Preparing output files...")
    ids = [qa["id"] for _, qa in selected]

    metadata = [
        {
            "id": qa["id"],
            "event_category": qa["event_category"],
            "score": qa["score"],
            "q_signal": qa["q_signal"],
            "c_signal": qa["c_signal"],
            "length_penalty": qa["length_penalty"],
            "bucket": qa["bucket"],
            "context": qa["context"],
            "question": qa["question"],
            "answers": qa["answers"]
        }
        for _, qa in selected
    ]

    OUTPUT_IDS.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_IDS.open("w", encoding="utf-8") as f:
        json.dump(ids, f, indent=2)

    with OUTPUT_META.open("w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    logging.info(f"Success! Generated slice with {len(ids)} questions.")
    logging.info(f"Event categories represented: {len(per_event_count)}")

if __name__ == "__main__":
    main()