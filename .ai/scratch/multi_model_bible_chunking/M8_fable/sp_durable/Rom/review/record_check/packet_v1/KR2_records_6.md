# KR2: records, file 6 of 9

## W2-006, Romans 3:19-3:20

Ids: public M8-Rom-015, part W2-006; this index keys it as W2-006 (from Rom/close/row_id_crosswalk.v1.json).
W2-006  Rom.3.19-Rom.3.20  confidence: medium_low  (full process, this checkout)
  hardness: 45 in Rom (score 3.315)
  signals: confidence 0.405, boundary_contested 0.6, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 3:18/3:19, near side: the catena ends at 3:18 on οὐκ ἔστιν φόβος θεοῦ (rp:Rom.3.18) (INFERRED). Far side: the argument's voice resumes at 3:19 with Οἴδαμεν δὲ ὅτι (rp:Rom.3.19), a first-person plural verb and de, and turns the catena into a statement on what the law says and to whom (INFERRED). The phrase on what the law says is the ho_nomos_legei formula at 3:19 (EXTRACTED). An RP pilcrow stands at 3:19 (EXTRACTED), which informs only and decides nothing (INFERRED). Against the seam, 3:19 refers back to the quotations as the law's speech, so the conclusion depends on the catena (INFERRED). Close 3:20/3:21, near side: 3:20 concludes with διότι ἐξ ἔργων νόμου οὐ δικαιωθήσεται πᾶσα σὰρξ (rp:Rom.3.20) and the reason διὰ γὰρ νόμου ἐπίγνωσις ἁμαρτίας (rp:Rom.3.20) (INFERRED). Far side: NYNI_DE opens 3:21, Νυνὶ δὲ χωρὶς νόμου (rp:Rom.3.21), a parent seam graded A (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Merging 3:19-20 into the catena row, one row for the parent: the backward reference of 3:19 to the law's speech supports it (INFERRED). Rejected because the voice, person and connective change at 3:19 and 3:19-20 state the general conclusion (INFERRED). Attaching 3:19-20 to the exposition that follows is barred by the parent seam and is weak on the text: Νυνὶ δὲ (rp:Rom.3.21) sets the new disclosure against the charge that 3:20 concludes (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 5)

  THE RULING IN ITS OWN WORDS (step 5, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 3:5-8, 3:9-18 and 3:19-20 did not move, and their grades did not change.", "reason": "The boss (claude-fable-5-2) ruled that ‘the row before takes the objection up again at 3:7-8’ and that therefore ‘the answer of 3:6 is not the closure nearest the seam’. The rule meant is that only a closing sign in the last verse befor  Other rulings: steps 4

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.3.19-Rom.3.20
        confidence: medium_low
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L16
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Front 3:18/3:19: catena end on the near side; voice, person and connective change at 3:19 on the far side; the backward reference of 3:19 to the law's speech stated against the seam. Back 3:20/3:21 (parent seam P08, grade A): conclusion at 3:20; nyni_de lists Rom.3.21."}, {"step": "2 devices", "result": "ho_nomos_legei at 3:19 and nyni_de at 3:21 present in the inventory; no other family formula in 3:19-3:20."}, {"step": "3 voice extent", "result": "The catena's far edge is stated with both extents (closing at 3:18, or 3:19-20 as its frame), as §8 rule 4 asks for the end of a catena."}, {"step": "4 citations and catenae", "result": "3:19-20 hold no citation formula of the CITATION family; the row does not split the catena (it begins after 3:18)."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P07; ends on the P07/P08 seam. argument is on the §6 list. 2 verses, within §6. medium_low, matching the target's expectation at the catena's far row seam."}, {"step": "6 disputed passages and reception", "result": "No zone verse; no listed divided reading in 3:19-3:20."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Greek strings verified. 'No difference verse and no sign site' in 3:19-3:20 confirmed against pmarks_Rom.json. Pilcrow at 3:19 and none at 3:21 confirmed."}]
        -> sp_durable/Rom/review/landed/lens_L1_W2.json /rows_checked/5
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "10 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)"}, {"step": "2 Witness differences", "result": "pmarks: 3:19 and 3:20 are neither sign sites nor difference verses, as the row states; the two witnesses' skeletons are equal in both verses (s3.py text)."}, {"step": "3 Numbering and zones", "result": "span Rom.3.19-Rom.3.20 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)"}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 3:18/3:19: as under W2-005. Close 3:20/3:21: 3:20 ends a sentence in both witnesses on a gar clause; 3:21 opens 'Νυνὶ δὲ' in both witnesses (rom_parsing.v1.jsonl lines 1273, 1274, 8474, 8475; nyni_de in the inventory for both), the adverb's first use in the letter (rom_concordance_by_lemma.v1.jsonl lines 478, first RP ref Rom.3.21, MEASURED there), and the phrase for God's righteousness stands in RP at 1:17, 3:21 and 3:22 and in no verse between (s5.py). The Greek bears the seam."}, {"step": "5 Marks", "result": "pmarks: RP pilcrow at 3:19 and none at 3:21; WEB paragraph starts at 3:19 and 3:21. Both match the row."}, {"step": "6 The lexical layer", "result": "The causal conjunction opening 3:20 is one lemma in both witnesses (rom_lemma lines 1258, 8459);
~ the row's reading of 3:20 as the conclusion is a label at INFERRED."}, {"step": "7 Tiers on Greek claims", "result": "NYNI_DE at 3:21 and the A grade are EXTRACTED from the inventory and the strategy table; the no-mark statement is EXTRACTED from pmarks; nothing is tiered above its evidence."}]
        -> sp_durable/Rom/review/landed/lens_L2_W2.json /rows_checked/5
   4. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W2.json
        why: PB accepts part W2 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/14
   5. disputes record: stated its reason
        listed_because: ["Rom.3.19-Rom.3.20: confidence medium_low", "Rom.3.5-Rom.3.8: confidence medium_low", "Rom.3.9-Rom.3.18: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The reviewer offered a new sentence for the first point, and the boss had to say whether a true closure is needed at a place where the plan itself sets the break.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 3:5-8, 3:9-18 and 3:19-20 did not move, and their grades did not change.", "reason": "The boss (claude-fable-5-2) ruled that ‘the row before takes the objection up again at 3:7-8’ and that therefore ‘the answer of 3:6 is not the closure nearest the seam’. The rule meant is that only a closing sign in the last verse before a break counts. The break was kept as the plan's own. The doubt about the formula's name was not decided: ‘its fact cannot be re-measured here’.", "evidence": "Rom/review/landed/ruling_PB_W2.json"}
        outcome: The boundary did not move. The passages 3:5-8, 3:9-18 and 3:19-20 did not move, and their grades did not change. The account of 3:9 no longer claims the answer in 3:6 as its support.
        before_after: The passages 3:5-8, 3:9-18 and 3:19-20 did not move, and their grades did not change. The account of 3:9 no longer claims the answer in 3:6 as its support.
        still_open: What to call the formula at 3:19 (routed item ROM-FE-PB-W2-01). The rival section 3:1-20 is recorded and was not ruled. The whole-book list also asks whether the plan's strong grades may stand where no listed sign closes the verse before (ROM-FE-TB-01); 3:9 is among the places it names.
        would_change_it: UNAVAILABLE
        story: At 3:9 Paul asks "Are we better than they?" and charges Jews and Greeks alike; then come ten verses of quotations; then, at 3:19, "we know that whatever the law says". The plan opens a main section at 3:9 but doubts it, since 3:1-20 could be one section. The writer said that the answer "May it never be" in 3:6 had closed the passage before. One reviewer showed that this cannot be, because Paul takes the same objection up again in 3:7-8. The boss agreed and had the account say that the verse before the break ends on a plain verdict, not on a listed closing sign. The break stayed. At 3:19 no one objected to the place; only the name of a formula was questioned.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/6
   6. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L4
   7. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L4
   8. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L4
   9. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L4
  10. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L4
  11. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-01]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-005 and W2-006 call ho_nomos_legei at 3:19 a formula 'of the citation family'; the lens reports that the inventory files it under citation but outside the CITATION family's member list.
        why: If family means the member list the wording overstates; if it means the formula's own field it is exact. No seam rests on it: 3:19 opens W2-006 after the catena's end, a listed closure.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L4
  12. low-confidence register: left open
        why_low_confidence: Against the seam, 3:19 refers back to the quotations as the law's speech, so the conclusion depends on the catena (INFERRED). The far edge of the catena is contested: one reading closes it at 3:18 and holds 3:19-20 apart, another reads 3:19-20 as the frame that completes it (INFERRED); the row states both extents (INFERRED). Recorded alternative: Merging 3:19-20 into the catena row, one row for the parent: the backward reference of 3:19 to the law's speech supports it (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L598
  13. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: Rejected because the voice, person and connective change at 3:19 and 3:19-20 state the general conclusion (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L598
  14. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.3.9-Rom.3.18 and Rom.3.21-Rom.3.26, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 2 questions on record name it, the widest of them classed one book. The review record names it together with 7 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L598
  language mention (greek_witnesses_differ, device_notes): ...The span holds no RP/SBLGNT difference verse and no SBLGNT sign site (EXTRACTED). The far edge of the catena is contested: one reading closes it...
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

