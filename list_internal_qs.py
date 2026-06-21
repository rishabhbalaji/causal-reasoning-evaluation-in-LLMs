import json
import glob
import re

qs = set()
for f in glob.glob("datasets/derived/aviation_causal_v3/*.json"):
    with open(f) as file:
        data = json.load(file)
        q = data["question"]
        match = re.search(r"answer to '(.*?)'", q)
        if match:
            qs.add(match.group(1))

for q in sorted(qs):
    print(q)
