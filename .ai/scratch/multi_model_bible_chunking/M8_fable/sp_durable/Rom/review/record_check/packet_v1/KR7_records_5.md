# KR7: records, file 5 of 10

## W7-009, Romans 13:11-13:14

Ids: public M8-Rom-068, part W7-009; this index keys it as W7-009 (from Rom/close/row_id_crosswalk.v1.json).
W7-009  Rom.13.11-Rom.13.14  confidence: medium_low  (full process, this checkout)
  hardness: 42 in Rom (score 3.75)
  signals: confidence 0.405, boundary_contested 0.3, objections 0.44, escalated 0.25, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, near side: 13:10 closes on an oun conclusion whose stems answer 13:8 (MEASURED), an inclusio (INFERRED). Onset, far side: 13:11 opens 'Καὶ τοῦτο, εἰδότες τὸν καιρόν' (rp:Rom.13.11), an elliptical kai touto that refers back (INFERRED), then a new subject, the time and waking from sleep (INFERRED); an RP pilcrow stands at 13:11 (EXTRACTED) and informs only (EXTRACTED). 13:11 is a difference verse: RP 'ὥρα ἡμᾶς ἤδη' (rp:Rom.13.11), SBLGNT reads 'ὥρα ⸂ἤδη ὑμᾶς⸃' (sbl:Rom.13.11) at 13:11, a different pronoun and order inside a sign span (MEASURED) [by slicing]. Interior: 13:12 opens 'Ἡ νὺξ προέκοψεν, ἡ δὲ ἡμέρα ἤγγικεν' (rp:Rom.13.12) and draws the first-person plural hortatory (INFERRED) 'ἀποθώμεθα οὖν' (rp:Rom.13.12) (EXTRACTED); SBLGNT reads '⸀ἀποβαλώμεθα οὖν' (sbl:Rom.13.12) at 13:12 (MEASURED) [by slicing]. 13:13 continues with 'εὐσχημόνως περιπατήσωμεν' (rp:Rom.13.13), and the day stem binds 13:12-13 (MEASURED). Close: 13:14 opens 'Ἀλλ’ ἐνδύσασθε' (rp:Rom.13.14) and its clothing verb answers the clothing verb of 13:12 (MEASURED), closing the time exhortation (INFERRED); SBLGNT reads 'ἀλλὰ ἐνδύσασθε' (sbl:Rom.13.14) at 13:14, the same words with the elision written out (MEASURED). Far side: 14:1 opens 'Τὸν δὲ ἀσθενοῦντα τῇ πίστει' (rp:Rom.14.1), a new subject, the one weak in faith, with de (INFERRED), at the parent and part seam 13:14/14:1 (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rejected: no seam at 13:10/13:11, one row for 13:8-13:14 (see W7-008) (INFERRED); the rival is recorded in §5 (EXTRACTED) and §7 expects 13:8-13:14 to yield low or medium_low rows (EXTRACTED). Why rejected: the time subject and the night-and-day frame (MEASURED) [stems] give 13:11-14 its own onset and close (INFERRED). Also rejected: a seam at 13:12/13:13 (INFERRED); the day stem binds 13:12 and 13:13 (MEASURED) and 13:13 continues the hortatory of 13:12 (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 9)

  THE RULING IN ITS OWN WORDS (step 9, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades.", "reason": "On the break at 13:10/13:11: The boss (claude-fable-5-2) corrected the label and said of the grades: the two passages ‘are both medium_low with the frontier flag true, as expected for the rival seam’. That is a check of the grade, not an argument for the b  Other rulings: steps 6

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.13.11-Rom.13.14
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L73
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset near side 13:10 oun conclusion, far side 'Καὶ τοῦτο, εἰδότες τὸν καιρόν' (rp:Rom.13.11) with RP pilcrow; close near side 'Ἀλλ’ ἐνδύσασθε' (rp:Rom.13.14), far side 'Τὸν δὲ ἀσθενοῦντα τῇ πίστει' (rp:Rom.14.1); agrees with W8-001's near-side reading of 13:14/14:1."}, {"step": "2 devices", "result": "No family device in 13:11-14 (no inventory formula lists these verses); clothing verb at 13:12 and 13:14 confirmed in RP."}, {"step": "3 voice extent", "result": "No quotation or interlocutor in 13:11-14."}, {"step": "4 citations and catenae", "result": "No citation in 13:11-14."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P29; ends at the B parent seam to P30; medium_low matches §7's 13:10/13:11 expectation."}, {"step": "6 disputed passages and reception", "result": "No disputed passage in 13:11-14."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Signs 13:11, 13:12 listed and match pmarks; difference 13:14 disclosed; the grammatical label 'hortatory' at 13:12 carries only EXTRACTED (finding L1-W7-008)."}]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /rows_checked/8
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "12 Greek strings in the row's fields, each followed by its rp: or sbl: token; 12 of 12 are exact substrings of the cited verse line of Rom_rp.txt or Rom_sbl.txt (s04_analyze.py section 1); no Greek character stands outside such a quotation; span 13:11-13:14"}, {"step": "2 Witness differences", "result": "difference verses in the span (pmarks rp_sbl_differences): ['13:11', '13:12', '13:14']; sign verses in the span (sbl_variant_sites): ['13:11', '13:12'], each listed in device_notes as a bare C:V; RP quotations at a difference verse whose skeleton does not stand word-bounded in the SBLGNT verse: 4 (at ['13:11', '13:12', '13:14']), each with an sbl: token for that verse in the row (s04_analyze.py sections 1-2). 13:11: the onset 'Καὶ τοῦτο, εἰδότες' (rp:Rom.13.11) stands in both; the pronoun and order difference (RP 'ὥρα ἡμᾶς ἤδη' (rp:Rom.13.11), SBLGNT 'ὥρα ⸂ἤδη ὑμᾶς⸃' (sbl:Rom.13.11)) is disclosed. 13:12: RP 'ἀποθώμεθα οὖν' (rp:Rom.13.12) and SBLGNT '⸀ἀποβαλώμεθα οὖν' (sbl:Rom.13.12) are different verbs, both quoted; the second difference (RP 'καὶ ἐνδυσώμεθα' (rp:Rom.13.12), SBLGNT '⸂ἐνδυσώμεθα δὲ⸃' (sbl:Rom.13.12)) is disclosed in device_notes; the clothing verb the close argues from stands in both. 13:14: RP 'Ἀλλ’ ἐνδύσασθε' (rp:Rom.13.14) and SBLGNT 'ἀλλὰ ἐνδύσασθε' (sbl:Rom.13.14) differ by the elision only."}, {"step": "3 Numbering and zones", "result": "span Rom.13.11-Rom.13.14 on the WEB face, 4 verses, inside P29; 10
~ distinct ref tokens, every one a verse of the book; the 4 sbl: tokens name verses SBLGNT prints (rom_lib.sbl_prints); nothing names 14:24-26 or 16:25"}, {"step": "4 The seam in Greek, from both sides", "result": "Opening edge 13:10/13:11: as under W7-008; the closure of 13:10 bears it and 'Καὶ τοῦτο' (rp:Rom.13.11) tells against it. Closing edge 13:14/14:1: 13:14 turns from the first-person plural subjunctives of 13:12-13 to a second-person plural imperative, 'Ἀλλ’ ἐνδύσασθε' (rp:Rom.13.14), whose verb answers the clothing verb of 13:12; 14:1 opens 'Τὸν δὲ ἀσθενοῦντα' (rp:Rom.14.1), a new object with de and its own imperative. The Greek bears the parent and part seam, and the carried row W8-001 reads the same two sides."}, {"step": "5 Marks", "result": "pmarks_Rom.json bears every mark the row claims: RP pilcrow present at ['13:11']; RP pilcrow absent at no verse claimed; WEB paragraph start at ['13:11']; each pilcrow claim is tiered EXTRACTED and said to inform only, each WEB start is said to drive nothing, and no sign site is argued as a reading"}, {"step": "6 The lexical layer", "result": "13:12 RP word 7 and the SBLGNT word at that place are first-person plural subjunctives of two lexemes (rom_parsing.v1.jsonl line 5786 (rp:Rom.13.12:7, parse_code V-2AMS-1P, tier REPORTED), rom_lemma.v1.jsonl line 5786 (rp:Rom.13.12:7, lexeme_keys G0659, lemma tier REPORTED, strongs tier REPORTED); rom_parsing.v1.jsonl line 12920 (sbl:Rom.13.12:7, parse_code V-1AMS-P--, tier REPORTED),
~ rom_lemma.v1.jsonl line 12920 (sbl:Rom.13.12:7, lexeme_keys G0577, lemma tier REPORTED, strongs tier INFERRED)); 13:13 word 4 is a first-person plural subjunctive (rom_parsing.v1.jsonl line 5802 (rp:Rom.13.13:4, parse_code V-AAS-1P, tier REPORTED)); 13:14 word 1 is a second-person plural imperative in both schemes (rom_parsing.v1.jsonl line 5816 (rp:Rom.13.14:1, parse_code V-AMM-2P, tier REPORTED); twin rom_parsing.v1.jsonl line 12950 (sbl:Rom.13.14:1, parse_code V-2AMD-P--, tier REPORTED)); 14:1 word 1 is a conjunction (rom_parsing.v1.jsonl line 5830 (rp:Rom.14.1:1, parse_code CONJ, tier REPORTED)). The clothing lexeme at 13:12 and 13:14, its only two places in the book: rom_concordance_by_lemma.v1.jsonl line 1712 (key G1746: book_occurrences rp count 2, sbl count 2 with link_tier INFERRED; in this part rp ['13:12', '13:14'], sbl ['13:12', '13:14']). The day lexeme at 13:12 and 13:13: rom_concordance_by_lemma.v1.jsonl line 1713 (key G2250: book_occurrences rp count 12, sbl count 11 with link_tier INFERRED; in this part rp ['13:12', '13:13'], sbl ['13:12', '13:13'])."}, {"step": "7 Tiers on Greek claims", "result": "13:11-13:14: stem counts are MEASURED and agree with the lexeme keys in both witnesses; the SBLGNT readings are MEASURED 'by slicing'. One grammatical label at 13:12 ('first-person plural hortatory') stands under the tier word EXTRACTED with no source line, where section 8 rule 8 gives INFERRED (finding L2-W7-005, CONCERN)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /rows_checked/8
   4. L1, claude-opus-5-5: OBJECTED [L1-W7-008]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "draws the first-person plural hortatory 'ἀποθώμεθα οὖν' (rp:Rom.13.12) (EXTRACTED)", "new": "draws the first-person plural hortatory (INFERRED) 'ἀποθώμεθα οὖν' (rp:Rom.13.12) (EXTRACTED)"}
        evidence: ["book_strategy_Rom.md §8 rule 8: a grammatical label is INFERRED", "the label 'first-person plural hortatory' on 'ἀποθώμεθα οὖν' (rp:Rom.13.12) carries only the tier EXTRACTED, which fits the slice, not the label"]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /findings/7
   5. L2, claude-fable-5-2: OBJECTED [L2-W7-005]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "draws the first-person plural hortatory 'ἀποθώμεθα οὖν' (rp:Rom.13.12) (EXTRACTED)", "new": "draws the hortatory 'ἀποθώμεθα οὖν' (rp:Rom.13.12) (EXTRACTED), a first-person plural form by this row's reading (INFERRED)"}
        evidence: ["Row text: the clause on 13:12 that ends in the quotation 'ἀποθώμεθα οὖν' (rp:Rom.13.12) carries the person, number and mood label 'first-person plural hortatory' under the single tier word EXTRACTED. Section 8 rule 8: 'A grammatical label is INFERRED.' No other tier word and no source line stands for the label in this row.", "The pinned parse supports the label at tier REPORTED, not EXTRACTED: rom_parsing.v1.jsonl line 5786 (rp:Rom.13.12:7, parse_code V-2AMS-1P, tier REPORTED); the SBLGNT word at the same place is another lexeme, '⸀ἀποβαλώμεθα' (sbl:Rom.13.12), rom_parsing.v1.jsonl line 12920 (sbl:Rom.13.12:7, parse_code V-1AMS-P--, tier REPORTED), rom_lemma.v1.jsonl line 12920 (sbl:Rom.13.12:7, lexeme_keys G0577, lemma tier REPORTED, strongs tier INFERRED), a first-person plural subjunctive as well. The label is right on both witnesses; only its tier is other than its evidence."]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /findings/4
   6. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W7.json
        why: PB accepts part W7 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/67
   7. part_boss, claude-fable-5-2: ruled [L1-W7-008]
        disposition: correction
        reason: Upheld: a grammatical label carried under a quotation's tag (class T-a).
        ref: 11
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/7
   8. part_boss, claude-fable-5-2: ruled [L2-W7-005]
        disposition: correction
        reason: Same defect as L1-W7-008.
        ref: 11
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/14
   9. disputes record: stated its reason
        listed_because: ["Rom.13.11-Rom.13.14: confidence medium_low", "Rom.13.8-Rom.13.10: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: No reviewer sent the break up. The plan had put the question on its own list for the final review before the writers began.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades.", "reason": "On the break at 13:10/13:11: The boss (claude-fable-5-2) corrected the label and said of the grades: the two passages ‘are both medium_low with the frontier flag true, as expected for the rival seam’. That is a check of the grade, not an argument for the break.", "evidence": "Rom/review/landed/ruling_PB_W7.json"}
        outcome: The boundary did not move. Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades. One label in the second account was changed.
        before_after: Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades. One label in the second account was changed.
        still_open: “Is 13:10/13:11 a parent seam?” The plan's working answer is no. It is routed item ROM-FE-STRAT-07, open. A count of the words that the two passages share, set against those that begin only at 13:11, would test the writer's reason.
        would_change_it: UNAVAILABLE
        story: Paul ends his words on love at 13:10, "love therefore is the fulfilment of the law", and continues "and this, knowing the time". The odd "and this" has no verb of its own and points back, so 13:8-14 might be one passage. The writer still opened a new one at 13:11, because the subject becomes the hour, night and day, and clothing oneself with light. Neither reviewer disputed the place; each corrected one label on a verb in 13:12. The boss noted that the low grade is what the plan expected. This is the least disputed of the full entries: its only opponent is the writer's own second thought. Each side also holds together: 13:10 answers 13:8 in the same words about love and the law, and in 13:11-14 the word "day" ties 13:12 to 13:13 and the word for putting on clothes ties 13:12 to 13:14, so one passage, 13:8-14, was refused.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/36
  10. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L107
  11. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L107
  12. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L107
  13. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L107
  14. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L107
  15. low-confidence register: left open
        why_low_confidence: Onset, near side: 13:10 closes on an oun conclusion whose stems answer 13:8 (MEASURED), an inclusio (INFERRED). Recorded alternative: Also rejected: a seam at 13:12/13:13 (INFERRED); the day stem binds 13:12 and 13:13 (MEASURED) and 13:13 continues the hortatory of 13:12 (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L634
  16. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: Why rejected: the time subject and the night-and-day frame (MEASURED) [stems] give 13:11-14 its own onset and close (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L634
  17. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.13.8-Rom.13.10 and Rom.14.1-Rom.14.4, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 1 question on record names it, the widest of them classed several units. The review record names it together with 6 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L634
  language mention (greek_witnesses_differ, boundary_rationale): ...3:11 (EXTRACTED) and informs only (EXTRACTED). 13:11 is a difference verse: RP 'ὥρα ἡμᾶς ἤδη' (rp:Rom.13.11), SBLGNT reads 'ὥρα ⸂ἤδη ὑμᾶς⸃' (sbl:Rom.13.11) at 13:11, a different pronoun and order inside a sign span (MEASURED) [by sl...
  language mention (greek_witnesses_differ, device_notes): ...: 13:11, 13:12, 13:14 (EXTRACTED); the readings are stated in the rationale (MEASURED) [by slicing]. At 13:12 SBLGNT also reads '⸂ἐνδυσώμεθα δὲ⸃' (sbl:Rom.13.12) where RP has 'καὶ ἐνδυσώμεθα' (rp:Rom.13.12) (MEASURED) [by slicing]. A WEB...
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

