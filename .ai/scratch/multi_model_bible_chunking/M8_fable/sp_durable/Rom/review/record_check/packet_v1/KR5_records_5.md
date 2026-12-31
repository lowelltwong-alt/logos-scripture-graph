# KR5: records, file 5 of 7

## W5-009, Romans 9:19-9:29 (its view goes on)

        exact_correction: {"field": "boundary_rationale", "old": "(a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED), and 9:25-9:29 is held whole", "new": "(a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED); against the seam, the formula opens on the comparative RP \"Ὡς καὶ\" (rp:Rom.9.25) (EXTRACTED), which ties the quoted calling to the calling of 9:24 (INFERRED), and 9:25-9:29 is held whole"}
        evidence: ["Rom_rp.txt Rom.9.25 opens \"Ὡς καὶ\" (rp:Rom.9.25), a comparative that hangs the quoted calling on the calling of Rom.9.24 \"οὓς καὶ ἐκάλεσεν\" (rp:Rom.9.24)", "W5-010 boundary_rationale names the 9:25 formula only as an onset; W5-009 weighs the calling stem and the proof relation but neither row weighs the comparative connective itself, which W5-001/W5-002 do weigh for the parallel comparative at 8:26"]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/12
   8. L2, claude-fable-5-2: OBJECTED [L2-W5-004]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "(a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED), and 9:25-9:29 is held whole", "new": "(a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED); its opening comparative particle ties the citation back to 9:24 and counts against the seam (INFERRED); 9:25-9:29 is held whole"}
        evidence: ["Rom_rp.txt Rom.9.25 opens \"Ὡς καὶ\" (rp:Rom.9.25); Rom_sbl.txt Rom.9.25 opens \"ὡς καὶ\" (sbl:Rom.9.25) in lower case, after Rom.9.24 ends on \"ἐθνῶν;—\" (sbl:Rom.9.24) (a question mark and a dash) where RP ends on \"ἐθνῶν;\" (rp:Rom.9.24). 9:24 and 9:25 are not in pmarks_Rom.json rp_sbl_differences and their skeletons are equal (work/s5_build.py), so the two editions differ here in punctuation and capitalisation only.", "rom_lemma.v1.jsonl lines 4156 (RP) and 11329 (SBLGNT): the first word of 9:25 carries lexeme key G5613 in both. rom_parsing.v1.jsonl line 4156 labels it ADV (RP side, REPORTED) and line 11329 labels it 'C- --------' (SBLGNT side, REPORTED): the two schemes label the part of speech differently, and neither is given here as the parse. On either label it is a particle of comparison that attaches the citation to the statement of 9:24.", "The row's onset evidence for 9:25 names the citation formula and the strategy's catena rule; neither W5-010 nor W5-009 names the opening particle as a link back across 9:24/9:25. The lens asks for the Greek signal at the onset and whether it bears the seam: here it tells against it.", "Both rows already hold medium_low and record the rival (one row 9:19-9:29) for the end review, and strategy section 7 names 9:25 as a row candidate, so the row may stand."]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/3
   9. L2, claude-fable-5-2: OBJECTED [L2-W5-006]
        kind: DEFECT
        tier: tier
        field: boundary_evidence_refs
        exact_correction: {"field": "boundary_evidence_refs", "old": ["rp:Rom.9.18 (near side: INFERENTIAL ara_oun conclusion) (EXTRACTED)", "rp:Rom.9.19 (far side: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change, RP pilcrow informs only) (EXTRACTED)", "sbl:Rom.9.19 (SBLGNT order and extra particle, DIATRIBE_QUESTION in SBLGNT only) (EXTRACTED)", "rp:Rom.9.20 (APOSTROPHE o_anthrope, row-internal) (EXTRACTED)", "rp:Rom.9.24 (close: the unfinished conditional ends on a question) (EXTRACTED)", "rp:Rom.9.25 (verse after the row: catena formula, a sweep citation form) (EXTRACTED)"], "new": ["rp:Rom.9.18 (near side: INFERENTIAL ara_oun conclusion) (EXTRACTED)", "rp:Rom.9.19 (far side: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change, RP pilcrow informs only) (EXTRACTED)", "sbl:Rom.9.19 (SBLGNT order and extra particle, DIATRIBE_QUESTION in SBLGNT only) (EXTRACTED)", "rp:Rom.9.20 (APOSTROPHE o_anthrope, row-internal) (EXTRACTED)", "rp:Rom.9.24 (close: the unfinished conditional ends on a question) (INFERRED)", "rp:Rom.9.25 (verse after the row: catena formula, a sweep citation form) (EXTRACTED)"]}
        evidence: ["W5-009 boundary_evidence_refs [4] reads 'rp:Rom.9.24 (close: the unfinished conditional ends on a question) (EXTRACTED)'. W5-010 boundary_evidence_refs [0] makes the same claim on the same verse in the same words and tiers it INFERRED, and W5-009's own boundary_rationale tiers the unfinished conditional of 9:22-9:24 INFERRED.", "Strategy section 8 rule 8: a grammatical label is INFERRED. No pinned lexical line states that the conditional lacks its apodosis; rom_parsing.v1.jsonl gives word parses only (9:24's verb: line 4146 RP, line 11319 SBLGNT, aorist third singular, REPORTED).", "What the witness bytes do give at EXTRACTED is the punctuation alone: Rom_rp.txt Rom.9.24 ends \"ἐθνῶν;\" (rp:Rom.9.24) and Rom_sbl.txt Rom.9.24 ends \"ἐθνῶν;—\" (sbl:Rom.9.24). The syntactic reading is the writer's."]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/5
  10. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.9.29
        differs_in: ["gender", "number"]
        rp: {"word": "Σόδομα", "code": "N-NSF", "parse": "gender: Feminine, number: Singular", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "Σόδομα", "code": "N- ----NPN-", "parse": "gender: neuter, number: plural", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the break after 9:29 rests on the end of the quotation; how the name Sodom is declined plays no part
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/12
  11. boss: ruled
        verdict: NOT_RULED
        ruling: Rom/review/landed/ruling_PB_W5.json
        why: Lowell decided on 2026-12-22 that Rom.9.19-Rom.9.29 is one passage. The boss accepted the two earlier rows, not this one.
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/47
  12. part_boss, claude-fable-5-2: ruled [L1-W5-013]
        disposition: correction
        reason: Both-sides test of the onset 9:25. Measured (s05 tok, ends): 9:25 opens on a comparative particle in both witnesses, RP after a question mark at the end of 9:24 and SBLGNT in lower case. Class C1-R6 would refuse a row that opens on a dependent head unless a section 7 disposition names the seam; both lenses report that the disposition for 9:6-29 names 9:25 as a row candidate, so the row stands and the link is recorded against the seam. One replacement serves this finding and L2-W5-004; the L2 wording is taken because it adds no quotation.
        ref: 17
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/12
  13. part_boss, claude-fable-5-2: ruled [L2-W5-004]
        disposition: correction
        reason: Confirmed as L1-W5-013; this lens's wording is installed.
        ref: 17
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/17
  14. part_boss, claude-fable-5-2: ruled [L2-W5-006]
        disposition: correction
        reason: Class T (T-c): that the conditional is unfinished is a syntactic reading; W5-010 tiers the same words INFERRED and so does W5-009's own rationale. The entry takes (INFERRED).
        ref: 16
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/19
  15. disputes record: stated its reason
        listed_because: ["Rom.9.19-Rom.9.29: confidence medium_low", "Rom.9.19-Rom.9.29: the boundary moved", "Lowell decided it"]
        escalation: The writer marked it for the final review (ROM-FE-LATE-17), and the first judge of the part ruled only on a condition. On a second look the second judge of the part and the judge of the whole book were asked. The orchestrating session put it to Lowell, because a break may change only on Lowell's word. Lowell's answer of 2026-12-22 was 'Yes to all four (Recommended)', and the first of the four was the two passage decisions.
        ruling: {"by": "Lowell", "decision": "Romans 9:19-29 is one passage; the break between 9:24 and 9:25 is taken out.", "reason": "9:25 opens on a clause of comparison (\"as he says also in Hosea\") that hangs on 9:24, and 9:24 is itself part of a conditional sentence that never gets its main clause. The verb \"call\" runs through 9:24, 9:25 and 9:26, and the quotations prove the claim that 9:24 makes. A break there parts a proof from its claim in the middle of a sentence. This is the judges' reason, which was before Lowell; Lowell gave the choice and no reason of Lowell's own.", "evidence": "Rom/decision_trail/owner_decisions.v1.json; Rom/owner_inputs/owner_words_2026-12-22.md"}
        outcome: The boundary moved. Romans 9:19-29 is one passage; the break between 9:24 and 9:25 is taken out. What it settles: The first judge of the part kept the writer's break because the plan names 9:25 as a possible start. Both reviewers had pointed to the "as" at 9:25 as telling against it. The second judge of the part and the whole-book judge would both take the break out, but differed on what to put in its place. How sure: The judges were leaning, not certain. The whole-book judge said that the book's rules permit the break that was taken out. Grade medium_low with the flag.
        before_after: Before: 9:19-9:24 and 9:25-9:29. After: 9:19-9:29.
        still_open: Whether the grade medium_low and the type diatribe_exchange are right: no judge named them, and the orchestrating session chose them. The new wording of this passage passed a script check, but it is not yet checked by a second reader.
        would_change_it: Reading 9:22-24 as a finished sentence, or a rule of the book that a run of quotations always opens a passage of its own.
        story: "You will say then to me": in 9:19 an objector speaks, and Paul answers with the potter and the clay. Until 2026-12-22 the passage ended at 9:24, and the quotations after it stood alone as 9:25-29. The trouble is that 9:25 opens with a comparison, "As he says also in Hosea", which hangs on 9:24, and that the word "called" runs on from 9:24 into the first quotation. So the break parted what Paul says about the people God called from the Scripture that proves it. Against that, the plan of the book names 9:25 as a place where a passage may begin, and on that ground the first judge of this part kept the break. A second judge of this part and the judge of the whole book would both take it out, though the second judge leaned to 9:19-21 and 9:22-29 and called one passage nearly as good. Lowell chose one passage on 2026-12-22 and gave no reason beyond the judges' own.
        story_by: orchestrating session, claude-opus-5-6
        story_date: 2026-12-22
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/26
  16. disputes record: stated its reason
        listed_because: ["Rom.9.19-Rom.9.24: confidence medium_low", "a question about it was sent to the end review"]
        escalation: The writer marked 9:19-29 for the final review, and the first reviewer left the same question to a ruling. The judge of this part named the condition on which the break stands, and left open whether the turn to the objector inside 9:19 counts as a close of the passage before.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "9:19-9:24 stays as the writer drew it.", "reason": "The break at 9:24/9:25 stands if the plan names 9:25 as a possible start; if it did not, 9:19-29 would have to be joined. The plan's section 7 does name it.", "evidence": "Rom/review/landed/ruling_PB_W5.json; Rom/book_strategy_Rom.md"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 9:19-9:24 before and after.
        still_open: Whether 9:19-29 should be one passage: the writer sent the question on, it is on the final-review list (ROM-FE-LATE-17), and nobody has ruled. Also whether a change of speaker that begins in 9:19 itself can count as the close of the passage before; the plan lets a passage open on a question only where the verses before have come to a close. That second point decides no boundary: the judge wrote that the passage meets the rule either way. Added on 2026-12-22: Lowell has now decided it. Romans 9:19-29 is one passage; the break between 9:24 and 9:25 is taken out.
        would_change_it: UNAVAILABLE
        story: "You will say then to me": in 9:19 an objector speaks, and Paul answers with the potter and the clay. The hard question is the end. 9:22-24 is a sentence that Paul never finishes, and the chain of quotations that begins at 9:25 proves what 9:24 has just said; the word "called" runs through 9:24, 9:25 and 9:26. So the writer weighed 9:19-29 as one passage and called it the chief doubt. Both reviewers added that 9:25 opens with "as" and so hangs on 9:24. It was divided at 9:25 because there Scripture begins to speak instead of Paul, and because the plan names 9:25 as a place where a passage may begin. The judge kept it on the condition that the plan really names 9:25, and took the reviewers' word that it does. It does; this was looked up on 2026-12-14.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/27
  17. disputes record: stated its reason
        listed_because: ["Rom.10.1-Rom.10.4: confidence medium_low", "Rom.9.25-Rom.9.29: confidence medium_low", "Rom.9.30-Rom.9.33: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The misreport went to the boss as an error in what the plan says. The whole-book question also compared the two accounts of 9:29/9:30, written by different writers.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades.", "reason": "The boss (claude-fable-5-2) ruled: the plan ‘records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge’. The whole-book ruling found no conflict at 9:29/9:30: ‘both rows end the catena at 9:29 on its formula and open 9:30 on the question formula’. (A catena is a chain of quotations.) Why 9:30 is preferred to 10:1 is the plan's own answer: an address ‘alone opens no parent under the device-onset rule’.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W6.json; Rom/strategy_plan_Rom.json"}
        outcome: The boundary did not move. The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades. One account now gives the rival as the plan states it, a main break at 9:33/10:1, and keeps the writer's own alternative as the writer's own.
        before_after: (part of the text of step 17, word for word)
        still_open: “Is 9:33/10:1 a parent seam (vocative with a prayer)?” is in the plan's list for the final review. The label of 10:1-4 is routed item ROM-FE-PB-W6-01. Comparing the turn at 10:1 with the address at 11:25, where the plan does open a section, would test the rule. Added on 2026-12-22: Lowell has now decided it. Romans 9:19-29 is one passage; the break between 9:24 and 9:25 is taken out.
        would_change_it: UNAVAILABLE
        story: The plan opens a main section at 9:30, "what shall we say then?", and runs it to 10:21. It admits a rival of similar strength: the section could open at 10:1, where Paul turns to his "brothers" and prays for Israel. The writer followed the plan and made 10:1 only the start of a smaller passage. But the writer described the rival wrongly, as if the plan had thought of running the passage on from 9:30 to 10:4. One reviewer caught this: the true rival makes the break at 10:1 stronger, while the writer's version removes it. The boss agreed and gave the exact new words. No boundary moved, and which of the two verses truly opens the section is left for the final review.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/28
  18. measured from the saved versions: BOUNDARY MOVED
        boundary_change: merged
        before: ["Rom.9.19-Rom.9.24", "Rom.9.25-Rom.9.29"]
        after: ["Rom.9.19-Rom.9.29"]
        from_version: sp_durable/Rom/writer/draft_rows_combined.jsonl
        to_version: sp_durable/Rom/rows_v1_final.jsonl
        decided in step(s): 10, 11, 12, 13, 14, 15, 16, 17 (none of them names a boundary move in so many words)
        (tied to this unit by: span overlap between two saved versions)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L51
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: W5-009 names as its C1 closure an addressee change that begins in its own first verse, 9:19, as W6-011 does at 11:25 (already listed from the PBB_B amendment report): whether such a change is the closure of the row before under C1-R2.
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L57
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: W5-009.device_notes presupposes scriptural wording behind the potter image, and W6-004.boundary_rationale calls 10:13 an unformulated promise; W1-008 and W7-006 show the form that states the question openly.
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L61
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L57
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 20)
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L61
  23. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L57
  24. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 20)
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L61
  25. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L57
  26. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 20)
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L61
  27. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L57
  28. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 20)
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L61
  29. routed to the end-of-campaign review: left open [ROM-FE-LATE-26]
        tier: EXTRACTED (the judges' words)
        what: One rule question: when the change of addressee begins in the opening verse of a passage (2:17, 9:19, 11:25), may it count as the close of the passage before? W5-009 is unchanged until the rule is set.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L146
  30. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-03]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L57
  31. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-BB-07]
        ruling: Rom/review/landed/ruling_BB_BOOK.json
        tier: TRANSCRIBED
        what: (the same text as step 20)
        why: Tier and wording: the implied source is shown by no staged file.
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L61
  32. routed to the end-of-campaign review: left open [ROM-FE-LATE-26]
        tier: EXTRACTED (the judges' words)
        what: (the same text as step 29)
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L146
  33. low-confidence register: left open
        why_low_confidence: Against the close: the calling stem runs 9:24, 9:25 and 9:26 across it (MEASURED) and the catena proves the claim of 9:24 (INFERRED), so the close is held at medium_low (INFERRED). Recorded alternative: A seam at 9:21/9:22 at the conditional is rejected because the vessel stem binds 9:21 to 9:22-9:23 (MEASURED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L617
  34. low-confidence register: left open
        why_low_confidence: Onset 9:25, near side: the 9:22-9:24 conditional ends on its question at 9:24 (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L618
  35. specialist-review queue: left open
        why_frontier_review_needed: Composed from measured facts: Rom.9.19-Rom.9.24 is recorded at medium_low confidence, 5 questions on record and still open name it, and the two blind lanes differ on whether it holds a defect.
        concern_type: contested_between_lanes
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L617
  36. specialist-review queue: left open
        why_frontier_review_needed: Boundary reasoning on record: its opening comparative particle ties the citation back to 9:24 and counts against the seam (INFERRED);
        concern_type: seam_evidence_on_one_face_or_none
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L618
  37. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.9.14-Rom.9.18 and Rom.9.25-Rom.9.29, so moving either boundary moves two units. It sits inside a frame shared with 3 other units of this book. 5 questions on record name it, the widest of them classed one book. The review record names it together with 12 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L617
  38. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.9.19-Rom.9.24 and Rom.9.30-Rom.9.33, so moving either boundary moves two units. It sits inside a frame shared with 3 other units of this book. 2 questions on record name it, the widest of them classed one book. The review record names it together with 13 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L618
  language mention (greek_witnesses_differ, boundary_rationale): ...ρεῖς οὖν μοι" (rp:Rom.9.19) (DIATRIBE_OBJECTOR ereis_oun, RP only, in rom_device_inventory.json) (EXTRACTED). SBLGNT reads "Ἐρεῖς ⸂μοι οὖν⸃· Τί ⸀οὖν ἔτι" (sbl:Rom.9.19) at 9:19, where the inventory finds a DIATRIBE_QUESTION in SBLGN...
  language mention (greek_witnesses_differ, device_notes): ...tor exchange holds SBLGNT signs at 9:19, 9:20, 9:23 (pmarks_Rom.json) (EXTRACTED); 9:23 is a sign site, not a difference verse, SBLGNT printing "⸀καὶ ἵνα" (sbl:Rom.9.23) (EXTRACTED). RP prints "Ἐρεῖς οὖν μοι, Τί ἔτι" (rp:Rom.9.19) at 9:19, SBLGNT "Ἐρεῖς ⸂μοι οὖν⸃· Τί ⸀...
  No separate step found for: author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

