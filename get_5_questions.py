import json

log_file = "logs/runs/aviation_causal_v3_binary_minimal_assumption_qwen25_14b_q4km.jsonl"
count = 0
results = []
with open(log_file, "r") as f:
    for line in f:
        data = json.loads(line)
        # some derived_questions might not have answers? Let's check "prediction" and "em"
        prediction = data.get("evaluation", {}).get("prediction", "")
        em = data.get("evaluation", {}).get("score", {}).get("em", 0)
        
        # let's find the ground truth from derived_question
        answers = data.get("output", {}).get("derived_question", {}).get("answers", [])
        gt = ""
        if answers:
            gt = answers[0].get("text", "")
            
        if not gt and em == 1:
            gt = prediction
            
        if gt.lower() == "yes" and prediction.lower() == "yes" and em == 1:
            results.append({
                "id": data["output"]["derived_question"]["id"],
                "question": data["output"]["derived_question"]["question"],
                "context": data["output"]["derived_question"]["context"],
                "ground_truth": gt,
            })
            count += 1
            if count == 5:
                break

with open("5_questions.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"Found {len(results)} questions.")
