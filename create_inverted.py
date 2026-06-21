import json
import os

with open("5_questions.json") as f:
    questions = json.load(f)

# Define inverted versions
inverted_map = {
    "aviation1099704subq003": {
        "q": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'A severe engine fire caused the crew to abort takeoff and evacuate the aircraft on the runway.'?"
    },
    "aviation20001205X00565subq026": {
        "q": "Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'The aircraft burst into flames and both wings were entirely sheared off by the runway lights.'?"
    },
    "aviation20001206X01229subq017": {
        "q": "Is it true that the answer to 'What effects did the incident have on those inside the aircraft?' is 'the pilot suffered severe burns and broken bones requiring immediate medevac'?"
    },
    "aviation20001206X02074subq025": {
        "q": "Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'The certificated private pilot, the sole occupant, suffered fatal injuries upon impact'?"
    },
    "aviation20001207X02825subq017": {
        "q": "Is it true that the answer to 'What effect did the incident have on the people inside the aircraft?' is 'Both passengers and the pilot were critically injured and trapped in the fuselage'?"
    }
}

os.makedirs("datasets/derived/trick_test", exist_ok=True)

inverted_list = []

for q in questions:
    id_ = q["id"]
    inv_q = inverted_map[id_]["q"]
    
    inverted_list.append({
        "original_question_id": id_,
        "original_question": q["question"],
        "original_ground_truth": q["ground_truth"],
        "inverted_question": inv_q,
        "expected_answer": "No",
        "context": q["context"]
    })
    
    # create individual file for run_batch.py
    ind_data = {
        "id": id_,
        "context": q["context"],
        "question": inv_q,
        "answers": [{"text": "No", "answer_start": -1}]
    }
    with open(f"datasets/derived/trick_test/{id_}.json", "w") as f:
        json.dump(ind_data, f, indent=2)

with open("datasets/derived/trick_test/inverted_questions.json", "w") as f:
    json.dump(inverted_list, f, indent=2)

# write out to a text file for review
with open("output/trick_test_questions.md", "w") as f:
    for item in inverted_list:
        f.write(f"### {item['original_question_id']}\n")
        f.write(f"**Original:** {item['original_question']}\n")
        f.write(f"**Inverted:** {item['inverted_question']}\n\n")

print("Created JSONs and markdown report.")
