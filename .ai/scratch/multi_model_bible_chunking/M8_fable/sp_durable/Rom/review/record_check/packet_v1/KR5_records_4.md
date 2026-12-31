# KR5: records, file 4 of 7

## W5-005, Romans 8:35-8:39

Ids: public M8-Rom-044, part W5-005; this index keys it as W5-005 (from Rom/close/row_id_crosswalk.v1.json).
W5-005  Rom.8.35-Rom.8.39  confidence: medium_low  (full process, this checkout)
  hardness: 44 in Rom (score 3.35)
  signals: confidence 0.405, boundary_contested 0.3, objections 0.44, escalated 0.25, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 8:35, near side: the for-us frame and the court answers end at 8:34 on the intercession clause, RP "ὃς καὶ ἐντυγχάνει ὑπὲρ ἡμῶν" (rp:Rom.8.34) (the frame is MEASURED by w5_sweep.py) (EXTRACTED). Far side: RP "Τίς ἡμᾶς χωρίσει ἀπὸ τῆς ἀγάπης τοῦ χριστοῦ" (rp:Rom.8.35) asks a new question about separation from love (INFERRED as a new subject) (EXTRACTED), and 8:35 carries no inventory formula (EXTRACTED), nor does an RP pilcrow stand at 8:35 (EXTRACTED). The same interrogative opens 8:33, 8:34 and 8:35 (EXTRACTED by slicing), which counts against this seam (INFERRED). Inside: CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED) stays with the question it serves, and the argument's own voice comes back at 8:37 with RP "Ἀλλ’ ἐν τούτοις πᾶσιν ὑπερνικῶμεν" (rp:Rom.8.37) (EXTRACTED), which answers 8:35 (INFERRED). Close 8:39: the separation stem returns, RP "δυνήσεται ἡμᾶς χωρίσαι ἀπὸ τῆς ἀγάπης τοῦ θεοῦ" (rp:Rom.8.39) (EXTRACTED), an inclusio with 8:35, the stem standing at those two verses only in 8:17-9:30 (w5_sweep.py) (MEASURED); the love stem of 8:35 and 8:37 returns there too (MEASURED). The verse ends on the verse-final 'our Lord' phrase the strategy records at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED). Far side: the parent seam 8:39/9:1, graded B (section 5) (EXTRACTED), where 9:1 opens an asyndetic first-person oath, RP "Ἀλήθειαν λέγω ἐν χριστῷ, οὐ ψεύδομαι" (rp:Rom.9.1) (EXTRACTED), turning to Paul's kin
~ (INFERRED); no RP pilcrow stands at 9:1 (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Two rivals. (a) The nine-verse single row for P18 (see W5-004), which keeps the question series unbroken (INFERRED). (b) A seam at 8:37/8:38 parting the conviction, RP "Πέπεισμαι γὰρ ὅτι" (rp:Rom.8.38) (EXTRACTED), from the answer it grounds: rejected because the gar of 8:38 grounds 8:37 (INFERRED) and 8:38-8:39 complete the separation inclusio opened at 8:35 (MEASURED). Rival (a) is the stronger and goes to Fable (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 9)

  THE RULING IN ITS OWN WORDS (step 9, disputes record; the longest reason given): "Who shall separate us from the love of Christ?" The question of 8:35 is answered in 8:37, and 8:39 closes the circle: nothing can separate us from the love of God. The verb "separate" stands at those two places and nowhere else from 8:17 to 9:30. The doubt is at the start, because the same "who" that opens 8:33 and 8:34 opens 8:35, so the break cuts into a chain of questions. The writer called the undivided 8:31-39 the stronger of two rivals and marked it for the campaign's final review. The other rival, a cut before "for I am persuaded" in 8:38, failed because that verse gives the reason for 8:37. The end is firm: 9:1 begins Paul's oath about his own people. No one asked to move either end.  Other rulings: steps 6, 7, 8

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.8.35-Rom.8.39
        confidence: medium_low
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L47
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "8:34/8:35 as in W5-004; 8:39/9:1 parent seam B: separation stem only at 8:35 and 8:39 (confirmed), 'our Lord' phrase at 8:39 per section 2, far side asyndetic oath at 9:1, no RP pilcrow at 9:1 (confirmed)"}, {"step": "2 devices", "result": "kathos_gegraptai at 8:36 confirmed; suite mark_symmetry flag on 'no RP pilcrow at 8:35' is a true negative claim (8:35 carries only a WEB start)"}, {"step": "3 voice extent", "result": "the 8:36 quotation speaks in the cited voice; the argument's voice returns at 8:37 with alla, per section 8 rule 4"}, {"step": "4 citations and catenae", "result": "citation 8:36 row-internal as the 6-8 target directs; G5 WEB marker before 8:37 excluded"}, {"step": "5 parents, typing, granularity, confidence", "result": "P18; 5 verses; typed argument though a question with its answer (L1-W5-010); medium_low"}, {"step": "6 disputed passages and reception", "result": "no disputed passage"}, {"step": "7 quotations, tiers, unquoted runs", "result": "quotes found; sign 8:38 listed, difference disclosed"}]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /rows_checked/4
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "8 quoted Greek strings in the row's fields (7 cited rp, 1 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.35-Rom.8.39 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part."}, {"step": "2 witness differences", "result": "pmarks_Rom.json sign verses in Rom.8.35-Rom.8.39: 8:38; device_notes lists each as a bare location. Difference verses in the span: 8:38; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 2, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton)."}, {"step": "3 numbering and zones", "result": "Span Rom.8.35-Rom.8.39 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 13 witness tokens (12 rp, 1 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py)."}, {"step": "4 seam in Greek, both sides", "result": "Onset 8:34/8:35: \"Τίς\" (rp:Rom.8.35) with no connective; neutral to mildly against, as the row records. Close 8:39/9:1: 9:1 opens \"Ἀλήθειαν λέγω\" (rp:Rom.9.1) with no connective and a first person singular verb after the first person plural of 8:35-8:39, the same in both witnesses; the Greek bears the B-graded parent seam."}, {"step": "5 marks", "result": "pmarks_Rom.json
~ over Rom.8.35-Rom.8.39 and the verse after it (9:1): RP pilcrows at none; WEB paragraph starts at 8:35, 8:37, 9:1. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only. The suite's one mark_symmetry flag (an RP claim at 8:35) falls on the row's denial of a pilcrow there, which pmarks confirms."}, {"step": "6 lexical layer", "result": "The separation verb stands at 8:35 and 8:39 only in 8:17-9:30 (rom_lemma.v1.jsonl lines 3695, 3763), as the row says. The love verb and noun stand at 8:28, 8:35, 8:37, 8:39 (lines 3579, 3698, 3734, 3766), and the verb also at 9:13 and 9:25 (lines 3975, 4172, 4173, the same key G0025), which the row's list omits (finding L2-W5-005). 9:1's verb is first person singular (rom_parsing.v1.jsonl line 3777)."}, {"step": "7 tiers on Greek claims", "result": "The inclusio count carries MEASURED with the script named; UNAVAILABLE on the source wording of the 8:36 citation fits the staged files; refs [4] puts 'asyndetic first-person oath' under EXTRACTED (finding L2-W5-008); the love-stem list is tiered MEASURED and is incomplete over the row's stated sweep range (finding L2-W5-005)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /rows_checked/4
   4. L1, claude-opus-5-5: OBJECTED [L1-W5-010]
        kind: CONCERN
        tier: row
        field: unit_type
        exact_correction: {"field": "unit_type", "old": "argument", "new": "diatribe_exchange"}
        evidence: ["Rom_rp.txt Rom.8.35 opens the question \"Τίς ἡμᾶς χωρίσει\" (rp:Rom.8.35) and Rom.8.37 answers \"Ἀλλ’ ἐν τούτοις πᾶσιν ὑπερνικῶμεν\" (rp:Rom.8.37); W5-005 boundary_rationale itself says 8:37 'answers 8:35 (INFERRED)'", "strategy section 6 defines diatribe_exchange as 'a question, objection or apostrophe with its answer'; W5-004, the same question-and-answer form in the same parent, is typed diatribe_exchange, W5-005 argument"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/9
   5. L2, claude-fable-5-2: OBJECTED [L2-W5-005]
        kind: CONCERN
        tier: byte
        field: observed_substrate_signals
        exact_correction: {"field": "observed_substrate_signals", "old": ["CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)", "verse-final 'our Lord' phrase at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED)", "no RP pilcrow at 8:35, 8:37 or 9:1 (EXTRACTED)", "separation stem 8:35, 8:39 and love stem 8:28, 8:35, 8:37, 8:39 (w5_sweep.py) (MEASURED)"], "new": ["CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)", "verse-final 'our Lord' phrase at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED)", "no RP pilcrow at 8:35, 8:37 or 9:1 (EXTRACTED)", "separation stem 8:35, 8:39 and love stem 8:28, 8:35, 8:37, 8:39, listed for 8:17-8:39 only (w5_sweep.py) (MEASURED)"]}
        evidence: ["Rom_rp.txt: the love verb stands at Rom.9.13, \"ἠγάπησα\" (rp:Rom.9.13) (word 4), and twice at Rom.9.25, \"ἠγαπημένην\" (rp:Rom.9.25) (words 16 and 17); both verses lie inside the range the row gives for its sweep ('in 8:17-9:30', boundary_rationale).", "rom_lemma.v1.jsonl lines 3975, 4172 and 4173 carry lexeme key G0025, the key of line 3579 (Rom.8.28) and line 3734 (Rom.8.37) (lemma tier REPORTED); the noun stands at 8:35 and 8:39 (lines 3698, 3766). SBLGNT side: lines 11147, 11345, 11346.", "Entry [3] lists 'love stem 8:28, 8:35, 8:37, 8:39' as MEASURED by the writer's sweep. The list reaches outside the row's parent to 8:28 but omits 9:13 and 9:25. The omitted forms are augmented or reduplicated, so their first letter differs from the stem's; whether that is why the sweep missed them cannot be said, because the writer's script is not an input of this lane.", "No seam moves: 9:13 and 9:25 lie outside P18, and the rationale's own claim (the love stem of 8:35 and 8:37 returns at 8:39) is true on the bytes. The correction scopes the list to the verses where it is complete (measured here: no other form of either lexeme in 8:17-8:39)."]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/4
   6. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W5.json
        why: PB accepts part W5 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/43
   7. part_boss, claude-fable-5-2: ruled [L1-W5-010]
        disposition: for_fable_end_review
        reason: A classification label, not a seam or a stated fact: W5-005 holds the question of 8:35 with its answer at 8:37 whichever type it carries. The lens quotes the strategy's definition of diatribe_exchange, which this lane cannot read, and L2 raised nothing here.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/9
   8. part_boss, claude-fable-5-2: ruled [L2-W5-005]
        disposition: correction
        reason: Byte finding confirmed. Measured (s05 stem): in RP 8:17-9:30 the love stem stands unaugmented at 8:28, 8:35, 8:37 and 8:39 and augmented at 9:13 and twice at 9:25, so the signal's list is complete only for 8:17-8:39. The lens's scoping is installed.
        ref: 10
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/18
   9. disputes record: stated its reason
        listed_because: ["Rom.8.35-Rom.8.39: confidence medium_low", "a question about it was sent to the end review"]
        escalation: The writer marked the rival, 8:31-39 as one passage, for the campaign's final review. The label question was sent there by the judge of this part.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "8:35-8:39 stays as the writer drew it.", "reason": "No passage crosses the breaks at 8:30/8:31 and 8:39/9:1, and the quotation of 8:36 stays inside its passage, so 8:35-39 was kept.", "evidence": "Rom/review/landed/ruling_PB_W5.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 8:35-8:39 before and after.
        still_open: Whether 8:31-39 should be one passage: the writer sent the question on, it is on the final-review list (ROM-FE-LATE-16), and nobody has ruled. Also whether 8:35-39 is labelled rightly.
        would_change_it: UNAVAILABLE
        story: "Who shall separate us from the love of Christ?" The question of 8:35 is answered in 8:37, and 8:39 closes the circle: nothing can separate us from the love of God. The verb "separate" stands at those two places and nowhere else from 8:17 to 9:30. The doubt is at the start, because the same "who" that opens 8:33 and 8:34 opens 8:35, so the break cuts into a chain of questions. The writer called the undivided 8:31-39 the stronger of two rivals and marked it for the campaign's final review. The other rival, a cut before "for I am persuaded" in 8:38, failed because that verse gives the reason for 8:37. The end is firm: 9:1 begins Paul's oath about his own people. No one asked to move either end.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/24
  10. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L14
  11. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: unit_type of W6-007 beside W8-008 and W2-005 (catena inside an argument); of W5-005 and W6-004 beside W5-004 (a question with its answer); the confidence of W5-007 (high) beside W5-008 and W6-011 (medium); the spread of the scale between writers (W9 has no medium_low row; W5 has two of the six high rows).
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L56
  12. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L14
  13. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 11)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L56
  14. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L14
  15. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 11)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L56
  16. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L14
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 11)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L56
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L14
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 11)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L56
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-05]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L14
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-02]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 11)
        why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
        status: open
        (this record speaks of 9 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L56
  22. part_boss, claude-fable-5-2: left open [L1-W5-010]
        what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
        why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /for_fable_end_review/4
  23. low-confidence register: left open
        why_low_confidence: The same interrogative opens 8:33, 8:34 and 8:35 (EXTRACTED by slicing), which counts against this seam (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L616
  24. specialist-review queue: left open
        why_frontier_review_needed: Boundary reasoning on record: the love stem of 8:35 and 8:37 returns there too (MEASURED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L616
  25. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.8.31-Rom.8.34 and Rom.9.1-Rom.9.5, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 4 questions on record name it, the widest of them classed campaign wide. The review record names it together with 8 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L616
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

## W5-009, Romans 9:19-9:29

Ids: public M8-Rom-048, part W5-009; this index keys it as W5-009 (from Rom/close/row_id_crosswalk.v1.json).
W5-009  Rom.9.19-Rom.9.29  confidence: medium_low  (full process, this checkout)
  hardness: 3 in Rom (score 7.469)
  signals: confidence 0.405, boundary_contested 0.6, boundary_moved 1.0, objections 0.607, escalated 0.429, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 9:19 (on the cal_no_onset list of strategy_plan_Rom.json) (EXTRACTED): near side, 9:18 concludes with ara oun (EXTRACTED), and the closure of the row before is an addressee change, from third-person argument to a second-person singular objector (INFERRED). Far side: RP "Ἐρεῖς οὖν μοι" (rp:Rom.9.19) (DIATRIBE_OBJECTOR ereis_oun, RP only, in rom_device_inventory.json) (EXTRACTED). SBLGNT reads "Ἐρεῖς ⸂μοι οὖν⸃· Τί ⸀οὖν ἔτι" (sbl:Rom.9.19) at 9:19, where the inventory finds a DIATRIBE_QUESTION in SBLGNT only and no objector formula (EXTRACTED), so the seam rests on the second-person verb both witnesses print, not on either device (INFERRED); an RP pilcrow at 9:19 informs only (pmarks_Rom.json) (EXTRACTED). Inside: the APOSTROPHE of 9:20, RP "ὦ ἄνθρωπε" (rp:Rom.9.20) (o_anthrope) (EXTRACTED), is row-internal as the strategy directs (book_strategy_Rom.md section 2) (EXTRACTED); the vessel stem binds 9:21-9:23 (w5_sweep.py) (MEASURED); and 9:22-9:24 is a conditional opened by RP "Εἰ δὲ θέλων ὁ θεὸς" (rp:Rom.9.22) whose apodosis never comes (the strategy's 9:22-9:24 anacoluthon) (INFERRED). 9:24, inside the row, ends the conditional on a question about those called from Jews and nations, RP "οὓς καὶ ἐκάλεσεν" (rp:Rom.9.24) (EXTRACTED). 9:25 opens no row: its formula, RP "Ὡς καὶ ἐν τῷ Ὡσηὲ λέγει" (rp:Rom.9.25) (a sweep citation form, book_strategy_Rom.md section 2, not a CITATION family verse) (EXTRACTED), opens on a comparative particle
~ that ties the citation back to 9:24 (INFERRED); the calling stem runs 9:24, 9:25 and 9:26 (w5_sweep.py) (MEASURED); and the catena proves the claim of 9:24, so it stays in the row of the claim it proves (INFERRED). The owner decided on 2026-12-22 that 9:19-9:29 is one passage (Rom/owner_inputs/owner_words_2026-12-22.md) (EXTRACTED). 9:25-9:29 is held whole with its introducing formula verse (section 6 and section 10 C4) (EXTRACTED). In the catena: Hosea (9:25-9:26) on those once not a people being called, then Isaiah (9:27-9:29) on Israel's remnant, introduced by CITATION esaias_legei_krazei at 9:27, RP "Ἠσαΐας δὲ κράζει" (rp:Rom.9.27), and kathos_proeireken at 9:29, RP "καθὼς προείρηκεν Ἠσαΐας" (rp:Rom.9.29) (rom_device_inventory.json) (EXTRACTED). Close 9:29: the citation ends with the verse, RP "ὡς Σόδομα ἂν ἐγενήθημεν, καὶ ὡς Γόμορρα ἂν ὡμοιώθημεν" (rp:Rom.9.29) (EXTRACTED), and the seed stem of 9:7-9:8 returns here (w5_sweep.py) (MEASURED), closing P20 on its opening theme (INFERRED). Far side: 9:30 opens DIATRIBE_QUESTION RP "Τί οὖν ἐροῦμεν" (rp:Rom.9.30) (ti_oun_eroumen) (EXTRACTED), where the argument's voice resumes in the first person plural (INFERRED); an RP pilcrow at 9:30 informs only (pmarks_Rom.json) (EXTRACTED). The plan grades 9:29/9:30 C, with the rival 9:33/10:1 recorded for P21 (book_strategy_Rom.md section 5) (EXTRACTED), so C10 caps this row at medium, and the rival seams inside it, at 9:21/9:22 and 9:24/9:25, hold it at medium_low (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Two rows, 9:19-9:24 and 9:25-9:29, the writer's own division, which the owner replaced on 2026-12-22 (EXTRACTED). For it: a catena with its introducing formula is the row candidate the strategy names at 9:25 (book_strategy_Rom.md section 7) (EXTRACTED), and Paul's own question gives way at 9:25 to quoted divine speech (INFERRED). Rejected because that seam falls inside an unfinished sentence, before a clause of comparison that depends on 9:24 (INFERRED). A second rival is 9:19-9:21 and 9:22-9:29: a new sentence begins at 9:22 and the address to one person is not carried on (INFERRED). Rejected because the vessel stem binds 9:21 to 9:22-9:23 (w5_sweep.py) (MEASURED) and 9:21 would end a row on a question left unanswered (INFERRED). A seam at 9:26/9:27 between Hosea and Isaiah is barred: 9:27 opens another citation formula, not a return of the argument's own voice (section 10 C4) (EXTRACTED).

  WHAT WOULD CHANGE IT: Reading 9:22-24 as a finished sentence, or a rule of the book that a run of quotations always opens a passage of its own. (step 15) / UNAVAILABLE (step 16)

  THE RULING IN ITS OWN WORDS (step 15, disputes record; the longest reason given): "You will say then to me": in 9:19 an objector speaks, and Paul answers with the potter and the clay. Until 2026-12-22 the passage ended at 9:24, and the quotations after it stood alone as 9:25-29. The trouble is that 9:25 opens with a comparison, "As he says also in Hosea", which hangs on 9:24, and that the word "called" runs on from 9:24 into the first quotation. So the break parted what Paul says about the people God called from the Scripture that proves it. Against that, the plan of the book names 9:25 as a place where a passage may begin, and on that ground the first judge of this part kept the break. A second judge of this part and the judge of the whole book would both take it out, though the second judge leaned to 9:19-21 and 9:22-29 and called one passage nearly as good. Lowell chose one passage on 2026-12-22 and gave no reason beyond the judges' own.  Other rulings: steps 11, 12, 14, 16, 17

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.9.19-Rom.9.24
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L51
   2. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.9.25-Rom.9.29
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L52
   3. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "9:18/9:19: C1 closure named as an addressee change; 9:24/9:25: calling stem and proof relation weighed against the close; the comparative of 9:25 is the W5-010 finding (L1-W5-013)"}, {"step": "2 devices", "result": "ereis_oun RP only and ti_oun_any SBLGNT only at 9:19, o_anthrope 9:20: confirmed; APOSTROPHE 9:20 row-internal per section 2"}, {"step": "3 voice extent", "result": "objector's extent at 9:19 stated with both rival extents and not decided, per section 8 rule 4"}, {"step": "4 citations and catenae", "result": "the 9:25-9:29 catena is not split; this row ends at its head"}, {"step": "5 parents, typing, granularity, confidence", "result": "P20; 6 verses; diatribe_exchange; medium_low; the 9:19-9:24 anacoluthon region of section 7 confirmed"}, {"step": "6 disputed passages and reception", "result": "vessels and election attributed to traditions (ASSUMED), not adjudicated"}, {"step": "7 quotations, tiers, unquoted runs", "result": "quotes found; signs 9:19, 9:20, 9:23 listed; 9:23 correctly a sign site but no difference"}]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /rows_checked/8
   4. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "9:24/9:25: comparative link not weighed (L1-W5-013); 9:29/9:30 parent seam C, catena ends with 9:29 and ti oun eroumen opens 9:30; W6-001 reads the same edge the same way from its side"}, {"step": "2 devices", "result": "esaias_legei_krazei 9:27 and kathos_proeireken 9:29 confirmed; 9:25 is a sweep citation form, not a CITATION family verse"}, {"step": "3 voice extent", "result": "the cited voice runs to the end of 9:29; the argument's voice resumes at 9:30"}, {"step": "4 citations and catenae", "result": "C4 satisfied: no seam strictly inside 9:25-9:29"}, {"step": "5 parents, typing, granularity, confidence", "result": "P20; 5 verses; scripture_catena; medium_low under the C cap"}, {"step": "6 disputed passages and reception", "result": "no disputed passage"}, {"step": "7 quotations, tiers, unquoted runs", "result": "quotes found; signs 9:26, 9:27, 9:28 listed; differences disclosed"}]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /rows_checked/9
   5. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "13 quoted Greek strings in the row's fields (9 cited rp, 4 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.19-Rom.9.24 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part."}, {"step": "2 witness differences", "result": "pmarks_Rom.json sign verses in Rom.9.19-Rom.9.24: 9:19, 9:20, 9:23; device_notes lists each as a bare location. Difference verses in the span: 9:19, 9:20; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 2, of which 1 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton). The onset rests on 9:19, where the RP run does not stand in SBLGNT in that order; the row quotes both readings and rests the seam on the verb both print, so the disclosure is made."}, {"step": "3 numbering and zones", "result": "Span Rom.9.19-Rom.9.24 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 19 witness tokens (14 rp, 5 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py)."}, {"step": "4 seam in Greek, both sides", "result": "Onset 9:18/9:19: as under W5-008; this row quotes both readings and rests the seam on the second-person verb both witnesses print. Close 9:24/9:25: 9:25 opens \"Ὡς καὶ\"
~ (rp:Rom.9.25) in RP and \"ὡς καὶ\" (sbl:Rom.9.25) in SBLGNT, a particle of comparison that attaches the citation to 9:24; SBLGNT ends 9:24 on \"ἐθνῶν;—\" (sbl:Rom.9.24) and goes on in lower case; the Greek tells against the seam, which the row holds at medium_low on other grounds (finding L2-W5-004, filed on W5-010)."}, {"step": "5 marks", "result": "pmarks_Rom.json over Rom.9.19-Rom.9.24 and the verse after it (9:25): RP pilcrows at 9:19; WEB paragraph starts at 9:19. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only."}, {"step": "6 lexical layer", "result": "The vessel noun stands at 9:21, 9:22, 9:23 (rom_lemma.v1.jsonl lines 4102, 4124, 4138) and the calling verb at 9:24, 9:25, 9:26 (lines 4146, 4162, 4187), as the row lists; the calling verb also stands earlier in the parent, at 9:7 and RP 9:11 (lines 3888, 3962), which the row's list leaves out without harm to its argument. 9:24's verb is aorist third singular in both twins (rom_parsing.v1.jsonl lines 4146 and 11319)."}, {"step": "7 tiers on Greek claims", "result": "refs [4] tiers 'the unfinished conditional ends on a question' EXTRACTED, while the rationale tiers the unfinished conditional INFERRED and W5-010 refs [0] tiers the same words INFERRED (finding L2-W5-006); the rival voice extents at 9:19-9:20 are stated and left open at INFERRED, as strategy section 8 rule 4 asks; refs [1] puts
~ 'addressee change' under EXTRACTED (finding L2-W5-008)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /rows_checked/8
   6. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "11 quoted Greek strings in the row's fields (8 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.25-Rom.9.29 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part."}, {"step": "2 witness differences", "result": "pmarks_Rom.json sign verses in Rom.9.25-Rom.9.29: 9:26, 9:27, 9:28; device_notes lists each as a bare location. Difference verses in the span: 9:26, 9:27, 9:28; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton)."}, {"step": "3 numbering and zones", "result": "Span Rom.9.25-Rom.9.29 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 16 witness tokens (13 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py)."}, {"step": "4 seam in Greek, both sides", "result": "Onset 9:24/9:25: \"Ὡς καὶ\" (rp:Rom.9.25); the particle of comparison links back (finding L2-W5-004), and the formula with the strategy's catena rule carries the row. Close 9:29/9:30: 9:30 opens \"Τί οὖν ἐροῦμεν\" (rp:Rom.9.30), the same in both witnesses on the skeleton; tested first as a conclusion, the inferential particle draws on 9:6-9:29, and the
~ question formula with its first person plural verb bears the C-graded seam; the carried W6-001 row reads the edge the same way."}, {"step": "5 marks", "result": "pmarks_Rom.json over Rom.9.25-Rom.9.29 and the verse after it (9:30): RP pilcrows at 9:30; WEB paragraph starts at 9:27, 9:29, 9:30. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only."}, {"step": "6 lexical layer", "result": "9:30's verb is first person plural in both twins (rom_parsing.v1.jsonl lines 4249 and 11417). The seed noun returns at 9:29 (rom_lemma.v1.jsonl line 4237) after 9:7-9:8, as the row says. 9:25's first word carries key G5613 in both witnesses (lines 4156 and 11329) and is labelled an adverb on the RP side and a conjunction on the SBLGNT side (rom_parsing.v1.jsonl lines 4156 and 11329): the schemes differ, and neither label is given here as the parse."}, {"step": "7 tiers on Greek claims", "result": "The three difference verses 9:26, 9:27 and 9:28 each carry both readings at EXTRACTED; UNAVAILABLE on the prophets' source wording fits the staged files; refs [0] tiers the 9:24 reading INFERRED, which is the right tier; the both-witness claim for the formulas at 9:25, 9:27 and 9:29 is MEASURED and holds on the skeleton."}]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /rows_checked/9
   7. L1, claude-opus-5-5: OBJECTED [L1-W5-013]
        kind: CONCERN
        tier: row
        field: boundary_rationale
