# Row bodies for gen_w5.py (exec'd there; R, S, E, row and the parent labels come from gen_w5.py).

# ---------------- W5-001 8:18-8:25 ----------------
row("Rom.8.18-Rom.8.25", P17, "argument", "medium_low", True,
    "argument: present sufferings weighed against coming glory, with creation and believers waiting",
    f"Onset 8:18, near side: 8:17 ends on the paired suffer-with and glorified-with clause, RP \"{R(8,17,11,16)}\" "
    f"(Rom_rp.txt) (EXTRACTED). Far side: 8:18 opens a first-person judgment joined by gar, RP \"{R(8,18,0,3)}\" "
    f"(EXTRACTED), which states the suffering-and-glory topic the row then argues (INFERRED). The gar links the verse "
    f"back across the seam and counts against it (INFERRED); the strategy grades 8:17/8:18 C and records the rival of one "
    f"parent 8:1-8:30 or a seam at 8:16/8:17 (book_strategy_Rom.md section 5) (EXTRACTED), so C10 caps this row at medium "
    f"and the §7 region 8:16-8:18 holds it at medium_low (INFERRED). An RP pilcrow stands at 8:18 and informs only "
    f"(pmarks_Rom.json) (EXTRACTED). Close 8:25: the expectant-waiting stem occurs at 8:19, 8:23 and 8:25 and the hope "
    f"stem at 8:20, 8:24 and 8:25, and neither occurs again in 8:26-9:30 (w5_sweep.py on the RP skeleton) (MEASURED); "
    f"8:25 ends both chains with RP \"{R(8,25,6,9)}\" (EXTRACTED). Far side: 8:26 brings a new subject, the Spirit, "
    f"with a comparative connective, RP \"{R(8,26,0,5)}\" (the subject reading is INFERRED) (EXTRACTED), and an RP "
    f"pilcrow stands at 8:26 (EXTRACTED). Against this close, the groaning stem runs 8:22, 8:23 and 8:26 across it "
    f"(MEASURED). Inside the row, the climax opener of 8:23 is OU_MONON_DE, which the strategy treats as texture that "
    f"never opens a row (rom_device_inventory.json, book_strategy_Rom.md section 2) (EXTRACTED), so creation's waiting "
    f"(8:19-8:22) and our own (8:23-8:25) stay together (INFERRED).",
    ["rp:Rom.8.17 (near side: suffer-with and glorified-with clause ends the verse) (EXTRACTED)",
     "rp:Rom.8.18 (far side: first-person judgment with gar, RP pilcrow informs only, C seam per strategy section 5) (EXTRACTED)",
     "rp:Rom.8.19-Rom.8.25 (waiting stem at 8:19, 8:23, 8:25 and hope stem at 8:20, 8:24, 8:25, by w5_sweep.py) (MEASURED)",
     "rp:Rom.8.23 (OU_MONON_DE texture inside the row, not an onset) (EXTRACTED)",
     "rp:Rom.8.26 (verse after the row: comparative connective, new subject, RP pilcrow informs only) (EXTRACTED)"],
    f"Two rivals. (a) A seam at 8:22/8:23, rowing creation's waiting (8:18-8:22) apart from ours (8:23-8:25): rejected "
    f"because the only signal at 8:23 is the OU_MONON_DE climax, which the strategy rules texture that never opens a row "
    f"(book_strategy_Rom.md section 2) (EXTRACTED), and because the waiting stem binds 8:19 to 8:23 and 8:25 (MEASURED, "
    f"w5_sweep.py). (b) One row 8:18-8:27 holding all three groanings (creation 8:22, we 8:23, the Spirit 8:26; "
    f"MEASURED): rejected because 8:26 opens its own comparative onset on a new subject and the row would run to ten "
    f"verses (INFERRED). Rival (b) is close, since the groaning stem crosses 8:25/8:26 (MEASURED).",
    ["OU_MONON_DE at 8:23 (ou_monon_de, RP and SBLGNT) (EXTRACTED)",
     "RP pilcrow at 8:18 and at 8:26, the verse after the row (EXTRACTED)",
     "no inventory formula key hits 8:18 or 8:26 (EXTRACTED)",
     "SBLGNT sign sites in the span: 8:20, 8:23, 8:24 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 8:20, 8:23, 8:24 (EXTRACTED)",
     "waiting stem 8:19, 8:23, 8:25; hope stem 8:20, 8:24, 8:25; groaning stem 8:22, 8:23, 8:26 (w5_sweep.py) (MEASURED)"],
    f"Sign verses of the span as bare locations: 8:20, 8:23, 8:24 (pmarks_Rom.json) (EXTRACTED). Witness differences, "
    f"none of which moves an edge (INFERRED): at 8:20 SBLGNT reads \"{S(8,20,12,14)}\" where RP reads "
    f"\"{R(8,20,12,14)}\" (EXTRACTED); at 8:23 SBLGNT reads \"{S(8,23,11,14)}\" where RP reads \"{R(8,23,11,14)}\" "
    f"(EXTRACTED); at 8:24 SBLGNT reads \"{S(8,24,12,15)}\" where RP reads \"{R(8,24,12,17)}\" (EXTRACTED). The onset "
    f"words of 8:18 and 8:26 are the same in both witnesses after the skeleton (gen_w5.py slices) (MEASURED). The WEB "
    f"translation starts new paragraphs at 8:18 and 8:26, formatting that was set aside (EXTRACTED). The 8:17/8:18 parent "
    f"seam is the strategy's, and whether P16 and P17 should be one parent is queued for Fable there (EXTRACTED, "
    f"strategy_plan_Rom.json for_fable_end_review).")

# ---------------- W5-002 8:26-8:27 ----------------
row("Rom.8.26-Rom.8.27", P17, "argument", "medium_low", True,
    "argument: the Spirit's help and intercession in weakness",
    f"Onset 8:26, near side: 8:25 closes the waiting and hope chains, neither of which recurs after 8:25 in the swept "
    f"range (w5_sweep.py) (MEASURED). Far side: RP \"{R(8,26,0,5)}\" (EXTRACTED) gives a comparative connective and a "
    f"new grammatical subject, the Spirit (INFERRED); an RP pilcrow stands at 8:26 and informs only (EXTRACTED, "
    f"pmarks_Rom.json). Against the seam: the groaning stem joins 8:22, 8:23 and 8:26 (MEASURED), and the comparative "
    f"ties the Spirit's help to the groaning before it (INFERRED). Close 8:27: the intercession verb of 8:26 returns, RP "
    f"\"{R(8,27,11,17)}\" (EXTRACTED), and rounds off the Spirit unit (INFERRED). Far side: 8:28 opens RP "
    f"\"{R(8,28,0,3)}\" (EXTRACTED) on a new subject, God's purpose working everything toward good for the called "
    f"(INFERRED). No inventory formula and no RP pilcrow mark 8:28 (EXTRACTED, rom_device_inventory.json; "
    f"pmarks_Rom.json), so this close rests on a change of subject alone and is held at medium_low (INFERRED).",
    ["rp:Rom.8.25 (near side: the waiting and hope chains end, by w5_sweep.py) (MEASURED)",
     "rp:Rom.8.26 (far side: comparative connective, the Spirit as subject, RP pilcrow informs only) (EXTRACTED)",
     "rp:Rom.8.27 (intercession verb of 8:26 returns, unit closes) (INFERRED)",
     "rp:Rom.8.28 (verse after the row: knowledge clause on a new subject, no inventory formula) (EXTRACTED)"],
    f"One row 8:26-8:30 joining the Spirit's intercession to the purpose chain: rejected because 8:28 turns to a new "
    f"subject and 8:29-8:30 form a closed chain of their own (INFERRED). The rival is close: no inventory device marks "
    f"either 8:26 or 8:28 (EXTRACTED), and 8:28 repeats the knowledge verb that opens 8:22 inside the previous row, RP "
    f"\"{R(8,22,0,1)}\" at 8:22 and \"{R(8,28,0,1)}\" at 8:28 (EXTRACTED), so the same opener does not mark a row there "
    f"(INFERRED).",
    ["RP pilcrow at 8:26 (EXTRACTED)",
     "no inventory formula key hits 8:26, 8:27 or 8:28 (EXTRACTED)",
     "SBLGNT sign site in the span: 8:26 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 8:26, 8:27 (EXTRACTED)",
     "groaning stem 8:22, 8:23, 8:26 and Spirit stem 8:23, 8:26, 8:27 (w5_sweep.py) (MEASURED)"],
    f"Sign verse of the span as a bare location: 8:26 (pmarks_Rom.json) (EXTRACTED); 8:27 is a difference verse but no "
    f"sign site (EXTRACTED). At 8:26 SBLGNT reads \"{S(8,26,6,9)}\" where RP reads \"{R(8,26,6,9)}\" (EXTRACTED), "
    f"SBLGNT reads \"{S(8,26,12,13)}\" where RP reads \"{R(8,26,12,13)}\" (EXTRACTED), and SBLGNT reads "
    f"\"{S(8,26,21,24)}\" without the phrase RP prints after the verb, \"{R(8,26,21,24)}\" (EXTRACTED). At 8:27 SBLGNT "
    f"reads \"{S(8,27,0,3)}\" where RP reads \"{R(8,27,0,3)}\" (EXTRACTED). The onset words of 8:26 and the closing "
    f"clause of 8:27 quoted above stand in both witnesses after the skeleton (gen_w5.py slices) (MEASURED), so no edge "
    f"rests on a difference (INFERRED). The manuscript readings behind the 8:26 signs are not staged (UNAVAILABLE). The "
    f"WEB starts a paragraph at 8:26 and at 8:28, and neither was used (EXTRACTED).")

# ---------------- W5-003 8:28-8:30 ----------------
row("Rom.8.28-Rom.8.30", P17, "argument", "medium", False,
    "argument: the purpose chain from foreknowledge to glorification",
    f"Onset 8:28, near side: 8:27 rounds off the Spirit's intercession (INFERRED). Far side: RP \"{R(8,28,0,3)}\" "
    f"opens a statement on God's purpose for those called, RP \"{R(8,28,11,16)}\" (EXTRACTED), a new subject (INFERRED); "
    f"no inventory formula and no RP pilcrow mark 8:28 (rom_device_inventory.json, pmarks_Rom.json) (EXTRACTED), so the "
    f"opening seam is the row's weaker edge (INFERRED). Close 8:30: the chain of aorist verbs (8:29 two, 8:30 three) "
    f"ends on RP \"{R(8,30,15,18)}\" (EXTRACTED); the glory stem of 8:17-8:18 returns here after 8:21 and at no verse "
    f"between (w5_sweep.py: 8:17, 8:18, 8:21, 8:30) (MEASURED), closing P17 on its opening theme (INFERRED). Far side: "
    f"the parent seam 8:30/8:31, graded A (book_strategy_Rom.md section 5) (EXTRACTED), where 8:31 opens a "
    f"DIATRIBE_QUESTION, RP \"{R(8,31,0,5)}\" (ti_oun_eroumen in RP and SBLGNT) (EXTRACTED); an RP pilcrow at 8:31 informs "
    f"only (EXTRACTED).",
    ["rp:Rom.8.28 (far side: knowledge clause on God's purpose, no inventory formula, no RP pilcrow) (EXTRACTED)",
     "rp:Rom.8.30 (close: last aorist of the chain, glory stem returns, by w5_sweep.py) (MEASURED)",
     "rp:Rom.8.31 (verse after the row: DIATRIBE_QUESTION ti_oun_eroumen, parent seam graded A, RP pilcrow informs only) (EXTRACTED)"],
    f"A seam at 8:28/8:29 isolating the chain of aorists: rejected because 8:29 opens with a hoti clause, RP "
    f"\"{R(8,29,0,3)}\" (EXTRACTED), that grounds 8:28 (INFERRED). The live rival is one row 8:26-8:30 (see W5-002), "
    f"held off only by the change of subject at 8:28 (INFERRED). A row past 8:30 is barred by the plan's parent seam "
    f"(strategy_plan_Rom.json parents) (EXTRACTED).",
    ["DIATRIBE_QUESTION at 8:31, the verse after the row (ti_oun_eroumen, RP and SBLGNT) (EXTRACTED)",
     "RP pilcrow at 8:31 (EXTRACTED); none at 8:28 (EXTRACTED)",
     "SBLGNT sign site in the span: 8:28 (EXTRACTED)",
     "RP/SBLGNT difference verse in the span: 8:28 (EXTRACTED)",
     "glory stem 8:17, 8:18, 8:21, 8:30 and calling stem 8:28, 8:30 (w5_sweep.py) (MEASURED)"],
    f"Sign verse of the span as a bare location: 8:28 (pmarks_Rom.json) (EXTRACTED); 8:29 and 8:30 are neither sign sites "
    f"nor difference verses (EXTRACTED). At 8:28 SBLGNT reads \"{S(8,28,3,6)}\" where RP reads \"{R(8,28,3,6)}\" "
    f"(EXTRACTED), and SBLGNT carries a sign before its verb, \"{S(8,28,7,9)}\" (EXTRACTED); what reading stands behind "
    f"that sign is not staged (UNAVAILABLE). The clause quoted at 8:28 and the 8:30 close stand in both witnesses after "
    f"the skeleton (gen_w5.py slices) (MEASURED). Election in 8:28-8:30 is read divergently: Augustinian and Reformed "
    f"traditions read an individual and unconditional predestination, while Arminian, Wesleyan and Eastern Orthodox "
    f"readings ground it in foreknowledge or read it corporately (ASSUMED: general reception history, no reception "
    f"source staged); this row reports these and decides none, and none moves an edge (INFERRED). The WEB paragraph "
    f"start at 8:28 is translation formatting, not used (EXTRACTED).")

# ---------------- W5-004 8:31-8:34 ----------------
row("Rom.8.31-Rom.8.34", P18, "diatribe_exchange", "medium_low", True,
    "rhetorical questions with answers in a courtroom idiom",
    f"Onset 8:31, far side: DIATRIBE_QUESTION RP \"{R(8,31,0,5)}\" (EXTRACTED, rom_device_inventory.json "
    f"ti_oun_eroumen, RP and SBLGNT), whose demonstrative object looks back on the chain just ended (INFERRED); an RP "
    f"pilcrow stands at 8:31 and informs only (pmarks_Rom.json) (EXTRACTED). Near side and C1: 8:31 is on the "
    f"cal_no_onset list (strategy_plan_Rom.json) (EXTRACTED), and the row before closes on the climax of the aorist chain "
    f"at 8:30 (INFERRED), which is none of the closure kinds that list names, since 8:30 carries no me genoito, no "
    f"citation end, no doxology, no amen, no benediction and no addressee change (EXTRACTED from the family lists of "
    f"rom_device_inventory.json); the seam is nonetheless the plan's own parent seam, graded A (EXTRACTED, "
    f"book_strategy_Rom.md section 5), and the mismatch is sent to Fable (INFERRED). Close 8:34: the phrase RP "
    f"\"{R(8,31,8,10)}\" stands at 8:31, 8:32 and 8:34 and in no verse of 8:35-8:39 (w5_sweep.py) (MEASURED), framing a "
    f"run of questions in court language with their answers: 8:33 asks who will accuse and answers with God as the one "
    f"justifying; 8:34 asks who condemns and answers with the Christ clauses ending on intercession, RP "
    f"\"{R(8,34,17,22)}\" (the court reading is INFERRED) (EXTRACTED). Far side: 8:35 asks a fresh question on separation "
    f"from love, RP \"{R(8,35,0,8)}\" (EXTRACTED), whose separation stem returns only at 8:39 (MEASURED).",
    ["rp:Rom.8.30 (near side: the aorist chain ends, no listed C1 closure kind) (EXTRACTED)",
     "rp:Rom.8.31 (DIATRIBE_QUESTION ti_oun_eroumen opens the parent and the row, RP pilcrow informs only) (EXTRACTED)",
     "rp:Rom.8.31-Rom.8.34 (for-us phrase at 8:31, 8:32, 8:34, absent from 8:35-8:39, by w5_sweep.py) (MEASURED)",
     "rp:Rom.8.35 (verse after the row: new question on separation from love) (EXTRACTED)"],
    f"One row for all of P18, 8:31-8:39 (nine verses): the questions run past 8:34, since 8:35 opens with the same "
    f"interrogative as 8:33, RP \"{R(8,33,0,1)}\" at 8:33 and \"{R(8,35,0,1)}\" at 8:35 (EXTRACTED), so this split cuts "
    f"a question series (INFERRED). Rejected narrowly, because the court vocabulary and its for-us frame end at 8:34 "
    f"while 8:35-8:39 carries its own separation frame (w5_sweep.py) (MEASURED); the rival is recorded for Fable "
    f"(INFERRED).",
    ["DIATRIBE_QUESTION at 8:31 (ti_oun_eroumen, RP and SBLGNT) (EXTRACTED)",
     "RP pilcrow at 8:31 (EXTRACTED)",
     "SBLGNT sign site in the span: 8:34 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 8:32, 8:34 (EXTRACTED)",
     "for-us phrase 8:31, 8:32, 8:34 in both witnesses, plus 8:26 in RP only (w5_sweep.py) (MEASURED)"],
    f"Sign verse of the span as a bare location: 8:34 (pmarks_Rom.json) (EXTRACTED). At 8:32 SBLGNT reads "
    f"\"{S(8,32,7,9)}\" where RP reads \"{R(8,32,7,9)}\", a full against an elided conjunction (EXTRACTED). At 8:34 "
    f"SBLGNT reads \"{S(8,34,0,3)}\" where RP reads \"{R(8,34,0,3)}\" (EXTRACTED), and SBLGNT reads \"{S(8,34,6,9)}\" "
    f"where RP reads \"{R(8,34,6,10)}\" (EXTRACTED). The frame phrase itself stands in both witnesses at 8:31, 8:32 and "
    f"8:34 (w5_sweep.py) (MEASURED); RP also prints it at 8:26, where SBLGNT does not (MEASURED), which is outside this "
    f"parent and moves no edge (INFERRED). The C1 form check may pass on the closure words named in the rationale, but "
    f"the true closure at 8:30 is a climax, not a listed closure kind (INFERRED).")

# ---------------- W5-005 8:35-8:39 ----------------
row("Rom.8.35-Rom.8.39", P18, "argument", "medium_low", True,
    "question with catalogue, citation and confident answer (hymnic climax)",
    f"Onset 8:35, near side: the for-us frame and the court answers end at 8:34 on the intercession clause, RP "
    f"\"{R(8,34,17,22)}\" (the frame is MEASURED by w5_sweep.py) (EXTRACTED). Far side: RP \"{R(8,35,0,8)}\" asks a new "
    f"question about separation from love (INFERRED as a new subject) (EXTRACTED), and no inventory formula or RP pilcrow "
    f"marks 8:35 (EXTRACTED). The same interrogative opens 8:33, 8:34 and 8:35 (EXTRACTED by slicing), which counts "
    f"against this seam (INFERRED). Inside: CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED) stays with the "
    f"question it serves, and the argument's own voice comes back at 8:37 with RP \"{R(8,37,0,5)}\" (EXTRACTED), which "
    f"answers 8:35 (INFERRED). Close 8:39: the separation stem returns, RP \"{R(8,39,8,16)}\" (EXTRACTED), an inclusio "
    f"with 8:35, the stem standing at those two verses only in 8:17-9:30 (w5_sweep.py) (MEASURED); the love stem of 8:35 "
    f"and 8:37 returns there too (MEASURED). The verse ends on the verse-final 'our Lord' phrase the strategy records at "
    f"8:39 (book_strategy_Rom.md section 2) (EXTRACTED). Far side: the parent seam 8:39/9:1, graded B (EXTRACTED, section "
    f"5), where 9:1 opens an asyndetic first-person oath, RP \"{R(9,1,0,6)}\" (EXTRACTED), turning to Paul's kin "
    f"(INFERRED); no RP pilcrow stands at 9:1 (EXTRACTED).",
    ["rp:Rom.8.34 (near side: intercession clause ends the court answers) (EXTRACTED)",
     "rp:Rom.8.35 (far side: new question on separation, no inventory formula, no RP pilcrow) (EXTRACTED)",
     "rp:Rom.8.36 (CITATION kathos_gegraptai, row-internal) (EXTRACTED)",
     "rp:Rom.8.39 (close: separation stem returns, inclusio with 8:35, by w5_sweep.py) (MEASURED)",
     "rp:Rom.9.1 (verse after the row: asyndetic first-person oath, parent seam graded B) (EXTRACTED)"],
    f"Two rivals. (a) The nine-verse single row for P18 (see W5-004), which keeps the question series unbroken "
    f"(INFERRED). (b) A seam at 8:37/8:38 parting the conviction, RP \"{R(8,38,0,3)}\" (EXTRACTED), from the answer it "
    f"grounds: rejected because the gar of 8:38 grounds 8:37 (INFERRED) and 8:38-8:39 complete the separation inclusio "
    f"opened at 8:35 (MEASURED). Rival (a) is the stronger and goes to Fable (INFERRED).",
    ["CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)",
     "verse-final 'our Lord' phrase at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED)",
     "no RP pilcrow at 8:35, 8:37 or 9:1 (EXTRACTED)",
     "SBLGNT sign site in the span: 8:38 (EXTRACTED)",
     "RP/SBLGNT difference verse in the span: 8:38 (EXTRACTED)",
     "separation stem 8:35, 8:39 and love stem 8:28, 8:35, 8:37, 8:39 (w5_sweep.py) (MEASURED)"],
    f"Sign verse of the span as a bare location: 8:38 (pmarks_Rom.json) (EXTRACTED). At 8:38 SBLGNT orders the list "
    f"\"{S(8,38,12,17)}\" where RP reads \"{R(8,38,11,17)}\" (EXTRACTED); the order of the powers moves no edge "
    f"(INFERRED). The scriptural wording behind the 8:36 citation is in no staged witness (UNAVAILABLE). Device item G5: "
    f"the WEB margin marker with no text before 8:37 is translation formatting and is excluded, as are the WEB paragraph "
    f"starts at 8:35 and 8:37 (book_strategy_Rom.md section 2) (EXTRACTED). The citation is held row-internal as the "
    f"strategy directs (section 7) (EXTRACTED).")

# ---------------- W5-006 9:1-9:5 ----------------
row("Rom.9.1-Rom.9.5", P19, "personal_statement", "high", False,
    "personal oath and lament for kin, ending in a blessing with amen",
    f"Onset 9:1, near side: 8:39 closes P18 on the separation inclusio (w5_sweep.py) (MEASURED) and the verse-final "
    f"'our Lord' phrase (book_strategy_Rom.md section 2) (EXTRACTED). Far side: 9:1 opens with no connective on a "
    f"first-person oath, RP \"{R(9,1,0,6)}\" (EXTRACTED), turning from the confident first-person plural to Paul's "
    f"singular grief over his kin (INFERRED); the strategy grades the seam B (section 5) (EXTRACTED) and no RP pilcrow "
    f"stands at 9:1 (pmarks_Rom.json) (EXTRACTED). Close 9:5: DOXOLOGY and DOXOLOGY_AMEN, RP \"{R(9,5,16,21)}\" "
    f"(rom_device_inventory.json eulogetos_eis_tous_aionas and amen, RP and SBLGNT) (EXTRACTED), closing_candidate "
    f"families tested as the last verse of the unit (EXTRACTED). Far side: 9:6 opens a negated thesis with de, RP "
    f"\"{R(9,6,0,9)}\" (EXTRACTED), the plan's P20 opening graded A (EXTRACTED). Inside: 9:2 hangs on the oath by a hoti "
    f"clause, 9:3 adds a gar clause, and 9:4-9:5 are a relative chain, RP \"{R(9,4,0,3)}\" (EXTRACTED), on the kin of "
    f"9:3, so the five verses form one syntactic unit (INFERRED).",
    ["rp:Rom.8.39 (near side: verse-final 'our Lord' phrase, separation inclusio closes) (EXTRACTED)",
     "rp:Rom.9.1 (far side: asyndetic first-person oath, parent seam graded B) (EXTRACTED)",
     "rp:Rom.9.5 (DOXOLOGY eulogetos_eis_tous_aionas and DOXOLOGY_AMEN close the unit) (EXTRACTED)",
     "rp:Rom.9.6 (verse after the row: negated thesis with de, parent seam graded A) (EXTRACTED)"],
    f"A seam at 9:3/9:4 rowing the oath and wish (9:1-9:3) apart from the list of Israel's privileges (9:4-9:5): "
    f"rejected because 9:4 opens on a relative pronoun whose antecedent is the kin of 9:3 (INFERRED), so no onset "
    f"stands there. Running the row on past 9:5 is barred by the amen and by the plan's parent seam (EXTRACTED, "
    f"strategy_plan_Rom.json).",
    ["DOXOLOGY at 9:5 (eulogetos_eis_tous_aionas, RP and SBLGNT) (EXTRACTED)",
     "DOXOLOGY_AMEN at 9:5 (amen, RP and SBLGNT) (EXTRACTED)",
     "no RP pilcrow at 9:1 or 9:6 (EXTRACTED)",
     "SBLGNT sign site in the span: 9:3 (EXTRACTED)",
     "RP/SBLGNT difference verse in the span: 9:3 (EXTRACTED)"],
    f"Sign verse of the span as a bare location: 9:3 (pmarks_Rom.json) (EXTRACTED). At 9:3 SBLGNT reads "
    f"\"{S(9,3,0,6)}\" where RP reads \"{R(9,3,0,6)}\" (EXTRACTED): a verb form and an order inside a sign, moving no "
    f"edge (INFERRED). The 9:5 punctuation: RP prints \"{R(9,5,11,21)}\" and SBLGNT \"{S(9,5,11,21)}\" (EXTRACTED). "
    f"Whether the blessing is said of the Christ or is a separate doxology to God is a divided reading: many patristic "
    f"and later Christological readings take it of Christ, while several modern critical and translation traditions "
    f"punctuate a separate doxology (general reception history, no reception source staged) (ASSUMED). This row decides "
    f"neither, and the 9:5/9:6 seam rests on the amen in either reading (book_strategy_Rom.md section 7) (EXTRACTED). The "
    f"WEB paragraph starts at 9:1 and 9:6 were not used (EXTRACTED).")

# ---------------- W5-007 9:6-9:13 ----------------
row("Rom.9.6-Rom.9.13", P20, "scriptural_exposition", "high", False,
    "scriptural exposition through the patriarchal cases (Isaac, Rebekah's twins)",
    f"Onset 9:6, near side: DOXOLOGY_AMEN closes 9:5 (rom_device_inventory.json) (EXTRACTED). Far side: RP "
    f"\"{R(9,6,0,9)}\" (EXTRACTED) states a negated thesis with de, the topic of the whole parent (INFERRED); the plan "
    f"grades the seam A (book_strategy_Rom.md section 5) (EXTRACTED) and no RP pilcrow stands at 9:6 (EXTRACTED, "
    f"pmarks_Rom.json). Inside: two patriarchal cases, Isaac with Sarah's promise (9:7-9:9, with the sweep's citation "
    f"form at 9:9, RP \"{R(9,9,0,5)}\"; EXTRACTED, book_strategy_Rom.md section 2) and Rebekah's twins (9:10-9:13), "
    f"joined by the OU_MONON_DE of 9:10, which is texture and never an onset (section 2) (EXTRACTED). The seed and "
    f"children stems bind 9:7 and 9:8 (w5_sweep.py) (MEASURED). Close 9:13: CITATION kathos_gegraptai (RP and SBLGNT; "
    f"EXTRACTED) introduces RP \"{R(9,13,2,9)}\" (EXTRACTED), and the citation ends with the verse (INFERRED). Far "
    f"side: 9:14 opens DIATRIBE_QUESTION with ME_GENOITO in the same verse, RP \"{R(9,14,0,3)}\" and "
    f"\"{R(9,14,8,10)}\" (ti_oun_eroumen and me_genoito) (EXTRACTED), and an RP pilcrow at 9:14 informs only "
    f"(EXTRACTED).",
    ["rp:Rom.9.5 (near side: DOXOLOGY_AMEN) (EXTRACTED)",
     "rp:Rom.9.6 (far side: negated thesis with de, parent seam graded A) (EXTRACTED)",
     "rp:Rom.9.10 (OU_MONON_DE texture inside the row, not an onset) (EXTRACTED)",
     "rp:Rom.9.13 (CITATION kathos_gegraptai, the citation ends the row) (EXTRACTED)",
     "rp:Rom.9.14 (verse after the row: DIATRIBE_QUESTION with ME_GENOITO, RP pilcrow informs only) (EXTRACTED)"],
    f"A seam at 9:9/9:10, at the OU_MONON_DE of 9:10, giving 9:6-9:9 (Isaac) and 9:10-9:13 (Rebekah): rejected because "
    f"that family is texture that never opens a row (book_strategy_Rom.md section 2) (EXTRACTED) and 9:10 has no finite "
    f"verb, its sentence running on into 9:11-9:12 (INFERRED from the RP text). Carrying the row on through 9:14 is "
    f"rejected because the me genoito answer of 9:14 is argued in 9:15-9:18, so 9:14 opens rather than closes "
    f"(INFERRED).",
    ["DIATRIBE_QUESTION and ME_GENOITO at 9:14, the verse after the row (EXTRACTED)",
     "CITATION at 9:13 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)",
     "OU_MONON_DE at 9:10 (ou_monon_de, RP and SBLGNT) (EXTRACTED)",
     "sweep citation form at 9:9 (book_strategy_Rom.md section 2) (EXTRACTED)",
     "travel_eleusomai key hit at 9:9 inside a quoted promise (EXTRACTED)",
     "RP pilcrow at 9:14 (EXTRACTED); none at 9:6 (EXTRACTED)",
     "SBLGNT sign sites in the span: 9:11, 9:13 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 9:11, 9:12 (EXTRACTED)",
     "seed stem 9:7, 9:8, 9:29; children stem 9:7, 9:8 (w5_sweep.py) (MEASURED)"],
    f"Sign verses of the span as bare locations: 9:11, 9:13 (pmarks_Rom.json) (EXTRACTED); 9:13 is a sign site, not a "
    f"difference verse (EXTRACTED). The witnesses divide 9:11 and 9:12 differently: RP ends 9:11 with "
    f"\"{R(9,11,17,24)}\" and opens 9:12 with \"{R(9,12,0,3)}\", while SBLGNT opens 9:12 with \"{S(9,12,0,7)}\" and "
    f"reads \"{S(9,12,7,8)}\" for the verb (EXTRACTED). At 9:11 SBLGNT reads \"{S(9,11,6,9)}\" where RP reads "
    f"\"{R(9,11,6,9)}\" (EXTRACTED). The row holds both verses, so neither the division nor the readings move an edge "
    f"(INFERRED). The travel_eleusomai key hits 9:9 inside a quoted divine promise, and 9:9 is not in the TRAVEL family "
    f"verse list (book_strategy_Rom.md section 2) (EXTRACTED) and is no travel notice here (INFERRED). The scriptural "
    f"wording behind the citations of 9:7, 9:9, 9:12 and 9:13 is in no staged witness (UNAVAILABLE). The phrase on God's "
    f"elective purpose at 9:11 belongs to the divided election readings of 9:6-9:29, which are attributed to their "
    f"traditions in metadata only and decide nothing here (no reception source staged) (ASSUMED). The WEB paragraph "
    f"starts at 9:6 and 9:14 were set aside (EXTRACTED).")

# ---------------- W5-008 9:14-9:18 ----------------
row("Rom.9.14-Rom.9.18", P20, "diatribe_exchange", "medium", True,
    "diatribe question with me genoito, two citations and two ara oun conclusions",
    f"Onset 9:14 (on the cal_no_onset list of strategy_plan_Rom.json) (EXTRACTED): near side, the citation ends at 9:13 "
    f"(CITATION kathos_gegraptai at 9:13) (EXTRACTED), closing the row before. Far side: DIATRIBE_QUESTION RP "
    f"\"{R(9,14,0,3)}\" with its ME_GENOITO answer in the same verse, RP \"{R(9,14,8,10)}\" (EXTRACTED, "
    f"rom_device_inventory.json ti_oun_eroumen and me_genoito, RP and SBLGNT), so question and answer stay in one row "
    f"(INFERRED); an RP pilcrow at 9:14 informs only (pmarks_Rom.json) (EXTRACTED). Inside: Moses at 9:15 (CITATION "
    f"moses_legei) then 9:16 (INFERENTIAL ara_oun), Pharaoh at 9:17 (CITATION legei_he_graphe) then 9:18 (INFERENTIAL "
    f"ara_oun) (rom_device_inventory.json) (EXTRACTED). 9:16 and 9:18 are on the cal_no_onset list (EXTRACTED), and an "
    f"INFERENTIAL is tested first as a conclusion (book_strategy_Rom.md section 2) (EXTRACTED): each concludes the "
    f"citation before it (INFERRED), so neither opens a row. Close 9:18: the second ara oun sums the mercy-and-hardening "
    f"argument, RP \"{R(9,18,0,9)}\" (EXTRACTED). Far side: 9:19 turns to a second-person singular objector, RP "
    f"\"{R(9,19,0,3)}\" (DIATRIBE_OBJECTOR ereis_oun hits RP only) (EXTRACTED), an addressee change (INFERRED), with an "
    f"RP pilcrow at 9:19 that informs only (EXTRACTED). Against the close: the objector's oun answers 9:18 directly and "
    f"the mercy stem returns at 9:23 (w5_sweep.py: 9:15, 9:16, 9:18, 9:23) (MEASURED), so 9:14-9:24 could be read as one "
    f"exchange (INFERRED).",
    ["rp:Rom.9.13 (near side: CITATION kathos_gegraptai, the citation ends) (EXTRACTED)",
     "rp:Rom.9.14 (far side: DIATRIBE_QUESTION ti_oun_eroumen with ME_GENOITO in the same verse, RP pilcrow informs only) (EXTRACTED)",
     "rp:Rom.9.16 (INFERENTIAL ara_oun, a conclusion, not an onset) (EXTRACTED)",
     "rp:Rom.9.18 (INFERENTIAL ara_oun closes the row) (EXTRACTED)",
     "rp:Rom.9.19 (verse after the row: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change) (EXTRACTED)"],
    f"One row 9:14-9:24 holding the objector's question with the exchange it answers: rejected because 9:19 changes "
    f"addressee to a second-person singular objector and opens the exchange the strategy names as a row candidate "
    f"(book_strategy_Rom.md section 7: row candidates at 9:14, 9:19 and 9:25) (EXTRACTED). A seam at 9:16/9:17 after the "
    f"first ara oun: rejected because the two citation-and-conclusion pairs are parallel and the second repeats the "
    f"first's pattern (INFERRED).",
    ["DIATRIBE_QUESTION at 9:14 (ti_oun_eroumen, RP and SBLGNT) (EXTRACTED)",
     "ME_GENOITO at 9:14 (me_genoito, RP and SBLGNT) (EXTRACTED)",
     "CITATION at 9:15 (moses_legei) and 9:17 (legei_he_graphe) (EXTRACTED)",
     "INFERENTIAL at 9:16 and 9:18 (ara_oun, RP and SBLGNT) (EXTRACTED)",
     "DIATRIBE_OBJECTOR at 9:19, the verse after the row (ereis_oun, RP only) (EXTRACTED)",
     "RP pilcrow at 9:14 and at 9:19 (EXTRACTED)",
     "SBLGNT sign site in the span: 9:15 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 9:15, 9:16 (EXTRACTED)",
     "mercy stem 9:15, 9:16, 9:18, 9:23 (w5_sweep.py) (MEASURED)"],
    f"Sign verse of the span as a bare location: 9:15 (pmarks_Rom.json) (EXTRACTED); 9:16 is a difference verse without "
    f"a sign (EXTRACTED). At 9:15 SBLGNT reads \"{S(9,15,0,4)}\" where RP reads \"{R(9,15,0,4)}\", and SBLGNT spells "
    f"\"{S(9,15,9,10)}\" where RP has \"{R(9,15,9,10)}\" (EXTRACTED). At 9:16 SBLGNT reads \"{S(9,16,9,12)}\" where RP "
    f"reads \"{R(9,16,9,12)}\" (EXTRACTED). The row's edges rest on 9:13, 9:14, 9:18 and 9:19 words, and the ara oun of "
    f"9:16 and 9:18 stands in both witnesses (gen_w5.py slices) (MEASURED), so no edge rests on a difference (INFERRED). "
    f"Mercy and hardening in 9:14-9:18 belong to the divided election readings of 9:6-9:29, reported here and never "
    f"adjudicated (no reception source staged) (ASSUMED). The scriptural wording behind 9:15 and 9:17 is not staged "
    f"(UNAVAILABLE). The WEB paragraph starts at 9:14 and 9:19 were not used (EXTRACTED).")

# ---------------- W5-009 9:19-9:24 ----------------
row("Rom.9.19-Rom.9.24", P20, "diatribe_exchange", "medium_low", True,
    "objector's question, apostrophe and potter analogy, ending in an unfinished conditional",
    f"Onset 9:19 (on the cal_no_onset list of strategy_plan_Rom.json) (EXTRACTED): near side, 9:18 concludes with ara oun "
    f"(EXTRACTED), and the closure of the row before is an addressee change, from third-person argument to a "
    f"second-person singular objector (INFERRED). Far side: RP \"{R(9,19,0,3)}\" (DIATRIBE_OBJECTOR ereis_oun, RP only, in "
    f"rom_device_inventory.json) (EXTRACTED). SBLGNT reads \"{S(9,19,0,6)}\" at 9:19, where the inventory finds a "
    f"DIATRIBE_QUESTION in SBLGNT only and no objector formula (EXTRACTED), so the seam rests on the second-person verb "
    f"both witnesses print, not on either device (INFERRED); an RP pilcrow at 9:19 informs only (EXTRACTED, "
    f"pmarks_Rom.json). Inside: the APOSTROPHE of 9:20, RP \"{R(9,20,1,3)}\" (o_anthrope) (EXTRACTED), is row-internal "
    f"as the strategy directs (book_strategy_Rom.md section 2) (EXTRACTED); the vessel stem binds 9:21-9:23 (MEASURED, "
    f"w5_sweep.py); and 9:22-9:24 is a conditional opened by RP \"{R(9,22,0,5)}\" whose apodosis never comes (INFERRED; "
    f"the strategy's 9:22-9:24 anacoluthon). Close 9:24: the conditional ends on a question about those called from "
    f"Jews and nations, RP \"{R(9,24,0,3)}\" (EXTRACTED). Far side: 9:25 opens the catena on its formula, RP "
    f"\"{R(9,25,0,6)}\" (a sweep citation form, book_strategy_Rom.md section 2, not a CITATION family verse) (EXTRACTED). "
    f"Against the close: the calling stem runs 9:24, 9:25 and 9:26 across it (MEASURED) and the catena proves the claim "
    f"of 9:24 (INFERRED), so the close is held at medium_low (INFERRED).",
    ["rp:Rom.9.18 (near side: INFERENTIAL ara_oun conclusion) (EXTRACTED)",
     "rp:Rom.9.19 (far side: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change, RP pilcrow informs only) (EXTRACTED)",
     "sbl:Rom.9.19 (SBLGNT order and extra particle, DIATRIBE_QUESTION in SBLGNT only) (EXTRACTED)",
     "rp:Rom.9.20 (APOSTROPHE o_anthrope, row-internal) (EXTRACTED)",
     "rp:Rom.9.24 (close: the unfinished conditional ends on a question) (EXTRACTED)",
     "rp:Rom.9.25 (verse after the row: catena formula, a sweep citation form) (EXTRACTED)"],
    f"Carrying the row through the catena to 9:29 (one eleven-verse row 9:19-9:29), since the catena answers 9:24 and "
    f"the calling stem crosses 9:24/9:25 (w5_sweep.py) (MEASURED): rejected because a catena with its introducing formula "
    f"is the row candidate the strategy names at 9:25 (book_strategy_Rom.md section 7) (EXTRACTED) and Paul's own "
    f"question gives way at 9:25 to quoted divine speech (INFERRED). This is the row's chief uncertainty and is recorded "
    f"for Fable (INFERRED). A seam at 9:21/9:22 at the conditional is rejected because the vessel stem binds 9:21 to "
    f"9:22-9:23 (MEASURED).",
    ["DIATRIBE_OBJECTOR at 9:19 (ereis_oun, RP only) (EXTRACTED)",
     "DIATRIBE_QUESTION at 9:19 in SBLGNT only (ti_oun_any) (EXTRACTED)",
     "APOSTROPHE at 9:20 (o_anthrope, RP and SBLGNT) (EXTRACTED)",
     "sweep citation form at 9:25, the verse after the row (book_strategy_Rom.md section 2) (EXTRACTED)",
     "RP pilcrow at 9:19 (EXTRACTED)",
     "SBLGNT sign sites in the span: 9:19, 9:20, 9:23 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 9:19, 9:20 (EXTRACTED)",
     "vessel stem 9:21, 9:22, 9:23; calling stem 9:24, 9:25, 9:26 (w5_sweep.py) (MEASURED)"],
    f"Sign verses of the span as bare locations: 9:19, 9:20, 9:23 (pmarks_Rom.json) (EXTRACTED); 9:23 is a sign site, "
    f"not a difference verse, SBLGNT printing \"{S(9,23,0,2)}\" (EXTRACTED). At 9:19 SBLGNT reads \"{S(9,19,0,6)}\" "
    f"where RP reads \"{R(9,19,0,5)}\" (EXTRACTED). At 9:20 SBLGNT reads \"{S(9,20,0,4)}\" where RP reads "
    f"\"{R(9,20,0,4)}\" (EXTRACTED). Voice extent at 9:19-9:20 is contested and not decided here: the objector may speak "
    f"only the first question of 9:19, RP \"{R(9,19,3,6)}\", or both questions through RP \"{R(9,19,6,12)}\" "
    f"(INFERRED); Paul's reply opens at 9:20 in either reading, after the objector's words (INFERRED). The vessels of "
    f"wrath and of mercy in 9:22-9:23 belong to the divided election readings (individual and eternal destiny in some "
    f"Reformed readings; corporate or historical vocation in others), reported here and never adjudicated (ASSUMED: no "
    f"reception source staged). The scriptural wording behind the potter image is in no staged witness (UNAVAILABLE). "
    f"The WEB paragraph start at 9:19 was not used (EXTRACTED).")

# ---------------- W5-010 9:25-9:29 ----------------
row("Rom.9.25-Rom.9.29", P20, "scripture_catena", "medium_low", True,
    "scripture catena (Hosea, then Isaiah) closing the parent",
    f"Onset 9:25, near side: the 9:22-9:24 conditional ends on its question at 9:24 (INFERRED). Far side: the catena "
    f"opens on its formula, RP \"{R(9,25,0,6)}\" (a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED), and "
    f"9:25-9:29 is held whole with its introducing formula verse (section 6 and section 10 C4) (EXTRACTED). Inside: Hosea "
    f"(9:25-9:26) on those once not a people being called, then Isaiah (9:27-9:29) on Israel's remnant, introduced by "
    f"CITATION esaias_legei_krazei at 9:27, RP \"{R(9,27,0,3)}\", and kathos_proeireken at 9:29, RP "
    f"\"{R(9,29,1,4)}\" (rom_device_inventory.json) (EXTRACTED); no row seam falls inside the catena (INFERRED). Close "
    f"9:29: the citation ends with the verse, RP \"{R(9,29,11,20)}\" (EXTRACTED), and the seed stem of 9:7-9:8 returns "
    f"here (w5_sweep.py) (MEASURED), closing P20 on its opening theme (INFERRED). Far side: 9:30 opens DIATRIBE_QUESTION "
    f"RP \"{R(9,30,0,3)}\" (ti_oun_eroumen) (EXTRACTED), where the argument's voice resumes in the first person plural "
    f"(INFERRED); an RP pilcrow at 9:30 informs only (pmarks_Rom.json) (EXTRACTED). The plan grades 9:29/9:30 C, with "
    f"the rival 9:33/10:1 recorded for P21 (book_strategy_Rom.md section 5) (EXTRACTED), so C10 caps this row at medium, "
    f"and the contested near seam holds it at medium_low (INFERRED).",
    ["rp:Rom.9.24 (near side: the unfinished conditional ends on a question) (INFERRED)",
     "rp:Rom.9.25 (far side: catena formula, a sweep citation form) (EXTRACTED)",
     "rp:Rom.9.27 (CITATION esaias_legei_krazei inside the catena) (EXTRACTED)",
     "rp:Rom.9.29 (CITATION kathos_proeireken, the catena ends, seed stem returns, by w5_sweep.py) (MEASURED)",
     "rp:Rom.9.30 (verse after the row: DIATRIBE_QUESTION ti_oun_eroumen, RP pilcrow informs only, C seam) (EXTRACTED)"],
    f"Joining the catena to 9:19-9:24 (see W5-009): the catena proves the calling of Jews and nations claimed at 9:24 "
    f"(INFERRED), and the calling stem crosses the seam (w5_sweep.py) (MEASURED); rejected because the catena with its "
    f"formula is a separable unit the strategy names as a row candidate at 9:25 (EXTRACTED, book_strategy_Rom.md section "
    f"7). A seam at 9:26/9:27 between Hosea and Isaiah is barred: 9:27 opens another citation formula, not a return of "
    f"the argument's own voice (section 10 C4) (EXTRACTED).",
    ["CITATION at 9:27 (esaias_legei_krazei) and 9:29 (kathos_proeireken) (EXTRACTED)",
     "sweep citation form at 9:25 (book_strategy_Rom.md section 2) (EXTRACTED)",
     "DIATRIBE_QUESTION at 9:30, the verse after the row (ti_oun_eroumen) (EXTRACTED)",
     "RP pilcrow at 9:30 (EXTRACTED)",
     "SBLGNT sign sites in the span: 9:26, 9:27, 9:28 (EXTRACTED)",
     "RP/SBLGNT difference verses in the span: 9:26, 9:27, 9:28 (EXTRACTED)",
     "calling stem 9:24, 9:25, 9:26; seed stem 9:7, 9:8, 9:29 (w5_sweep.py) (MEASURED)"],
    f"Sign verses of the span as bare locations: 9:26, 9:27, 9:28 (pmarks_Rom.json) (EXTRACTED). At 9:26 SBLGNT reads "
    f"\"{S(9,26,6,8)}\" where RP reads \"{R(9,26,6,8)}\" (EXTRACTED). At 9:27 SBLGNT reads \"{S(9,27,18,21)}\" where RP "
    f"reads \"{R(9,27,18,21)}\" (EXTRACTED). At 9:28 SBLGNT prints a shorter verse, \"{S(9,28,3,7)}\", where RP reads "
    f"\"{R(9,28,3,12)}\" (EXTRACTED). The formulas at 9:25, 9:27 and 9:29 and the 9:29 close stand in both witnesses "
    f"after the skeleton (gen_w5.py slices) (MEASURED), so no edge rests on a difference (INFERRED). The source "
    f"wording behind the Hosea and Isaiah citations is in no staged witness (UNAVAILABLE); the prophets are "
    f"named because RP and SBLGNT name them (EXTRACTED). The catena's far edge is also the W5/W6 part boundary, which W6 "
    f"weighs from its side (book_strategy_Rom.md section 9) (EXTRACTED). The WEB paragraph starts at 9:27, 9:29 and 9:30 "
    f"were not used (EXTRACTED).")
