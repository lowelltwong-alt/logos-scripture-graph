# KR5: records, file 3 of 7

## W5-004, Romans 8:31-8:34

Ids: public M8-Rom-043, part W5-004; this index keys it as W5-004 (from Rom/close/row_id_crosswalk.v1.json).
W5-004  Rom.8.31-Rom.8.34  confidence: medium_low  (full process, this checkout)
  hardness: 34 in Rom (score 4.314)
  signals: confidence 0.405, boundary_contested 0.3, objections 0.702, escalated 0.631, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 8:31, far side: DIATRIBE_QUESTION RP "Τί οὖν ἐροῦμεν πρὸς ταῦτα" (rp:Rom.8.31) (rom_device_inventory.json ti_oun_eroumen, RP and SBLGNT) (EXTRACTED), whose demonstrative object looks back on the chain just ended (INFERRED); an RP pilcrow stands at 8:31 and informs only (pmarks_Rom.json) (EXTRACTED). Near side and C1: 8:31 is on the cal_no_onset list (strategy_plan_Rom.json) (EXTRACTED), and the row before closes on the climax of the aorist chain at 8:30 (INFERRED), which is none of the closure kinds that list names, since 8:30 carries no me genoito, no citation end, no doxology, no amen, no benediction and no addressee change (EXTRACTED from the family lists of rom_device_inventory.json, save the addressee change, whose absence is INFERRED); so no listed closure stands in 8:30, and the row opens at the start of parent P18, on the plan's seam, a parent seam graded A (book_strategy_Rom.md section 5) (EXTRACTED). Close 8:34: the phrase RP "ὑπὲρ ἡμῶν" (rp:Rom.8.31) stands at 8:31, 8:32 and 8:34 and in no verse of 8:35-8:39 (w5_sweep.py) (MEASURED), framing a run of questions in court language with their answers: 8:33 asks who will accuse and answers with God as the one justifying; 8:34 asks who condemns and answers with the Christ clauses ending on intercession, RP "ὃς καὶ ἐντυγχάνει ὑπὲρ ἡμῶν" (rp:Rom.8.34) (the court reading is INFERRED) (EXTRACTED). Far side: 8:35 asks a fresh question on separation from love, RP "Τίς ἡμᾶς χωρίσει
~ ἀπὸ τῆς ἀγάπης τοῦ χριστοῦ" (rp:Rom.8.35) (EXTRACTED), whose separation stem returns only at 8:39 (MEASURED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): One row for all of P18, 8:31-8:39 (nine verses): the questions run past 8:34, since 8:35 opens with the same interrogative as 8:33, RP "Τίς" (rp:Rom.8.33) at 8:33 and "Τίς" (rp:Rom.8.35) at 8:35 (EXTRACTED), so this split cuts a question series (INFERRED). Rejected narrowly, because the court vocabulary and its for-us frame end at 8:34 while 8:35-8:39 carries its own separation frame (w5_sweep.py) (MEASURED); the rival is recorded for Fable (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): "What then shall we say about these things?" opens the great close of chapter 8. The writer saw that all of 8:31-39 could be one passage, because the questions run on: "who" opens 8:33, 8:34 and 8:35 alike. It was divided after 8:34 all the same, and the writer called the decision narrow. Up to 8:34 the words are those of a court, with accuser, judge and advocate, and "for us" returns in 8:31, 8:32 and 8:34 and not after it. From 8:35 the subject is what could separate us from Christ's love. The writer marked the undivided version for the campaign's final review. The reviewers raised nothing about this break, and the judge kept both passages without discussing the question.  Other rulings: steps 8, 9, 10, 11

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.8.31-Rom.8.34
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L46
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "8:30/8:31: near side has no C1 closure kind (row says so), far side DIATRIBE_QUESTION, plan grade A (L1-W5-007); 8:34/8:35: 'for us' phrase at 8:31, 8:32, 8:34 (and RP 8:26) and none in 8:35-8:39 confirmed; far side 8:35 an asyndetic question on separation"}, {"step": "2 devices", "result": "ti_oun_eroumen at 8:31 confirmed; no other inventory key in 8:32-8:34"}, {"step": "3 voice extent", "result": "questions in the first-person plural voice, each answered in its own verse (8:33, 8:34); no objector"}, {"step": "4 citations and catenae", "result": "no citation in 8:31-8:34"}, {"step": "5 parents, typing, granularity, confidence", "result": "P18; 4 verses; diatribe_exchange fits section 6; medium_low; one-row P18 rival recorded"}, {"step": "6 disputed passages and reception", "result": "no disputed passage; no reception claim"}, {"step": "7 quotations, tiers, unquoted runs", "result": "quotes found; sign 8:34 listed, differences 8:32, 8:34 disclosed; 'addressee change' absence tagged EXTRACTED (L1-W5-008); 'rP' and doubled verse (L1-W5-009)"}]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /rows_checked/3
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "12 quoted Greek strings in the row's fields (9 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.31-Rom.8.34 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part."}, {"step": "2 witness differences", "result": "pmarks_Rom.json sign verses in Rom.8.31-Rom.8.34: 8:34; device_notes lists each as a bare location. Difference verses in the span: 8:32, 8:34; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton)."}, {"step": "3 numbering and zones", "result": "Span Rom.8.31-Rom.8.34 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 16 witness tokens (13 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py)."}, {"step": "4 seam in Greek, both sides", "result": "Onset 8:30/8:31: \"Τί οὖν ἐροῦμεν\" (rp:Rom.8.31), as under W5-003; the formula bears the seam, and the row itself reports that 8:30 offers none of the closure kinds C1 lists and sends that to the end review. Close 8:34/8:35: 8:35 opens \"Τίς\" (rp:Rom.8.35) with no connective, the interrogative that also opens 8:33 and 8:34; alone it marks no break and tells mildly
~ against, as the row says. The for-us phrase stands in RP at 8:26, 8:31, 8:32, 8:34 and in SBLGNT at 8:31, 8:32, 8:34 (work/s5_build.py on the skeleton), which is what the row reports."}, {"step": "5 marks", "result": "pmarks_Rom.json over Rom.8.31-Rom.8.34 and the verse after it (8:35): RP pilcrows at 8:31; WEB paragraph starts at 8:31, 8:35. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only."}, {"step": "6 lexical layer", "result": "8:34's participle is \"κατακρίνων\" (rp:Rom.8.34) in RP and \"⸀κατακρινῶν\" (sbl:Rom.8.34) in SBLGNT, an accent difference at a sign, which the row discloses; rom_parsing.v1.jsonl labels both present active participle (lines 3673 and 10846, REPORTED), so the layer reports no tense difference although the accents differ (see unresolved_uncertainty). The verb that closes 8:34 is the simplex of 8:27 (rom_lemma.v1.jsonl lines 3572 and 3690, key G1793)."}, {"step": "7 tiers on Greek claims", "result": "The phrase counts carry MEASURED with the script named; the courtroom reading carries INFERRED; refs [0] puts 'the aorist chain ends' under EXTRACTED (finding L2-W5-008); device_notes miscases RP once and names 8:34 twice (finding L2-W5-011)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /rows_checked/3
   4. L1, claude-opus-5-5: OBJECTED [L1-W5-007]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        evidence: ["strategy_plan_Rom.json cal_no_onset lists 8:31; strategy section 2 device-onset decision: a DIATRIBE_QUESTION opens a PARENT only with a listed closure on the near side; Rom.8.30 carries none of the listed kinds (no ME_GENOITO, CITATION, DOXOLOGY, DOXOLOGY_AMEN, benediction or VOCATIVE verse at 8:30 in rom_device_inventory.json)", "strategy section 5 grades P18's opening A on the family alone, so the plan and the section 2 rule disagree at 8:30/8:31; the row discloses this and sends it to Fable", "_validate_writer_part_rom.py passed C1 on this row with no warning; the rationale holds the closure words only inside a negated list ('no me genoito, no citation end, no doxology, no amen, no benediction and no addressee change'), so the keyword predicate passes in form"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/6
   5. L1, claude-opus-5-5: OBJECTED [L1-W5-008]
        kind: DEFECT
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "(EXTRACTED from the family lists of rom_device_inventory.json)", "new": "(EXTRACTED from the family lists of rom_device_inventory.json, save the addressee change, whose absence is INFERRED)"}
        evidence: ["W5-004 boundary_rationale tags 'no addressee change' as EXTRACTED from the family lists of rom_device_inventory.json; an addressee change is not an inventory family (strategy section 2 family table), so its absence cannot be read from those lists; strategy section 8 rule 8 allows EXTRACTED for a negative claim only when read from an inventory list"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/7
   6. L1, claude-opus-5-5: OBJECTED [L1-W5-009]
        kind: DEFECT
        tier: wording
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "At 8:34 rP prints", "new": "RP prints"}
        evidence: ["W5-004 device_notes reads 'At 8:34 rP prints ... (rp:Rom.8.34) at 8:34': a case error in the siglum and the verse named twice"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/8
   7. L2, claude-fable-5-2: OBJECTED [L2-W5-011]
        kind: DEFECT
        tier: wording
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "At 8:34 rP prints", "new": "RP prints"}
        evidence: ["W5-004 device_notes reads 'At 8:34 rP prints' and then repeats 'at 8:34' after the quotation: the primary witness's siglum is miscased and the verse is named twice in one clause. No fact changes."]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/10
   8. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W5.json
        why: PB accepts part W5 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/42
   9. part_boss, claude-fable-5-2: ruled [L1-W5-007]
        disposition: correction
        reason: Class C1 (C1-R1) answers the question the row sent to Fable: 8:31 is the start of parent P18 and a device-onset verse, no listed closure stands in 8:30, and a row at a plan parent start opens on the plan's seam and says so. The row's own list already shows no closure. The declared form is installed and the words 'the mismatch is sent to Fable' go, since the class ruling has decided it. The lens's point about the validator's predicate is the orchestrator's.
        ref: 9
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/6
  10. part_boss, claude-fable-5-2: ruled [L1-W5-008]
        disposition: correction
        reason: Class T (T-a): a negative read from the inventory's family lists is EXTRACTED; that no addressee change stands at 8:30 is a reading. The lens's wording is installed.
        ref: 8
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/7
  11. part_boss, claude-fable-5-2: ruled [L1-W5-009]
        disposition: for_fable_end_review
        reason: Wording that changes no fact (OW-40): a miscased siglum and a verse named twice.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/8
  12. part_boss, claude-fable-5-2: ruled [L2-W5-011]
        disposition: for_fable_end_review
        reason: Wording that changes no fact (OW-40); the same clause as L1-W5-009.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/24
  13. disputes record: stated its reason
        listed_because: ["Rom.8.31-Rom.8.34: confidence medium_low", "a question about it was sent to the end review"]
        escalation: The writer marked the rival, 8:31-39 as one passage, for the campaign's final review. The rulings on this part and on the whole book do not answer it.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "8:31-8:34 stays as the writer drew it.", "reason": "The passage opens at 8:31 on the plan's break, which the record now says plainly; the two passages of 8:31-39 were kept, with no comment on the writer's rival.", "evidence": "Rom/review/landed/ruling_PB_W5.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 8:31-8:34 before and after.
        still_open: Whether 8:31-39 should be one passage. The writer sent the question on, it is on the final-review list (ROM-FE-LATE-16), and nobody has ruled. Whether the plan's grade for the break before 8:31 may stand, since nothing on the list of closing signs stands in the verse before, is routed item ROM-FE-TB-01.
        would_change_it: UNAVAILABLE
        story: "What then shall we say about these things?" opens the great close of chapter 8. The writer saw that all of 8:31-39 could be one passage, because the questions run on: "who" opens 8:33, 8:34 and 8:35 alike. It was divided after 8:34 all the same, and the writer called the decision narrow. Up to 8:34 the words are those of a court, with accuser, judge and advocate, and "for us" returns in 8:31, 8:32 and 8:34 and not after it. From 8:35 the subject is what could separate us from Christ's love. The writer marked the undivided version for the campaign's final review. The reviewers raised nothing about this break, and the judge kept both passages without discussing the question.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/23
  14. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: device_notes
        proposed_cure: Leave to the routed items.
        defective_text: At 8:34 rP prints
        byte_evidence: rP for RP stands twice in the corpus and sBLGNT once (W5-001 or W5-004, and W5-002).
        -> sp_durable/Rom/merged_close/lane_b_e1/final_check.json /residual/7
  15. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: device_notes
        proposed_cure: Leave to the routed items.
        defective_text: At 8:34 rP prints
        byte_evidence: rP for RP stands twice in the corpus and sBLGNT once (W5-001 or W5-004, and W5-002).
        -> sp_durable/Rom/merged_close/lane_b_e1/postcheck.json /residual/7
  16. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L13
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L14
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L17
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: unit_type of W6-007 beside W8-008 and W2-005 (catena inside an argument); of W5-005 and W6-004 beside W5-004 (a question with its answer); the confidence of W5-007 (high) beside W5-008 and W6-011 (medium); the spread of the scale between writers (W9 has no medium_low row; W5 has two of the six high rows).
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L56
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L13
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L14
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L17
  23. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L56
  24. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L13
  25. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L14
  26. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L17
  27. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L56
  28. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L13
  29. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L14
  30. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L17
  31. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L56
  32. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L13
  33. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L14
  34. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L17
  35. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L56
  36. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-04]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L13
  37. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L14
  38. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-08]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L17
  39. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L56
  40. part_boss, claude-fable-5-2: left open [L1-W5-009]
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /for_fable_end_review/3
  41. part_boss, claude-fable-5-2: left open [L2-W5-011]
        what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /for_fable_end_review/7
  42. low-confidence register: left open
        why_low_confidence: Recorded at medium_low confidence for Rom.8.31-Rom.8.34; no sentence of the row's boundary reasoning passes the transcription filter (witness bytes, quotations, internal codes, process talk), so its reason is not transcribed here.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L615
  43. specialist-review queue: left open
        why_frontier_review_needed: Composed from measured facts: Rom.8.31-Rom.8.34 is recorded at medium_low confidence, 5 questions on record and still open name it, and the two blind lanes do not differ on whether it holds a defect.
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L615
  44. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.8.28-Rom.8.30 and Rom.8.35-Rom.8.39, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 5 questions on record name it, the widest of them classed one book. The review record names it together with 7 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L615
  No separate step found for: cross_check, author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

