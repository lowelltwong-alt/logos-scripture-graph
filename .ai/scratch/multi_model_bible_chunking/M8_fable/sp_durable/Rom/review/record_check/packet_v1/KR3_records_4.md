# KR3: records, file 4 of 7

## W3-006, Romans 5:6-5:8

Ids: public M8-Rom-023, part W3-006; this index keys it as W3-006 (from Rom/close/row_id_crosswalk.v1.json).
W3-006  Rom.5.6-Rom.5.8  confidence: medium_low  (full process, this checkout)
  hardness: 38 in Rom (score 4.101)
  signals: confidence 0.405, boundary_contested 0.6, objections 0.095, escalated 0.429, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 5:6, the verse after the seam: rp:Rom.5.6 "Ἔτι γὰρ χριστός," opens a statement about Christ's death for the ungodly (EXTRACTED) [sliced]. The verse before the seam: 5:5 ends the chain on the gift of the Spirit (INFERRED). The gar ties 5:6 to the love named in 5:5 and weakens the seam (INFERRED). Interior: 5:6 and 5:8 both end on the same verb, rp:Rom.5.6 "ὑπὲρ ἀσεβῶν ἀπέθανεν." closing 5:6, and at the close of the second verse named, rp:Rom.5.8 "χριστὸς ὑπὲρ ἡμῶν ἀπέθανεν." (MEASURED) [the last skeleton word of both verses is the same aorist], an inclusio round the maxim of 5:7 (INFERRED). Close 5:8, near side: Christ's death on behalf of the speakers is named as the proof of God's love (INFERRED). Far side: 5:9 opens an a fortiori inference with oun, rp:Rom.5.9 "Πολλῷ οὖν μᾶλλον," (EXTRACTED) [sliced]; the phrase much more stands at 5:10, 5:15 and 5:17 as well (MEASURED), so the a fortiori form opens a new step (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): A row 5:6-5:11 running to the OU_MONON_DE close of the parent, on the ground that 5:9-5:10 argue from the death named in 5:6-5:8 (INFERRED). Rejected: the repeated verse-final verb of 5:6 and 5:8 closes a frame (MEASURED) [(INFERRED) as a frame] and 5:9 opens with an inferential form that starts a new step (INFERRED); the merge stays the main rival (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 9)

  THE RULING IN ITS OWN WORDS (step 9, disputes record; the longest reason given): "While we were yet weak", Christ died for the ungodly: 5:6 to 5:8 show God's love by that death. In the Greek, 5:6 and 5:8 end on the same word, "died", and the writer took that as a frame around the three verses. Both ends are still soft. 5:6 opens with "for" and explains the love named in 5:5, and 5:9 argues straight on from the same death. So the writer kept 5:6-11 as the main rival and gave the passage a fairly low grade. It ends at 5:8 because 5:9 begins a new step, "much more then". No reviewer asked to move either end. One asked that the repeated word be kept as a fact and the frame be called a reading, and that was done.  Other rulings: steps 5, 6, 7, 8

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.5.6-Rom.5.8
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L26
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides (OW-3)", "result": "onset 5:6 (gar) with its link to 5:5 weighed; close 5:8/5:9: 5:9 is not a family hit or cal_no_onset verse; the row reads its a fortiori form as a new step"}, {"step": "2 devices", "result": "no family hits 5:6-5:8; RP 5:6 and 5:8 both end on the same aorist, as the row's MEASURED claim says"}, {"step": "3 voice extent", "result": "no contested extent"}, {"step": "4 citations and catenae", "result": "no citation"}, {"step": "5 parents, typing, granularity, confidence", "result": "inside P10; argument; 3 verses; medium_low"}, {"step": "6 disputed passages and reception", "result": "no disputed passage; no rule-7 reading"}, {"step": "7 quotations, tiers, unquoted runs", "result": "6 tagged Greek quotes byte-found; sign and difference 5:6 listed (pmarks)"}]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /rows_checked/7
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "6 token-quoted Greek strings (rp 5, sbl 1), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:5:6, rp:5:8, rp:5:9, sbl:5:6. No Greek stands outside a token-quoted string."}, {"step": "2 Witness differences", "result": "pmarks sign verses in the span: 5:6; rp_sbl_differences verses in the span: 5:6; each is written as a bare C:V location in device_notes (script test true). Onset at difference verse 5:6: the first two words stand in both witnesses (SBLGNT inside a sign pair) and SBLGNT repeats the adverb later at a sign; the row says so and slices it. The verse-final verb of 5:6 and 5:8 stands in both."}, {"step": "3 Numbering and zones", "result": "Span Rom.5.6-Rom.5.8 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:5.9, rp:5.5, rp:5.9; no sbl: token on 14:24-14:26 and nothing names 16:25."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 5:5/5:6: gar (against, as the row says). Close 5:8/5:9: 5:9 opens dative adjective, oun, adverb, rp:Rom.5.9:1 (rom_lemma line 1969, lemma tier REPORTED; rom_parsing line 1969, code CONJ, tier REPORTED), sbl:Rom.5.9:1 (rom_lemma line 9158, lemma tier REPORTED; rom_parsing line 9158, code C- --------, tier REPORTED). Tested as a conclusion first, the oun draws the a fortiori inference out
~ of the death named in 5:8, so the Greek tells against this close; the row keeps the merge 5:6-5:11 as its main rival and holds medium_low."}, {"step": "5 Marks", "result": "pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): none; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated."}, {"step": "6 The lexical layer", "result": "The verse-final verbs are one lexeme and one parse in both twins: rp:Rom.5.6:10 (rom_lemma line 1934, lemma tier REPORTED; rom_parsing line 1934, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.6:11 (rom_lemma line 9123, lemma tier REPORTED; rom_parsing line 9123, code V- 3AAI-S--, tier REPORTED), rp:Rom.5.8:17 (rom_lemma line 1967, lemma tier REPORTED; rom_parsing line 1967, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.8:17 (rom_lemma line 9156, lemma tier REPORTED; rom_parsing line 9156, code V- 3AAI-S--, tier REPORTED) (aorist active indicative third singular; the two editions spell the lemma differently, one key, rule 4). The a fortiori phrase MEASURED in chapter 5 at rp 5:9, 5:10, 5:15, 5:17; sbl 5:9, 5:10, 5:15, 5:17."}, {"step": "7 Tiers on Greek claims", "result": "Rationale and rejected-alternative fields separate the MEASURED repetition from the INFERRED frame; refs entry 2 does not (finding L2-W3-006)."}]
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /rows_checked/7
   4. L2, claude-fable-5-2: OBJECTED [L2-W3-006]
        kind: CONCERN
        tier: tier
        field: boundary_evidence_refs
        exact_correction: {"field": "boundary_evidence_refs", "old": ["rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)", "rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)", "rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)", "rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)", "rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"], "new": ["rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)", "rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)", "rp:Rom.5.8 [WARRANT-close:near] verse-final verb repeats that of 5:6 (MEASURED)", "rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)", "rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)"]}
        evidence: ["Refs entry 2: 'verse-final aorist repeats that of 5:6, an inclusio (MEASURED)'. The measured fact is the repeated last skeleton word of 5:6 and 5:8 (s3_checks.py: the same word ends both verses in RP and in SBLGNT). 'An inclusio' is a reading, which the row's own rationale and rejected-alternative field tier INFERRED; 'aorist' is a grammatical label (strategy section 8 rule 8: INFERRED).", "Lexical support for the label, at its producer's tier: rp:Rom.5.6:10 (rom_lemma line 1934, lemma tier REPORTED; rom_parsing line 1934, code V-2AAI-3S, tier REPORTED), rp:Rom.5.8:17 (rom_lemma line 1967, lemma tier REPORTED; rom_parsing line 1967, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.6:11 (rom_lemma line 9123, lemma tier REPORTED; rom_parsing line 9123, code V- 3AAI-S--, tier REPORTED), sbl:Rom.5.8:17 (rom_lemma line 9156, lemma tier REPORTED; rom_parsing line 9156, code V- 3AAI-S--, tier REPORTED)."]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /findings/5
   5. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W3.json
        why: PB2 accepts part W3 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/22
   6. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W3-006]
        disposition: dismissed
        reason: Remedied by the fix-up and verified on the bytes of the FIXUP rows (work/s3.py: the changes record replays from the round-1 rows to the FIXUP rows with no residual difference, and the ordered text stands exactly once). FX-W3-07: the 5:8 entry of W3-008 reads 'verse-final verb repeats that of 5:6 (MEASURED)'. Measured: 5:6 and 5:8 end on the same skeleton word in both witnesses. The tense label left in a bracket of the rationale and in observed_substrate_signals goes with L2-W3-009.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/16
   7. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W3-006]
        disposition: fixup_order
        reason: Class T (T-a, T-c): measured (s05 ends), 5:6 and 5:8 end on the same word in RP. That it is an aorist is a label and that the pair is an inclusio is a reading; both stand under (MEASURED) in W3-008's evidence ref. The entry is cut back to the measured repetition.
        ref: FX-W3-07
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/16
   8. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W3-006]
        reason: (the same text as step 6)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /dismissed/12
   9. disputes record: stated its reason
        listed_because: ["Rom.5.6-Rom.5.8: confidence medium_low"]
        escalation: No one sent this boundary up. Neither reviewer asked to move it.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "5:6-5:8 stays as the writer drew it.", "reason": "That 5:6 and 5:8 end on the same word is measured; that the pair forms a frame is a reading. The entry was cut back to the repetition and the boundary stayed.", "evidence": "Rom/review/landed/ruling_PB_W3.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 5:6-5:8 before and after.
        still_open: Nothing about the boundary. The writer calls 5:6-11 the main rival.
        would_change_it: UNAVAILABLE
        story: "While we were yet weak", Christ died for the ungodly: 5:6 to 5:8 show God's love by that death. In the Greek, 5:6 and 5:8 end on the same word, "died", and the writer took that as a frame around the three verses. Both ends are still soft. 5:6 opens with "for" and explains the love named in 5:5, and 5:9 argues straight on from the same death. So the writer kept 5:6-11 as the main rival and gave the passage a fairly low grade. It ends at 5:8 because 5:9 begins a new step, "much more then". No reviewer asked to move either end. One asked that the repeated word be kept as a fact and the frame be called a reading, and that was done.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/12
  10. part_boss, claude-fable-5-2: ordered a change [FX-W3-07]
        order: In the entry given as the exact span, replace 'verse-final aorist repeats that of 5:6, an inclusio (MEASURED)' with 'verse-final verb repeats that of 5:6 (MEASURED)'.
        exact_spans: ["rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)"]
        fact: The repeated last word of 5:6 and 5:8 is measured; the tense label and the inclusio are readings (T-c).
        verse: 5:8
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /fixup_orders/6
  11. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: boundary_evidence_refs
        order: FX-W3-07
        evidence: replacement text cut from the order string of ruling_PB_W3.json by script; old span counted once in the landed field
        before: rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)
        after: rp:Rom.5.8 [WARRANT-close:near] verse-final verb repeats that of 5:6 (MEASURED)
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/24
  12. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Onset 5:6, near side:
        after: Onset 5:6, the verse after the seam:
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/35
  13. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Far side:
        after: The verse before the seam:
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/36
  14. low-confidence register: left open
        why_low_confidence: The gar ties 5:6 to the love named in 5:5 and weakens the seam (INFERRED). The verse before the seam: 5:5 ends the chain on the gift of the Spirit (INFERRED). On the recorded alternative: Rejected: the repeated verse-final verb of 5:6 and 5:8 closes a frame (MEASURED) [(INFERRED) as a frame] and 5:9 opens with an inferential form that starts a new step (INFERRED); the merge stays the main rival (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L602
  15. specialist-review queue: left open
        why_frontier_review_needed: Boundary reasoning on record: Close 5:8, near side: Christ's death on behalf of the speakers is named as the proof of God's love (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L602
  16. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.5.1-Rom.5.5 and Rom.5.9-Rom.5.11, so moving either boundary moves two units. It sits inside a frame shared with 2 other units of this book. 1 question on record names it, the widest of them classed one book. The review record names it together with 7 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L602
  language mention (greek_witnesses_differ, device_notes): ...5:6 is a difference verse at this row's onset: RP opens with the particle pair and the name, and SBLGNT prints the pair inside a sign span and repeats the adverb later in the verse (EXTRACTED) [sliced below]; the ...
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L41 says W3-008; in the rows file cited by its source, Rom/review/landed/ruling_PB2_W3.json the number means 5:6-5:8, but the record names other verses
  No separate step found for: cross_check, author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

## W3-007, Romans 5:9-5:11

Ids: public M8-Rom-024, part W3-007; this index keys it as W3-007 (from Rom/close/row_id_crosswalk.v1.json).
W3-007  Rom.5.9-Rom.5.11  confidence: medium  (full process, this checkout)
  hardness: 78 in Rom (score 0.613)
  signals: confidence 0.071, language 0.4

  WHY THIS UNIT (the writer's reason): Onset 5:9, the verse after the seam: rp:Rom.5.9 "Πολλῷ οὖν μᾶλλον," draws an a fortiori inference (EXTRACTED) [sliced; reading (INFERRED)]. The verse before the seam: 5:8 repeats the verse-final verb of 5:6 (MEASURED), read as the close of a frame (INFERRED). Interior: 5:10 repeats the a fortiori form and brings in reconciliation (MEASURED) [the reconciliation stem stands at 5:10 and 5:11 only within 5:1-5:11]. Close 5:11, near side: the OU_MONON_DE climax, rp:Rom.5.11 "οὐ μόνον δέ,", ends on the reconciliation now received, rp:Rom.5.11 "δι’ οὗ νῦν τὴν καταλλαγὴν ἐλάβομεν." (EXTRACTED) [sliced]. Far side: 5:12 opens with the INFERENTIAL dia touto and a comparison, rp:Rom.5.12 "Διὰ τοῦτο, ὥσπερ δι’ ἑνὸς ἀνθρώπου" (EXTRACTED); the plan sets the parent seam 5:11/5:12 here and grades it A (EXTRACTED) [book_strategy_Rom.md section 5].

  STRONGEST ALTERNATIVE REJECTED (the writer's): A seam at 5:10/5:11, taking 5:11 as a one-verse climactic row (INFERRED). Rejected: OU_MONON_DE is texture, never an onset (EXTRACTED) [strategy section 2], and 5:11 continues the reconciliation of 5:10 (MEASURED) [stem, (INFERRED) link]; a one-verse row is allowed only for a doxology, a benediction or the thesis (EXTRACTED) [strategy section 6].

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 5)

  THE RULING IN ITS OWN WORDS (step 5, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The three verse ranges did not change, nor did their fairly low grades.", "reason": "The boss (claude-fable-5-2) ruled for the class that such a verse may open a passage only on grounds that do not depend on the formula. At 5:18 those grounds were found: ‘the comparison pair of 5:12 returns at 5:18, 5:19 and 5:21; section 7's disposi  Other rulings: steps 4

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.5.9-Rom.5.11
        confidence: medium
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L27
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides (OW-3)", "result": "onset 5:9 after the 5:8 frame; close at the A parent seam 5:11/5:12: near side ou_monon_de at 5:11, far side dia_touto at 5:12, RP pilcrow at 5:12 reported as informing only"}, {"step": "2 devices", "result": "ou_monon_de (5:11) and dia_touto (5:12) confirmed in the inventory; OU_MONON_DE is used on the closing side only"}, {"step": "3 voice extent", "result": "no contested extent"}, {"step": "4 citations and catenae", "result": "no citation"}, {"step": "5 parents, typing, granularity, confidence", "result": "P10 ends at 5:11; argument; 3 verses; medium; the one-verse rival is rejected on §6"}, {"step": "6 disputed passages and reception", "result": "no disputed passage; no rule-7 reading"}, {"step": "7 quotations, tiers, unquoted runs", "result": "4 tagged Greek quotes byte-found; no sign or difference in 5:9-5:11; pilcrow 5:12 as pmarks holds it"}]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /rows_checked/8
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "4 token-quoted Greek strings (rp 4, sbl 0), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:5:11, rp:5:12, rp:5:9. No Greek stands outside a token-quoted string."}, {"step": "2 Witness differences", "result": "pmarks sign verses in the span: none; rp_sbl_differences verses in the span: none; each is written as a bare C:V location in device_notes (script test true). No sign site and no difference verse in 5:9-5:11 (pmarks); the row says none."}, {"step": "3 Numbering and zones", "result": "Span Rom.5.9-Rom.5.11 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:5.12, rp:5.12, rp:5.8; no sbl: token on 14:24-14:26 and nothing names 16:25."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 5:8/5:9: inferential oun (see W3-008), against a break. Close 5:11/5:12: 5:11 opens the ou monon de formula, rp:Rom.5.11:2 (rom_lemma line 2006, lemma tier REPORTED; rom_parsing line 2006, code CONJ, tier REPORTED); 5:12 opens preposition and neuter demonstrative, rp:Rom.5.12:0 (rom_lemma line 2025, lemma tier REPORTED; rom_parsing line 2025, code PREP, tier REPORTED), rp:Rom.5.12:1 (rom_lemma line 2026, lemma tier REPORTED; rom_parsing line 2026, code D-ASN, tier REPORTED), twins sbl:Rom.5.12:0 (rom_lemma line 9214, lemma tier REPORTED;
~ rom_parsing line 9214, code P- --------, tier REPORTED), sbl:Rom.5.12:1 (rom_lemma line 9215, lemma tier REPORTED; rom_parsing line 9215, code RD ----ASN-, tier REPORTED). Tested as a conclusion first, the demonstrative points back over 5:1-5:11, so the inferential is neutral to against; the inventory family and the new comparison bear the seam (grade A)."}, {"step": "5 Marks", "result": "pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): 5:12; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated."}, {"step": "6 The lexical layer", "result": "Reconciliation in 5:1-5:11 is two lexemes, verb twice at 5:10 and noun at 5:11: G2644 (rom_concordance_by_lemma line 671; rp refs 5.10,5.10; sbl refs 5.10,5.10, link tier INFERRED), G2643 (rom_concordance_by_lemma line 673; rp refs 5.11,11.15; sbl refs 5.11,11.15, link tier INFERRED); the row's 'stem at 5:10 and 5:11 only' reproduces."}, {"step": "7 Tiers on Greek claims", "result": "The rationale puts 'closes the frame' under MEASURED (finding L2-W3-007); OU_MONON_DE as texture is EXTRACTED from the strategy table (line 40)."}]
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /rows_checked/8
   4. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W3.json
        why: PB2 accepts part W3 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/23
   5. disputes record: stated its reason
        listed_because: ["Rom.5.12-Rom.5.14: confidence medium_low", "Rom.5.15-Rom.5.17: confidence medium_low", "Rom.5.18-Rom.5.21: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The reviewers sent two things up: whether a break may stand at 5:18 without a closing formula before it, and whether the opening at 5:12 had been tested from both sides.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The three verse ranges did not change, nor did their fairly low grades.", "reason": "The boss (claude-fable-5-2) ruled for the class that such a verse may open a passage only on grounds that do not depend on the formula. At 5:18 those grounds were found: ‘the comparison pair of 5:12 returns at 5:18, 5:19 and 5:21; section 7's disposition says the comparison resumes at 5:18’. The claim of support from the plan was struck out: ‘5:18 is no plan parent start’. At 5:12 the break is the plan's own, and the test was ordered to be written in. On the length of the interruption: ‘The lens's wording is installed; no extent is adjudicated.’", "evidence": "Rom/review/landed/ruling_PB_W3.json"}
        outcome: The boundary did not move. The three verse ranges did not change, nor did their fairly low grades. The text did. The account of 5:18 now says that “the device carries nothing here”. The account of 5:12 now weighs both directions, and that of 5:14 says the longer extent stays possible. The wrong count was corrected.
        before_after: (part of the text of step 5, word for word)
        still_open: How far the interruption runs. The short form "closes the parenthesis" still stands in some notes (routed item ROM-FE-PB2-W3-04), and one ordinal is ambiguous (ROM-FE-PB2-W3-02). Whether the plan may call 5:12 a strong boundary with no closing formula before it is routed item ROM-FE-TB-01; the first reviewer had put this to the boss among the open doubts. A grammatical study of where the second half of the comparison stands would settle the length. Whether the account of 5:18 may count the full stop after 5:17, which the editors supplied, as a sign for the break is routed item ROM-FE-LATE-10.
        would_change_it: UNAVAILABLE
        story: At 5:12 Paul begins a comparison, "just as through one man", and does not finish it; he comes back to it at 5:18. So the question is how far the interruption runs, to 5:14 or to 5:17. The writer cut after 5:14 and again after 5:17, and said that both lengths remain possible. One reviewer objected that the third piece, 5:18-21, claimed support from the plan that the plan does not give; the other found no test of whether "for this reason" in 5:12 simply finishes 5:1-11, and caught a wrong count. The boss struck out the false claim but kept the break at 5:18. The reasons given were that the sentence before it is complete and that the comparison ‘as’ and ‘so also’ returns there. Where the interruption ends was left undecided on purpose. The best rival is one passage 5:12-17, which would let the interruption run to 5:17.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (this record speaks of 4 units)
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/13
   6. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Onset 5:9, near side:
        after: Onset 5:9, the verse after the seam:
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/37
   7. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Far side:
        after: The verse before the seam:
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/38
  language mention (greek_witnesses_differ, device_notes): ... 5:2-5:3 (MEASURED), a frame for the parent that corroborates its close and decides nothing alone (INFERRED). SBLGNT signs inside this row: none (EXTRACTED) [sign list read by script from pmarks_Rom.json]. Difference verses inside this row: none (EXTRACTED) [difference list read by...
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/merged_close/lane_a_e1/final_check.json /residual/2 says W3-009; neither its verses nor a rows file it cites shows which
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/merged_close/lane_b_e1/final_check.json /residual/1 says W3-009; neither its verses nor a rows file it cites shows which
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/merged_close/lane_a_e1/postcheck.json /residual/2 says W3-009; neither its verses nor a rows file it cites shows which
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/merged_close/lane_b_e1/postcheck.json /residual/1 says W3-009; neither its verses nor a rows file it cites shows which
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/lens_L2_W3.json /findings/6 says W3-009; in the rows file this record's file cites the number means 5:9-5:11, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/ruling_PB_W3.json /fixup_orders/7 says W3-009; in the rows file this record's file cites the number means 5:9-5:11, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/25 says W3-009; in the rows file this record's file cites the number means 5:9-5:11, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/26 says W3-009; in the rows file this record's file cites the number means 5:9-5:11, but the record names other verses
  No separate step found for: cross_check, author_response, escalation, final_check, open_items, later_audit (it may still be recorded, for example in the disputes record)

