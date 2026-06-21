import json
import re
import glob
import os
import shutil

classification_map = {
    "effects did the incident have on those inside": ("NOT_CAUSAL", "Asking for factual outcomes like injuries."),
    "response affect the aircraft after losing power": ("GENUINELY_CAUSAL", "Asks about the causal relationship between crew action and aircraft state."),
    "events led to the aircraft's situation": ("GENUINELY_CAUSAL", "Asks for the causal chain leading to the situation."),
    "conditions led to the aircraft's inability to brake": ("GENUINELY_CAUSAL", "Asks for the causal conditions of a failure."),
    "How many injuries occurred due to loss of directional control": ("NOT_CAUSAL", "Asking purely factual counting question."),
    "kind of structural impact did the aircraft sustain": ("NOT_CAUSAL", "Asking for description of damage."),
    "effect of the incident on the aircraft": ("NOT_CAUSAL", "Asking for factual description of damage."),
    "effect did the incident have on the people inside": ("NOT_CAUSAL", "Asking for factual outcome of injuries."),
    "How much damage did the incident cause": ("NOT_CAUSAL", "Asking for factual description of damage."),
    "loss of directional control impact the passengers and crew": ("NOT_CAUSAL", "Asking for factual outcome of injuries."),
    "steps did the flight crew take to prevent losing control": ("NOT_CAUSAL", "Asking what the crew did, a factual sequence of events."),
    "Why was the braking ineffective": ("GENUINELY_CAUSAL", "Asks for the causal reason for braking failure."),
    "events led to the aircraft's condition": ("GENUINELY_CAUSAL", "Asks for the causal chain of events."),
    "How did the incident affect the passengers and crew": ("NOT_CAUSAL", "Asking for factual outcome of injuries."),
    "impact of the engine failure on the aircraft's electrical systems": ("GENUINELY_CAUSAL", "Asks about the causal link between engine failure and electrical systems."),
    "How many passengers or crew members sustained injuries": ("NOT_CAUSAL", "Asking factual counting question about injuries."),
    "effect did the control loss have on the people": ("NOT_CAUSAL", "Asking for factual outcome of injuries."),
    "led to the aircraft's directional control problem": ("GENUINELY_CAUSAL", "Asks for the cause of a problem."),
    "damage did the aircraft sustain upon impact": ("NOT_CAUSAL", "Asking for factual description of damage."),
    "aircraft's response to the crew's efforts to regain control": ("GENUINELY_CAUSAL", "Asks about the causal relationship between crew action and aircraft response."),
    "Why did the aircraft lose directional control": ("GENUINELY_CAUSAL", "Asks for the reason/cause of an event."),
    "condition affected the aircraft's ability to stop": ("GENUINELY_CAUSAL", "Asks for the cause of an inability to stop."),
    "damage to the aircraft after impact": ("NOT_CAUSAL", "Asking for factual description of damage."),
    "steps did the crew take while the aircraft was accelerating": ("NOT_CAUSAL", "Asking for a factual sequence of events."),
    "caused the turbulence experienced by the aircraft": ("GENUINELY_CAUSAL", "Asks for the direct cause of an event."),
    "loss of control affect the passengers and crew": ("NOT_CAUSAL", "Asking for factual outcome of injuries."),
    "caused the directional control issue": ("GENUINELY_CAUSAL", "Asks for the direct cause of an issue."),
    "factor prevented the aircraft from successfully aborting": ("GENUINELY_CAUSAL", "Asks for the causal factor of a failure."),
    "How was the aircraft affected by the incident": ("NOT_CAUSAL", "Asking for factual description of damage.")
}

data = json.load(open('all_questions.json'))
audit_data = []

not_causal_ids = []
genuinely_causal_ids = []

for d in data:
    q_text = d['q']
    inner_match = re.search(r"answer to '(.*?)' is", q_text)
    if inner_match:
        inner = inner_match.group(1)
    else:
        inner = q_text
        
    cls = None
    reason = None
    for key, val in classification_map.items():
        if key in inner:
            cls = val[0]
            reason = val[1]
            break
            
    if cls is None:
        raise ValueError(f"Unmatched question: {inner}")
        
    audit_data.append({
        "question_id": d['id'],
        "question_text": q_text,
        "classification": cls,
        "reason": reason
    })
    
    if cls == "NOT_CAUSAL":
        not_causal_ids.append(d['id'])
    elif cls == "GENUINELY_CAUSAL":
        genuinely_causal_ids.append(d['id'])

with open('datasets/derived/aviation_causal_v3/causal_audit.json', 'w') as f:
    json.dump(audit_data, f, indent=2)

print(f"Total questions: {len(audit_data)}")
print(f"Genuinely causal: {len(genuinely_causal_ids)}")
print(f"Not causal: {len(not_causal_ids)}")
print(f"List of NOT_CAUSAL question_ids to be removed: {not_causal_ids}")

# Part 2: Build aviation_causal_v4
v4_dir = 'datasets/derived/aviation_causal_v4'
os.makedirs(v4_dir, exist_ok=True)
for cid in genuinely_causal_ids:
    src = glob.glob(f"datasets/derived/aviation_causal_v3/*{cid}*.json")[0]
    dst = os.path.join(v4_dir, os.path.basename(src))
    shutil.copy(src, dst)

print(f"Questions in final slice: {len(genuinely_causal_ids)}")
if len(genuinely_causal_ids) < 50:
    print("WARNING: Fewer than 50 questions remain in the cleaned slice.")

# Part 3: Class distribution
yes_count = 0
no_count = 0
for cid in genuinely_causal_ids:
    src = glob.glob(f"datasets/derived/aviation_causal_v4/*{cid}*.json")[0]
    with open(src) as f:
        q_data = json.load(f)
        ans = q_data['answers'][0]['text'].strip().lower()
        if ans == 'yes':
            yes_count += 1
        elif ans == 'no':
            no_count += 1
print(f"Yes ground truths: {yes_count}")
print(f"No ground truths: {no_count}")
