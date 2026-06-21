import json
import os
import glob
import re

input_dir = "datasets/derived/aviation_causal_v3"
output_dir = "datasets/derived/aviation_causal_v4"
audit_file = os.path.join(output_dir, "quality_audit.json")

os.makedirs(output_dir, exist_ok=True)

audit_results = []
keep_count = 0

def is_causal(q_internal):
    q_lower = q_internal.lower()
    
    # Rejections
    if "how did" in q_lower and ("affect" in q_lower or "impact" in q_lower):
        return False, "Asks about factual effects/impacts rather than causes."
    if "how many injuries" in q_lower or "how many passengers" in q_lower:
        return False, "Asks for factual injury counts."
    if "how much damage" in q_lower or "what was the damage" in q_lower or "what kind of damage" in q_lower or "what kind of structural impact" in q_lower:
        return False, "Asks for factual description of damage."
    if "what effect" in q_lower or "what effects" in q_lower or "how was the aircraft affected" in q_lower or "what was the effect" in q_lower or "what was the impact" in q_lower:
        return False, "Asks for factual effects/results."
    if "what steps did" in q_lower:
        return False, "Asks for factual sequence of actions."
    if "what was the aircraft" in q_lower and "affected" not in q_lower and "impact" not in q_lower:
        return False, "Asks for factual state or description."
    if "what condition affected" in q_lower:
        # A bit ambiguous, let's treat it as factual state, or maybe causal?
        return False, "Asks for factual condition affecting rather than explicit cause."
        
    # Keeps
    if "what caused" in q_lower:
        return True, "Explicitly asks for a cause."
    if "why" in q_lower:
        return True, "Explicitly asks for a reason/cause."
    if "led to" in q_lower:
        return True, "Asks for conditions or events that caused the outcome."
    if "what factor" in q_lower:
        return True, "Asks for a causal factor."
        
    return False, "Does not explicitly ask for a cause or reason."

for fpath in sorted(glob.glob(os.path.join(input_dir, "*.json"))):
    with open(fpath) as f:
        data = json.load(f)
        
    q = data["question"]
    match = re.search(r"answer to '(.*?)'", q)
    if match:
        internal_q = match.group(1)
    else:
        internal_q = q
        
    keep, reason = is_causal(internal_q)
    
    audit_results.append({
        "question_id": data["id"],
        "question_text": q,
        "keep": keep,
        "reason": reason
    })
    
    if keep:
        keep_count += 1
        with open(os.path.join(output_dir, os.path.basename(fpath)), "w") as out_f:
            json.dump(data, out_f, indent=2)

with open(audit_file, "w") as f:
    json.dump(audit_results, f, indent=2)

with open("output/aviation_causal_v4_report.txt", "w") as f:
    f.write(f"Kept {keep_count} out of {len(audit_results)} questions.\n\n")
    f.write("Rejected questions:\n")
    for res in audit_results:
        if not res["keep"]:
            f.write(f"- {res['question_id']}:\n  Question: {res['question_text']}\n  Reason: {res['reason']}\n\n")

print("Filtering complete. Report saved to output/aviation_causal_v4_report.txt.")
