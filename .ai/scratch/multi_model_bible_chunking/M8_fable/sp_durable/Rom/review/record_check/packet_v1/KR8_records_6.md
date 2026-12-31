# KR8: records, file 6 of 7

## W9-005, Romans 16:17-16:19 (its view goes on)

        story: The writer kept the warning against troublemakers together with the blessing that follows it, 16:17-20. One reviewer answered that the plan for the book gives the warning as 16:17-19, and allows a blessing to be a passage by itself only where its verse holds nothing else; it was the writer who had noted that the plan also speaks of a 16:20 passage, and who had refused it. The writer's best case was strong: the first sentence of 16:20 is a promise, that God will soon crush Satan under the readers' feet, and a promise can finish a warning. The boss ruled that the plan's naming of the verse stands unless a measured fact shows the plan wrong, and a reading is not such a fact. So 16:20 became a one-verse blessing. Both new accounts say openly that the break follows the plan and not a proof from the words. Still open is whether the first sentence of 16:20 is really a blessing or a promise.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/45
  15. part_boss, claude-fable-5-2: ordered a change [FX-W9-03]
        order: Cut this row to Rom.16.17-Rom.16.19 (closing_appeal) and write a new one-verse row Rom.16.20-Rom.16.20 (benediction) inside parent P38 (class ruling S6-e). For the 16:20 row: expected confidence medium (strategy section 7); disclose the rival that the first sentence of 16:20 is a promise with a future verb that closes the appeal of 16:17-19 (INFERRED), and say the row follows the strategy's disposition, not a measured byte fact against that rival; disclose that 16:20b, the grace clause after RP's mid-verse pilcrow, cannot be split on the verse face; state the far side 16:21 across the plan's parent seam 16:20/16:21. For the 16:17-19 row: state its close at 16:19 from both sides. Keep the C1-R1 statement at 16:17 as it stands (no listed closure is claimed; the plan's parent seam is named). In device_notes at 16:17 replace the gloss 'imperative in RP, indicative form in SBLGNT' with neutral wording: the same verb in a different form in each witness; if the forms are named, name them from the staged parsings (REPORTED), which give an imperative in both witnesses. Renumber chunk_index_in_book.
        exact_spans: ["Rom.16.17-Rom.16.20", "imperative in RP, indicative form in SBLGNT, as I gloss it (INFERRED)"]
        fact: RP 16:20 holds two sentences: the first has the God of peace as subject, and the second is the grace clause. The class ruling S6-e gives closing_appeal as 16:17-19 and 16:20 as its own row, and lets a row depart from it only on a MEASURED byte fact; W9-006 holds 16:20 on a reading. At 16:17 the verb in question carries the parse code V-AAM-2P in the RP parsing (product line 7077) and a second-person plural code with the imperative mood letter in the SBLGNT parsing (product line 14135).
        verse: 16:20
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /fixup_orders/2
  16. measured from the saved versions: BOUNDARY MOVED
        boundary_change: split
        before: ["Rom.16.17-Rom.16.20"]
        after: ["Rom.16.17-Rom.16.19", "Rom.16.20-Rom.16.20"]
        from_version: sp_durable/Rom/writer/draft_rows_combined.jsonl
        to_version: sp_durable/Rom/rows_v1_final.jsonl
        decided in step(s): 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 (none of them names a boundary move in so many words); same change: W9-006
        (tied to this unit by: span overlap between two saved versions)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L88
  17. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: <whole row>
        order: FX-W9-03
        evidence: strategy sections 6 and 7 read; inventory PEACE/GRACE_BENEDICTION 16:20; pmarks rp_paragraph_midverse 16:20, rp_sbl_differences lacks 16:20; verb form at 16:17 sliced from both witnesses, forms not named
        after: {"decision_id": "W9-006", "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": 6, "span": "Rom.16.20-Rom.16.20", "boundary_rationale": "One-verse row inside parent P38, of the benediction kind that strategy section 6 allows at that length (EXTRACTED). Onset, near side: 16:19 ends on Paul's wish for the addressees, \"θέλω δὲ ὑμᾶς\" (rp:Rom.16.19) (INFERRED). Onset, far side: 16:20 takes a new subject, \"Ὁ δὲ θεὸς τῆς εἰρήνης\" (rp:Rom.16.20) (INFERRED), and stands in the PEACE_BENEDICTION verse list (EXTRACTED). The benediction families are closing candidates and lend nothing to an opening (from rom_device_inventory.json how_these_are_used) (EXTRACTED), so the edge 16:19/16:20 follows the strategy's disposition, closing_appeal at 16:17-19 and a 16:20 row (from strategy sections 6 and 7) (EXTRACTED), and not a measured byte fact against the rival that keeps 16:20 with the appeal (INFERRED). Against the onset: the first sentence is a promise with a future verb, \"συντρίψει τὸν Σατανᾶν\" (rp:Rom.16.20), that can be read as closing the appeal of 16:17-19 (INFERRED), and strategy section 6 keeps this unit type for a verse that holds the benediction alone (EXTRACTED), so whether the promise counts as part of a benediction is left open here (INFERRED). Interior: the second sentence is the grace clause, \"Ἡ χάρις\" (rp:Rom.16.20) (GRACE_BENEDICTION verse list holds 16:20) (EXTRACTED). Close, near side: 16:20 ends on that grace clause (INFERRED). Close, far
~ side: 16:21 opens the GREETING formula again, \"Ἀσπάζονται ὑμᾶς\" (rp:Rom.16.21) (GREETING verse list holds 16:21) (EXTRACTED), in the third person and from Paul's companions, a change of speaker (INFERRED), across the plan's parent seam 16:20/16:21 (from plan) (EXTRACTED).", "boundary_evidence_refs": ["rp:Rom.16.20 (PEACE_BENEDICTION Ὁ δὲ θεὸς τῆς εἰρήνης and GRACE_BENEDICTION Ἡ χάρις; the whole row) (EXTRACTED)", "rp:Rom.16.19 (near side of the onset: Paul's wish θέλω δὲ ὑμᾶς) (INFERRED)", "rp:Rom.16.21 (far side of the close: GREETING formula Ἀσπάζονται ὑμᾶς) (EXTRACTED)"], "strongest_rejected_alternative": "One row 16:17-16:20, the whole of parent P38, with no edge at 16:20: the first sentence of 16:20 is a promise with a future verb, \"συντρίψει τὸν Σατανᾶν\" (rp:Rom.16.20), that closes the appeal of 16:17-19 on this reading (INFERRED), and a closing candidate family is tested as the last verse of a unit, never as an opening (from rom_device_inventory.json how_these_are_used) (EXTRACTED). Rejected because the row follows the strategy's disposition, which gives closing_appeal as 16:17-19 and speaks of the 16:20 row (from strategy sections 6 and 7) (EXTRACTED), and not because of a measured byte fact against this rival (INFERRED). A second rival, a seam before the grace clause inside 16:20, cannot be drawn on the verse face (from strategy section 7) (EXTRACTED).", "literature_type_guess": "closing benedictions (promise of peace and grace clause)", "confidence": "medium",
~ "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": false, "frontier_flag_considered": true, "non_authorizing": true, "review_status": "pending", "parent_collection": "P38 (Warning and benediction)", "unit_type": "benediction", "writer_part": "W9", "writer_decision_id": "W9-6", "writer_attempt_id": "rom_writer_W9_a1", "observed_substrate_signals": ["PEACE_BENEDICTION (16:20) (EXTRACTED)", "GRACE_BENEDICTION (16:20) (EXTRACTED)", "GREETING (16:21, far side) (EXTRACTED)", "RP mid-verse pilcrow at 16:20 (EXTRACTED)", "RP pilcrow at 16:21 (far side) (EXTRACTED)", "SBLGNT sign site (EXTRACTED)"], "device_notes": "Mark disclosure set (from pmarks_Rom.json) (EXTRACTED): an RP mid-verse pilcrow inside 16:20 before the grace clause, and an RP pilcrow at 16:21, the verse after the row (EXTRACTED); the list of RP verse-start marks does not hold 16:20 (EXTRACTED). The WEB extract carries a mid-verse start at 16:20 and starts a paragraph at 16:21 (EXTRACTED), and no mark drives a seam (INFERRED). 16:20b, the grace clause after RP's mid-verse pilcrow, cannot be split on the verse face and stays in this row (from strategy section 7) (EXTRACTED). SBLGNT sign-site verses in this span, as bare locations: 16:20 (from pmarks_Rom.json sbl_variant_sites) (EXTRACTED); a sign marks a variant site only and drives no seam here (INFERRED). 16:20 is a sign site but not a difference verse (from pmarks_Rom.json) (EXTRACTED). At 16:21, outside the row, SBLGNT reads \"⸀Ἀσπάζεται ὑμᾶς\"
~ (sbl:Rom.16.21) where RP reads \"Ἀσπάζονται ὑμᾶς\" (rp:Rom.16.21), listed in pmarks_Rom.json rp_sbl_differences (EXTRACTED), and the far side of the close does not turn on the difference (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.", "language": "G"}
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/23
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: The phrase 'both slices cut from the witness files by this lane's builder (MEASURED)' still stands 20 times in the FIXUP rows (5 in W9-001, 2 in W9-002, 2 in W9-003, 6 in W9-004, 3 in W9-005, 0 in W9-006, 2 in W9-007).
        why: Whether a script-cut witness slice is MEASURED or EXTRACTED is a book-wide class question for one sweep; round 1 sent it to the end review and told the fix-up to keep the part's usage. No seam or byte fact depends on the tier word.
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L44
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: boundary_evidence_refs entries in all seven rows carry runs of witness Greek without quotation marks, some of four or more words (for example the two 16:16 sentences in W9-004's ref for rp:Rom.16.16, and the four-word appeal formula in the refs of W9-001, W9-002, W9-004 and W9-005). Each run is a substring of the verse its entry names (work/s3.py).
        why: Strategy section 8 rule 9 bars an unquoted run of four or more witness words in any prose field; the part validator's C9 check is GREEN on these rows, so the tool does not treat this field's lead-cited runs as unquoted. Whether rule 9 reaches boundary_evidence_refs is a form question for the whole book; it changes no fact, so it is not corrected here (OW-40).
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L45
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 18)
        why: (the same text as step 18)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L44
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: (the same text as step 19)
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L45
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 18)
        why: (the same text as step 18)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L44
  23. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: (the same text as step 19)
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L45
  24. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 18)
        why: (the same text as step 18)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L44
  25. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: (the same text as step 19)
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L45
  26. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 18)
        why: (the same text as step 18)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L44
  27. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: (the same text as step 19)
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L45
  28. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 18)
        why: (the same text as step 18)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L44
  29. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-02]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 19)
        why: (the same text as step 19)
        status: open
        (this record speaks of 4 units)
        (tied to this unit by: the passage this number meant, by the rows file cited by its source, Rom/review/landed/ruling_PB2_W9.json)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L45
  language mention (greek_witnesses_differ, boundary_rationale): ...he 16:20 row (EXTRACTED), and it does not rest on a measured byte fact (INFERRED). 16:17, 16:18 and 16:19 are difference verses whose SBLGNT readings are named in device_notes (EXTRACTED)....
  language mention (greek_witnesses_differ, device_notes): ...arks_Rom.json sbl_variant_sites) (EXTRACTED). At 16:17 RP reads "καὶ ἐκκλίνατε ἀπ’ αὐτῶν." (rp:Rom.16.17) and SBLGNT reads "καὶ ⸀ἐκκλίνετε ἀπʼ αὐτῶν·" (sbl:Rom.16.17): the same verb in a different form in each witness, as I gloss it...
  language mention (greek_witnesses_differ, step 5): ...{"field": "device_notes", "old": "imperative in RP, indicative form in SBLGNT", "new": "the same verb in a different form in each witness"}...
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/12 says W9-005; in the rows file this record's file cites the number means 16:16-16:16, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/13 says W9-005; in the rows file this record's file cites the number means 16:16-16:16, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/14 says W9-005; its verses fit 16:17-16:19, but in the rows file this record's file cites the number means 16:16-16:16
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/17 says W9-005; its verses fit 16:17-16:19, but in the rows file this record's file cites the number means 16:16-16:16
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/18 says W9-005; in the rows file this record's file cites the number means 16:16-16:16, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/19 says W9-005; in the rows file this record's file cites the number means 16:16-16:16, but the record names other verses
  MAY BE ABOUT THIS PASSAGE, not certain: sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/20 says W9-005; its verses fit 16:17-16:19, but in the rows file this record's file cites the number means 16:16-16:16
  No separate step found for: cross_check, author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

