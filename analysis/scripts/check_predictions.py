#!/usr/bin/env python3
"""
Check prediction accuracy and empty predictions across all JSONL log files.
Handles malformed JSON gracefully.
"""
import json
import glob
from pathlib import Path

def safe_get(obj, *keys, default=None):
    """Safely traverse nested dict/list structures."""
    current = obj
    for key in keys:
        if isinstance(current, dict):
            current = current.get(key)
        else:
            return default
        if current is None:
            return default
    return current if current is not None else default

print(f"{'FILE':<55} {'CORRECT':>8} {'EMPTY':>7} {'ACC':>8}")
print("-" * 82)

for fpath in sorted(glob.glob("logs/runs/*.jsonl")):
    total, correct, empty = 0, 0, 0
    with open(fpath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
                # Skip non-dict entries (malformed JSON)
                if not isinstance(item, dict):
                    continue
                pred = safe_get(item, "evaluation", "prediction", default="")
                em = safe_get(item, "evaluation", "score", "em", default=0)
                correct += int(em or 0)
                # Check for None and empty string
                if pred is None or pred == "":
                    empty += 1
                total += 1
            except (json.JSONDecodeError, AttributeError, TypeError):
                # Skip malformed JSON lines
                continue
    
    acc = f"{correct/total*100:.1f}%" if total else "N/A"
    print(f"{Path(fpath).stem:<55} {correct:>5}/{total:<3} {empty:>5} empty  {acc:>6}")
