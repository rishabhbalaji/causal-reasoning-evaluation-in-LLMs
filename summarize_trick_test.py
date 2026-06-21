import json

with open("datasets/derived/trick_test/inverted_questions.json") as f:
    inverted_data = json.load(f)

# Build map of inverted questions
# The inverted questions in datasets/derived/trick_test/ have ID format 'id' 
# wait, looking back at create_inverted.py, the files were written with ID equal to id_. But the run output showed:
# [6/10] trick_aviation1099704subq003 — em: 1
# Let me double check what ID they were given.
