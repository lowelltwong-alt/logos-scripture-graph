# KR7: records, file 2 of 10

## W7-005, Romans 12:14-12:16

Ids: public M8-Rom-064, part W7-005; this index keys it as W7-005 (from Rom/close/row_id_crosswalk.v1.json).
W7-005  Rom.12.14-Rom.12.16  confidence: low  (full process, this checkout)
  hardness: 1 in Rom (score 8.321)
  signals: confidence 0.988, boundary_contested 1.0, objections 0.607, escalated 0.631, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset: 12:14 opens 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14), a second-person imperative after the participial run 12:9-13 (MEASURED) [ending sweep, labels INFERRED], with a new object, persecutors (INFERRED); no RP pilcrow at 12:14 (EXTRACTED). The pursue stem links 12:13 and 12:14 (MEASURED), which weakens the seam (INFERRED). Interior: 12:15 carries two infinitives, 'Χαίρειν μετὰ χαιρόντων, καὶ κλαίειν' (rp:Rom.12.15) in RP (rp:Rom.12.15), and SBLGNT reads 'χαίρειν μετὰ ⸀χαιρόντων, κλαίειν' (sbl:Rom.12.15) at 12:15 without the kai (MEASURED) [by slicing]; 12:16 opens on likemindedness toward one another (INFERRED). Close: 12:16 ends on the imperative 'Μὴ γίνεσθε φρόνιμοι' (rp:Rom.12.16), a second finite imperative that answers the imperatives of 12:14 (INFERRED). Far side: 12:17 opens 'Μηδενὶ κακὸν ἀντὶ κακοῦ' (rp:Rom.12.17), an asyndetic prohibition on returning evil, and the evil stem stands at 12:17 and at 12:21, nowhere between and nowhere earlier in P27 (MEASURED), a frame (INFERRED). Against the seam: participles run on from 12:16 into 12:17-12:19 (MEASURED), so form does not mark 12:16/12:17 (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rejected: 12:14-12:21 as one row of 8 verses, read as one series on the response to hostility (persecutors at 12:14, evil repaid at 12:17, vengeance at 12:19, the enemy at 12:20) (INFERRED). For it: the hostility theme opens at 12:14 and returns at 12:17, and 12:15-16 interrupt it with in-group maxims (INFERRED). Against it: the evil stem frames 12:17-12:21 exactly (MEASURED). Both readings are close (INFERRED); this row is held at low and the seam goes to review (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove. The writer cut it at 12:14 and at 12:17 and called the middle piece, 12:14-16, the least certain in this stretch. One reviewer asked the boss whether the second cut is too weak, because the theme of answering hostility starts at 12:14, "bless those who persecute you", and runs to the end at 12:21. The other reviewer found that the writer had said something untrue about the Greek verb forms, but did not attack the cuts. The boss corrected the false statement and kept both breaks. The reason was one word: one Greek word for "evil" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses (the "evil" of 12:9 is another Greek word), so it holds 12:17-21 together like a frame. The writer's own words remain true, that both readings are close.  Other rulings: steps 8, 10, 12

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.12.14-Rom.12.16
        confidence: low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L69
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset: near side 12:13 participial run, far side 2pl imperative at 12:14; close: near side 'Μὴ γίνεσθε φρόνιμοι' (rp:Rom.12.16), far side 'Μηδενὶ κακὸν ἀντὶ κακοῦ' (rp:Rom.12.17) with kak- stem only at 12:17 and 12:21 within P27 (chk.py). Row itself states the form does not mark 12:16/12:17."}, {"step": "2 devices", "result": "No family device in 12:14-16; the signals list's 'no participle endings 12:14-12:15' contradicts 'διώκοντας' (rp:Rom.12.14) and 'χαιρόντων' (rp:Rom.12.15) (finding L1-W7-002)."}, {"step": "3 voice extent", "result": "No quotation or interlocutor in 12:14-16."}, {"step": "4 citations and catenae", "result": "No citation in 12:14-16."}, {"step": "5 parents, typing, granularity, confidence", "result": "3-verse maxim_series row at low inside P27; §6 names 12:9-21 as an over-split risk; the 12:16/12:17 seam rests on a lexical frame only (finding L1-W7-009)."}, {"step": "6 disputed passages and reception", "result": "No disputed passage in 12:14-16."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Signs 12:14, 12:15 listed and match pmarks; SBLGNT slices at 12:14, 12:15 byte-exact."}]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /rows_checked/4
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "8 Greek strings in the row's fields, each followed by its rp: or sbl: token; 8 of 8 are exact substrings of the cited verse line of Rom_rp.txt or Rom_sbl.txt (s04_analyze.py section 1); no Greek character stands outside such a quotation; span 12:14-12:16"}, {"step": "2 Witness differences", "result": "difference verses in the span (pmarks rp_sbl_differences): ['12:14', '12:15']; sign verses in the span (sbl_variant_sites): ['12:14', '12:15'], each listed in device_notes as a bare C:V; RP quotations at a difference verse whose skeleton does not stand word-bounded in the SBLGNT verse: 3 (at ['12:14', '12:15']), each with an sbl: token for that verse in the row (s04_analyze.py sections 1-2). The row's onset quotation 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14) ends on the pronoun SBLGNT lacks and its 12:15 quotation 'Χαίρειν μετὰ χαιρόντων, καὶ κλαίειν' (rp:Rom.12.15) holds a kai SBLGNT lacks ('χαίρειν μετὰ ⸀χαιρόντων, κλαίειν' (sbl:Rom.12.15)); both are disclosed, and the imperative, the infinitives and the catchword it argues from stand in both witnesses."}, {"step": "3 Numbering and zones", "result": "span Rom.12.14-Rom.12.16 on the WEB face, 3 verses, inside P27; 7 distinct ref tokens, every one a verse of the book; the 3 sbl: tokens name verses SBLGNT prints (rom_lib.sbl_prints); nothing names 14:24-26 or 16:25"}, {"step": "4 The seam in Greek, from both sides", "result": "Opening edge 12:13/12:14: as under W7-004; the
~ finite imperative 'Εὐλογεῖτε' (rp:Rom.12.14) bears it and the shared lexeme tells against it. Closing edge 12:16/12:17: near side 12:16 ends 'Μὴ γίνεσθε φρόνιμοι παρ’ ἑαυτοῖς' (rp:Rom.12.16), a finite imperative after three nominative participles; far side 12:17 opens 'Μηδενὶ κακὸν ἀντὶ κακοῦ ἀποδιδόντες' (rp:Rom.12.17), asyndetic, with a nominative participle again. Form does not mark this seam; it rests on the lexeme that first stands at 12:17 in this parent and returns at 12:21. The Greek is neutral to weakly against; the row says so and holds low."}, {"step": "5 Marks", "result": "pmarks_Rom.json bears every mark the row claims: RP pilcrow present at no verse claimed; RP pilcrow absent at ['12:14']; WEB paragraph start at ['12:14']; each pilcrow claim is tiered EXTRACTED and said to inform only, each WEB start is said to drive nothing, and no sign site is argued as a reading"}, {"step": "6 The lexical layer", "result": "12:14 words 0, 4 and 7 are second-person plural imperatives and 12:15 words 0 and 4 are infinitives in both schemes (rom_parsing.v1.jsonl line 5453 (rp:Rom.12.14:0, parse_code V-PAM-2P, tier REPORTED); rom_parsing.v1.jsonl line 5457 (rp:Rom.12.14:4, parse_code V-PAM-2P, tier REPORTED); rom_parsing.v1.jsonl line 5460 (rp:Rom.12.14:7, parse_code V-PNM-2P, tier REPORTED); rom_parsing.v1.jsonl line 5461 (rp:Rom.12.15:0, parse_code V-PAN, tier REPORTED); twin rom_parsing.v1.jsonl line 12599 (sbl:Rom.12.15:0, parse_code V--PAN----, tier REPORTED)); 12:16 word
~ 14 is an imperative (rom_parsing.v1.jsonl line 5482 (rp:Rom.12.16:14, parse_code V-PNM-2P, tier REPORTED)) and words 4, 8 and 12 nominative participles (rom_parsing.v1.jsonl line 5472 (rp:Rom.12.16:4, parse_code V-PAP-NPM, tier REPORTED)). The evil lexeme: rom_concordance_by_lemma.v1.jsonl line 1623 (key G2556: book_occurrences rp count 16, sbl count 15 with link_tier INFERRED; in this part rp ['12:17', '12:17', '12:21', '12:21', '13:3', '13:4', '13:4', '13:10'], sbl ['12:17', '12:17', '12:21', '12:21', '13:3', '13:4', '13:4', '13:10']), with no hit in 12:9-12:16, so 'nowhere earlier in P27' holds on the lexeme keys of both witnesses; it stands at 12:17 and 12:21 and not at 12:18-12:20."}, {"step": "7 Tiers on Greek claims", "result": "12:14-12:17: the mood labels ride on 'MEASURED [ending sweep, labels INFERRED]' in the rationale; the SBLGNT readings at 12:14 and 12:15 are MEASURED 'by slicing'. The signal 'no participle endings 12:14-12:15 (MEASURED)' is contradicted by the bytes of both verses (finding L2-W7-002, DEFECT)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /rows_checked/4
   4. L1, claude-opus-5-5: OBJECTED [L1-W7-002]
        kind: DEFECT
        tier: byte
        field: observed_substrate_signals
        exact_correction: {"field": "observed_substrate_signals", "old": ["imperatives 12:14, 12:16 (MEASURED)", "no participle endings 12:14-12:15 (MEASURED)", "sbl_variant_sites 12:14, 12:15 (EXTRACTED)", "rp_sbl_differences 12:14, 12:15 (EXTRACTED)"], "new": ["imperatives 12:14, 12:16 (MEASURED)", "no nominative plural participle endings 12:14-12:15 (MEASURED)", "sbl_variant_sites 12:14, 12:15 (EXTRACTED)", "rp_sbl_differences 12:14, 12:15 (EXTRACTED)"]}
        evidence: ["Rom_rp.txt Rom.12.14 'διώκοντας' (rp:Rom.12.14) and Rom.12.15 'χαιρόντων' (rp:Rom.12.15) are participle forms", "chk.py ending sweep: 12:14-12:15 hold no nominative plural participle, which is the contrast the row's argument uses"]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /findings/1
   5. L1, claude-opus-5-5: OBJECTED [L1-W7-009]
        kind: CONCERN
        tier: row
        field: span
        evidence: ["book_strategy_Rom.md §6 names the maxims 12:9-21 as an over-split risk: split only at a text signal", "W7-005's own rationale: 'form does not mark 12:16/12:17' (participles run 12:16-12:19: 'φρονοῦντες' (rp:Rom.12.16), 'ἀποδιδόντες' (rp:Rom.12.17), 'εἰρηνεύοντες' (rp:Rom.12.18), 'ἐκδικοῦντες' (rp:Rom.12.19))", "the 12:16/12:17 seam rests on the kak- stem frame alone (chk.py: kak- at 12:17 and 12:21 within P27), a word link; the hostility theme the row's own rival cites runs from 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14) to 12:21", "the row holds confidence low and sends the seam to review"]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /findings/8
   6. L2, claude-fable-5-2: OBJECTED [L2-W7-002]
        kind: DEFECT
        tier: byte
        field: observed_substrate_signals
        exact_correction: (the same text as step 4)
        evidence: ["List item: 'no participle endings 12:14-12:15 (MEASURED)'. The same fact as L2-W7-001, in this row's own field: Rom_rp.txt Rom.12.14 word 2 'διώκοντας' (rp:Rom.12.14), rom_parsing.v1.jsonl line 5455 (rp:Rom.12.14:2, parse_code V-PAP-APM, tier REPORTED); Rom.12.15 words 2 and 6 'χαιρόντων' (rp:Rom.12.15) and 'κλαιόντων' (rp:Rom.12.15), rom_parsing.v1.jsonl line 5463 (rp:Rom.12.15:2, parse_code V-PAP-GPM, tier REPORTED), rom_parsing.v1.jsonl line 5467 (rp:Rom.12.15:6, parse_code V-PAP-GPM, tier REPORTED).", "s04_analyze.py section 5: participles 12:14 = 1 (accusative plural), 12:15 = 2 (genitive plural); nominative plural participles 12:14-12:15 = 0 in both witnesses. The correction replaces only that one list item; the other 3 items are unchanged."]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /findings/1
   7. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.12.16
        differs_in: ["voice"]
        rp: {"word": "συναπαγόμενοι.", "code": "V-PMP-NPM", "parse": "voice: Middle", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "συναπαγόμενοι.", "code": "V- -PPPNPM-", "parse": "voice: passive", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the break after 12:16 rests on the command that ends the verse and on the new prohibition of 12:17, not on the voice of the participle
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/19
   8. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W7.json
        why: PB accepts part W7 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/63
   9. part_boss, claude-fable-5-2: ruled [L1-W7-002]
        disposition: correction
        reason: Upheld: the same refuted claim in W7-005's signal list.
        ref: 3
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/1
  10. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W7-009]
        disposition: dismissed
        reason: The seams inside 12:9-12:21 meet class S6-d on the bytes: the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses, so the inclusio opens at W7-006's first verse and closes at its last; W7-005 is low and W7-006 medium_low, neither high; and with correction 4 both sides of the opening edge are stated. No seam moves.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/8
  11. part_boss, claude-fable-5-2: ruled [L2-W7-002]
        disposition: correction
        reason: Same defect as L1-W7-002.
        ref: 3
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/11
  12. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W7-009]
        reason: (the same text as step 10)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /dismissed/0
  13. disputes record: stated its reason
        listed_because: ["Rom.12.14-Rom.12.16: confidence low", "Rom.12.17-Rom.12.21: confidence medium_low", "Rom.12.9-Rom.12.13: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The first reviewer handed the second cut to the boss as a possible merger of 12:14-21. The boss had already been asked, for the whole book, what kind of signal can carry a break inside this chain of sayings.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand, and so do their grades (12:14-16 low, the others fairly low).", "reason": "The class ruling (claude-fable-5-2) was that ‘a seam inside 12:9-12:21 needs a text signal of section 8 rule 3 measured from the bytes’, and that a frame counts when both ends are measured and ‘the stem stands nowhere else in the parent’. On that test the objection was dismissed: ‘the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses’, so that the frame opens at the first verse of the passage and closes at its last. (An inclusio is a frame made by repeating a word at both ends.) The false claim was upheld as an error and rewritten.", "evidence": "Rom/review/landed/ruling_PB_W7.json; Rom/review/landed/ruling_TB_BOOK.json"}
        outcome: The boundary did not move. No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand, and so do their grades (12:14-16 low, the others fairly low). The text changed in two ways. The claim about participles now speaks only of the nominative plural forms. The account of 12:17 now says openly that “form does not mark the seam”.
        before_after: (part of the text of step 13, word for word)
        still_open: No numbered item was sent on for this boundary. The low grade is the mark of the doubt: a reader who finds the hostility theme a stronger signal than the "evil" frame would join 12:14-21.
        would_change_it: UNAVAILABLE
        story: Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove. The writer cut it at 12:14 and at 12:17 and called the middle piece, 12:14-16, the least certain in this stretch. One reviewer asked the boss whether the second cut is too weak, because the theme of answering hostility starts at 12:14, "bless those who persecute you", and runs to the end at 12:21. The other reviewer found that the writer had said something untrue about the Greek verb forms, but did not attack the cuts. The boss corrected the false statement and kept both breaks. The reason was one word: one Greek word for "evil" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses (the "evil" of 12:9 is another Greek word), so it holds 12:17-21 together like a frame. The writer's own words remain true, that both readings are close.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/35
  14. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED
        proposed_cure: Drop one locus. Wording.
        defective_text: (rp:Rom.12.15) in RP (rp:Rom.12.15)
        byte_evidence: The locus is written twice; the quotation is exact.
        -> sp_durable/Rom/merged_close/lane_a_e1/final_check.json /residual/3
  15. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: boundary_rationale
        proposed_cure: Delete the second tag.
        defective_text: (rp:Rom.12.15) in RP (rp:Rom.12.15)
        byte_evidence: The reference tag stands twice.
        -> sp_durable/Rom/merged_close/lane_b_e1/final_check.json /residual/6
  16. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED
        proposed_cure: Drop one locus. Wording.
        defective_text: (rp:Rom.12.15) in RP (rp:Rom.12.15)
        byte_evidence: The locus is written twice; the quotation is exact.
        -> sp_durable/Rom/merged_close/lane_a_e1/postcheck.json /residual/3
  17. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: boundary_rationale
        proposed_cure: Delete the second tag.
        defective_text: (rp:Rom.12.15) in RP (rp:Rom.12.15)
        byte_evidence: The reference tag stands twice.
        -> sp_durable/Rom/merged_close/lane_b_e1/postcheck.json /residual/6
  18. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-08]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-005 prints the reference rp:Rom.12.15 twice for one quotation.
        why: Both merged lanes found it. Wording.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L128
  19. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-08]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-005 prints the reference rp:Rom.12.15 twice for one quotation.
        why: Both merged lanes found it. Wording.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L128
  20. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-08]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-005 prints the reference rp:Rom.12.15 twice for one quotation.
        why: Both merged lanes found it. Wording.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L128
  21. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-08]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-005 prints the reference rp:Rom.12.15 twice for one quotation.
        why: Both merged lanes found it. Wording.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L128
  22. low-confidence register: left open
        why_low_confidence: Both readings are close (INFERRED); this row is held at low and the seam goes to review (INFERRED). The pursue stem links 12:13 and 12:14 (MEASURED), which weakens the seam (INFERRED). On the recorded alternative: Against it: the evil stem frames 12:17-12:21 exactly (MEASURED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L631
  23. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: For it: the hostility theme opens at 12:14 and returns at 12:17, and 12:15-16 interrupt it with in-group maxims (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L631
  24. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.12.9-Rom.12.13 and Rom.12.17-Rom.12.21, so moving either boundary moves two units. It sits inside a frame shared with 2 other units of this book. 3 questions on record name it, the widest of them classed one book. The review record names it together with 8 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L631
  language mention (greek_witnesses_differ, boundary_rationale): ...12:15 carries two infinitives, 'Χαίρειν μετὰ χαιρόντων, καὶ κλαίειν' (rp:Rom.12.15) in RP (rp:Rom.12.15), and SBLGNT reads 'χαίρειν μετὰ ⸀χαιρόντων, κλαίειν' (sbl:Rom.12.15) at 12:15 without the kai (MEASURED) [by slicing]; 12:16 op...
  language mention (greek_witnesses_differ, device_notes): ...:15 (EXTRACTED) [pmarks_Rom.json sbl_variant_sites]. Difference verses: 12:14 and 12:15 (EXTRACTED). At 12:14 SBLGNT reads 'εὐλογεῖτε τοὺς ⸀διώκοντας' (sbl:Rom.12.14) and lacks the pronoun RP carries in 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶ...
  No separate step found for: author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

