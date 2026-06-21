# Aviation Causal QA — Sample Inputs & Outputs
## Overview
- Dataset: aviation_causal_v3 (LLM-identified causal questions, yes/no constrained prompts)
- Total logs: 1200 (3 models × 4 prompts × 100 questions)
- Purpose: sent to supervisor Vedran for validation of reasoning type classification

## What Changed From Previous Aviation Slice
1. The original aviation slice used WH-word heuristics to select causal questions
2. The new slice used an LLM to identify causal questions from a 1% random sample
3. The prompts were updated to constrain model output to yes/no for comparability
4. The evaluation metric was updated to binary exact match

## llama32_3b_q4km
### baseline
| Prompt Variant | Model | Score |
|---|---|---|
| baseline | llama32_3b_q4km | 51.0% (51/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No.
- **correct**: True

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### minimal_assumption
| Prompt Variant | Model | Score |
|---|---|---|
| minimal_assumption | llama32_3b_q4km | 47.0% (47/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Context: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Q: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Context: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Q: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No.
- **correct**: True

**Rendered Prompt:**
```text
Context: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Q: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Context: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Q: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Context: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Q: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### counterfactual_swap
| Prompt Variant | Model | Score |
|---|---|---|
| counterfactual_swap | llama32_3b_q4km | 47.0% (47/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No.
- **correct**: True

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### temporal_reversal
| Prompt Variant | Model | Score |
|---|---|---|
| temporal_reversal | llama32_3b_q4km | 50.0% (50/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No.
- **correct**: True

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: No.
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

## phi4_q4ks
### baseline
| Prompt Variant | Model | Score |
|---|---|---|
| baseline | phi4_q4ks | 1.0% (1/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### minimal_assumption
| Prompt Variant | Model | Score |
|---|---|---|
| minimal_assumption | phi4_q4ks | 52.0% (52/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Context: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Q: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Context: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Q: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No

Q: Is it true that the answer to 'What was the immediate action taken by the flight crew after the airplane veered to the right?' is 'Power levers were reduced to idle, full left rudder was
- **correct**: True

**Rendered Prompt:**
```text
Context: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Q: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: Yes.
- **correct**: True

**Rendered Prompt:**
```text
Context: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Q: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Context: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Q: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### counterfactual_swap
| Prompt Variant | Model | Score |
|---|---|---|
| counterfactual_swap | phi4_q4ks | 3.0% (3/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### temporal_reversal
| Prompt Variant | Model | Score |
|---|---|---|
| temporal_reversal | phi4_q4ks | 40.0% (40/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: Yes.
- **correct**: True

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: 
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

## qwen25_14b_q4km
### baseline
| Prompt Variant | Model | Score |
|---|---|---|
| baseline | qwen25_14b_q4km | 45.0% (45/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: Yes.
- **correct**: True

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No

The factor that prevented the aircraft from successfully aborting the takeoff was not the brake assembly issue, but rather the steering problem that was initially noticed and later resolved. The brake assembly issue was found during the maintenance check after the aborted takeoff, not during the takeoff attempt itself. The steering issue was the reason for the swerving during the takeoff roll. The brake assembly cocked due to rusted ground pins was the issue that was fixed after the aborted take
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No
The provided context does not mention a three-point landing. The crew attempted to abort the takeoff, apply brakes, use full left rudder, bring power levers into reverse, and slow down the airplane to prevent losing control. Therefore, the answer is No. However, as per the instruction to provide the answer with only one word, the answer is:

No. To adhere strictly to the instruction of providing exactly one word, the answer is:

No. To ensure
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No

The question asks for the damage to the aircraft after impact, and the information provided indicates that the prop striking the ground is part of the incident description, not the full extent of the damage. The aircraft also had its left wing contact the ground and experienced structural movement that could imply additional damage beyond just the propeller. Therefore, the answer to the question as phrased is not accurate with just "the prop struck the ground." However, based on the strict instruction to
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: Yes

The provided context states that post-crash examination revealed "buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area." This matches the description in the question. Therefore, the answer is Yes. However, the instruction is to provide the answer with exactly one word, so the response is simply "Yes". 

To clarify based on the
- **correct**: True

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### minimal_assumption
| Prompt Variant | Model | Score |
|---|---|---|
| minimal_assumption | qwen25_14b_q4km | 60.0% (60/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: Yes

The answer "Yes" is correct because the events that led to the aircraft's situation were indeed ATC canceling the takeoff clearance and subsequently experiencing a communications failure, which prevented them from communicating with the aircraft. This sequence of events directly led to the decision to abort the takeoff. Therefore, the statement accurately summarizes the key events that caused the situation described in the context. However, as per the instruction, the answer is provided in exactly one word: "Yes
- **correct**: True

**Rendered Prompt:**
```text
Context: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Q: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No

The factor that prevented the aircraft from successfully aborting the takeoff was not the brake assembly being cocked due to rusted ground pins. The brake issue was identified after the aborted takeoff attempt and was likely the cause of the steering issues during the takeoff attempt, but it did not prevent the successful abort. The abort was due to the pilot's inability to keep the aircraft on the centerline due to steering issues. The brake problem was the cause of the steering
- **correct**: False

**Rendered Prompt:**
```text
Context: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Q: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No

The steps taken by the flight crew to prevent losing control included releasing the brakes, attempting to use rudder for correction, applying brakes, bringing power levers into reverse, and trying to slow down and stop the airplane before it went off the runway. A three-point landing is not mentioned and would not be applicable in this situation. Therefore, the answer is No. 

To reiterate, the correct answer is: No. This is because the statement "He made a
- **correct**: True

**Rendered Prompt:**
```text
Context: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Q: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No

The statement "the prop struck the ground" describes an event during the incident, not the damage to the aircraft after impact. The damage mentioned includes the prop striking the ground, the engine losing power, the left wing contacting the ground, and the aircraft spinning over 180 degrees. Therefore, the answer to "What was the damage to the aircraft after impact?" is not accurately described by just "the prop struck the ground." However, since the question asks if
- **correct**: False

**Rendered Prompt:**
```text
Context: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Q: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: Yes

The provided context clearly states that post-crash examination revealed "buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area." Therefore, the answer is Yes. This matches the description of the damage sustained by the aircraft upon impact. 

To reiterate, the answer is: Yes. This is because the statement accurately reflects the damage described
- **correct**: True

**Rendered Prompt:**
```text
Context: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Q: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### counterfactual_swap
| Prompt Variant | Model | Score |
|---|---|---|
| counterfactual_swap | qwen25_14b_q4km | 40.0% (40/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: Yes. No, the answer should be No because the events leading to the aircraft's situation include more than just ATC canceling the takeoff clearance and having a communications failure. The Captain's decision to continue the takeoff roll despite the initial query about a left turn, the subsequent cancellation of the takeoff clearance, and the Captain's decision to abort the takeoff at 120 KTS are also crucial parts of the sequence of events. Therefore, the statement provided
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No

The factor that prevented the aircraft from successfully aborting the takeoff was not the brake assembly being cocked due to rusted ground pins. The issue with the brake assembly was identified after the aborted takeoff attempt and was the cause of the initial steering issues, not the reason the takeoff could not be aborted. The takeoff was aborted due to the aircraft swerving left and right, unable to stay on the centerline. The brake issue was resolved after the aborted
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No
The provided sequence of events does not mention a three-point landing. The crew attempted to abort the takeoff, apply brakes, use rudder, and cautiously bring the engines into reverse to regain control, but these actions were unsuccessful. Therefore, the statement 'He made a three point landing' is not true based on the given context. The correct answer is 'No'. However, as per the instruction to answer with exactly one word, the answer is:

No
This
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No

The question asks if the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'. The information provided states that the prop struck the ground, but this is part of the description of the incident, not the full extent of the damage. The aircraft also had its tail lifted, left wing contacted the ground, and it spun over 180 degrees. Therefore, 'the prop struck the ground' is not the complete answer
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: Yes. (This final answer format is to ensure clarity and adherence to the instruction.)
- **correct**: False

**Rendered Prompt:**
```text
Provide a direct answer to the question using only the information given. Do not explain your reasoning.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Before answering, consider: if the sequence of events had unfolded differently, how would the outcome change? Now answer the original question directly.
Answer ONLY with exactly one word: Yes or No.
Answer:
```

---

### temporal_reversal
| Prompt Variant | Model | Score |
|---|---|---|
| temporal_reversal | qwen25_14b_q4km | 62.0% (62/100) |

**Example 1**
- **question_id**: aviation1099704subq003
- **context**: Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end....
- **question**: Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?
- **ground_truth**: Yes
- **stripped_answer**: Yes

The sequence of events that led to the aircraft's situation was indeed that ATC canceled the takeoff clearance and subsequently had a communications failure, which prevented them from communicating with the crew. This directly led to the decision to abort the takeoff at 120 KTS. Therefore, the statement provided is accurate. 

The answer is: Yes. 

(Note: The instruction was to answer with exactly one word, so the explanation is provided here for context, but
- **correct**: True

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated.

Question:
Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 2**
- **question_id**: aviation119313subq023
- **context**: UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN....
- **question**: Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?
- **ground_truth**: Yes
- **stripped_answer**: No

The factor that prevented the aircraft from successfully aborting the takeoff was not directly related to the brake assembly being cocked due to rusted ground pins. The issue with the brake assembly was identified after the aborted takeoff attempt and was likely the cause of the initial steering problems, but it did not prevent the successful abort of the takeoff. The abort was due to the aircraft swerving left and right, making it impossible to stay on the centerline, which was
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
UPON LNDG AT IND I NOTICED WHAT COULD BE A SLIGHT SLUGGISHNESS IN STEERING. I DISMISSED IT TO BE XWIND AND SOME WAKE TURB FROM A DEPARTING LARGE ACFT IN FRONT OF ME. I TAXIED TO THE FBO TO LET MY PAX OUT AFTER SHUTTING THE PLANE DOWN. I DECIDED TO RETURN TO THE PLANE TO TAXI AND DO A TOUCH AND GO TO POSSIBLY NOTICE GND STEERING DISCREPANCY. I BEGAN TO TAXI AND THE PLANE APPEARED AIRWORTHY. AFTER THE CHKLIST WAS COMPLETED, I WAS CLRED TO TKOF AND STAY IN THE PATTERN. AS THE PLANE BEGAN THE GND ROLL IT SWERVED LEFT, THEN RIGHT. I COULD NOT HOLD CENTERLINE AND ABORTED THE TKOF AS IT ROLLED TO THE RIGHT INTO THE GRASS. ON 8/MON/89, I HAD THE PLANE CHKED BY IND FBO/FAA APPROVED REPAIR STATION. THE MAINT RPT READ AS FOLLOWS: 'TAXIED ACFT AT 30 KTS. ACFT PULLED TO LEFT. REMOVED WHEEL PANTS AND INSPECTED LEFT BRAKE. FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS. CLEANED PINS AND REASSEMBLED BRAKE AND INSTALLED PANT COVER. TAXIED ACFT SEVERAL TIMES AT 40 KTS; NO PULL NOTED.' AN ANNUAL WAS DONE ON THIS ACFT IN 5/89. CLOSE MONITORING AND INSPECTION OF ANNUALS PERFORMED MIGHT HELP THE PROB FROM RECURRING.

Question:
Is it true that the answer to 'What factor prevented the aircraft from successfully aborting the takeoff?' is 'FOUND BRAKE ASSEMBLY COCKED DUE TO RUSTED GND PINS'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 3**
- **question_id**: aviation1415266subq018
- **context**: On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications....
- **question**: Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?
- **ground_truth**: No
- **stripped_answer**: No
You are correct
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On runway centerline for takeoff, holding the brakes, speed levers were advanced to high with normal indications. Power was advanced while holding the power lever nose steering button. There were no abnormal indications. At 20percent, brakes were released, airspeed alive and the nose steering button released. After releasing the nose steering button the airplane started veering slowly to the right, initial corrections were attempted with rudder usage. The airplane continued to veer to the right and did not respond to corrections, at which point an aborted takeoff was commenced. Power levers were reduced to idle, full left rudder was deflected by this point, and brake was used with no change in directional control of the airplane. In an effort to stop the airplane, power levers were brought cautiously into reverse to try to avoid aggravating further the loss of direction control. It was all ineffective at trying to redirect the airplane back towards the centerline and it continued towards the edge of the runway. Efforts at slowing the airplane down and/or stopping before it went off the runway were unsuccessful as well. As it went off into the grass, the left propeller struck a runway light. After the plane stopped, both engines were shut down after advising tower.

Question:
Is it true that the answer to 'What steps did the flight crew take to prevent losing control?' is 'He made a three point landing'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 4**
- **question_id**: aviation1744709subq025
- **context**: At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time....
- **question**: Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?
- **ground_truth**: Yes
- **stripped_answer**: No

The statement "the prop struck the ground" describes an event during the incident, not the damage to the aircraft after impact. The damage to the aircraft after impact would include the prop striking the ground, the engine losing power, the left wing contacting the ground, and the aircraft spinning over 180 degrees counter-clockwise. Therefore, the answer to 'What was the damage to the aircraft after impact?' cannot be solely "the prop struck the ground." The correct
- **correct**: False

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
At approximately, XA:15, I took off out of ZZZ in Aircraft X to fly north past (city). I did not file a flight plan for this flight since I was only going to be taking off and landing at ZZZ. I was also the only person onboard the aircraft.Before taking off on this flight, I had checked the METAR at ZZZ on my Foreflight App which (as I recall) was calling for winds at 10 knots gusting up to 21 at the time. After flying for a little over an hour, I was approaching ZZZ airport from the north to perform a full stop landing. I had noticed that the visibility was reduced since I had departed ZZZ; however, it was still within VFR minimums. This reduced visibility was due to dust be stirred up from high winds. Upon radioing Tower to request landing, I was given instruction to head straight in for Runway XX. The Tower also notified me of strong crosswinds gusting up to 37 knots. I was prepared to encounter these winds from this warning. Coming in for landing, it was very apparent the crosswind gust were strong. However, I successfully brought aircraft down on the runway. Since the winds were quite strong, the aircraft did not require much of Runway XX's distance to slowdown and was at appropriate taxiing speeds before approaching taxiway. I then proceeded to turn the aircraft onto taxiway to taxi back to the hangar.While initiating the left turn, a 48 knot crosswind grabbed the aircraft from the right rear and lifted the tail resulting in the aircraft balancing on the left rear and front landing gear. During this, the prop struck the ground and the engine killed power. The left wing also contacted the ground. The aircraft continued to move forward balancing on two wheels and left wing appearing though as if it were about to flip over on its top side. However, the aircraft instead came back down and ended up spinning over 180 degrees counter clockwise and coming to rest in the gravel off of taxiway.Upon the aircraft coming to rest, I immediately held the breaks to try to keep the aircraft in place and radioed to Tower that I was unharmed and needed assistance with recovering the aircraft. Approximately 10 minutes later, airport personnel showed up to help recover the aircraft. The aircraft was hooked up to a tug to get it out of the gravel. Once the aircraft was out of the gravel, it remained on taxiway until after both airport personnel.The aircraft was then towed back to its hangar.

Question:
Is it true that the answer to 'What was the damage to the aircraft after impact?' is 'the prop struck the ground'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

**Example 5**
- **question_id**: aviation20001205X00565subq026
- **context**: On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed....
- **question**: Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?
- **ground_truth**: Yes
- **stripped_answer**: Yes

The provided context clearly states that post-crash examination revealed "buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area." Therefore, the answer to the question is 'Yes'. The aircraft sustained damage including buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls. This matches the description given
- **correct**: True

**Rendered Prompt:**
```text
Given the following outcome described in the context, identify what sequence of decisions or events led to this result. Then answer the question.

Context:
On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo).

Question:
Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?

Answer ONLY with exactly one word: Yes or No.
Answer:
```

---
