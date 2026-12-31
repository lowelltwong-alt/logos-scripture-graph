"""gen_text: lane S prose for the Acts strategy (acts_strategy_a1#e1). Placeholders {{q|WIT|C:V|head|tail|full|N}} are
sliced from the witnesses by gen_strategy.py; {{NAME}} blocks are generated there. Nothing here is a quotation."""

SEAM = {
 "P01": ("Book opening.", "First-person preface to Theophilus recalling 'the first book' (the Luke-Acts overlap with Luke 24:36-53 is REPORTED by the hardness entry; Luke is not staged). End side: 1:14/1:15 below. Internal rival seams 1:5/1:6 (NARRATIVE_TRANSITION at 1:6, EXTRACTED; RP pilcrow 1:6) and 1:11/1:12 (travel notice; RP pilcrow 1:12) stay inside for the rows."),
 "P02": ("1:14 ends the company's list with a persistence summary (INFERRED).", "Time notice and new action (Peter rises among the brothers); SPEECH_ADDRESS at 1:16 (EXTRACTED); RP pilcrow 1:15 (EXTRACTED)."),
 "P03": ("1:26 states the outcome of the lot (Matthias counted with the eleven; INFERRED).", "Time notice for the day of Pentecost. Chapter-first verse: the RP layer has no pilcrow at any chapter's first verse (MEASURED, s04), so its silence here is no evidence."),
 "P04": ("2:47 closes the community summary with a growth clause (the stem προσετ- at 2:41, 2:47, 5:14, 10:48, 11:24 and 13:36, MEASURED, s03; 10:48 and 13:36 are other senses, INFERRED).", "New time, place and cast (Peter and John going up to the temple). The witnesses put ἐπὶ τὸ αὐτό on opposite sides of this seam (RP at the head of 3:1, SBLGNT at the end of 2:47; MEASURED, s05): disclosed, never a ground."),
 "P05": ("4:22 closes the hearing with an explanatory age notice (INFERRED).", "Release and change of place and audience ('to their own'); RP pilcrow 4:23."),
 "P06": ("5:16 ends the signs summary 5:12-16 (INFERRED).", "New actors (the high priest and the Sadducees) rise against the apostles; RP pilcrow 5:17."),
 "P07": ("5:42 is a daily-teaching summary (INFERRED).", "Time notice (NARRATIVE_TRANSITION at 6:1, EXTRACTED) with a new problem in the community."),
 "P08": ("6:7 growth notice with λόγος and ηὔξανεν (MEASURED in both witnesses).", "New subject (Stephen) and an RP pilcrow at 6:8. Rival recorded: 6:1-7 as the opening of the Stephen cycle (Stephen is named in 6:5)."),
 "P09": ("8:3 ends the persecution notice of 8:1-3 (Saul ravaging the church; INFERRED).", "Resumptive transition (NARRATIVE_TRANSITION, EXTRACTED); the same three-word phrase reopens at 11:19 (MEASURED, s03); RP pilcrow 8:4. No WEB paragraph starts here (EXTRACTED): the seam stands on the Greek alone."),
 "P10": ("8:25 return notice with μὲν οὖν (NARRATIVE_TRANSITION, EXTRACTED).", "An angel of the Lord speaks to Philip (ANGEL control set, EXTRACTED) and the place changes to the desert road; RP pilcrow 8:26."),
 "P11": ("8:40 itinerary close (Philip reaches Caesarea; INFERRED).", "Cast change resuming Saul from 8:3. Chapter-first verse (no RP pilcrow can stand here; see P03)."),
 "P12": ("9:31 churches notice (MEASURED).", "Ἐγένετο δέ with Peter's travel (NARRATIVE_TRANSITION, EXTRACTED); RP pilcrow 9:32."),
 "P13": ("9:43 is a stay notice opened by Ἐγένετο δέ (a transition device used at a close; EXTRACTED membership, INFERRED role).", "New character and place (a man in Caesarea). Chapter-first verse."),
 "P14": ("10:48 closes with the request that Peter stay some days (INFERRED).", "Change of place (Judea) and audience (the apostles and the brothers hear). Chapter-first verse."),
 "P15": ("11:18 is the audience's reaction closing Peter's account (ἀκούσαντες δέ, MEASURED, s03).", "The resumptive phrase of 8:4 (MEASURED); RP pilcrow 11:19."),
 "P16": ("11:30 mission notice (the relief sent by Barnabas and Saul; INFERRED).", "Time notice (MEASURED, s03) and a new actor, Herod. Chapter-first verse."),
 "P17": ("12:24 growth notice with λόγος and ηὔξανεν (MEASURED).", "Travel notice of Barnabas and Saul; RP pilcrow 12:25; no WEB paragraph start (EXTRACTED). Rival recorded: 12:25/13:1, with 12:25 closing the mission of 11:29-30 (the stem διακονι- at 11:29 and 12:25, MEASURED) and 13:1 opening a new place and cast list. Fable item."),
 "P18": ("13:12 the proconsul's belief closes the Cyprus episode (INFERRED).", "Travel notice by sea from Paphos; RP pilcrow 13:13."),
 "P19": ("13:52 closing state of the disciples (joy and the Holy Spirit; INFERRED).", "Ἐγένετο δέ with a new place, Iconium (NARRATIVE_TRANSITION, EXTRACTED). Chapter-first verse."),
 "P20": ("14:28 stay notice closing the return to Antioch (INFERRED).", "New cast (men down from Judea) and a new dispute. Chapter-first verse."),
 "P21": ("15:35 stay notice: Paul and Barnabas remain in Antioch (INFERRED).", "Time notice and Paul's proposal; RP pilcrow 15:36."),
 "P22": ("16:5 churches notice (MEASURED).", "Travel notice; RP reads a participle where SBLGNT reads a finite verb (MEASURED, s03): either is a travel notice. RP pilcrow 16:6."),
 "P23": ("16:15 Lydia's household baptized and the hospitality close (INFERRED).", "Ἐγένετο δέ (NARRATIVE_TRANSITION, EXTRACTED) on the way to the place of prayer; RP pilcrow 16:16. First-person plural runs across this seam (MEASURED, s03): no ground either way."),
 "P24": ("16:40 departure close (INFERRED).", "Travel notice through Amphipolis and Apollonia. Chapter-first verse."),
 "P25": ("17:15 escort to Athens and departure (INFERRED).", "Place notice (Athens) with Paul waiting; RP pilcrow 17:16."),
 "P26": ("17:34 names the converts: the response close of the Athens scene (INFERRED).", "Time and departure from Athens. Chapter-first verse."),
 "P27": ("18:23 ends the itinerary 18:18-23 (INFERRED).", "New character (Apollos) and place (Ephesus); RP pilcrow 18:24; no WEB paragraph start (EXTRACTED). The journey shape's 18:22/18:23 seam stays inside P26 for the rows."),
 "P28": ("19:7 number notice (about twelve men; INFERRED close).", "New phase: Paul enters the synagogue; RP pilcrow 19:8."),
 "P29": ("19:20 growth notice with λόγος and ηὔξανεν (MEASURED).", "Ὡς δέ with Paul's resolve for Jerusalem and Rome; RP pilcrow 19:21."),
 "P30": ("19:41 dismissal after ταῦτα εἰπών (EXTRACTED; SBLGNT prints these words at the end of its 19:40).", "Time after the uproar and Paul's departure. Chapter-first verse."),
 "P31": ("20:16 purpose notice closing the coasting voyage (INFERRED).", "Summons from Miletus: a new audience, the Ephesian elders; RP pilcrow 20:17."),
 "P32": ("20:38 the parting escort to the ship (INFERRED).", "Departure by sea; first-person plural resumes here after none in RP from 20:16 to 20:38 (MEASURED, s03; narrator use INFERRED). Chapter-first verse."),
 "P33": ("21:16 the lodging stage with Mnason (INFERRED).", "Arrival at Jerusalem; RP pilcrow 21:17."),
 "P34": ("21:26 completes the plan of 21:23-24 (INFERRED).", "Time notice with new actors (Jews from Asia); RP pilcrow 21:27; no WEB paragraph start (EXTRACTED)."),
 "P35": ("22:29 the tribune's fear on learning Paul is a Roman (INFERRED).", "Time notice (NARRATIVE_TRANSITION, EXTRACTED) and the council summoned; RP pilcrow 22:30; no WEB paragraph start (EXTRACTED)."),
 "P36": ("23:11 the night word to Paul (NARRATIVE_TRANSITION at 23:11, EXTRACTED).", "Time notice with new actors (the plotters); RP pilcrow 23:12."),
 "P37": ("23:35 custody order in Herod's praetorium (INFERRED).", "Time notice and the accusers' arrival. Chapter-first verse."),
 "P38": ("25:12 Festus's ruling on the appeal (INFERRED).", "Time notice with new actors (Agrippa and Bernice); RP pilcrow 25:13."),
 "P39": ("26:32 Agrippa's closing verdict (INFERRED).", "Decision to sail; first-person plural resumes (MEASURED). Chapter-first verse."),
 "P40": ("27:44 all brought safe to land (INFERRED).", "Recognition of the island. Counterevidence: the stem διασωθ- chains across the seam (27:44, 28:1, 28:4; MEASURED, s03). Rival recorded: 27:1-28:16 as one voyage parent. Chapter-first verse."),
 "P41": ("28:16 arrival in Rome; the last first-person plural verb (MEASURED, s03).", "Ἐγένετο δέ with a time notice (NARRATIVE_TRANSITION, EXTRACTED) and a SPEECH_ADDRESS in the same verse (EXTRACTED); RP pilcrow 28:17."),
}

FAMILY_USE = {
 "SPEECH_ADDRESS": "row-onset hypothesis for a speech, taken with its narrative introduction; opens no parent alone",
 "GROWTH_NOTICE": "closing hypothesis; under the working rule it closes the parent it ends (all three do)",
 "SUMMARY_NOTICE": "closing hypothesis; membership defect reported (13:36 in, 2:47 out; see phase0_defects)",
 "NARRATIVE_TRANSITION": "onset hypothesis; corroborates a frame change, never proves one; ταῦτα εἰπών can close",
 "CITATION": "sub-unit evidence inside a speech; never an opening alone",
 "SPIRIT_FILLING": "texture only", "WITNESS": "texture only", "RESURRECTION_KERYGMA": "texture only",
 "VISION": "texture only", "ANGEL": "texture only",
}

DEVICE_DISP = [
 "Working answer: closing class. 6:7, 12:24 and 19:20 each end a parent in §5, and each next verse (6:8, 12:25, 19:21) carries an independent onset and an RP pilcrow (EXTRACTED). Never an opening. Carried to Fable unchanged.",
 "Working answer: the device is the co-occurrence of λόγος and ηὔξανεν within one verse, which both witnesses carry at all three verses (MEASURED, s03, gapped pattern); the fixed order is a sub-form. Rows quote RP and disclose SBLGNT's order at 19:20.",
 "Working answer: one device, whose grammatical number the witnesses read differently at 9:31 (RP plural, SBLGNT singular; EXTRACTED). The closing role is the same; a row holding 9:31 quotes RP and discloses SBLGNT.",
 "Working answer: no unit opens inside a verse. The speech row opens at the verse that holds the narrative introduction and the address (7:2, 13:16, 15:7, 15:13); the mid-verse pilcrow is disclosed as RP's paragraphing.",
 "Working answer: yes. The words exist in both witnesses and only the verse number differs; 19:41 closes P29 on both faces, and a row holding 19:40-41 discloses where SBLGNT prints them.",
]

ZONE_DISP = {
 "Acts.8.37": "Printed by no staged witness (RP, SBLGNT and the WEB text all lack it; WEB keeps a marker line carrying only a footnote). No row cites it; P10 and W04 run across the marker, and their verse counts exclude it. The verse as other witnesses print it is cross-tradition metadata (§4).",
 "Acts.15.34": "Printed by no staged witness (WEB keeps a marker line only). No row cites it; P20 and W07 run across it. Other witnesses' text is metadata (§4).",
 "Acts.19.41": "RP and WEB print it as a verse; SBLGNT prints the same words at the end of its 19:40 (MEASURED). It closes P29 on every face. A row holding it quotes RP and discloses SBLGNT's numbering; no sbl: token names it.",
 "Acts.24.6": "RP's main file is quoted; RP's separate file ACT24.csv prints its own 24:6, not staged for reading here (UNAVAILABLE). A row holding 24:6 discloses that. The seam decisions near it rest on the speech frame of 24:2-8 and the assent of 24:9, which hold in every witness.",
 "Acts.24.7": "RP prints it only in its separate file (merged by greek_lib); SBLGNT prints no such verse; WEB keeps a marker line only. A row holding 24:6-8 quotes RP 24:7 to disclose it, never as ground for a seam or a rival, and says that the merged sequence joins two RP files. No web: or sbl: token names it; P37's count excludes it.",
 "Acts.24.8": "As 24:6: the main file is quoted and the separate file's differing text is disclosed as UNAVAILABLE here.",
 "Acts.28.29": "RP and WEB print it; SBLGNT does not (MEASURED). A row holding it quotes RP and discloses SBLGNT's absence; no sbl: token names it. It falls inside P41 and decides no seam.",
}

SCRUTINY = [
 "P01 is 1:1-1:14. The Luke 24:36-53 overlap is CROSS_BOOK metadata and the third lens's ground; Luke is not staged. The forty days (1:3) is content, not a seam ground. Rows decide 1:5/1:6 and 1:11/1:12. Expected medium_low on the opening row's extent.",
 "P03 holds all of chapter 2. The quotation 2:17-21 stays in one row with its formula verse 2:16 (convention C4). The 2:38-41 readings are reported neutrally (§4). Rows decide 2:41/2:42 from both sides; the 2:47/3:1 word shift is disclosed. Expected medium_low at 2:41-42.",
 "P05 is 4:23-5:16. At 4:25 SBLGNT reads a longer opening (MEASURED token difference): disclosed. The phrase 'at the apostles' feet' at 4:35, 4:37 and 5:2 (MEASURED) is evidence for one sequence from 4:32 to 5:11. The summary scopes 4:32-35 and 5:12-16 are for the rows. Expected low or medium_low there.",
 "P07 and P08 sit in W03, with internal parent seam 6:7/6:8. The 7:2 address is mid-verse (row opens at 7:2). The witness differences at 7:14 (word order), 7:16 and 7:43 (names; MEASURED) are disclosed. The speech's internal cuts are for the rows. Expected medium_low at 8:1-3.",
 "P10 is 8:26-8:40. The quotation 8:32-33 stays in one row with its introduction at 8:32. 8:37 is printed by no staged witness: no row cites it, and the span runs across the marker.",
 "P11, P34 and P38 hold the three tellings; convention C5 governs retold accounts. 9:7 shows no RP/SBLGNT difference; at 22:9 RP adds a clause (MEASURED). The hearing difference between the tellings is a content parallel, disclosed, never a seam ground.",
 "P13 and P14 sit in one part (W05, internal parent seam 10:48/11:1), so one reviewer holds both tellings. Convention C5 applies.",
 "12:25's place goes to Fable (working answer: it opens P17). P18 is 13:13-13:52. The 13:32/13:33 verse-division shift (MEASURED) moves the quotation's front edge between witnesses. At 13:48 the witnesses differ in a verb's number (MEASURED), and the verse's reception is reported neutrally.",
 "P20 is 15:1-15:35. The end of the 15:16-18 quotation depends on the witness: RP closes a sentence at 15:17 and reads 15:18 as a full clause, where SBLGNT runs 15:17 into a short 15:18 (MEASURED). The decree differences at 15:20 and 15:29 are disclosed; other witnesses' decree wording is metadata. No row cites 15:34.",
 "P22 and P23. The we-onset at 16:10 falls inside P22 and decides nothing. The 16:6-7 differences (RP participle against SBLGNT finite verb; 'of Jesus' in SBLGNT only; MEASURED) are disclosed. The 16:15/16:16 seam rests on Ἐγένετο δέ.",
 "P25 is 17:16-17:34, with the reaction close 17:32-34 in the same parent (MEASURED, §5 check). At 17:26 RP's 'blood' is absent from SBLGNT (MEASURED): disclosed. The natural-theology reception is reported neutrally.",
 "19:1-7 lies in P27 with Apollos (18:24-28), and the 19:7/19:8 parent seam rests on the number notice and the synagogue onset. 20:17-38 is P31. At 20:28 RP reads 'of the Lord and God' where SBLGNT reads 'of God' (MEASURED): disclosed. The Spirit-reception and polity readings are reported neutrally.",
 "24:1-27 lies inside P37 (24:1-25:12). The 24:6-8 zone convention is in §3. 26:1-32 lies inside P38, where the defence is broken off at 26:24 (convention C3). At 26:28 the witnesses differ in the infinitive (MEASURED): disclosed. Expected medium_low at 24:27/25:1.",
 "P39 and P40 sit in W12, with internal parent seam 27:44/28:1. At 27:14 the witnesses differ in the wind's name and at 28:16 RP reads more (MEASURED): disclosed. The nautical vocabulary is texture for the ORIGINAL_LANGUAGE reviewer note. The διασωθ- chain across 27:44/28:1 is counterevidence, recorded.",
 "P41 is 28:17-28:31. The quotation 28:26-27 stays in one row with its formula at 28:25; the speaker resumes at 28:28. 28:29 is printed by RP and WEB, not by SBLGNT. The open ending (28:30-31) closes by position: 28:31 carries no growth formula (MEASURED). Expected medium_low on the last row's scope.",
]

FABLE = [
 ("Device-onset working rule (the plan's cal_no_onset): may a device open or close a unit in Acts?", "No device opens a unit alone. A parent onset needs a narrator's frame change at a verse head, which a device only corroborates. The five panel notices close the parent they end when the next verse carries an independent onset. Other summary and number notices are row-level closures whose scope the rows argue from both sides. A speech address opens a speech row only with its introduction. First-person plural onsets and citation formulae open nothing.", "§2 working rule; notice sweeps and parent-edge coincidences MEASURED (s03); device memberships EXTRACTED from acts_device_inventory.json."),
 ("Does the notice-panel frame hold as the book's macro-structure, given that it selects five of eleven growth or number notice verses and that the sixth 'notice' (28:31) carries no growth formula?", "Adopted as the frame, with a recorded weakness. The five carry fixed formulas in both witnesses and each is followed by an independent onset with an RP pilcrow. The selection criterion (the word or the churches as subject, rather than a local count) is INFERRED.", "§1; notice_sweep in s03_out.json; RP pilcrows EXTRACTED."),
 ("12:25: does it open the Antioch commission (seam 12:24/12:25) or close the famine mission (seam 12:25/13:1)?", "It opens P17 (12:24/12:25), by the panel rule. The rival is strong: διακονι- at 11:29 and 12:25 forms an inclusio, and 13:1 opens a new place and cast list. The staged witnesses both read εἰς and punctuate differently; punctuation never decides.", "§1, §5 P17; s04 slices of 12:25 in both witnesses; s03 frame_sweep diakoni."),
 ("Speech with frame: do the interruption verses (4:1, 10:44, 22:22, 26:24) always open a row, and does a reaction close always share the speech's parent?", "Yes as a working convention (C3). All twelve speech-end and reaction pairs tested lie in one parent (MEASURED).", "§5 same-parent check; frame_sweep MEASURED."),
 ("Where does the 15:16-18 quotation end, given that the witnesses divide and word 15:17-18 differently?", "The quotation unit is 15:15-15:18 for row purposes (C4), so no row seam falls between 15:17 and 15:18. Whether 15:18 is quotation or comment is disclosed per witness.", "s05 slices of 15:17-18 in RP and SBLGNT."),
 ("How should rows treat the eight verse-division shifts between RP and SBLGNT (2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40, 13:32/13:33, 13:38/13:39, 24:18/24:19, 25:7/25:8)?", "Spans stay on the WEB face. A row whose first or last verse belongs to a shift pair discloses both witnesses' division by slicing. The pairs 5:39/5:40 (the speech's end against the council's assent) and 2:47/3:1 (a parent seam) are the ones that bear on a seam.", "s05_out.json shifts; §3 table."),
 ("24:6-8: may a row quote the merged RP sequence (main-file 24:6 and 24:8 with the separate file's 24:7) as one running text?", "No. The row quotes each verse by its file and discloses the join; ACT24.csv's own 24:6 and 24:8 are not staged for reading (UNAVAILABLE). No seam or rival rests on 24:7's wording.", "pmarks rp_separate_file note; s03 zone slices."),
 ("The RP pilcrow layer carries no mark at any chapter's first verse (0 of 28): an edition fact or a staging artefact?", "Unknown. Until it is settled, the absence of an RP pilcrow at a chapter's first verse is no evidence for or against a seam (C14).", "s04 census MEASURED; 16 of 40 parent onsets are chapter-first verses."),
 ("Journey shape: should 18:22/18:23 be a parent seam?", "No. It falls inside the itinerary 18:18-23, whose next strong onset is 18:24; the rows may cut there.", "§1 tested shapes; §5 P26 and P27."),
 ("24:27: does Festus's succession close the Felix scene or open the Festus scene?", "It is left inside P37 for the rows. 25:1 resumes with οὖν, which binds it to 24:27.", "s05 slices of 24:27 and 25:1."),
 ("Is the third lens (CROSS_BOOK) decorrelated?", "Only if its brief pins cross-book witness slices that the floor lanes do not read; otherwise it is rung 1 and one correlated voice.", "§11; method record section 19."),
 ("SUMMARY_NOTICE membership: 13:36 is in the family (David's burial idiom inside a speech) and 2:47 is out (a growth clause). Which is right?", "13:36 should leave the family and 2:47 should join it (INFERRED from the sliced verses). Membership confirmation is Fable's.", "s04 notice slices; inventory family lists EXTRACTED."),
]

ONSET_RULE = ("Working rule (INFERRED; for Fable). (1) No device opens a parent or a row by itself. A parent onset needs a "
              "narrator's frame change at a verse head: a time notice, a travel or place notice, or a change of cast or "
              "audience. A device at that verse (Ἐγένετο δέ, μὲν οὖν, a time phrase) corroborates the change and never "
              "proves it. (2) A growth notice with λόγος and ηὔξανεν (6:7, 12:24, 19:20), or a churches notice (9:31, "
              "16:5), closes the parent it ends when the next verse carries an independent onset of kind (1); all five "
              "do, and each is a parent end in §5 (the verses_web list). (3) The other summary and number notices (2:41, "
              "2:47, 4:4, 5:14, 11:21, 11:24) are row-level closures: whether one closes what precedes it, opens what "
              "follows, or stands as a row of its own is argued by the rows from both sides. (4) A speech address opens "
              "a speech row only together with its narrative introduction; a mid-verse address (7:2, 13:16, 15:7, "
              "15:13) never splits a verse. (5) The onset or end of first-person plural narration opens or closes "
              "nothing by itself. (6) A citation formula opens no row; the quotation stays in the row of the speech "
              "that cites it.")

LENS_REASON = ("OW-19 floor: two blind lanes on every unit group. Third lane: CROSS_BOOK on every unit group. Acts scores "
               "3 on connections (EXTRACTED, readiness record). Its opening overlaps Luke 24:36-53 (REPORTED). It tells "
               "one call three times and Cornelius's story twice, and its speeches cite scripture at length (MEASURED "
               "sweeps). The third lane counts as decorrelated (rung 2, a different evidence base) only if its brief "
               "pins cross-book witness slices the floor lanes do not read: Luke 24:36-53, Gal 1:15-2:14, Rom "
               "15:25-32 and 1 Cor 16:1-4 in RP, SBLGNT and WEB. Without those pins it reaches rung 1 only and is "
               "recorded as one correlated voice, never as a majority. RECEPTION_TRADITION and "
               "ORIGINAL_LANGUAGE_OR_VERSIONAL are not chosen, because no reception source, ancient version or Western "
               "witness is staged (OW-35), so either would rest on no pinned file.")

TESTED = [
 {"shape": "notice-panel frame (6:7, 9:31, 12:24, 16:5, 19:20; 28:31 as the end)", "for": "The five interior notices carry one of two fixed formulas in both witnesses (MEASURED, s03). Each next verse has an independent onset and an RP pilcrow (EXTRACTED). The frame's seams coincide with parent seams in §5.", "against": "It selects five of eleven growth or number notice verses, on an INFERRED criterion. 28:31 carries no growth formula (MEASURED). Panel VI is far larger than the others (MEASURED). The direction of 12:25 is contested.", "verdict": "ADOPTED as the macro frame; it is not a seam source beyond its five closures"},
 {"shape": "geographic (1:8): Jerusalem 1-7, Judea and Samaria 8-12, the ends of the earth 13-28", "for": "'Judea and Samaria' co-occur only at 1:8 and 8:1, and 'end of the earth' occurs only at 1:8 and 13:47 (MEASURED). The resumptive phrase at 8:4 recurs at 11:19 (MEASURED).", "against": "As a seam source it fixes only the 8:1-4 region (adopted as 8:3/8:4). 13:47 lies inside a speech. Jerusalem stays a scene after chapter 8.", "verdict": "RECORDED as a thematic programme; it agrees with the adopted parents at 8:3/8:4 and adds no other seam"},
 {"shape": "two protagonists: Peter 1-12, Paul 13-28 (hinge 12:24-13:4)", "for": "Name tokens: Peter in chapters 1-5, 8-12 and once in 15; Saul or Paul from 7 on; 'Paul' first in chapter 13 (MEASURED, s03).", "against": "Chapters 8 to 12 overlap. The hinge is a region of several verses, not one seam.", "verdict": "RECORDED as a grouping; its hinge region holds the adopted 12:24/12:25 seam"},
 {"shape": "journeys: 13:4-14:28, 15:36-18:22, 18:23-21:16; the meeting 15:1-35; arrest to Rome 21:17-28:31", "for": "14:28/15:1, 15:35/15:36 and 21:16/21:17 carry their own onsets and are parent seams here.", "against": "The text numbers no journeys. 18:22/18:23 falls inside one itinerary, and 13:3/13:4 resumes the sending of 13:1-3.", "verdict": "PARTLY ADOPTED where its seams have their own onsets; 18:22/18:23 and 13:3/13:4 are left to the rows"},
 {"shape": "speech-keyed (major speeches and their frames)", "for": "23 verses carry a fixed vocative address (EXTRACTED).", "against": "Only one address verse stands at a parent start (28:17, MEASURED). Speeches sit inside episodes, so keying parents to them would cut frames and reaction closes.", "verdict": "REJECTED as a parent seam source; used at row level (convention C3)"},
 {"shape": "first-person plural sections (a text feature, not a shape)", "for": "Narrator first-person plural runs at 16:10-17, 20:5-15, 21:1-18 and 27:1-28:16 (MEASURED hits; narrator use INFERRED; RP lacks 20:7's pronoun, SBLGNT has it).", "against": "Onsets coincide with parent starts only at 21:1 and 27:1, and ends only at 28:16; the other edges fall inside parents. The seams that do coincide rest on other signals.", "verdict": "DISCLOSED as a feature; it decides no seam"},
]
