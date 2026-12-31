# KR5: records, file 6 of 7

## W6-001, Romans 9:30-9:33

Ids: public M8-Rom-049, part W6-001; this index keys it as W6-001 (from Rom/close/row_id_crosswalk.v1.json).
W6-001  Rom.9.30-Rom.9.33  confidence: medium_low  (full process, this checkout)
  hardness: 32 in Rom (score 4.4)
  signals: confidence 0.405, boundary_contested 1.0, objections 0.095, escalated 0.095, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Plan seam: 9:30 is the start of plan parent P21, and 9:29/9:30 is the plan's parent seam in strategy §5, a hard row boundary under strategy §8 rule 1 (EXTRACTED). Onset, near side: 9:29 closes the 9:25-29 catena on the citation formula "καθὼς προείρηκεν Ἠσαΐας" (rp:Rom.9.29) (EXTRACTED), and its quoted conditional runs to the verse end, "καὶ ὡς Γόμορρα ἂν ὡμοιώθημεν" (rp:Rom.9.29), so a citation ends before this row (INFERRED). Onset, far side: 9:30 opens with the DIATRIBE_QUESTION formula "Τί οὖν ἐροῦμεν" (rp:Rom.9.30) at the verse head (EXTRACTED), and Paul answers it at once with a statement contrasting the nations and Israel (INFERRED). An RP pilcrow stands at 9:30 and informs only (EXTRACTED). Close, near side: 9:32 asks "Διὰ τί" (rp:Rom.9.32) and answers with the stumbling clause "προσέκοψαν γὰρ τῷ λίθῳ τοῦ προσκόμματος" (rp:Rom.9.32) (INFERRED), which 9:33 grounds with "καθὼς γέγραπται" (rp:Rom.9.33) (EXTRACTED). The row ends where that citation ends, on "οὐ καταισχυνθήσεται" (rp:Rom.9.33) (INFERRED). Close, far side: 10:1 turns to the vocative "Ἀδελφοί" (rp:Rom.10.1) and a first-person wish and prayer, a change of addressee and of voice (INFERRED). The opening seam 9:29/9:30 is graded C in strategy §5, so C10 caps this row at medium (EXTRACTED). It is held at medium_low because 10:2-10:4 keep Israel's failure as their subject through clauses opened by gar (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): The strategy records the rival seam 9:33/10:1 at parent level (EXTRACTED). Under that rival P21 would open at 10:1 and 9:30-9:33 would stay with the preceding parent after the 9:25-9:29 catena (INFERRED); it is not taken here because the plan fixes 9:29/9:30 as the parent seam and a parent seam is a hard row boundary (strategy §8 rule 1) (EXTRACTED). A row-level rival is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (INFERRED). In its favour, 10:2 and 10:3 open with gar and 10:3 returns to the righteousness noun of 9:30-9:31 (INFERRED). From 9:30 to the end of chapter 10 that noun stands in 9:30, 9:31, 10:3, 10:4, 10:5, 10:6 and 10:10, and just before, in RP only, at 9:28 (MEASURED). Rejected because 9:33 completes a citation and 10:1 brings a vocative with a move from argued third person to first-person prayer, which the device-onset rule counts as a row onset after a citation end (INFERRED). A seam at 9:31/9:32 was also weighed and rejected: the question of 9:32 asks the cause of 9:31 and cannot stand apart from it (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 7)

  THE RULING IN ITS OWN WORDS (step 7, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades.", "reason": "The boss (claude-fable-5-2) ruled: the plan ‘records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge’. The whole-book ruling found no conflict at 9:29/9:30: ‘both rows end the catena at 9:29 on its formula and open 9:30 on the question formula’. (A catena is a chain of quotations.) Why 9:30 is preferred to 10:1 is the plan's own answer: an address ‘alone opens no parent under the device-onset rule’.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W6.json; Rom/strategy_plan_Rom.json"}  Other rulings: steps 5, 6

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.9.30-Rom.9.33
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L53
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Near side 9:29 ends the 9:25-9:29 catena (kathos_proeireken at 9:29 in the CITATION pairs); far side 9:30 opens on ti_oun_eroumen (DIATRIBE_QUESTION pairs). 9:30 is on the cal_no_onset list and the row names the citation end, so C1 holds. Close: the 9:33 citation (kathos_gegraptai) ends with the verse; far side 10:1 brings adelphoi_any and a first-person prayer. W5-010 closes on 9:29 from its side, so the 9:29/9:30 edge agrees both ways."}, {"step": "2 devices", "result": "ti_oun_eroumen (9:30), kathos_proeireken (9:29), kathos_gegraptai (9:33) and adelphoi_any (10:1) all stand in rom_device_inventory.json formulae at those verses; the RP pilcrow at 9:30 is in pmarks rp_paragraph_starts. No family verse in 9:30-9:33 goes unweighed."}, {"step": "3 voice extent", "result": "The 9:30 question is answered in the same verse and the 9:32 cause question is answered in-verse, both in Paul's voice; no WEB quotation mark or paragraph is cited (C3 holds)."}, {"step": "4 citations and catenae", "result": "The 9:33 citation stays with the 9:32 cause it grounds; the C4 catena 9:25-9:29 lies wholly in W5-010, so no seam falls inside it."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P21 (9:30-10:21), no parent seam crossed; diatribe_exchange is in the §6 list; 4 verses. P21's opening is graded C, so C10 caps at medium and medium_low sits under it. The strongest_rejected_alternative misstates the
~ strategy's recorded rival (finding L1-W6-001)."}, {"step": "6 disputed passages and reception", "result": "No §8 rule 7 divided reading falls in 9:30-9:33; no 14:24-26 or 16:25 token (C6, C7 hold)."}, {"step": "7 quotations, tiers, unquoted runs", "result": "14 Greek quotations, each byte-exact in Rom_rp.txt or Rom_sbl.txt (s03_facts.py). The sign sites 9:31, 9:32 and 9:33 match pmarks sbl_variant_sites, and the difference verses 9:31-9:33 are disclosed with their SBLGNT readings (C5). The validator found no C8 or C9 problem."}]
        -> sp_durable/Rom/review/landed/lens_L1_W6.json /rows_checked/0
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "14 Greek strings in the row's fields, each tested as an exact substring of the verse line its token cites (s03_main.py against Rom_rp.txt and Rom_sbl.txt): 14 found, 0 failed, 0 without a token. RP verses cited: 9:29, 9:30, 9:31, 9:32, 9:33, 10:1. SBLGNT verses cited: 9:31, 9:32, 9:33."}, {"step": "2 witness differences", "result": "Sign verses in the span: 9:31, 9:32, 9:33, each listed as a bare location in device_notes. Difference verses in the span: 9:31, 9:32, 9:33, each with an sbl: token in the row. The RP quotations at 9:31, 9:32 and 9:33 that do not stand in SBLGNT (for example \"προσέκοψαν γὰρ\" (rp:Rom.9.32) against \"⸀ἔργων· ⸀προσέκοψαν\" (sbl:Rom.9.32)) are each disclosed with the SBLGNT reading in device_notes; the words the seams rest on (the question formula of 9:30, the cause question of 9:32, the citation formula of 9:33) stand in both witnesses by skeleton."}, {"step": "3 numbering and zones", "result": "Span Rom.9.30-Rom.9.33 on the WEB face, 4 verses, 9:30 to 9:33, inside P21 with no parent seam crossed; 9 distinct ref tokens, each a verse its witness prints; no sbl: token at 14:24, 14:25 or 14:26 and nothing names 16:25 (s08_build.py assertions; citation_sweep GREEN in the suite)."}, {"step": "4 the seam in Greek, from both sides", "result": "Onset 9:29/9:30: near side, the quoted conditional runs to the end of 9:29; far side, \"Τί οὖν ἐροῦμεν\" (rp:Rom.9.30). Its conjunction (rom_lemma line 4248, CONJ,
~ REPORTED) is inferential, and the answer of 9:30-9:31 takes up the nations and Israel of 9:24-9:29, so the Greek ties back as much as it opens: neutral, in line with the plan's grade C and the row's medium_low; W5-010 reads the edge the same way from its side. Close 9:33/10:1: the citation ends with 9:33 and 10:1 opens with no connective on the vocative \"Ἀδελφοί\" (rp:Rom.10.1) (rom_parsing line 4309, Noun Vocative Plural Masculine; SBLGNT twin line 11473, code N- ----VPM-): the Greek bears the seam."}, {"step": "5 marks", "result": "RP pilcrow at 9:30 confirmed in pmarks rp_paragraph_starts and claimed as informing only; the row makes no WEB paragraph claim (WEB starts at 9:29, 9:30 and 10:1 exist and are unused); WEB footnotes at 9:29 and 9:33 confirmed in web_footnote_verses; sign sites 9:31, 9:32, 9:33 confirmed."}, {"step": "6 the lexical layer", "result": "The row's sweep (righteousness noun at 9:30, 9:31, 10:3, 10:4, 10:5, 10:6, 10:10) agrees with rom_lemma for RP: first lines 4255, 4267, 4345, 4363, 4371, 4388, 4470, and no other verse of 9:29-11:33 (s04_lex.py)."}, {"step": "7 tiers on Greek claims", "result": "The sweep claim at 9:30-10:10 is MEASURED with the lane's sweep named; the formula and mark claims at 9:29, 9:30, 9:33 and 10:1 are EXTRACTED; the voice and addressee labels at 10:1 are INFERRED; no label is stated above INFERRED without a source."}]
        -> sp_durable/Rom/review/landed/lens_L2_W6.json /rows_checked/0
   4. L1, claude-opus-5-5: OBJECTED [L1-W6-001]
        kind: DEFECT
        tier: row
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "The strategy records the rival seam 9:33/10:1 at parent level, and its nearest row form is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (EXTRACTED).", "new": "The strategy records the rival seam 9:33/10:1 at parent level (EXTRACTED). Under that rival P21 would open at 10:1 and 9:30-9:33 would stay with the preceding parent after the 9:25-9:29 catena (INFERRED); it is not taken here because the plan fixes 9:29/9:30 as the parent seam and a parent seam is a hard row boundary (strategy §8 rule 1) (EXTRACTED). A row-level rival is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (INFERRED)."}
        evidence: ["book_strategy_Rom.md §5 P21 row: grade C, 'rival 9:33/10:1 (VOCATIVE with a prayer) recorded'; §7: 'the 9:30-10:21 parent with its rival at 10:1 (C)'. The recorded rival is a PARENT seam at 9:33/10:1, under which P21 would open at 10:1 and 9:30-9:33 would fall on the near side of that parent seam.", "W6-001 strongest_rejected_alternative attributes to the strategy (tagged EXTRACTED) a different rival, 'one row for 9:30-10:4, taking 10:1 as a turn inside one account', which the strategy does not record; that row form is the writer's construction (INFERRED at most) and runs opposite to the recorded rival, which hardens rather than dissolves the 9:33/10:1 edge.", "Consequence: the row never weighs the rival that actually bears on it (9:30-9:33 staying with the preceding parent after the 9:25-9:29 catena, cf. W5-010 closing on rp:Rom.9.29 \"καὶ ὡς Γόμορρα ἂν ὡμοιώθημεν\"), nor states why the plan's 9:29/9:30 parent seam binds it (§8 rule 1)."]
        -> sp_durable/Rom/review/landed/lens_L1_W6.json /findings/0
   5. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W6.json
        why: PB accepts part W6 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/48
   6. part_boss, claude-fable-5-2: ruled [L1-W6-001]
        disposition: correction
        reason: Upheld: strategy §5 records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge under EXTRACTED. Exact text given.
        ref: 1
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W6.json /rulings/0
   7. disputes record: stated its reason
        listed_because: ["Rom.10.1-Rom.10.4: confidence medium_low", "Rom.9.25-Rom.9.29: confidence medium_low", "Rom.9.30-Rom.9.33: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The misreport went to the boss as an error in what the plan says. The whole-book question also compared the two accounts of 9:29/9:30, written by different writers.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades.", "reason": "The boss (claude-fable-5-2) ruled: the plan ‘records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge’. The whole-book ruling found no conflict at 9:29/9:30: ‘both rows end the catena at 9:29 on its formula and open 9:30 on the question formula’. (A catena is a chain of quotations.) Why 9:30 is preferred to 10:1 is the plan's own answer: an address ‘alone opens no parent under the device-onset rule’.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W6.json; Rom/strategy_plan_Rom.json"}
        outcome: The boundary did not move. The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades. One account now gives the rival as the plan states it, a main break at 9:33/10:1, and keeps the writer's own alternative as the writer's own.
        before_after: (part of the text of step 7, word for word)
        still_open: “Is 9:33/10:1 a parent seam (vocative with a prayer)?” is in the plan's list for the final review. The label of 10:1-4 is routed item ROM-FE-PB-W6-01. Comparing the turn at 10:1 with the address at 11:25, where the plan does open a section, would test the rule. Added on 2026-12-22: Lowell has now decided it. Romans 9:19-29 is one passage; the break between 9:24 and 9:25 is taken out.
        would_change_it: UNAVAILABLE
        story: The plan opens a main section at 9:30, "what shall we say then?", and runs it to 10:21. It admits a rival of similar strength: the section could open at 10:1, where Paul turns to his "brothers" and prays for Israel. The writer followed the plan and made 10:1 only the start of a smaller passage. But the writer described the rival wrongly, as if the plan had thought of running the passage on from 9:30 to 10:4. One reviewer caught this: the true rival makes the break at 10:1 stronger, while the writer's version removes it. The boss agreed and gave the exact new words. No boundary moved, and which of the two verses truly opens the section is left for the final review.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/28
   8. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED
        proposed_cure: Name the scope (from 9:30) in the sentence. Campaign-end review.
        defective_text: the sweep of the righteousness noun in strongest_rejected_alternative (9:30, 9:31, 10:3 to 10:6, 10:10) states no scope
        byte_evidence: RP prints the noun at 9:28 also; SBLGNT does not.
        -> sp_durable/Rom/merged_close/lane_a_e1/final_check.json /residual/1
   9. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED
        proposed_cure: Name the scope (from 9:30) in the sentence. Campaign-end review.
        defective_text: the sweep of the righteousness noun in strongest_rejected_alternative (9:30, 9:31, 10:3 to 10:6, 10:10) states no scope
        byte_evidence: RP prints the noun at 9:28 also; SBLGNT does not.
        -> sp_durable/Rom/merged_close/lane_a_e1/postcheck.json /residual/1
  10. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-05]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 9:33/10:1 a parent seam (vocative with a prayer)?
        why: Working answer in force: No: 9:30-10:21 is one parent graded C; 10:1 is a row candidate. Evidence: VOCATIVE at 10:1 alone opens no parent under the device-onset rule; 9:30 DIATRIBE_QUESTION (EXTRACTED).
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L105
  11. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-05]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 9:33/10:1 a parent seam (vocative with a prayer)?
        why: (the same text as step 10)
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L105
  12. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-07]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W6-001 lists where the righteousness noun stands from 9:30 on and does not say where its count begins. RP prints the noun at 9:28 also.
        why: Scope of a measured list.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L127
  13. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-05]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 9:33/10:1 a parent seam (vocative with a prayer)?
        why: (the same text as step 10)
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L105
  14. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-07]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W6-001 lists where the righteousness noun stands from 9:30 on and does not say where its count begins. RP prints the noun at 9:28 also.
        why: Scope of a measured list.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L127
  15. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-05]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 9:33/10:1 a parent seam (vocative with a prayer)?
        why: (the same text as step 10)
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L105
  16. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-07]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W6-001 lists where the righteousness noun stands from 9:30 on and does not say where its count begins. RP prints the noun at 9:28 also.
        why: Scope of a measured list.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L127
  17. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-STRAT-05]
        ruling: Rom/strategy_plan_Rom.json
        tier: TRANSCRIBED
        what: Is 9:33/10:1 a parent seam (vocative with a prayer)?
        why: (the same text as step 10)
        status: open
        (tied to this unit by: the seam named by its two verses in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L105
  18. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-07]
        ruling: Rom/merged_close/lane_a_e1/postcheck.json
        tier: REPORTED
        what: W6-001 lists where the righteousness noun stands from 9:30 on and does not say where its count begins. RP prints the noun at 9:28 also.
        why: Scope of a measured list.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L127
  19. low-confidence register: left open
        why_low_confidence: It is held at medium_low because 10:2-10:4 keep Israel's failure as their subject through clauses opened by gar (INFERRED). Plan seam: 9:30 is the start of plan parent P21, and 9:29/9:30 is the plan's parent seam in strategy §5, a hard row boundary under strategy §8 rule 1 (EXTRACTED). Recorded alternative: A row-level rival is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L619
  20. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: A seam at 9:31/9:32 was also weighed and rejected: the question of 9:32 asks the cause of 9:31 and cannot stand apart from it (INFERRED).
        concern_type: contested_between_lanes
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L619
  21. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.9.25-Rom.9.29 and Rom.10.1-Rom.10.4, so moving either boundary moves two units. It sits inside a frame shared with 4 other units of this book. 2 questions on record name it, the widest of them classed one book. The review record names it together with 10 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L619
  language mention (greek_witnesses_differ, device_notes): ...At 9:31 SBLGNT reads "εἰς ⸀νόμον οὐκ ἔφθασεν" (sbl:Rom.9.31) where RP prints "εἰς νόμον δικαιοσύνης οὐκ ἔφθασεν" (rp:Rom.9.31) (EX...
  No separate step found for: cross_check, author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

## W6-009, Romans 11:16-11:24

Ids: public M8-Rom-057, part W6-009; this index keys it as W6-009 (from Rom/close/row_id_crosswalk.v1.json).
W6-009  Rom.11.16-Rom.11.24  confidence: medium_low  (full process, this checkout)
  hardness: 4 in Rom (score 7.15)
  signals: confidence 0.405, boundary_contested 1.0, boundary_moved 1.0, objections 0.44, escalated 0.25, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, near side: 11:15 closes the lesser-to-greater frame begun at 11:12 with "ζωὴ ἐκ νεκρῶν" (rp:Rom.11.15) (INFERRED). Onset, far side: 11:16 opens "Εἰ δὲ ἡ ἀπαρχὴ ἁγία" (rp:Rom.11.16) and continues "καὶ εἰ ἡ ῥίζα ἁγία, καὶ οἱ κλάδοι" (rp:Rom.11.16), the premise of the olive image (INFERRED). By this lane's sweep the branch stem stands in 11:16, 11:17, 11:18, 11:19 and 11:21, and the root stem in 11:16, 11:17 and 11:18 (MEASURED). Interior: 11:17 turns to a singular addressee, "σὺ δὲ ἀγριέλαιος ὢν" (rp:Rom.11.17), and 11:18 warns "μὴ κατακαυχῶ τῶν κλάδων" (rp:Rom.11.18) (INFERRED). 11:19 brings the DIATRIBE_OBJECTOR formula "Ἐρεῖς οὖν" (rp:Rom.11.19) with the objector's words "Ἐξεκλάσθησαν κλάδοι, ἵνα ἐγὼ ἐγκεντρισθῶ" (rp:Rom.11.19) (EXTRACTED). It opens no row, because the row before it has closed by none of the closures the device-onset rule requires (INFERRED). 11:20 answers in Paul's voice with "Καλῶς" (rp:Rom.11.20) and the command "Μὴ ὑψηλοφρόνει, ἀλλὰ φοβοῦ" (rp:Rom.11.20) (INFERRED). 11:21 grounds the command with a threat ending "μήπως οὐδέ σου φείσεται" (rp:Rom.11.21), which ends the warning (INFERRED). 11:22 turns inside the row and opens none: "Ἴδε οὖν χρηστότητα καὶ ἀποτομίαν θεοῦ" (rp:Rom.11.22) is an imperative with an inferential particle that concludes 11:17-11:21 and names two terms that this verse and the next apply in turn, severity to the fallen and kindness to the addressee on the condition "ἐὰν ἐπιμείνῃς"
~ (rp:Rom.11.22) (INFERRED). 11:23 answers that condition with its opposite for the broken branches, "ἐὰν μὴ ἐπιμείνωσιν" (rp:Rom.11.23), so the verb of continuing binds 11:22 to 11:23 (INFERRED). The graft stem stands in 11:17, 11:19, 11:23 and 11:24, counted by script in both Greek editions (MEASURED). The olive word stands in 11:17 and 11:24 and nowhere between (MEASURED), so the image that opens at 11:17 closes in 11:24, and the singular addressee continues to 11:24 (INFERRED). The owner decided on 2026-12-22 that 11:16-11:24 is one passage (Rom/owner_inputs/owner_words_2026-12-22.md) (EXTRACTED). Close, near side: 11:24 grounds the hope of regrafting with a lesser-to-greater question, "πόσῳ μᾶλλον οὗτοι" (rp:Rom.11.24), ending "τῇ ἰδίᾳ ἐλαίᾳ" (rp:Rom.11.24) (INFERRED). Close, far side: 11:25 opens the DISCLOSURE formula "Οὐ γὰρ θέλω ὑμᾶς ἀγνοεῖν" (rp:Rom.11.25) with the vocative "ἀδελφοί" (rp:Rom.11.25) (EXTRACTED). That is an addressee change from the singular reader to a plural one (INFERRED), at the parent seam 11:24/11:25 graded A in strategy §5 (EXTRACTED). The opening at 11:15/11:16 has its own rival, weighed at W6-008, and the row holds a real turn at 11:22, so it is held at medium_low (INFERRED). An RP pilcrow stands at 11:25, across the far seam, and informs only (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rival A: two rows, 11:16-11:21 and 11:22-11:24, the writer's own division, which the owner replaced on 2026-12-22 (EXTRACTED). For it: 11:22 sets out two terms that 11:22-11:24 apply in turn to the addressee and to the broken branches, while 11:17-11:21 hold the warning against boasting with its objection and answer (INFERRED), and the branch noun stops at 11:21 (MEASURED). Rejected because 11:22 concludes 11:17-11:21, the olive word frames 11:17-11:24 and 11:24 still addresses the singular reader (INFERRED). Rival B: a row seam at 11:18/11:19 at the objector formula (INFERRED). Rejected because no closure of the kinds the strategy's device-onset rule names stands at 11:18 (EXTRACTED). Rival C: 11:16 joined to W6-008, weighed there (INFERRED). Rival D: a row opening at 11:23, where the subject turns to the broken branches with "Καὶ ἐκεῖνοι δέ" (rp:Rom.11.23) (INFERRED). Rejected because the condition of 11:23 answers the condition of 11:22 (INFERRED).

  WHAT WOULD CHANGE IT: A counted sign at 11:22 that opens passages elsewhere in the letter, or a rule that a conclusion with its own pair of terms stands apart. (step 12) / UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): The writer divided the argument about Israel's stumbling and the olive tree into 11:11-15, 11:16-21 and 11:22-24. The start at 11:11 is the plan's: the chain of quotations ends at 11:10, and 11:11 asks a new question, "did they stumble that they might fall", and answers it at once. The last cut got the lowest grade on the scale, because 11:22, "see then the goodness and severity of God", sums up the verses before it as much as it begins anything. The first reviewer told the boss that this cut is one of the two weakest of the part and that one passage, 11:16-24, might be better; no ruling answered that. The same reviewer pointed out that the last piece ends on a question, which the plan says should never end a passage; the second reviewer corrected small claims about the two editions and about who is being addressed. The boss left all three breaks standing. The best case against the cut at 11:22 is the writer's own: the olive tree, its branches and the single "you" run on without a stop to 11:24. No ruling ever gave a reason for this cut as such, so it stands on the writer's ground alone: 11:22 names two things, "the goodness and severity of God", 11:22-23 applies them in turn, and the condition "if you continue in his goodness" in 11:22 is answered in 11:23 by "if they don’t continue in their unbelief".  Other rulings: steps 9, 10, 11, 12

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.11.16-Rom.11.21
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L61
   2. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.11.22-Rom.11.24
        confidence: low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "confidence", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L62
   3. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Near side: 11:15 closes the frame; far side 11:16 opens on a conditional premise, with the branch and root stems starting there (confirmed). Close: the 11:21 threat; far side 11:22 'ide oun', which the row records as also concluding 11:17-11:21, hence medium_low."}, {"step": "2 devices", "result": "ereis_oun at 11:19 (DIATRIBE_OBJECTOR) confirmed. 11:19 is on the cal_no_onset list; it is held internal because no closure stands at 11:18, as C1 requires. The branch stem stands in 11:16-11:19 and 11:21, and the root stem in 11:16-11:18 (s03)."}, {"step": "3 voice extent", "result": "§8 rule 4 names 11:19. In RP and SBLGNT alike, Paul's reply begins at the head of 11:20, so the objection and its answer are kept together. The row states its reading and decides no seam on it."}, {"step": "4 citations and catenae", "result": "No citation formula in the span."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P23; diatribe_exchange (an apostrophe with objection and answer, as §6 allows); 6 verses; medium_low; the frontier flag is set."}, {"step": "6 disputed passages and reception", "result": "No §8 rule 7 reading; no zone token."}, {"step": "7 quotations, tiers, unquoted runs", "result": "19 Greek quotations, all byte-exact. The sign sites 11:17, 11:20 and 11:21 match pmarks; 11:18 is a difference verse only (confirmed)."}]
        -> sp_durable/Rom/review/landed/lens_L1_W6.json /rows_checked/8
   4. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Near side: the 11:21 threat; far side the 11:22 inferential imperative, recorded as also concluding 11:17-11:21. Close: the 11:24 question; far side 11:25, the disclosure formula with vocative and a move from singular to plural addressee, at the A parent seam."}, {"step": "2 devices", "result": "disclosure_ou_thelo_agnoein and adelphoi_any at 11:25, and the pilcrow at 11:25, confirmed. The graft stem stands in 11:23 and 11:24 within the row (also 11:17 and 11:19 outside), consistent with W6-009's rival A."}, {"step": "3 voice extent", "result": "The singular addressee runs through 11:22-11:24; nothing is contested."}, {"step": "4 citations and catenae", "result": "No citation in the span."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P23; argument; 3 verses; low, one step under the target's expected medium_low. The frontier flag is set and the rival 11:16-11:24 is recorded. The close on a question is not weighed against §2 ruling (1) (finding L1-W6-007)."}, {"step": "6 disputed passages and reception", "result": "No §8 rule 7 reading; no zone token."}, {"step": "7 quotations, tiers, unquoted runs", "result": "15 Greek quotations, all byte-exact. The sign sites 11:22 and 11:23 match pmarks, and both difference verses are disclosed."}]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L1_W6.json /rows_checked/9
   5. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "19 Greek strings in the row's fields, each tested as an exact substring of the verse line its token cites (s03_main.py against Rom_rp.txt and Rom_sbl.txt): 19 found, 0 failed, 0 without a token. RP verses cited: 11:15, 11:16, 11:17, 11:18, 11:19, 11:20, 11:21, 11:22. SBLGNT verses cited: 11:17, 11:18, 11:20, 11:21."}, {"step": "2 witness differences", "result": "Sign verses in the span: 11:17, 11:20, 11:21, each listed as a bare location in device_notes. Difference verses in the span: 11:17, 11:18, 11:20, 11:21, each with an sbl: token in the row. 11:17, 11:18, 11:20 and 11:21 are each disclosed; the close quotation \"μήπως οὐδέ σου φείσεται\" (rp:Rom.11.21) differs from SBLGNT by its first word and the row says so."}, {"step": "3 numbering and zones", "result": "Span Rom.11.16-Rom.11.21 on the WEB face, 6 verses, 11:16 to 11:21, inside P23 with no parent seam crossed; 12 distinct ref tokens, each a verse its witness prints; no sbl: token at 14:24, 14:25 or 14:26 and nothing names 16:25 (s08_build.py assertions; citation_sweep GREEN in the suite)."}, {"step": "4 the seam in Greek, from both sides", "result": "Onset 11:15/11:16: see W6-008; neutral. Close 11:21/11:22: \"Ἴδε οὖν\" (rp:Rom.11.22), an imperative with the inferential (rom_parsing line 5011, rom_lemma line 5012): it concludes 11:17-11:21 and tells against the seam; the row tests it first as a conclusion, says so and holds medium_low."}, {"step": "5 marks",
~ "result": "No RP pilcrow from 11:14 to 11:24 confirmed (pilcrows stand at 11:13 and 11:25); sign sites 11:17, 11:20 and 11:21 confirmed; 11:18 is a difference verse without a sign; no WEB paragraph claim (WEB start at 11:16 unused)."}, {"step": "6 the lexical layer", "result": "Branch noun at 11:16, 11:17, 11:18, 11:19 and 11:21 (rom_lemma lines 4937, 4942, 4964, 4980, 5004) and root noun at 11:16, 11:17 and 11:18 (4933, 4954, 4971) confirmed. The pronoun \"σὺ δὲ\" (rp:Rom.11.17) is second person nominative singular in RP (rom_parsing line 4944) and nominative singular in the SBLGNT twin's code (line 12087); \"Ἐρεῖς οὖν\" (rp:Rom.11.19) is coded second person singular future (line 4977)."}, {"step": "7 tiers on Greek claims", "result": "The stem claims at 11:16-11:21 are MEASURED with the sweep named; the voice extent of 11:19 is given as the lane's reading (INFERRED) and names no rival extent, which section 8 rule 4 asks for: left to the literary-form lens, since the Greek offers no rival boundary inside 11:19."}]
        -> sp_durable/Rom/review/landed/lens_L2_W6.json /rows_checked/8
   6. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "15 Greek strings in the row's fields, each tested as an exact substring of the verse line its token cites (s03_main.py against Rom_rp.txt and Rom_sbl.txt): 15 found, 0 failed, 0 without a token. RP verses cited: 11:22, 11:23, 11:24, 11:25. SBLGNT verses cited: 11:22, 11:23."}, {"step": "2 witness differences", "result": "Sign verses in the span: 11:22, 11:23, each listed as a bare location in device_notes. Difference verses in the span: 11:22, 11:23, each with an sbl: token in the row. 11:22 and 11:23 are both disclosed; the conditional pair stands in both witnesses in different verb forms (\"ἐὰν ἐπιμείνῃς\" (rp:Rom.11.22) and \"ἐὰν ⸀ἐπιμένῃς\" (sbl:Rom.11.22); \"ἐὰν μὴ ἐπιμείνωσιν\" (rp:Rom.11.23) and \"ἐὰν μὴ ⸀ἐπιμένωσι\" (sbl:Rom.11.23)), one lemma on both sides (rom_lemma lines 5027, 5039, 12170, 12181), so the word link 11:22-11:23 does not rest on a differing word."}, {"step": "3 numbering and zones", "result": "Span Rom.11.22-Rom.11.24 on the WEB face, 3 verses, 11:22 to 11:24, inside P23 with no parent seam crossed; 6 distinct ref tokens, each a verse its witness prints; no sbl: token at 14:24, 14:25 or 14:26 and nothing names 16:25 (s08_build.py assertions; citation_sweep GREEN in the suite)."}, {"step": "4 the seam in Greek, from both sides", "result": "Onset 11:21/11:22: see W6-009; the inferential concludes, and the row is held at low for it. Close 11:24/11:25: the rhetorical question ends with 11:24; \"Οὐ γὰρ
~ θέλω ὑμᾶς ἀγνοεῖν, ἀδελφοί\" (rp:Rom.11.25): the disclosure formula, the vocative and the plural pronoun bear the parent seam (grade A); the conjunction ties back (see L2-W6-006 at W6-011)."}, {"step": "5 marks", "result": "RP pilcrow at 11:25 confirmed, across the far seam and claimed as informing only; sign sites 11:22 and 11:23 confirmed; no WEB paragraph claim."}, {"step": "6 the lexical layer", "result": "Graft verb at 11:23 and 11:24 confirmed (rom_lemma lines 5042 and 5063, twice each; it also stands at 11:17 and 11:19 in W6-009). Kindness noun of 11:22: accusative in RP (rom_parsing line 5025), nominative code in SBLGNT (line 12167), no twin. The RP verb of 11:22 is coded third person singular in the pinned output (line 5027, V-AAS-3S) where the SBLGNT form is coded second person singular (line 12170): no row claim rests on the person; reported under unresolved_uncertainty."}, {"step": "7 tiers on Greek claims", "result": "The sentence at the 11:24/11:25 close that tiers the addressee change EXTRACTED is finding L2-W6-005; the case and tense labels at 11:22 are left as the lane's reading (INFERRED)."}]
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> sp_durable/Rom/review/landed/lens_L2_W6.json /rows_checked/9
   7. L1, claude-opus-5-5: OBJECTED [L1-W6-007]
        kind: CONCERN
        tier: row
        field: boundary_rationale
