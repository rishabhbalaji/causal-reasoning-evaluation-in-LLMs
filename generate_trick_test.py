import json
import os

q1_ctx = """Original clearance was to maintain runway heading. We were given takeoff clearance, the Captain transferred aircraft control to me. As I began the takeoff roll, the Captain queried ATC about a left turn out some time after departure due to a weather cell 10 miles off the departure end. Tower Controller stated he would coordinate that. As we passed through 80 KTS, and as the Captain called '80 KTS' the Tower Controller canceled our takeoff clearance. The Captain told ATC we don't need the turn right away, and asked if we could continue. Tower did not respond. Captain queried the Tower again whether they wanted us to continue straight out since a turn wasn't immediately needed or stop the takeoff. Tower still did not respond. Not having a takeoff clearance anymore, the Captain called 'Abort, I have control' at 120 KTS and performed a smooth and gradual abort, with no aggressive braking or reverse thrust, due to the long length of the runway. I advised Tower that we were aborting takeoff, but still received no response. We slowed to taxi speed and turned left onto taxiway. At this time we heard a mic repeatedly being keyed on the Tower frequency, with no voice. We then heard another voice on the frequency asking us for radio checks 2 or 3 times. The Tower then was able to communicate with us and stated they were having communication problems. They instructed us to taxi back to for departure. I advised that we would need at least 15 minutes for brake stabilization and cooling. We stopped to call Dispatch to advise of the rejected takeoff and to speak with maintenance control. I spoke with the passengers and flight attendants while the Capt spoke with maintenance control, explained what happened and what we did, and that the hottest brake temp was the right-inboard brake which peaked at 7 and was already decreasing. Maintenance advised that no inspections were necessary. Capt then coordinated with Dispatch to rework our fuel requirements, and we then departed. Tower handed us off to departure, never having explained what had happened, other than their communications failure. The remainder of the flight was uneventful. We rejected takeoff at 120 KTS on an ungrooved, wet runway. ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us. We could have aborted earlier as soon as ATC issued the instruction. We also could have refused the takeoff clearance until a turnout had been coordinated."""
q2_ctx = """On April 15, 1999, approximately 1105 Pacific daylight time, a Cessna 177, N3564F, registered to and being flown by a student pilot, was substantially damaged during a hard landing and subsequent loss of directional control, while landing at the Auburn Municipal airport, Auburn, Washington. The pilot was uninjured. No flight plan had been filed and visual meteorological gusty wind conditions prevailed. The flight, which was a student solo, was to have been operated under 14CFR91, and originated from the Auburn airport approximately 1045. The student pilot reported that after taking off and remaining in the pattern at Auburn he 'noticed that the air had become considerably rougher' so he departed to the operating area. After about 15 minutes he returned and executed an approach to runway 16. He reported that upon entering the pattern he noted that he 'was really getting bounced around' and that 'the winds had picked up considerably and seemed to be continuously changing directions.' Dissatisfied with his first approach, he executed a go-around and set up for a second approach utilizing less flap extension and a higher power setting and approach speed. The student pilot reported that 'when I was about to touch down, a very strong crosswind gust from the east seemed to lift the plane upward and to the right.' Perceiving that he had insufficient runway available for another go-around, he chose to commit to a landing and 'the aircraft landed very hard and bounced very high' and he 'had much difficulty trying to maintain directional control as the winds kept tossing (me) around.' The aircraft departed the right side of the runway, during which the propeller struck a runway light. Post crash examination revealed buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls where the aircraft's tail skid had been impacted and forced up into the tailcone area.Winds at Seattle-Tacoma International airport (eight nautical miles north-northwest of the Auburn airport) at 1056 local time were reported as from 350 degrees magnetic at 13 knots. The winds one hour later were reported as 010 degrees magnetic at 12 knots gusting to 20 knots.Winds at the Renton airport (ten nautical miles north of the Auburn airport) at 1053 local time were reported as from 290 degrees magnetic at 18 knots. The winds one hour later were reported as 030 degrees magnetic at 12 knots gusting to 22 knots.The student pilot reported an approximate total of 41 hours of flight time (39 hours in the Cessna 177) of which a total of 4 hours were pilot-in-command (solo)."""
q3_ctx = """On May 5, 1994, at 1015 central daylight time, an Airtractor AT- 402, N91966, operated by Dennis E. McGarity, collided with the terrain following a loss of engine power on takeoff from the Sikeston Airport, Sikeston, Missouri. The accident occurred at the initiation of the CFR 14 Part 137 agricultural application flight. Visual meteorological conditions prevailed and no flight plan was filed. The airplane was substantially damaged and the pilot was not injured. The flight was to have originated at the time of the accident.The pilot reported that immediately after lifting off the runway, a total loss of engine power occurred. He stated the airplane 'pitched violently nose down' and collided with the terrain off the left side of the runway. The airplane was loaded with 25 gallons of PROWL Herbicide mixed with 315 gallons of water when the accident occurred. A chemical spill did occur. Post accident inspection by Federal Aviation Administration Inspectors revealed there was internal engine damage.The engine, a Pratt and Whitney PT-6A, was removed and taken to Aviall, Inc., for inspection under the observation of FAA Inspectors. During the inspection, it was determined that an internal failure of the engine had occurred. Compressor and power turbine blades were then shipped to Aviall's Metallurgical Laboratory for further inspection. This inspection revealed, 'One C.T. blade had fractured through the airfoil in high cycle fatigue. The nature of the origin could not be determined. The remainder of the C.T. blades had fractured in tensile overload.' See attached inspection report."""
q4_ctx = """On August 11, 1994, at 0930 Pacific daylight time, a Piper PA28R- 200, N4374X, sustained a main landing gear collapse following a loss of directional control on landing at the Fresno, California, airport. The aircraft slid off the runway and collided with runway lights, damaging the right wing and horizontal stabilizer. The aircraft was owned and operated by the pilot and was on a personal cross-country flight. Visual meteorological conditions prevailed at the time and no flight plan was filed. The aircraft sustained substantial damage. The certificated private pilot, the sole occupant, was not injured. The flight originated at Carlsbad, California, on the morning of the accident at 0720 hours with an intended destination of Fresno.In his written statement, the pilot reported that he was on the landing ground roll when he began applying the brakes. The aircraft started pulling to the left and the pilot could not maintain directional control with full right rudder and brake. The pilot stated that the aircraft began to slide and the right main gear collapsed.The aircraft was examined by a Federal Aviation Administration (FAA) airworthiness inspector from the Fresno, California, Flight Standards District Office.The inspector reported that he did not find any unusual heat signatures on the brake disks, nor did he report any evidence of a brake system malfunction. There were no flat spots on either of the main tires and all three tires exhibited evidence of skid abrasion 90 degrees to the tread.Abrasion marks oriented perpendicular to the longitudinal axis were observed under the right wing. The right main landing gear was collapsed with the extend/retract rod end broken and the associated support bracket ripped out of the forward spar.The nose gear strut was found bent about 15 degrees to the left. Complete continuity was established between the cockpit rudder pedals and the nose gear steering collar."""
q5_ctx = """On January 18, 1995, at 1515 eastern standard time, a Matto KR-2A Modified, N612W, collided with terrain during a forced landing near Boone, North Carolina. The private pilot was not injured, and the aircraft had substantial damage. The homebuilt, experimental aircraft was operated under the provisions of 14 CFR Part 91 by the pilot. Visual meteorological conditions existed at the time, and no flight plan was filed for the local, personal flight. The flight originated in Mountain City, Tennessee at 1415.The pilot reported that the aircraft was in cruise flight, about 5,500 feet mean sea level, when the propeller separated from the engine. The pilot prepared for a forced landing. The aircraft was force landed on an open field, on rising, mountainous terrain. Structural damage to the airframe resulted. The propeller was not located.The propeller flange, located on the engine crankshaft, had six holes for attaching the propeller. The ends of three bolts remained in the flange holes, and the heads were missing. The other three bolts were not located. The fracture surfaces of the located bolt ends exhibited a bright, crystalline appearance."""

inverted_questions = [
  {
    "original_question_id": "aviation1099704subq003",
    "original_question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'ATC canceled our takeoff clearance and subsequently had a communications failure and were unable to communicate with us.'?",
    "original_ground_truth": "Yes",
    "inverted_question": "Is it true that the answer to 'What events led to the aircraft's situation?' is 'A sudden microburst severely compromised the aircraft's lift, forcing the Captain to execute an immediate high-speed abort.'?",
    "expected_answer": "No",
    "context": q1_ctx
  },
  {
    "original_question_id": "aviation20001205X00565subq026",
    "original_question": "Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'buckling in the forward fuselage and firewall area, as well as jamming of the elevator controls'?",
    "original_ground_truth": "Yes",
    "inverted_question": "Is it true that the answer to 'What kind of damage did the aircraft sustain upon impact?' is 'severe crumpling of the left wing spar and rupture of the primary fuel tank'?",
    "expected_answer": "No",
    "context": q2_ctx
  },
  {
    "original_question_id": "aviation20001206X01229subq017",
    "original_question": "Is it true that the answer to 'What effects did the incident have on those inside the aircraft?' is 'the pilot was not injured'?",
    "original_ground_truth": "Yes",
    "inverted_question": "Is it true that the answer to 'What effects did the incident have on those inside the aircraft?' is 'the pilot sustained a concussion and severe lacerations to their hands'?",
    "expected_answer": "No",
    "context": q3_ctx
  },
  {
    "original_question_id": "aviation20001206X02074subq025",
    "original_question": "Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'The certificated private pilot, the sole occupant, was not injured'?",
    "original_ground_truth": "Yes",
    "inverted_question": "Is it true that the answer to 'How many injuries occurred due to loss of directional control?' is 'Both the pilot and the passenger suffered fractured ribs due to the harsh impact'?",
    "expected_answer": "No",
    "context": q4_ctx
  },
  {
    "original_question_id": "aviation20001207X02825subq017",
    "original_question": "Is it true that the answer to 'What effect did the incident have on the people inside the aircraft?' is 'The private pilot was not injured'?",
    "original_ground_truth": "Yes",
    "inverted_question": "Is it true that the answer to 'What effect did the incident have on the people inside the aircraft?' is 'The private pilot was rendered unconscious and required immediate medevac'?",
    "expected_answer": "No",
    "context": q5_ctx
  }
]

os.makedirs('datasets/derived/trick_test', exist_ok=True)
with open('datasets/derived/trick_test/inverted_questions.json', 'w') as f:
    json.dump(inverted_questions, f, indent=2)

os.makedirs('datasets/derived/trick_test_slice2', exist_ok=True)
for d in inverted_questions:
    slice_data = {
        "id": f"trick_{d['original_question_id']}",
        "context": d["context"],
        "question": d["inverted_question"],
        "answers": [{"text": "No", "answer_start": -1}]
    }
    with open(f"datasets/derived/trick_test_slice2/trick_{d['original_question_id']}.json", 'w') as f:
        json.dump(slice_data, f, indent=2)
    print(f"Original ID: {d['original_question_id']}")
    print(f"Inverted Question: {d['inverted_question']}")
    print("-" * 40)
