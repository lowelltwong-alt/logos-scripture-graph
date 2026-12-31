# KR2: records, file 3 of 9

## W2-003, Romans 3:1-3:4

Ids: public M8-Rom-012, part W2-003; this index keys it as W2-003 (from Rom/close/row_id_crosswalk.v1.json).
W2-003  Rom.3.1-Rom.3.4  confidence: medium  (full process, this checkout)
  hardness: 54 in Rom (score 5.088)
  signals: confidence 0.071, boundary_contested 1.0, objections 0.845, escalated 0.738, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 2:29/3:1, near side: 2:29 closes the circumcision argument on its antithesis of human and divine praise (INFERRED). 3:1 opens plan parent P06, so 2:29/3:1 is the plan's seam (EXTRACTED). No listed closure stands in 2:29: the addressee change lies inside the unit before, where the second-person singular of 2:17-27 gives way to the third person at 2:28, and the question of 3:1 about the Jew and circumcision continues in the third person (INFERRED). Far side: the DIATRIBE_QUESTION Τί οὖν τὸ περισσὸν τοῦ Ἰουδαίου (rp:Rom.3.1) opens the objection that 2:28-29 provoke (EXTRACTED). Interior: 3:2 answers in Paul's voice, Πολὺ κατὰ πάντα τρόπον (rp:Rom.3.2) (INFERRED). 3:3 asks again, Τί γὰρ εἰ ἠπίστησάν τινες (rp:Rom.3.3), a question form the sweep found outside the family (EXTRACTED). Its answer is the me genoito at 3:4 (EXTRACTED). Close 3:4/3:5, near side: 3:4 answers with Μὴ γένοιτο (rp:Rom.3.4) and carries the formula καθὼς γέγραπται (rp:Rom.3.4) (EXTRACTED). The quotation it introduces runs to the end of the verse, so the citation ends with the verse (INFERRED). Far side: 3:5 opens a new conditional and asks τί ἐροῦμεν (rp:Rom.3.5), a DIATRIBE_QUESTION (EXTRACTED). The question of 3:3 stays with its answer (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): One row for the whole parent, reading its chain of questions as one exchange on God's faithfulness (INFERRED). Rejected because 3:4 completes a question and answer and closes on a citation, while 3:5 opens a second objection, on God's justice, with its own DIATRIBE_QUESTION (EXTRACTED). The rival stays live: the dikai- stem of the 3:4 quotation returns in 3:5, δικαιωθῇς (rp:Rom.3.4) and δικαιοσύνην (rp:Rom.3.5), a word link across the seam (INFERRED). A row ending at 3:3 is excluded because it would cut the question of 3:3 from its answer (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 15)

  THE RULING IN ITS OWN WORDS (step 15, disputes record; the longest reason given): A questioner asks in 3:1 what advantage the Jew has, and 3:4 answers that God stays true. The plan for the book starts a new section at 3:1. The writer had added a second reason: that Paul stops speaking to "you" just before it. Both reviewers counted, and the "you" stops earlier: 2:27 still says "judge you", and 2:28 already says "he". The judge agreed, took that reason out, and said openly that the start rests on the plan and on the new question. The end was also close: in Greek, "righteousness" in 3:5 has the same root as a verb in the quotation of 3:4. The writer still stopped at 3:4, because question and answer are complete there and 3:5 raises a second objection. No one asked to move either end.  Other rulings: steps 9, 10, 11, 12, 13, 14

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.3.1-Rom.3.4
        confidence: medium
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L13
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Front 2:29/3:1: the near side is the antithesis at 2:29, but the 'addressee change' the row names as its C1 closure falls at 2:27/2:28, inside the row before, not at this seam (check.py pronoun sweep; finding L1-W2-002). Back 3:4/3:5: me genoito and citation at 3:4 on the near side, DIATRIBE_QUESTION (ti_eroumen_bare lists Rom.3.5) on the far side; the dikai- word link across the seam is weighed as the live rival."}, {"step": "2 devices", "result": "ti_oun_any at 3:1, ti_gar at 3:3 (a diatribe_question formula key in the inventory, listed by the strategy's sweep as a question form outside the family), me_genoito and kathos_gegraptai at 3:4: all present in rom_device_inventory.json."}, {"step": "3 voice extent", "result": "Objector's questions at 3:1 and 3:3 and Paul's answers at 3:2 and 3:4 are stated as one reading and nothing further decided; consistent with §8 rule 4."}, {"step": "4 citations and catenae", "result": "The 3:4 citation stays in the row of the me genoito answer it supports; it is not a C4 catena. Its end is tiered EXTRACTED though the inventory records no extent (finding L1-W2-004)."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P06 (3:1-3:8). diatribe_exchange is on the §6 list. 4 verses; the §6 over-split risk for 3:1-8 is respected: two questions with their answers, not one row per question. medium, front seam A: C10 not engaged."}, {"step": "6 disputed passages
~ and reception", "result": "No zone verse; no listed divided reading in 3:1-3:4."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Greek strings verified, including the 3:3 punctuation contrast (RP and SBLGNT text checked in check.py). Sign verses 3:2 and 3:4 listed; difference 3:4 disclosed. The rp:Rom.3.1 onset ref tags its addressee-change clause EXTRACTED (finding L1-W2-003)."}]
        -> sp_durable/Rom/review/landed/lens_L1_W2.json /rows_checked/2
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "20 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)"}, {"step": "2 Witness differences", "result": "pmarks: sign verses in 3:1-3:4 are 3:2 and 3:4, equal to the row's list; the one difference verse, 3:4, is disclosed (the verb form in the quotation, and the sign before the formula). The words the close rests on at 3:4, the me genoito and the formula, stand in SBLGNT on the skeleton. 3:3 is not in rp_sbl_differences, as the row says, and the punctuation difference it reports there is in the bytes (SBLGNT sets a question mark after the second word)."}, {"step": "3 Numbering and zones", "result": "span Rom.3.1-Rom.3.4 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)"}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 2:29/3:1: as under W2-002; the row's claim that the unit before closed with an addressee change is mislocated: finding L2-W2-003. Close 3:4/3:5: 3:4 holds the answer and the quotation to its end; 3:5 opens 'Εἰ δὲ ἡ ἀδικία ἡμῶν' with de (rom_parsing.v1.jsonl lines 1068, 8269) in the first person plural. The stem link the row records across this seam joins two lemmas (rom_lemma.v1.jsonl lines 1056, 1073: keys G1344 at 3:4 and G1343 at 3:5). The Greek bears the seam
~ weakly: a continuative connective and a word link against, a change of person and a new conditional for; the row grades medium and keeps the merge as its rival."}, {"step": "5 Marks", "result": "pmarks: no RP pilcrow at 3:1 or 3:5; WEB paragraph starts at 3:1 and 3:5; sign site at 3:2 in the refs. All match; the row says the seam stands without the WEB starts."}, {"step": "6 The lexical layer", "result": "The only 2nd-singular forms in 3:1-3:8 are the four inside the quotation at 3:4 (rom_parsing lines 1056, 1060, 1062, 1066). The SBLGNT lemma row for the verb of saying at 3:5 carries contested_keys (rom_lemma line 8277) and is used here for no meaning."}, {"step": "7 Tiers on Greek claims", "result": "ti_gar at 3:3 is a formula of the inventory outside the DIATRIBE_QUESTION members, and 3:3 is in the strategy's sweep list (section 2), so 'outside the family (EXTRACTED)' holds. The citation-extent claim is tiered above its evidence: finding L2-W2-004."}]
        -> sp_durable/Rom/review/landed/lens_L2_W2.json /rows_checked/2
   4. L1, claude-opus-5-5: OBJECTED [L1-W2-002]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "The unit before 3:1 has closed with an addressee change: the second-person singular of 2:17-27 gives way to a third-person question about the Jew and circumcision (INFERRED).", "new": "The unit before 3:1 has closed with an addressee change inside it: the second-person singular of 2:17-27 gives way at 2:28 to a third-person definition of the Jew, and the third-person question of 3:1 continues that person, so the change falls at 2:27/2:28 and not at this seam (INFERRED)."}
        evidence: ["check.py skeleton sweep of second-person singular pronouns (su, sou, soi, se) over rp:Rom.2.17-Rom.3.8: hits at 2:17, 2:25 and 2:27; none at 2:28, 2:29, 3:1, 3:2 or 3:3; the next hits are at 3:4, inside the quotation", "W2-002 strongest_rejected_alternative itself places the change at 2:27/2:28: 'the address gives way to a third-person definition'", "strategy §10 C1: a row opening on a cal_no_onset verse (3:1 is one) must name a closure of the row before it; the addressee change named here falls two verses inside that row, not at 2:29/3:1"]
        -> sp_durable/Rom/review/landed/lens_L1_W2.json /findings/1
   5. L1, claude-opus-5-5: OBJECTED [L1-W2-003]
        kind: CONCERN
        tier: tier
        field: boundary_evidence_refs
        exact_correction: {"field": "boundary_evidence_refs", "old": ["rp:Rom.2.29 [WARRANT-onset:far] antithetic close οὗ ὁ ἔπαινος οὐκ ἐξ ἀνθρώπων, ἀλλ’ ἐκ τοῦ θεοῦ (INFERRED)", "rp:Rom.3.1 [WARRANT-onset:near] DIATRIBE_QUESTION Τί οὖν τὸ περισσὸν τοῦ Ἰουδαίου, after an addressee change (EXTRACTED)", "rp:Rom.3.2 [ANCHOR] answer Πολὺ κατὰ πάντα τρόπον (INFERRED)", "rp:Rom.3.3 [ANCHOR] question form Τί γὰρ εἰ ἠπίστησάν τινες from the sweep list (EXTRACTED)", "rp:Rom.3.4 [WARRANT-close:near] ME_GENOITO answer and CITATION formula καθὼς γέγραπται (EXTRACTED)", "sbl:Rom.3.4 [DISCLOSURE-device] SBLGNT reads ⸀νικήσεις in the quotation (EXTRACTED)", "rp:Rom.3.5 [WARRANT-close:far] DIATRIBE_QUESTION τί ἐροῦμεν (EXTRACTED)", "rp:Rom.3.5-Rom.3.8 [WARRANT-rival:merge] 3.4/3.5 one exchange through the verdict clause (INFERRED)", "sbl:Rom.3.2 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)"], "new": ["rp:Rom.2.29 [WARRANT-onset:far] antithetic close οὗ ὁ ἔπαινος οὐκ ἐξ ἀνθρώπων, ἀλλ’ ἐκ τοῦ θεοῦ (INFERRED)", "rp:Rom.3.1 [WARRANT-onset:near] DIATRIBE_QUESTION Τί οὖν τὸ περισσὸν τοῦ Ἰουδαίου (EXTRACTED)", "rp:Rom.3.2 [ANCHOR] answer Πολὺ κατὰ πάντα τρόπον (INFERRED)", "rp:Rom.3.3 [ANCHOR] question form Τί γὰρ εἰ ἠπίστησάν τινες from the sweep list (EXTRACTED)", "rp:Rom.3.4 [WARRANT-close:near] ME_GENOITO answer and CITATION formula καθὼς γέγραπται (EXTRACTED)", "sbl:Rom.3.4 [DISCLOSURE-device] SBLGNT reads ⸀νικήσεις in the quotation (EXTRACTED)", "rp:Rom.3.5
~ [WARRANT-close:far] DIATRIBE_QUESTION τί ἐροῦμεν (EXTRACTED)", "rp:Rom.3.5-Rom.3.8 [WARRANT-rival:merge] 3.4/3.5 one exchange through the verdict clause (INFERRED)", "sbl:Rom.3.2 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)"]}
        evidence: ["W2-003 boundary_evidence_refs entry rp:Rom.3.1 [WARRANT-onset:near] tags 'after an addressee change' EXTRACTED; the rationale tags the same claim INFERRED, and no inventory or mark file records an addressee change", "check.py pronoun sweep: the change of person falls at 2:27/2:28, not at 2:29/3:1"]
        -> sp_durable/Rom/review/landed/lens_L1_W2.json /findings/2
   6. L1, claude-opus-5-5: OBJECTED [L1-W2-004]
        kind: DEFECT
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "and ends on a quotation introduced by καθὼς γέγραπται (rp:Rom.3.4), so the citation ends with the verse (EXTRACTED).", "new": "and carries the formula καθὼς γέγραπται (rp:Rom.3.4) (EXTRACTED). The quotation it introduces runs to the end of the verse, so the citation ends with the verse (INFERRED)."}
        evidence: ["rom_device_inventory.json formulae.kathos_gegraptai verses_rp holds Rom.3.4 and formulae.me_genoito verses_rp holds Rom.3.4: the hits are EXTRACTED", "Rom_rp.txt rp:Rom.3.4: the formula stands mid-verse and the quotation follows it; the inventory records no quotation extent, and strategy §8 rule 4 makes a quotation's end a reading (where the argument's own voice resumes)", "strategy §8 rule 8: a device claim is EXTRACTED from rom_device_inventory.json; the extent claim is not in that file"]
        -> sp_durable/Rom/review/landed/lens_L1_W2.json /findings/3
   7. L2, claude-fable-5-2: OBJECTED [L2-W2-003]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "The unit before 3:1 has closed with an addressee change: the second-person singular of 2:17-27 gives way to a third-person question about the Jew and circumcision (INFERRED).", "new": "The unit before 3:1 has closed on that antithesis; the addressee change lies inside it, where the second-person singular of 2:17-27 gives way to the third person at 2:28, and the question of 3:1 about the Jew and circumcision continues in the third person (INFERRED)."}
        evidence: ["The last second-person-singular form before 3:1 is 'σὲ' at Rom_rp.txt Rom.2.27 (rom_parsing.v1.jsonl lines 955, 8156, REPORTED code P-2AS; SBLGNT twin line 8156 agrees in case and number).", "s5.py section D, census of RP parse codes: 2nd-singular forms stand in 2:17, 2:18, 2:19, 2:21, 2:22, 2:23, 2:25 and 2:27, and in none of 2:28, 2:29, 3:1, 3:2 or 3:3. The person changes at 2:27/2:28, inside row W2-002, and 2:28-29 and 3:1 are alike in the third person.", "At the seam 2:29/3:1 itself no addressee changes, so the closure kind that convention C1 asks the 3:1 onset to name (3:1 is in cal_no_onset.verses_web) is not located at this seam. What closes 2:29 in the Greek is the antithesis and the sentence end, which the row also names. The refs entry for rp:Rom.3.1 repeats 'after an addressee change' under the tier EXTRACTED."]
        -> sp_durable/Rom/review/landed/lens_L2_W2.json /findings/2
   8. L2, claude-fable-5-2: OBJECTED [L2-W2-004]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": ", so the citation ends with the verse (EXTRACTED)", "new": " (EXTRACTED); that the quotation runs to the end of the verse is read from the first person plural that resumes at 3:5 (INFERRED)"}
        evidence: ["Rom_rp.txt Rom.3.4 holds the formula 'καθὼς γέγραπται' at words 11-12 and the quoted words after it to the end of the verse; rom_device_inventory.json lists kathos_gegraptai and me_genoito at Rom.3.4 in both witnesses (s3.py dev), which is what EXTRACTED covers.", "No staged file marks where the quotation ends. That it ends with the verse is read from the Greek: the quotation is in the second person singular (rom_parsing.v1.jsonl lines 1056, 1060, 1062, 1066, REPORTED) and 3:5 resumes in the first person plural, 'Εἰ δὲ ἡ ἀδικία ἡμῶν' (rom_parsing.v1.jsonl lines 1071, 1076, REPORTED codes P-1GP and V-FAI-1P).", "The extent claim is an inference set under EXTRACTED (strategy section 8 rule 8). The neighbouring part's row W3-001 tiers the same kind of claim '[for the formula; extent (INFERRED)]'."]
        -> sp_durable/Rom/review/landed/lens_L2_W2.json /findings/3
   9. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W2.json
        why: PB accepts part W2 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/11
  10. part_boss, claude-fable-5-2: ruled [L1-W2-002]
        disposition: correction
        reason: Class C1 (C1-R1): 3:1 opens plan parent P06, and W2-003 claims a listed closure, an addressee change, that does not stand at 2:29/3:1. Measured (s05 exact): RP second-person singular pronoun forms in 2:17-3:4 stand at 2:17, 2:25 and 2:27 and next at 3:4 inside the quotation; none at 2:28, 2:29 or 3:1-3:3, so the change of person falls at 2:27/2:28. The claim is replaced by the C1-R1 statement; no span changes.
        ref: 2
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W2.json /rulings/1
  11. part_boss, claude-fable-5-2: ruled [L1-W2-003]
        disposition: correction
        reason: Class T (T-c, T-mix): the 3:1 evidence ref tiers 'after an addressee change' EXTRACTED. The addressee change is a reading and is placed where the bytes put it, at 2:27/2:28. The words are kept rather than deleted as the lens proposed, so the entry still says what the question follows, and the entry takes its lowest tier (INFERRED), with one tier word as the refs grammar allows.
        ref: 3
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W2.json /rulings/2
  12. part_boss, claude-fable-5-2: ruled [L1-W2-004]
        disposition: correction
        reason: Class T (T-b): the formula's presence at 3:4 is EXTRACTED; that the citation ends with the verse is INFERRED. The lens's split is installed (old string occurs once).
        ref: 4
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W2.json /rulings/3
  13. part_boss, claude-fable-5-2: ruled [L2-W2-003]
        disposition: correction
        reason: Same defect as L1-W2-002 and the same pronoun measurement; correction 2 says what both lenses ask, in the C1-R1 form.
        ref: 2
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W2.json /rulings/15
  14. part_boss, claude-fable-5-2: ruled [L2-W2-004]
        disposition: correction
        reason: Same sentence as L1-W2-004; correction 4 installs the split. The lens's ground for the extent (the person that resumes at 3:5) is a reading and is not added to the row.
        ref: 4
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W2.json /rulings/16
  15. disputes record: stated its reason
        listed_because: ["a review record on it uses a word for moving or splitting; read in full, no one asked to move the boundary"]
        escalation: The ruling on questions that many passages share sent up one point about the start: whether the plan's grade for the break before 3:1 may stand. Neither reviewer asked to move it.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "3:1-3:4 stays as the writer drew it.", "reason": "The change of address falls at 2:27/2:28 and not before 3:1, so that reason was replaced by a plain statement that the break before 3:1 is the plan's.", "evidence": "Rom/review/landed/ruling_PB_W2.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 3:1-3:4 before and after.
        still_open: Whether the plan's grade for the break before 3:1 may stand, since nothing on the list of closing signs stands in 2:29 (routed item ROM-FE-TB-01). Whether some notes in this stretch give a reading as if it were a recorded fact waits for the end review.
        would_change_it: UNAVAILABLE
        story: A questioner asks in 3:1 what advantage the Jew has, and 3:4 answers that God stays true. The plan for the book starts a new section at 3:1. The writer had added a second reason: that Paul stops speaking to "you" just before it. Both reviewers counted, and the "you" stops earlier: 2:27 still says "judge you", and 2:28 already says "he". The judge agreed, took that reason out, and said openly that the start rests on the plan and on the new question. The end was also close: in Greek, "righteousness" in 3:5 has the same root as a verb in the quotation of 3:4. The writer still stopped at 3:4, because question and answer are complete there and 3:5 raises a second objection. No one asked to move either end.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/5
  16. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: W2-001 ('so the citation ends with 2:24'), W2-002 ('the citation ends with the postpositive formula'), W2-003 ('Its answer is the me genoito at 3:4'), W2-004 ('with a counter-question on God judging the world'), W2-008 ('so the question ends with its answer inside the row'), each under (EXTRACTED); T-b tiers an end, a closure or an answer INFERRED.
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L7
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L7
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L7
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L7
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L7
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W2-04]
        ruling: Rom/review/landed/ruling_PB_W2.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: The list is from reading, not from a sweep, and the class ruling makes its own check advisory; one tier sweep for the book is safer than piecemeal corrections (OW-40).
        status: open
        (this record speaks of 5 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L7
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

