# KR7: records, file 4 of 10

## W7-008, Romans 13:8-13:10

Ids: public M8-Rom-067, part W7-008; this index keys it as W7-008 (from Rom/close/row_id_crosswalk.v1.json).
W7-008  Rom.13.8-Rom.13.10  confidence: medium_low  (full process, this checkout)
  hardness: 50 in Rom (score 2.715)
  signals: confidence 0.405, boundary_contested 0.3, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, near side: 13:7 concludes the render-to-all list (INFERRED). Onset, far side: 13:8 opens 'Μηδενὶ μηδὲν ὀφείλετε' (rp:Rom.13.8), an asyndetic prohibition (INFERRED); an RP pilcrow stands at 13:8 (EXTRACTED) and informs only (EXTRACTED). Against the seam: the debt stem of 13:7 returns at 13:8 (MEASURED); the parent seam 13:7/13:8 is graded C (EXTRACTED) [book_strategy_Rom.md §5]. 13:8 is a difference verse: RP 'τὸ ἀγαπᾷν ἀλλήλους' (rp:Rom.13.8), SBLGNT reads 'τὸ ⸂ἀλλήλους ἀγαπᾶν⸃' (sbl:Rom.13.8) at 13:8, word order inside a sign span (MEASURED) [by slicing]. Interior: 13:9 carries a citation form the families do not carry (REPORTED) [from book_strategy_Rom.md §2 sweep], with the commandments and the summary 'Ἀγαπήσεις τὸν πλησίον' (rp:Rom.13.9); SBLGNT reads 'ἐν ⸂τῷ λόγῳ τούτῳ⸃ ἀνακεφαλαιοῦται' (sbl:Rom.13.9) at 13:9 where RP has 'ἐν τούτῳ τῷ λόγῳ ἀνακεφαλαιοῦται' (rp:Rom.13.9) (MEASURED) [by slicing]. Close: 13:10 ends 'πλήρωμα οὖν νόμου ἡ ἀγάπη' (rp:Rom.13.10), an oun conclusion whose law and fulfilment stems answer the law stem and the verb of fulfilling at 13:8 (MEASURED), an inclusio (INFERRED). Far side: 13:11 opens 'Καὶ τοῦτο, εἰδότες τὸν καιρόν' (rp:Rom.13.11) with an RP pilcrow (EXTRACTED) and turns to the time and to night and day (INFERRED); kai touto links back, which is evidence against that seam (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rejected: one row 13:8-13:14, the whole parent, reading kai touto at 13:11 as a continuation of the love command (INFERRED). For it: kai touto has no verb and refers back (INFERRED). Against it: 13:11-14 changes subject to the time, with its own night-and-day frame (MEASURED) [this lane's stem sweep: the day stem at 13:12 and 13:13, the clothing stem at 13:12 and 13:14]. Also rejected: moving 13:8 into 13:1-7 on the debt link (MEASURED), forbidden by the parent seam (EXTRACTED). The C grade of 13:7/13:8 and the rival 13:10/13:11 (EXTRACTED) [§5] hold this row at medium_low (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 5)

  THE RULING IN ITS OWN WORDS (step 5, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades.", "reason": "On the break at 13:10/13:11: The boss (claude-fable-5-2) corrected the label and said of the grades: the two passages ‘are both medium_low with the frontier flag true, as expected for the rival seam’. That is a check of the grade, not an argument for the b  Other rulings: steps 4

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.13.8-Rom.13.10
        confidence: medium_low
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L72
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset near side 13:7 render-to-all, far side 'Μηδενὶ μηδὲν ὀφείλετε' (rp:Rom.13.8), debt link and C grade weighed; close near side 'πλήρωμα οὖν νόμου ἡ ἀγάπη' (rp:Rom.13.10) answering nom-/pler- at 13:8 (chk.py stems 13:8, 13:10), far side 'Καὶ τοῦτο, εἰδότες τὸν καιρόν' (rp:Rom.13.11) weighed against."}, {"step": "2 devices", "result": "13:9 citation form is on §2's non-family list (13:9), correctly REPORTED as outside the families; oun at 13:10 tested as a conclusion."}, {"step": "3 voice extent", "result": "The 13:9 commandment quotations end inside 13:9; 13:10 resumes the argument; no WEB quotation mark cited."}, {"step": "4 citations and catenae", "result": "The citation stays in its argument row; 13:9 is not a C4 catena."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P29; opening C seam; medium_low under the C10 ceiling; 3-verse paraenesis."}, {"step": "6 disputed passages and reception", "result": "No disputed passage in 13:8-10."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Signs 13:8, 13:9 listed and match pmarks; SBLGNT slices byte-exact."}]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /rows_checked/7
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "8 Greek strings in the row's fields, each followed by its rp: or sbl: token; 8 of 8 are exact substrings of the cited verse line of Rom_rp.txt or Rom_sbl.txt (s04_analyze.py section 1); no Greek character stands outside such a quotation; span 13:8-13:10"}, {"step": "2 Witness differences", "result": "difference verses in the span (pmarks rp_sbl_differences): ['13:8', '13:9']; sign verses in the span (sbl_variant_sites): ['13:8', '13:9'], each listed in device_notes as a bare C:V; RP quotations at a difference verse whose skeleton does not stand word-bounded in the SBLGNT verse: 2 (at ['13:8', '13:9']), each with an sbl: token for that verse in the row (s04_analyze.py sections 1-2). 13:8: the onset 'Μηδενὶ μηδὲν ὀφείλετε' (rp:Rom.13.8) and the law-and-fulfilling words at the verse end stand in both witnesses; the order difference inside the sign span (RP 'τὸ ἀγαπᾷν ἀλλήλους' (rp:Rom.13.8), SBLGNT 'τὸ ⸂ἀλλήλους ἀγαπᾶν⸃' (sbl:Rom.13.8)) is disclosed. 13:9: the summary 'Ἀγαπήσεις τὸν πλησίον' (rp:Rom.13.9) stands in both; the order difference before the verb is disclosed. 13:10 is no difference verse, and the far-side opening of 13:11, 'Καὶ τοῦτο, εἰδότες' (rp:Rom.13.11), stands in both on the skeleton."}, {"step": "3 Numbering and zones", "result": "span Rom.13.8-Rom.13.10 on the WEB face, 3 verses, inside P29; 7 distinct ref tokens, every one a verse of the book; the 3 sbl: tokens name verses SBLGNT prints (rom_lib.sbl_prints);
~ nothing names 14:24-26 or 16:25"}, {"step": "4 The seam in Greek, from both sides", "result": "Opening edge 13:7/13:8: as under W7-007; the asyndetic prohibition 'Μηδενὶ μηδὲν ὀφείλετε' (rp:Rom.13.8) bears it, the stem link tells against it, grade C. Closing edge 13:10/13:11: 13:10 ends 'πλήρωμα οὖν νόμου ἡ ἀγάπη' (rp:Rom.13.10), where oun concludes 13:8-10 and the law and fulfilment words answer 13:8, a closure; 13:11 opens 'Καὶ τοῦτο, εἰδότες' (rp:Rom.13.11), a conjunction and a neuter demonstrative with a participle and no finite verb before the hoti clause, which points back. The Greek closes 13:10 and ties 13:11 backward; the row records both and holds medium_low."}, {"step": "5 Marks", "result": "pmarks_Rom.json bears every mark the row claims: RP pilcrow present at ['13:8', '13:11']; RP pilcrow absent at no verse claimed; WEB paragraph start at ['13:8']; WEB footnote verse ['13:9']; each pilcrow claim is tiered EXTRACTED and said to inform only, each WEB start is said to drive nothing, and no sign site is argued as a reading"}, {"step": "6 The lexical layer", "result": "13:8 word 2 is a second-person plural imperative in both schemes (rom_parsing.v1.jsonl line 5705 (rp:Rom.13.8:2, parse_code V-PAM-2P, tier REPORTED); twin rom_parsing.v1.jsonl line 12839 (sbl:Rom.13.8:2, parse_code V-2PAD-P--, tier REPORTED)); 13:10 word 8 is a conjunction (rom_parsing.v1.jsonl line 5754 (rp:Rom.13.10:8, parse_code CONJ, tier REPORTED)); 13:11 word 1 is a neuter accusative
~ demonstrative and word 2 a participle (rom_parsing.v1.jsonl line 5759 (rp:Rom.13.11:1, parse_code D-ASN, tier REPORTED); rom_parsing.v1.jsonl line 5760 (rp:Rom.13.11:2, parse_code V-RAP-NPM, tier REPORTED)). The inclusio words: law lexeme at 13:8 and 13:10 rom_concordance_by_lemma.v1.jsonl line 1683 (key G3551: book_occurrences rp count 75, sbl count 74 with link_tier INFERRED; in this part rp ['13:8', '13:10'], sbl ['13:8', '13:10']); the verb of fulfilling at 13:8 rom_concordance_by_lemma.v1.jsonl line 1685 (key G4137: book_occurrences rp count 6, sbl count 6 with link_tier INFERRED; in this part rp ['13:8'], sbl ['13:8']) and the noun at 13:10 rom_concordance_by_lemma.v1.jsonl line 1697 (key G4138: book_occurrences rp count 4, sbl count 4 with link_tier INFERRED; in this part rp ['13:10'], sbl ['13:10']), two lexemes of one stem, as the row's wording has it."}, {"step": "7 Tiers on Greek claims", "result": "13:8-13:11: the citation form at 13:9 is tiered REPORTED from the strategy's sweep list (strategy section 2 lists 13:9 among the forms the families do not carry), not raised; the SBLGNT readings are MEASURED 'by slicing'; the inclusio and the backward reference of kai touto are INFERRED; the commandment sources are UNAVAILABLE. No tier on a Greek claim in this row is stronger than its evidence."}]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /rows_checked/7
   4. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W7.json
        why: PB accepts part W7 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/66
   5. disputes record: stated its reason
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
   6. close_lane, claude-opus-5-5: checked
        severity: low
        tier: EXTRACTED
        proposed_cure: Add "informs only", as the other rows do. Wording.
        defective_text: opens ... with an RP pilcrow (EXTRACTED)
        byte_evidence: The far-side sentence names the pilcrow among the onset signs with no "informs only". In both rows another text signal carries the seam.
        (tied to this unit by: unit ids named in the text of `row_id`)
        -> sp_durable/Rom/merged_close/lane_a_e1/final_check.json /residual/4
   7. close_lane, claude-opus-5-5: checked
        severity: low
        tier: EXTRACTED
        proposed_cure: Add "informs only", as the other rows do. Wording.
        defective_text: opens ... with an RP pilcrow (EXTRACTED)
        byte_evidence: The far-side sentence names the pilcrow among the onset signs with no "informs only". In both rows another text signal carries the seam.
        (tied to this unit by: unit ids named in the text of `row_id`)
        -> sp_durable/Rom/merged_close/lane_a_e1/postcheck.json /residual/4
   8. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L107
   9. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L107
  10. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-09]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-002 and W7-008 name RP's pilcrow among the onset signs without the words 'informs only' that the other rows carry.
        why: Another text sign carries both seams.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L129
  11. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L107
  12. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-09]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-002 and W7-008 name RP's pilcrow among the onset signs without the words 'informs only' that the other rows carry.
        why: Another text sign carries both seams.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L129
  13. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L107
  14. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-09]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-002 and W7-008 name RP's pilcrow among the onset signs without the words 'informs only' that the other rows carry.
        why: Another text sign carries both seams.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L129
  15. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-07]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 13:10/13:11 a parent seam?
        why: Working answer in force: No: 13:8-13:14 is one parent graded C; 13:11 is a row candidate. Evidence: 13:11 opens kai touto (a link); RP pilcrow at 13:11 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L107
  16. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-09]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W7-002 and W7-008 name RP's pilcrow among the onset signs without the words 'informs only' that the other rows carry.
        why: Another text sign carries both seams.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L129
  17. low-confidence register: left open
        why_low_confidence: The C grade of 13:7/13:8 and the rival 13:10/13:11 (EXTRACTED) [§5] hold this row at medium_low (INFERRED). Onset, near side: 13:7 concludes the render-to-all list (INFERRED). Recorded alternative: Also rejected: moving 13:8 into 13:1-7 on the debt link (MEASURED), forbidden by the parent seam (EXTRACTED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L633
  18. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: Rejected: one row 13:8-13:14, the whole parent, reading kai touto at 13:11 as a continuation of the love command (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L633
  19. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.13.1-Rom.13.7 and Rom.13.11-Rom.13.14, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 1 question on record names it, the widest of them classed several units. The review record names it together with 6 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L633
  language mention (greek_witnesses_differ, boundary_rationale): ...d C (EXTRACTED) [book_strategy_Rom.md §5]. 13:8 is a difference verse: RP 'τὸ ἀγαπᾷν ἀλλήλους' (rp:Rom.13.8), SBLGNT reads 'τὸ ⸂ἀλλήλους ἀγαπᾶν⸃' (sbl:Rom.13.8) at 13:8, word order inside a sign span (MEASURED) [by slicing]. Interio...
  No separate step found for: cross_check, author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

