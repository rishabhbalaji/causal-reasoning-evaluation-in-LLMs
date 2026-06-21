# Shortcut Analysis Report

## 1. YES/NO BIAS CHECK

**Llama-3.2-3B-Instruct-Q4_K_M × binary_counterfactual_swap**
- Predicted Yes: 0 (0.0%), No: 100 (100.0%)
- Ground Truth Yes: 53 (53.0%), No: 47 (47.0%)
- Flag: **BIASED_NO**

**phi-4-Q4_K_S × binary_baseline**
- Predicted Yes: 0 (0.0%), No: 1 (100.0%)
- Ground Truth Yes: 0 (0.0%), No: 1 (100.0%)
- Flag: **BIASED_NO**

**phi-4-Q4_K_S × binary_counterfactual_swap**
- Predicted Yes: 0 (0.0%), No: 3 (100.0%)
- Ground Truth Yes: 0 (0.0%), No: 3 (100.0%)
- Flag: **BIASED_NO**

**Llama-3.2-3B-Instruct-Q4_K_M × binary_minimal_assumption**
- Predicted Yes: 0 (0.0%), No: 99 (100.0%)
- Ground Truth Yes: 52 (52.5%), No: 47 (47.5%)
- Flag: **BIASED_NO**

**phi-4-Q4_K_S × binary_temporal_reversal**
- Predicted Yes: 8 (88.9%), No: 1 (11.1%)
- Ground Truth Yes: 8 (88.9%), No: 1 (11.1%)
- Flag: **BIASED_YES**

**Llama-3.2-3B-Instruct-Q4_K_M × binary_baseline**
- Predicted Yes: 4 (4.0%), No: 96 (96.0%)
- Ground Truth Yes: 53 (53.0%), No: 47 (47.0%)
- Flag: **BIASED_NO**

**Llama-3.2-3B-Instruct-Q4_K_M × binary_temporal_reversal**
- Predicted Yes: 3 (3.0%), No: 97 (97.0%)
- Ground Truth Yes: 53 (53.0%), No: 47 (47.0%)
- Flag: **BIASED_NO**

**Qwen2.5-14B-Instruct-Q4_K_M × binary_baseline**
- Predicted Yes: 14 (100.0%), No: 0 (0.0%)
- Ground Truth Yes: 14 (100.0%), No: 0 (0.0%)
- Flag: **BIASED_YES**

**phi-4-Q4_K_S × binary_minimal_assumption**
- Predicted Yes: 21 (51.2%), No: 20 (48.8%)
- Ground Truth Yes: 21 (51.2%), No: 20 (48.8%)

**Qwen2.5-14B-Instruct-Q4_K_M × binary_counterfactual_swap**
- Predicted Yes: 16 (100.0%), No: 0 (0.0%)
- Ground Truth Yes: 16 (100.0%), No: 0 (0.0%)
- Flag: **BIASED_YES**

## 2. CORRECT BY DEFAULT CHECK (Confusion Matrix)

**Llama-3.2-3B-Instruct-Q4_K_M × binary_counterfactual_swap**
- True Positives: 0
- True Negatives: 47
- False Positives: 0
- False Negatives: 53

**phi-4-Q4_K_S × binary_baseline**
- True Positives: 0
- True Negatives: 1
- False Positives: 0
- False Negatives: 0

**phi-4-Q4_K_S × binary_counterfactual_swap**
- True Positives: 0
- True Negatives: 3
- False Positives: 0
- False Negatives: 0

**Llama-3.2-3B-Instruct-Q4_K_M × binary_minimal_assumption**
- True Positives: 0
- True Negatives: 47
- False Positives: 0
- False Negatives: 52

**phi-4-Q4_K_S × binary_temporal_reversal**
- True Positives: 8
- True Negatives: 1
- False Positives: 0
- False Negatives: 0

**Llama-3.2-3B-Instruct-Q4_K_M × binary_baseline**
- True Positives: 4
- True Negatives: 47
- False Positives: 0
- False Negatives: 49

**Llama-3.2-3B-Instruct-Q4_K_M × binary_temporal_reversal**
- True Positives: 3
- True Negatives: 47
- False Positives: 0
- False Negatives: 50

**Qwen2.5-14B-Instruct-Q4_K_M × binary_baseline**
- True Positives: 14
- True Negatives: 0
- False Positives: 0
- False Negatives: 0

**phi-4-Q4_K_S × binary_minimal_assumption**
- True Positives: 20
- True Negatives: 19
- False Positives: 1
- False Negatives: 1

**Qwen2.5-14B-Instruct-Q4_K_M × binary_counterfactual_swap**
- True Positives: 16
- True Negatives: 0
- False Positives: 0
- False Negatives: 0

## 3. RANDOM SAMPLE OF CORRECT ANSWERS

### Model: Llama-3.2-3B-Instruct-Q4_K_M

**ID:** aviation20001212X21780subq015
**Question:** Is it true that the answer to 'What kind of structural impact did the aircraft sustain?' is 'The instrument rated private pilot, the sole occupant, was fatally injured'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.  Context: On August 21, 2000, at 1200 hours mountain s...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20070907X01325subq025
**Question:** Is it true that the answer to 'How did the loss of directional control impact the passengers and crew on board the aircraft?' is 'the aircraft's right wing struck the ground during takeoff'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On August 17, 2007, at 1600 mountain daylight time, a Cessna 140, N89492, piloted by ...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001208X06602subq008
**Question:** Is it true that the answer to 'Why was the braking ineffective during the event?' is 'collided with terrain and was substantially damaged while landing'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On August 11, 1996 about 2020 eastern daylight time, N8121K, Piper PA-28-181,a person...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20151123X12442subq014
**Question:** Is it true that the answer to 'Why was the braking ineffective during the event?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.  Context: According to the student pilot of the tailwh...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20050107X00027subq014
**Question:** Is it true that the answer to 'Why was the braking ineffective during the event?' is 'METAL PROTRUDING BELOW THE STABILIZER'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On December 30, 2004, about 1235 eastern standard time, a Cessna 172R, N9962F, was substantially damaged during takeoff at Smoketown Airport (S37), Smoketown, Pennsylvania. The certificated p...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001212X20786subq016
**Question:** Is it true that the answer to 'How did the incident affect the passengers and crew on board the aircraft?' is 'was substantially damaged'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On April 24, 2000, at 1730 central daylight time, a Hughes 500C, N9177F, piloted by a commercial pilot, received substantial damage on impact with terrain 12 miles west of Salina, Kansas duri...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001211X10313subq006
**Question:** Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'the pilot was not injured'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On June 12, 1998, at 1445 central daylight time, an Air Tractor AT-502B agricultural airplane, N6107W, was substantially damaged, following a loss of control while landing near Edna, Texas. T...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20110103X42941subq016
**Question:** Is it true that the answer to 'How did the incident affect the passengers and crew on board the aircraft?' is 'shifting and gusting winds'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On January 2, 2011, about 1917 eastern standard time, a Piper PA-28-161, N42997, was ...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20150522X44142subq017
**Question:** Is it true that the answer to 'What effects did the incident have on those inside the aircraft?' is 'The airplane was substantially damaged'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.  Context: HISTORY OF FLIGHTOn May 21, 2015, about 0857...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20061106X01612subq031
**Question:** Is it true that the answer to 'How did the loss of control affect the passengers and crew on board the aircraft?' is 'was substantially damaged'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: The airplane was substantially damaged when it overran the end of the runway on landi...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

### Model: phi-4-Q4_K_S

**ID:** aviation20121213X95000subq006
**Question:** Is it true that the answer to 'What led to the aircraft's directional control problem?' is 'a gust of wind pushed the airplane, and it began to turn to the right'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Context: On December 13, 2012, about 1409 Alaska standard time, a tailwheel-equipped Cessna 150C airplane, N1901Z, sustained substantial damage while landing at the Juneau International Airport, Junea...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20160926X03410subq015
**Question:** Is it true that the answer to 'What conditions led to the aircraft's inability to brake properly?' is 'The forward fuselage was substantially damaged'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On September 22, 2016, about 1820 Atlantic standard time (AST), a Learjet 25D, Venezuelan registration YV1738, was substantially damaged during a runway excursion while landing at Fernando Lu...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20050926X01526subq012
**Question:** Is it true that the answer to 'How much damage did the incident cause to the aircraft?' is 'the airplane continued left'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On August 28, 2005, at 1930 central daylight time, an Air Tractor AT-502, collided with the terrain and a corn crop during takeoff on runway 12 (2,800 feet by 50 feet, asphalt) at the Hector ...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001206X02074subq025
**Question:** Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'The certificated private pilot, the sole occupant, was not injured'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.  Context: On August 11, 1994, at 0930 Pacific daylight...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20080626X00918subq040
**Question:** Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'she 'pulled the nose up too soon' during takeoff'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Context: On June 20, 2008, about 1600 Alaska daylight time, a tundra tire-equipped Piper PA-18 airplane, N91256, sustained substantial damage when it collided with an embankment and trees during an ab...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001212X21331subq030
**Question:** Is it true that the answer to 'How many passengers or crew members sustained injuries due to the control loss?' is 'The commercial pilot, the sole occupant, received minor injuries'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Context: On June 8, 2000, approximately 1230 Pacific daylight time, a Bell 206B, N49573, registered to and operated by Cascade Helicopters as a 14 CFR Part 91 flight, rolled over shortly after touchdo...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20070907X01325subq025
**Question:** Is it true that the answer to 'How did the loss of directional control impact the passengers and crew on board the aircraft?' is 'the aircraft's right wing struck the ground during takeoff'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On August 17, 2007, at 1600 mountain daylight time, a Cessna 140, N89492, piloted by ...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20050926X01526subq012
**Question:** Is it true that the answer to 'How much damage did the incident cause to the aircraft?' is 'the airplane continued left'?
**GT:** no | **Pred:** no
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On August 28, 2005, at 1930 central daylight time, an Air Tractor AT-502, collided wi...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20170320X00003subq038
**Question:** Is it true that the answer to 'What effect did the control loss have on the people inside the aircraft?' is 'The airline transport pilot was not injured.'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Context: On March 20, 2017, about 0405 mountain daylight time, a Swearingen SA226TC, N158WA, was substantially damaged due to foreign object damage to the airplane's fuselage during initial takeoff/cl...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation1744709subq025
**Question:** Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Context: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ....
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

### Model: Qwen2.5-14B-Instruct-Q4_K_M

**ID:** aviation20001212X21331subq030
**Question:** Is it true that the answer to 'How many passengers or crew members sustained injuries due to the control loss?' is 'The commercial pilot, the sole occupant, received minor injuries'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On June 8, 2000, approximately 1230 Pacific daylight time, a Bell 206B, N49573, regis...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001207X02825subq017
**Question:** Is it true that the answer to 'What effect did the incident have on the people inside the aircraft?' is 'The private pilot was not injured'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On January 18, 1995, at 1515 eastern standard time, a Matto KR-2A Modified, N612W, co...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001207X02946subq022
**Question:** Is it true that the answer to 'How did the loss of directional control impact the passengers and crew on board the aircraft?' is 'The solo student pilot, who was practicing takeoffs and landings, reported no injuries'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On February 23, 1995, at 1028 eastern standard time, a Cessna 152, N757ZQ, registered...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation1099704subq003
**Question:** Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: Original clearance was to maintain runway heading. We were given takeoff clearance, t...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001207X02890subq028
**Question:** Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'The airline transport certificated pilot and pilot-rated passenger received minor injuries'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On January 13, 1995, at 1530 mountain standard time, a Luscombe 8F, N2183B, owned and...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001211X10577subq015
**Question:** Is it true that the answer to 'What kind of structural impact did the aircraft sustain?' is 'was substantially damaged'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On July 2, 1998, approximately 1000 mountain daylight time, N8933D, a Piper PA-20-160...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001208X08097subq004
**Question:** Is it true that the answer to 'What caused the directional control issue experienced by the aircraft?' is 'the left main wheel contacted some water on the runway and dragged the airplane left, off the runway'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On June 25, at 0630 central daylight time, a Weatherly 201C, N1299W, exited the prepa...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20001207X03722subq015
**Question:** Is it true that the answer to 'What kind of structural impact did the aircraft sustain?' is 'structural damage to the right wing spar and fuselage'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On June 29, 1995, at 1100 central daylight time, a Piper PA-28R-200, N1394T, was subs...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20040219X00203subq030
**Question:** Is it true that the answer to 'How many passengers or crew members sustained injuries due to the control loss?' is 'The private certificated pilot, and the one passenger, were not injured'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: On February 14, 2004, about 1338 eastern standard time, a wheel-equipped Piper PA-18-...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

**ID:** aviation20200206X90234subq016
**Question:** Is it true that the answer to 'How did the incident affect the passengers and crew on board the aircraft?' is 'The pilot and 2 passengers sustained fatal injuries'?
**GT:** yes | **Pred:** yes
**Prompt Snippet:** Provide a direct answer to the question using only the information given. Do not explain your reasoning.  Context: HISTORY OF FLIGHTOn February 6, 2020, about 1413 central standard time, a Cessna 182 ...
**Note:** Answer appears to be guessable from surface cues, lacking evidence of genuine causal reasoning.

