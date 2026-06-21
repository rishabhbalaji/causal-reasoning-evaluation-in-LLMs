import json

snippets = [
    {
        "title": "A.2.1_prompt_baseline.png (Baseline prompt)",
        "lang": "text",
        "content": """Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Answer ONLY with exactly one word: Yes or No.
Answer:"""
    },
    {
        "title": "A.2.2_prompt_minimal_assumption.png (Minimal Assumption prompt)",
        "lang": "text",
        "content": """Context: {{CONTEXT}}

Q: {{QUESTION}}
Answer ONLY with exactly one word: Yes or No.
Answer:"""
    },
    {
        "title": "A.2.3_prompt_counterfactual_swap.png (Counterfactual Swap prompt)",
        "lang": "text",
        "content": """Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:"""
    },
    {
        "title": "A.2.4_prompt_temporal_reversal.png (Temporal Reversal prompt)",
        "lang": "text",
        "content": """Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Answer ONLY with exactly one word: Yes or No.
Answer:"""
    },
    {
        "title": "A.3.1_example_copa.png (COPA example)",
        "lang": "json",
        "content": """{
  "id": "copa_val_0",
  "context": "The man turned on the faucet.",
  "question": "Which option is the most likely effect?",
  "choices": [
    "The toilet filled with water.",
    "Water flowed from the spout."
  ],
  "choice_1": "The toilet filled with water.",
  "choice_2": "Water flowed from the spout.",
  "label": 1,
  "meta": {
    "question_type": "effect"
  }
}"""
    },
    {
        "title": "A.3.2_example_causalbench.png (CausalBench example)",
        "lang": "json",
        "content": """{
  "id": "causalbench_val_0000",
  "context": "Imagine a self-contained, hypothetical world with only the following conditions, and without any unmentioned factors or causal relationships: CEO has a direct effect on director and having visited England. Having visited England has a direct effect on employee. Director has a direct effect on employee. We know that CEO's decision to fire the employee causes not having visited England and director signing the termination letter. having visited England and director signing the termination letter causes employee being fired. We observed the CEO decides to retain the employee.",
  "question": "Would changing “having visited England” to “not having visited England” automatically lead to the employee being fired?",
  "ground_truth": "No",
  "meta": {
    "bucket": "A_directional",
    "slice_version": "causalbench_l1_v2_strict",
    "sampling_strategy": "2D_stratified_exclusive"
  }
}"""
    },
    {
        "title": "A.3.3_example_counterbench.png (CounterBench example)",
        "lang": "json",
        "content": """{
  "id": "counterbench_val_0000",
  "given_info": "We know that Glent causes Razz, Razz causes Pex, Pex causes Zurn, Zurn causes Melf, Melf causes Crip, Crip causes not Flen, Flen causes Tork, and Tork causes Zlim.",
  "question": "Would Zlim occur if not Glent instead of Glent?",
  "ground_truth": "yes",
  "meta": {
    "type": "basic",
    "question_id": "240"
  }
}"""
    },
    {
        "title": "A.3.4_example_aviationqa.png (Aviation QA example)",
        "lang": "json",
        "content": """{
  "id": "aviation1352140subq001",
  "context": "On visual approach from the northeast to land I was handed off from Approach to Tower. ATIS information Zulu was current and as I recall, ATIS winds were reported at 170 at 15 gusting to 25. Tower instructed me to report a 3-mile left base for runway 17, which I did. When I did, tower informed me that 'winds are all over the place' and asked me if I would prefer runway 22. I recall the wind check at that time as approximately 190 at 20-something gusting to 20-something. At a 30 degree crosswind (190 to 220) I determined the crosswind component to be between 12 and 15 knots, which is less than the aircraft's 18 knot limit. I chose runway 22 because it is longer than 17. Soon after landing, on rollout a very strong gust from the left occurred. I must have overcorrected which caused the aircraft to leave the runway, to the left. I still had substantial airspeed and 20 degrees of flaps still deployed, so I chose to apply full power, take off, and do a go around. Tower asked if I thought there was any aircraft damage and I replied that I didn't think so. Tower then reported that the winds were variable and 'back and forth' - 180 at 20-ish gusting to 25 at the moment, so I chose runway 17, then landed normally. I discovered the passenger side front side window had been broken in the upper-rear corner. No other damage was apparent, and there were no injuries. Tower phone called me about 1/2 hour later to inform me that on rollout I had collided or ran over one runway edge light (this is possibly what broke the window). In hindsight, when initially offered the choice of runway 22 or 17, and while on final approach, I should have requested several wind checks because the wind was variable and shearing slightly. Due to the gusting conditions I stopped flap deployment at 20 degrees and added 1/2 of the gust factor (which was about 25/2=12 knots). My approach speed was about 80 knots which was probably too fast and caused more float than desired, and made the rollout more lengthy and difficult to control. On the other hand, with less speed upon leaving the runway, I would have been too slow to add power and get airborne again. The resulting rollout off the runway may have resulted in possible injuries and substantially more aircraft damage.Perhaps I should have just gone around initially, in hopes of lesser wind on a subsequent approach, however, my initial landing itself was reasonable, it was the gust at a higher-than-desirable rollout speed that caused the problem. This emphasizes the importance of appropriate, stable final approach speeds during very windy conditions, and maintaining high vigilance and crosswind corrections AFTER touchdown and on rollout and taxi.Other nearby airports were reporting equally strong and gusty wind conditions, so diverting to any of them may not have resulted in any better outcome.",
  "question": "Why did the pilot abort the landing?",
  "answers": [
    {
      "text": "a very strong gust from the left occurred. I must have overcorrected which caused the aircraft to leave the runway, to the left",
      "answer_start": 709
    }
  ],
  "event_category": "Aircraft encounters wind shear during approach or landing"
}"""
    },
    {
        "title": "A.3.5_example_aviationcausalv3.png (Aviation Causal v3 example)",
        "lang": "json",
        "content": """{
  "id": "aviation1099704subq003",
  "context": "Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.",
  "question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?",
  "answers": [
    {
      "text": "Yes",
      "answer_start": -1
    }
  ],
  "event_category": "ATC event during take-off"
}"""
    },
    {
        "title": "A.4.1_yaml_full_config.png (YAML full config)",
        "lang": "yaml",
        "content": """experiment_name: aviation_causal_v3_binary_baseline_qwen25_14b_q4km
model:
  name: qwen2.5-14b-instruct
  file: models/gguf/Qwen2.5-14B-Instruct-Q4_K_M.gguf
  quantisation: Q4_K_M
data:
  dataset_type: aviation
  dataset_path: datasets/raw/aviation_qa_v1.1.json
  derived_question_path: datasets/derived/aviation_causal_v3
prompt:
  template_path: prompts/active/aviation_binary_baseline.txt
sampling:
  max_tokens: 96
logging:
  output_dir: logs/runs/aviation_causal_v3_binary_baseline_qwen25_14b_q4km.jsonl
runtime:
  timeout_seconds: 900"""
    },
    {
        "title": "A.5.1_system_dashboard.png (System dashboard)",
        "lang": "bash",
        "content": """watch -n1 'python3 -c "
import glob, json, os
files = glob.glob(\\"logs/runs/*.jsonl\\")
if not files:
    print(\\"No logs found.\\")
    exit(0)
progress, latest, accuracy = [], [], []
for f in sorted(files):
    fname = os.path.basename(f)
    name = fname.replace(\\".jsonl\\", \\"\\")
    with open(f, \\"r\\", encoding=\\"utf-8\\") as file:
        lines = [l.strip() for l in file if l.strip()]

    c = len(lines)
    progress.append(f\\"{c}/100  {fname}\\")

    if c > 0:
        # Latest EM
        last_d = json.loads(lines[-1])
        score = last_d.get(\\"evaluation\\", {}).get(\\"score\\")
        em = score.get(\\"em\\", \\"?\\") if isinstance(score, dict) else score
        latest.append(f\\"em={em}  {name}\\")

        # Complete Accuracy
        s = 0
        for l in lines:
            sc = json.loads(l).get(\\"evaluation\\", {}).get(\\"score\\")
            s += sc.get(\\"em\\", 0) if isinstance(sc, dict) else (int(sc) if sc is not None else 0)
        accuracy.append(f\\"{s}/{c} ({s/c:.1%})  {name}\\")
print(\\"=== Progress ===\\\\n\\" + \\"\\\\n\\".join(progress))
print(\\"\\\\n=== Latest EM scores ===\\\\n\\" + \\"\\\\n\\".join(latest))
print(\\"\\\\n=== Complete EM Accuracy ===\\\\n\\" + \\"\\\\n\\".join(accuracy))
"'"""
    },
    {
        "title": "A.6.1_llm_causal_identification_prompt.png (Causal ID regex rules)",
        "lang": "python",
        "content": """def classify_causal(q_text):
    text = q_text.lower()
    
    # Causal patterns
    causal_patterns = [
        (r'\\bwhy\\b', "The question explicitly asks for a reason or explanation using 'why'."),
        (r'\\bcause(d|s)?\\b', "The question explicitly asks about the cause of an event."),
        (r'\\breason(s)?\\b', "The question asks for the reason behind an occurrence."),
        (r'\\bdue to\\b', "The question asks what an event was due to."),
        (r'\\bwhat would\\b.*\\bhappen\\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\\bwhat if\\b', "The question poses a counterfactual or hypothetical scenario."),
        (r'\\bresult(ed)? in\\b', "The question asks about what an action resulted in."),
        (r'\\bled to\\b', "The question explores what previous events led to an outcome."),
        (r'\\bcontribut(ed|ing)? factor(s)?\\b', "The question asks for factors that contributed to an event."),
        (r'\\bimpact(ed)?\\b', "The question asks about the impact or effect of an event."),
        (r'\\beffect(s)?\\b', "The question asks about the effect of an event."),
        (r'\\bhow did\\b.*\\b(affect|impact)\\b', "The question asks about the impact or effect of an event."),
        (r'\\binfluence(d)?\\b', "The question asks about what influenced an event."),
        (r'\\bpurpose of\\b', "The question asks for the underlying purpose or mechanism of an action."),
        (r'\\bprevent(ed)?\\b', "The question asks about preventing an event, involving a causal mechanism.")
    ]
    
    for pattern, reason in causal_patterns:
        if re.search(pattern, text):
            return True, reason
            
    return False, "The question asks for a factual detail rather than a causal mechanism." """
    }
]

with open('thesis_code_snippets.md', 'a') as f:
    f.write('\n\n---\n\n## Appendix Raw Code Snippets for Screenshots\n\n')
    for item in snippets:
        f.write(f"### {item['title']}\n")
        f.write(f"```{item['lang']}\n")
        f.write(item['content'])
        f.write("\n```\n\n")

print("Done appending to thesis_code_snippets.md")
