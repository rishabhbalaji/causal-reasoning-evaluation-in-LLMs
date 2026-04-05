"""Shared evaluation metrics for extractive QA tasks."""

import re
from collections import Counter
from typing import Optional


def normalize_text(text: Optional[str]) -> str:
    """
    Normalize text for evaluation:
    - Lowercase
    - Strip whitespace
    - Remove punctuation (non-alphanumeric or whitespace)
    - Collapse multiple spaces
    """
    if text is None:
        return ""
    
    # Lowercase and strip
    text = text.lower().strip()
    
    # Remove all characters that are not alphanumeric or whitespace
    text = re.sub(r"[^\w\s]", "", text)
    
    # Collapse multiple spaces into one
    text = re.sub(r"\s+", " ", text)
    
    return text


def f1_score(prediction: Optional[str], ground_truth: Optional[str]) -> float:
    """
    Compute token-level F1 score using standard QA F1 formula.
    """
    if prediction is None or ground_truth is None:
        return 0.0

    prediction_norm = normalize_text(prediction)
    ground_truth_norm = normalize_text(ground_truth)

    prediction_tokens = prediction_norm.split()
    ground_truth_tokens = ground_truth_norm.split()

    if not prediction_tokens or not ground_truth_tokens:
        return 0.0

    common_tokens = Counter(prediction_tokens) & Counter(ground_truth_tokens)
    num_same = sum(common_tokens.values())

    if num_same == 0:
        return 0.0

    precision = 1.0 * num_same / len(prediction_tokens)
    recall = 1.0 * num_same / len(ground_truth_tokens)
    f1 = (2 * precision * recall) / (precision + recall)

    return f1
