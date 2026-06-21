import json
from experiment.adapters.extraction_utils import extract_yes_no

with open('logs/runs/aviation_phi4_q4ks_v1.jsonl', 'r') as f:
    for line in f:
        d = json.loads(line)
        if d['output']['derived_question']['id'] == 'aviation20181119X93520subq028':
            raw = d.get('evaluation', {}).get('extraction', {}).get('raw_stdout', '')
            if not raw: raw = d.get('output', {}).get('stdout', '')
            
            old_extractor_logic_stripped = d.get('evaluation', {}).get('extraction', {}).get('stripped', '')
            new_extractor_res = extract_yes_no(raw)
            print("Raw Model Output verbatim:")
            print(repr(raw))
            print("Old Extractor would have returned:")
            print(repr(old_extractor_logic_stripped))
            print("New extract_yes_no() returns:")
            print(repr(new_extractor_res))
            break
