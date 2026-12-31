# KR6: records, file 8 of 8

## W7-003, Romans 12:3-12:8

Ids: public M8-Rom-062, part W7-003; this index keys it as W7-003 (from Rom/close/row_id_crosswalk.v1.json).
W7-003  Rom.12.3-Rom.12.8  confidence: medium_low  (full process, this checkout)
  hardness: 41 in Rom (score 3.75)
  signals: confidence 0.405, boundary_contested 0.3, objections 0.44, escalated 0.25, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, near side: 12:2 completes the appeal of 12:1 on its purpose phrase (INFERRED). Onset, far side: 12:3 opens 'Λέγω γάρ' (rp:Rom.12.3), a first-person statement on the grace given to Paul that addresses each one among the readers and turns to sober thinking measured by faith (INFERRED); an RP pilcrow stands at 12:3 (EXTRACTED) and informs only (EXTRACTED). The gar ties 12:3 back to 12:1-2 (INFERRED), so the seam is weak (INFERRED). Interior: 12:4 opens 'Καθάπερ γὰρ' (rp:Rom.12.4), grounding 12:3 with the body analogy (INFERRED); the body stem and the member stem both run 12:4-12:5 (MEASURED) [this lane's stem sweep]; 12:6 opens 'Ἔχοντες δὲ χαρίσματα' (rp:Rom.12.6), a participle that carries the analogy into the gifts, and the grace stem of 12:3 returns at 12:6 (MEASURED), a link that binds 12:3-8 (INFERRED). Close: 12:8 ends the list of gifts (INFERRED), RP 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8) (EXTRACTED); its last items are verbless pairs and nothing follows in the list (INFERRED). Far side: 12:9 opens 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9), an asyndetic verbless maxim on a new subject, love (INFERRED), at the parent seam 12:8/12:9 (EXTRACTED) [strategy_plan_Rom.json].

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rejected: a seam at 12:5/12:6, giving the body analogy (12:3-5) and the gifts (12:6-8) their own rows (INFERRED). Why rejected: 12:6 opens with a participle and de and has no finite verb of its own in RP (INFERRED) [the writer had no morphology layer], so it hangs on 12:5 and cannot open a unit (INFERRED). Also rejected: one row 12:1-12:8 (see W7-002) (INFERRED); the gar at 12:3 is the evidence for it and holds this row at medium_low (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 9)

  THE RULING IN ITS OWN WORDS (step 9, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 12:1-2 and 12:3-8 stand with the same verses and grades.", "reason": "The boss (claude-fable-5-2) granted the criticism and changed nothing: the ground ‘does not discriminate between the candidates, but the seam 12:2/12:3 is the strategy's own rival seam and is held at medium_low with the frontier flag’. So the break at   Other rulings: steps 6, 8

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.12.3-Rom.12.8
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L67
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset near side 12:2 (purpose phrase), far side 'Λέγω γάρ' (rp:Rom.12.3) with gar weighed against; close 12:8 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8), far side 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9) at the parent seam 12:8/12:9 (B)."}, {"step": "2 devices", "result": "parakalo_any is substring-only at 12:8 (rom_device_inventory.json substring_reading), correctly said not to be the appeal formula; no family device opens 12:3."}, {"step": "3 voice extent", "result": "No interlocutor or quotation in 12:3-8."}, {"step": "4 citations and catenae", "result": "No citation in 12:3-8."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P26; 6 verses, paraenesis; rejected 12:5/12:6 split because 12:6 has no finite verb in RP (true: 'Ἔχοντες δὲ χαρίσματα' (rp:Rom.12.6) is participial); medium_low consistent with the weak gar seam."}, {"step": "6 disputed passages and reception", "result": "No disputed passage named in 12:3-8."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Signs 12:4, 12:5 listed and match pmarks; SBLGNT slices byte-exact; the literary label 'ends the list of gifts' carries only EXTRACTED (finding L1-W7-010)."}]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /rows_checked/2
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "9 Greek strings in the row's fields, each followed by its rp: or sbl: token; 9 of 9 are exact substrings of the cited verse line of Rom_rp.txt or Rom_sbl.txt (s04_analyze.py section 1); no Greek character stands outside such a quotation; span 12:3-12:8"}, {"step": "2 Witness differences", "result": "difference verses in the span (pmarks rp_sbl_differences): ['12:4', '12:5']; sign verses in the span (sbl_variant_sites): ['12:4', '12:5'], each listed in device_notes as a bare C:V; RP quotations at a difference verse whose skeleton does not stand word-bounded in the SBLGNT verse: 2 (at ['12:4', '12:5']), each with an sbl: token for that verse in the row (s04_analyze.py sections 1-2). The row's interior argument at 12:4-12:5 rests on 'Καθάπερ γὰρ' (rp:Rom.12.4) and on the body and member lexemes, all printed by both witnesses; the order difference at 12:4 ('μέλη πολλὰ' (rp:Rom.12.4) against '⸂πολλὰ μέλη⸃' (sbl:Rom.12.4)) and the article at 12:5 ('ὁ δὲ' (rp:Rom.12.5) against '⸀τὸ δὲ' (sbl:Rom.12.5)) are disclosed and carry no seam."}, {"step": "3 Numbering and zones", "result": "span Rom.12.3-Rom.12.8 on the WEB face, 6 verses, inside P26; 10 distinct ref tokens, every one a verse of the book; the 3 sbl: tokens name verses SBLGNT prints (rom_lib.sbl_prints); nothing names 14:24-26 or 16:25"}, {"step": "4 The seam in Greek, from both sides", "result": "Opening edge 12:2/12:3: near side the purpose phrase of 12:2; far side 'Λέγω
~ γάρ' (rp:Rom.12.3): gar tells against the seam, and the row says so. Closing edge 12:8/12:9: 12:8 ends the list on 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8), the fourth article-and-participle item of the verse; 12:9 opens 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9), a nominal clause with no connective and no verb. The Greek bears the parent seam. Inside the row, 12:6 opens 'Ἔχοντες δὲ χαρίσματα' (rp:Rom.12.6) with no finite verb through 12:8 (finding L2-W7-007 on how the row uses that fact)."}, {"step": "5 Marks", "result": "pmarks_Rom.json bears every mark the row claims: RP pilcrow present at ['12:3']; RP pilcrow absent at no verse claimed; WEB paragraph start at no verse claimed; each pilcrow claim is tiered EXTRACTED and said to inform only, each WEB start is said to drive nothing, and no sign site is argued as a reading"}, {"step": "6 The lexical layer", "result": "12:3 word 1 and 12:4 word 1 are conjunctions (rom_parsing.v1.jsonl line 5301 (rp:Rom.12.3:1, parse_code CONJ, tier REPORTED); rom_parsing.v1.jsonl line 5332 (rp:Rom.12.4:1, parse_code CONJ, tier REPORTED)); 12:6 word 0 is a nominative plural participle in both schemes (rom_parsing.v1.jsonl line 5362 (rp:Rom.12.6:0, parse_code V-PAP-NPM, tier REPORTED); twin rom_parsing.v1.jsonl line 12501 (sbl:Rom.12.6:0, parse_code V--PAPNPM-, tier REPORTED)). Word links the row counts: member lexeme rom_concordance_by_lemma.v1.jsonl line 1564 (key G3196: book_occurrences rp count 10, sbl count 10 with link_tier INFERRED; in this part
~ rp ['12:4', '12:4', '12:5'], sbl ['12:4', '12:4', '12:5']); grace lexeme at 12:3 and 12:6 rom_concordance_by_lemma.v1.jsonl line 1559 (key G5485: book_occurrences rp count 25, sbl count 25 with link_tier INFERRED; in this part rp ['12:3', '12:6'], sbl ['12:3', '12:6']); body lexeme rom_concordance_by_lemma.v1.jsonl line 1531 (key G4983: book_occurrences rp count 13, sbl count 13 with link_tier INFERRED; in this part rp ['12:1', '12:4', '12:5'], sbl ['12:1', '12:4', '12:5'])."}, {"step": "7 Tiers on Greek claims", "result": "12:3-12:8: the stem counts are MEASURED with the sweep named ('this lane's stem sweep') and agree with the lexeme keys; the participle and no-finite-verb labels at 12:6 are INFERRED, with the note that no morphology layer was staged when the row was written; the parakalo_any substring-only hit at 12:8 is EXTRACTED and stands in the inventory (substring_only_verses holds Rom.12.8 for both witnesses)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /rows_checked/2
   4. L1, claude-opus-5-5: OBJECTED [L1-W7-010]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "Close: 12:8 ends the list of gifts, RP 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8) (EXTRACTED)", "new": "Close: 12:8 ends the list of gifts (INFERRED), RP 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8) (EXTRACTED)"}
        evidence: ["book_strategy_Rom.md §8 rule 8: a literary label is INFERRED; 'ends the list of gifts' is a reading of 12:8, while the slice 'ὁ ἐλεῶν, ἐν ἱλαρότητι' (rp:Rom.12.8) is what is EXTRACTED", "the same row's boundary_evidence_refs tags 'rp:Rom.12.8 (list of gifts ends)' INFERRED, so the two fields disagree on the tier"]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /findings/9
   5. L2, claude-fable-5-2: OBJECTED [L2-W7-007]
        kind: CONCERN
        tier: row
        field: strongest_rejected_alternative
        evidence: ["Row text: '12:6 opens with a participle and de and has no finite verb of its own in RP (INFERRED) [no morphology layer staged], so it hangs on 12:5 and cannot open a unit (INFERRED)'.", "The three Greek facts are true and are true of both witnesses: Rom_rp.txt Rom.12.6 opens 'Ἔχοντες δὲ χαρίσματα' (rp:Rom.12.6); rom_parsing.v1.jsonl line 5362 (rp:Rom.12.6:0, parse_code V-PAP-NPM, tier REPORTED) (twin rom_parsing.v1.jsonl line 12501 (sbl:Rom.12.6:0, parse_code V--PAPNPM-, tier REPORTED)); rom_parsing.v1.jsonl line 5363 (rp:Rom.12.6:1, parse_code CONJ, tier REPORTED); s04_analyze.py section 4 lists no finite verb in 12:6, 12:7 or 12:8 (participles only: 12:6 words 0 and 7, 12:7 word 7, 12:8 words 2, 7, 11 and 15).", "None of the three excludes an onset in this part's own rows: s04_analyze.py section 5 finds no finite verb in any of 12:9-12:13, where W7-004 opens a row and a parent on 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9) followed by nominative participles (rom_parsing.v1.jsonl line 5411 (rp:Rom.12.9:3, parse_code V-PAP-NPM, tier REPORTED)); and the same connective opens the next parent at 14:1, 'Τὸν δὲ ἀσθενοῦντα' (rp:Rom.14.1). So 'cannot open a unit' is stronger than the Greek allows; the rival seam 12:5/12:6 is rejected on a ground that does not discriminate. The row's seam choice may stand on its other ground (the participle carrying the analogy into the gifts)."]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /findings/6
   6. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W7.json
        why: PB accepts part W7 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/61
   7. part_boss, claude-fable-5-2: ruled [L1-W7-010]
        disposition: correction
        reason: Upheld: a reading carried under a quotation's tag (class T-b).
        ref: 12
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/9
   8. part_boss, claude-fable-5-2: ruled [L2-W7-007]
        disposition: for_fable_end_review
        reason: W7-003's ground for rejecting its rival does not discriminate between the candidates, but the seam 12:2/12:3 is the strategy's own rival seam and is held at medium_low with the frontier flag. A weighing and wording question.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/16
   9. disputes record: stated its reason
        listed_because: ["Rom.12.1-Rom.12.2: confidence medium_low", "Rom.12.3-Rom.12.8: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The reviewer said that the remedy was a new weighing and not a correction, and handed it to the boss.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 12:1-2 and 12:3-8 stand with the same verses and grades.", "reason": "The boss (claude-fable-5-2) granted the criticism and changed nothing: the ground ‘does not discriminate between the candidates, but the seam 12:2/12:3 is the strategy's own rival seam and is held at medium_low with the frontier flag’. So the break at 12:3 stands on the writer's reasons and the plan's permission.", "evidence": "Rom/review/landed/ruling_PB_W7.json"}
        outcome: The boundary did not move. The passages 12:1-2 and 12:3-8 stand with the same verses and grades. Only the two labels were corrected; the weak reason against 12:5/12:6 is still in the text.
        before_after: The passages 12:1-2 and 12:3-8 stand with the same verses and grades. Only the two labels were corrected; the weak reason against 12:5/12:6 is still in the text.
        still_open: A better ground for refusing 12:5/12:6, or a decision to accept it (routed item ROM-FE-PB-W7-02). On the plan's list: “Is 12:2/12:3 a parent seam?” with the working answer that it is not.
        would_change_it: UNAVAILABLE
        story: Romans 12 begins with an appeal to offer the body as a living sacrifice, 12:1-2, and goes on at 12:3 with "for I say" and a lesson about gifts in one body. The word "for" makes the second part the reason for the first, which speaks for keeping the eight verses together. The writer cut at 12:3 all the same, at a fairly low grade, and said that this was better than forcing a stronger one. One reviewer did not attack the cut, but showed that a neighbouring rival at 12:6 had been refused for a reason that would also rule out an opening the writer accepts at 12:9. The boss called that a question of weighing and wording, left the passages alone and passed the point on. The plan sees 12:3 as a smaller break only and has put the larger question on its list for the final review.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/34
  10. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L25
  11. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L25
  12. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-06]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 12:2/12:3 a parent seam?
        why: Working answer in force: No: 12:1-12:8 is one parent; 12:3 is a row candidate. Evidence: 12:3 opens lego gar (a link); RP pilcrow at 12:3 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L106
  13. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L25
  14. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-06]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 12:2/12:3 a parent seam?
        why: Working answer in force: No: 12:1-12:8 is one parent; 12:3 is a row candidate. Evidence: 12:3 opens lego gar (a link); RP pilcrow at 12:3 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L106
  15. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L25
  16. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-06]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 12:2/12:3 a parent seam?
        why: Working answer in force: No: 12:1-12:8 is one parent; 12:3 is a row candidate. Evidence: 12:3 opens lego gar (a link); RP pilcrow at 12:3 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L106
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L25
  18. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-06]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 12:2/12:3 a parent seam?
        why: Working answer in force: No: 12:1-12:8 is one parent; 12:3 is a row candidate. Evidence: 12:3 opens lego gar (a link); RP pilcrow at 12:3 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L106
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W7-02]
        ruling: Rom/review/landed/ruling_PB_W7.json
        tier: TRANSCRIBED
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L25
  20. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-06]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 12:2/12:3 a parent seam?
        why: Working answer in force: No: 12:1-12:8 is one parent; 12:3 is a row candidate. Evidence: 12:3 opens lego gar (a link); RP pilcrow at 12:3 informs only (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L106
  21. part_boss, claude-fable-5-2: left open [L2-W7-007]
        what: the ground on which W7-003 rejects its rival at 12:2/12:3
        why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /for_fable_end_review/1
  22. low-confidence register: left open
        why_low_confidence: Onset, near side: 12:2 completes the appeal of 12:1 on its purpose phrase (INFERRED). The gar ties 12:3 back to 12:1-2 (INFERRED), so the seam is weak (INFERRED). Recorded alternative: Rejected: a seam at 12:5/12:6, giving the body analogy (12:3-5) and the gifts (12:6-8) their own rows (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L629
  23. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: the gar at 12:3 is the evidence for it and holds this row at medium_low (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L629
  24. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.12.1-Rom.12.2 and Rom.12.9-Rom.12.13, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 2 questions on record name it, the widest of them classed several units. The review record names it together with 7 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L629
  language mention (greek_witnesses_differ, device_notes): ...an: 12:4, 12:5 (EXTRACTED) [pmarks_Rom.json sbl_variant_sites]. Difference verses: 12:4 and 12:5 (EXTRACTED). SBLGNT reads '⸂πολλὰ μέλη⸃' (sbl:Rom.12.4) at 12:4 where RP has 'μέλη πολλὰ' (rp:Rom.12.4) (MEASURED) [word order, by slic...
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

