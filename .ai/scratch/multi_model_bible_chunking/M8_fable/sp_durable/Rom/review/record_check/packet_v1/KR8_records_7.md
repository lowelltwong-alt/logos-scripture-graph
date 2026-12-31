# KR8: records, file 7 of 7

## W9-006, Romans 16:20

Ids: public M8-Rom-083, part W9-006; this index keys it as W9-006 (from Rom/close/row_id_crosswalk.v1.json).
W9-006  Rom.16.20-Rom.16.20  confidence: medium  (full process, this checkout)
  hardness: 56 in Rom (score 3.899)
  signals: confidence 0.071, boundary_moved 1.0, objections 0.095, escalated 0.429, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): One-verse row inside parent P38, of the benediction kind that strategy section 6 allows at that length (EXTRACTED). Onset, near side: 16:19 ends on Paul's wish for the addressees, "θέλω δὲ ὑμᾶς" (rp:Rom.16.19) (INFERRED). Onset, far side: 16:20 takes a new subject, "Ὁ δὲ θεὸς τῆς εἰρήνης" (rp:Rom.16.20) (INFERRED), and stands in the PEACE_BENEDICTION verse list (EXTRACTED). The benediction families are closing candidates and lend nothing to an opening (from rom_device_inventory.json how_these_are_used) (EXTRACTED), so the edge 16:19/16:20 follows the strategy's disposition, closing_appeal at 16:17-19 and a 16:20 row (from strategy sections 6 and 7) (EXTRACTED), and not a measured byte fact against the rival that keeps 16:20 with the appeal (INFERRED). Against the onset: the first sentence is a promise with a future verb, "συντρίψει τὸν Σατανᾶν" (rp:Rom.16.20), that can be read as closing the appeal of 16:17-19 (INFERRED), and strategy section 6 keeps this unit type for a verse that holds the benediction alone (EXTRACTED), so whether the promise counts as part of a benediction is left open here (INFERRED). Interior: the second sentence is the grace clause, "Ἡ χάρις" (rp:Rom.16.20) (GRACE_BENEDICTION verse list holds 16:20) (EXTRACTED). Close, near side: 16:20 ends on that grace clause (INFERRED). Close, far side: 16:21 opens the GREETING formula again, "Ἀσπάζονται ὑμᾶς" (rp:Rom.16.21) (GREETING verse list holds 16:21) (EXTRACTED), in the
~ third person and from Paul's companions, a change of speaker (INFERRED), across the plan's parent seam 16:20/16:21 (from plan) (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): One row 16:17-16:20, the whole of parent P38, with no edge at 16:20: the first sentence of 16:20 is a promise with a future verb, "συντρίψει τὸν Σατανᾶν" (rp:Rom.16.20), that closes the appeal of 16:17-19 on this reading (INFERRED), and a closing candidate family is tested as the last verse of a unit, never as an opening (from rom_device_inventory.json how_these_are_used) (EXTRACTED). Rejected because the row follows the strategy's disposition, which gives closing_appeal as 16:17-19 and speaks of the 16:20 row (from strategy sections 6 and 7) (EXTRACTED), and not because of a measured byte fact against this rival (INFERRED). A second rival, a seam before the grace clause inside 16:20, cannot be drawn on the verse face (from strategy section 7) (EXTRACTED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): The writer kept the warning against troublemakers together with the blessing that follows it, 16:17-20. One reviewer answered that the plan for the book gives the warning as 16:17-19, and allows a blessing to be a passage by itself only where its verse holds nothing else; it was the writer who had noted that the plan also speaks of a 16:20 passage, and who had refused it. The writer's best case was strong: the first sentence of 16:20 is a promise, that God will soon crush Satan under the readers' feet, and a promise can finish a warning. The boss ruled that the plan's naming of the verse stands unless a measured fact shows the plan wrong, and a reading is not such a fact. So 16:20 became a one-verse blessing. Both new accounts say openly that the break follows the plan and not a proof from the words. Still open is whether the first sentence of 16:20 is really a blessing or a promise.  Other rulings: steps 6, 7, 8, 9, 10, 11, 12

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.16.17-Rom.16.20
        confidence: medium
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L88
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Opening 16:16/16:17: APPEAL with VOCATIVE on the far side; on the near side the greeting run ends but no C1-listed closure stands at 16:16; the parent seam is the plan's (A), so the C1 tension is the strategy's (recorded in unresolved_uncertainty). Closing 16:20/16:21: two benedictions on the near side, a third-person greeting \"Ἀσπάζονται ὑμᾶς\" (rp:Rom.16.21) on the far side; parent seam A."}, {"step": "2 devices", "result": "APPEAL and adelphoi vocative at 16:17, PEACE_BENEDICTION and GRACE_BENEDICTION at 16:20 confirmed; RP mid-verse pilcrow at 16:20 (offset 74) disclosed as interior."}, {"step": "3 voice extent", "result": "Paul's appeal with gar grounds at 16:18 and 16:19; no contested extent."}, {"step": "4 citations and catenae", "result": "None in 16:17-20."}, {"step": "5 parents, typing, granularity, confidence", "result": "The row equals parent P38 (16:17-16:20); medium matches section 7's expected medium for the 16:20 row; inclusion of 16:20 departs from section 6's closing_appeal example 16:17-19 on an inferred reading (finding L1-W9-009)."}, {"step": "6 disputed passages and reception", "result": "16:20b grace clause after the RP mid-verse pilcrow is disclosed as unsplittable on the verse face, as the section 7 disposition requires."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Greek quotations verified; sign sites 16:17 16:18 16:19 16:20 listed bare; 16:20 correctly stated as a sign
~ site, not a difference verse."}]
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /rows_checked/5
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "12 token-cited Greek quotations, from 16:17 to 16:21, each an exact substring of the verse it cites; the refs-entry runs at 16:17 and 16:21 likewise."}, {"step": "2 Witness differences", "result": "Sign verses 16:17, 16:18, 16:19, 16:20 listed and equal to pmarks; difference verses 16:17, 16:18, 16:19 each have an sbl: reading; 16:20 is rightly a sign site and not a difference verse (skeleton-equal). The onset formula and both grounding openings of 16:18 and 16:19 stand in SBLGNT. The gloss of the 16:17 difference as imperative against indicative is not what the pinned parses say (finding L2-W9-006)."}, {"step": "3 Numbering and zones", "result": "Span Rom.16.17-Rom.16.20 on the WEB face, 4 verses; 16:20 is kept whole. No token names 14:24, 14:25, 14:26 or 16:25 (s2_checks.py zone scan over the whole row: no hit); every rp: and sbl: token names a verse that witness prints."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 16:16/16:17: \"Παρακαλῶ δὲ ὑμᾶς, ἀδελφοί,\" with an infinitive of watching: the formula and the vocative bear the onset; the near side is the end of the greetings and not a listed closure (the row says so). Close 16:20/16:21: \"Ὁ δὲ θεὸς τῆς εἰρήνης συντρίψει\" is a future statement, then a verbless grace wish, then a third-person greeting with no connective at 16:21: the Greek bears the seam."}, {"step": "5 Marks", "result": "RP pilcrows at 16:17 and 16:21; the RP mid-verse pilcrow of
~ 16:20 stands at character offset 74, where the text reads \"Ἡ χάρις\" (pmarks rp_paragraph_midverse; s2_checks.py), so it does precede the grace clause; WEB starts at 16:17 and 16:21 and a WEB mid-verse start at 16:20. The three mark types are kept apart and none drives."}, {"step": "6 The lexical layer", "result": "16:20: rom_parsing line 7136 (RP, V-FAI-3S) and line 14191 (SBLGNT, code 'V- 3FAI-S--'), REPORTED: a future indicative in both, which supports the row's reading that the first clause is a promise and that the verse does not hold a benediction alone. 16:17: lines 7058 (V-PAI-1S) and 7062 (V-PAN); lines 7077 and 14135 for the differing verb (finding L2-W9-006)."}, {"step": "7 Tiers on Greek claims", "result": "appeal_parakalo_de_hymas and adelphoi_any hold 16:17, peace_benediction and grace_benediction hold 16:20, in both witnesses: EXTRACTED stands. The mark sentence of device_notes carries its EXTRACTED once, before the colon. 3 MEASURED tags on slices (finding L2-W9-007)."}]
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /rows_checked/5
   4. L1, claude-opus-5-5: OBJECTED [L1-W9-009]
        kind: CONCERN
        tier: row
        field: span
        evidence: ["book_strategy_Rom.md section 6 gives the closing_appeal type as 'closing_appeal (16:17-19)' and a benediction row as 'a one-verse row only where the verse holds the benediction alone'; the row spans 16:17-16:20 and is typed closing_appeal", "the row's own boundary_rationale names 16:20's first clause the peace benediction \"Ὁ δὲ θεὸς τῆς εἰρήνης συντρίψει τὸν Σατανᾶν\" (rp:Rom.16.20) (PEACE_BENEDICTION hit, rom_device_inventory.json), while its strongest_rejected_alternative rejects a 16:20 row because that clause is a future promise, not a benediction alone (INFERRED)", "the reading is defensible (the future verb links the promise to the warning of 16:17-19) and the rival is recorded, but it departs from section 6's span example on an inferred reading that the inventory's own label runs against"]
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /findings/8
   5. L2, claude-fable-5-2: OBJECTED [L2-W9-006]
        kind: CONCERN
        tier: row
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "imperative in RP, indicative form in SBLGNT", "new": "the same verb in a different form in each witness"}
        evidence: ["Row text at 16:17: 'imperative in RP, indicative form in SBLGNT, as I gloss it (INFERRED)'.", "Rom_rp.txt Rom.16.17 token 19 \"ἐκκλίνατε\": ../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl line 7077, parse_code V-AAM-2P, decoded Verb Aorist Active Imperative 2nd Plural (REPORTED).", "Rom_sbl.txt Rom.16.17 token 19 \"⸀ἐκκλίνετε\": ../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl line 14135, parse_code 'V- 2PAD-P--' (REPORTED; the layer stores no decoding for this scheme).", "In the same output the mood letter D stands on SBLGNT tokens whose RP twins are decoded Imperative (lines 13924 and 14104, code 'V- 2AMD-P--', twins at lines 6867 and 7047), and the letter I on tokens whose twins are decoded Indicative (line 14116, twin line 7058). So the pinned SBLGNT parse does not call the form indicative; the two witnesses differ in the tense stem, not in mood. Reading D as imperative is my comparison (INFERRED).", "../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl lines 7077 and 14135: both tokens carry the same lemma value and lexeme key G1578 (the SBLGNT number INFERRED)."]
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /findings/5
   6. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W9.json
        why: PB2 accepts part W9 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/82
   7. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-009]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. The part now rows 16:17-16:19 as closing_appeal (W9-005) and 16:20 as its own benediction row at medium (W9-006), as order FX-W9-03 and class ruling S6-e require. Both rows say the edge follows the strategy's disposition and not a measured byte fact, and W9-006 discloses the rival and the unsplittable grace clause.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/8
   8. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-006]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. W9-005 device_notes now reads 'the same verb in a different form in each witness' at 16:17 and names no mood, so no parse claim remains in the row and no lexical line is relied on.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/15
   9. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W9-009]
        disposition: fixup_order
        reason: Upheld under class ruling S6-e: closing_appeal is 16:17-19 and 16:20 is its own row; W9-006 holds 16:20 on a reading, not on a measured byte fact.
        ref: FX-W9-03
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/8
  10. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W9-006]
        disposition: fixup_order
        reason: Upheld: the gloss 'indicative form in SBLGNT' at 16:17 is against the staged SBLGNT parsing, which gives an imperative; and 16:20 becomes its own row under class ruling S6-e.
        ref: FX-W9-03
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/15
  11. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-009]
        reason: (the same text as step 7)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/8
  12. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-006]
        reason: (the same text as step 8)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/15
  13. disputes record: stated its reason
        listed_because: ["Rom.16.17-Rom.16.19: the boundary moved", "Rom.16.20-Rom.16.20: the boundary moved", "Rom.16.21-Rom.16.24: the boundary moved", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The reviewer's question went to the boss twice: once as a class question about places where the plan's own sentences pull against each other, and once as an order for this passage. The whole-book ruling later asked whether the disputed places, 16:20 and 16:24 among them, are disclosed alike.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Divided into 16:17-19 and 16:20. Before: 16:17-20.", "reason": "The boss (claude-fable-5-2) ruled for the class: ‘a row departs from a span the strategy names only on a MEASURED byte fact that the strategy's premise is false’. The writer's ground was judged to be a reading: it ‘holds 16:20 on a reading, not on a measured byte fact’. The rival was not called false; it had to be written into the new account. On 16:24 the whole-book ruling found the disclosures compatible: ‘16:20 and 16:24 are sign sites and not difference verses’. It found no disputed status used as a reason for a boundary.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W9.json; Rom/review/landed/ruling_TB_BOOK.json"}
        outcome: The boundary moved. Before: 16:17-20. After: 16:17-19 and 16:20. The passage 16:21-24 kept its span, its close at 16:24 and its confidence. The boundary at 16:20/16:21 did not move; the text before it is now the one-verse blessing.
        before_after: (part of the text of step 13, word for word)
        still_open: What is open first is “whether the first sentence of 16:20 is a benediction or a promise”, which the class ruling leaves open as a rival (routed item ROM-FE-TB-03). Evidence that Paul's other letters close a warning with such a promise would bear on it, but no other letter was staged for this book. The plan also left open whether the staged SBLGNT shows its edition faithfully at 16:24, and a later check of the Greek files asked for the same (routed item ROM-FE-RCPT-LX1-01).
        would_change_it: UNAVAILABLE
        story: The writer kept the warning against troublemakers together with the blessing that follows it, 16:17-20. One reviewer answered that the plan for the book gives the warning as 16:17-19, and allows a blessing to be a passage by itself only where its verse holds nothing else; it was the writer who had noted that the plan also speaks of a 16:20 passage, and who had refused it. The writer's best case was strong: the first sentence of 16:20 is a promise, that God will soon crush Satan under the readers' feet, and a promise can finish a warning. The boss ruled that the plan's naming of the verse stands unless a measured fact shows the plan wrong, and a reading is not such a fact. So 16:20 became a one-verse blessing. Both new accounts say openly that the break follows the plan and not a proof from the words. Still open is whether the first sentence of 16:20 is really a blessing or a promise.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/45
  14. part_boss, claude-fable-5-2: ordered a change [FX-W9-03]
        order: Cut this row to Rom.16.17-Rom.16.19 (closing_appeal) and write a new one-verse row Rom.16.20-Rom.16.20 (benediction) inside parent P38 (class ruling S6-e). For the 16:20 row: expected confidence medium (strategy section 7); disclose the rival that the first sentence of 16:20 is a promise with a future verb that closes the appeal of 16:17-19 (INFERRED), and say the row follows the strategy's disposition, not a measured byte fact against that rival; disclose that 16:20b, the grace clause after RP's mid-verse pilcrow, cannot be split on the verse face; state the far side 16:21 across the plan's parent seam 16:20/16:21. For the 16:17-19 row: state its close at 16:19 from both sides. Keep the C1-R1 statement at 16:17 as it stands (no listed closure is claimed; the plan's parent seam is named). In device_notes at 16:17 replace the gloss 'imperative in RP, indicative form in SBLGNT' with neutral wording: the same verb in a different form in each witness; if the forms are named, name them from the staged parsings (REPORTED), which give an imperative in both witnesses. Renumber chunk_index_in_book.
        exact_spans: ["Rom.16.17-Rom.16.20", "imperative in RP, indicative form in SBLGNT, as I gloss it (INFERRED)"]
        fact: RP 16:20 holds two sentences: the first has the God of peace as subject, and the second is the grace clause. The class ruling S6-e gives closing_appeal as 16:17-19 and 16:20 as its own row, and lets a row depart from it only on a MEASURED byte fact; W9-006 holds 16:20 on a reading. At 16:17 the verb in question carries the parse code V-AAM-2P in the RP parsing (product line 7077) and a second-person plural code with the imperative mood letter in the SBLGNT parsing (product line 14135).
        verse: 16:20
        (tied to this unit by: the wider passage this number meant in the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /fixup_orders/2
  15. measured from the saved versions: BOUNDARY MOVED
        boundary_change: split
        before: ["Rom.16.17-Rom.16.20"]
        after: ["Rom.16.17-Rom.16.19", "Rom.16.20-Rom.16.20"]
        from_version: sp_durable/Rom/writer/draft_rows_combined.jsonl
        to_version: sp_durable/Rom/rows_v1_final.jsonl
        decided in step(s): 6, 7, 8, 9, 10, 11, 12, 13, 14 (none of them names a boundary move in so many words); same change: W9-005
        (tied to this unit by: span overlap between two saved versions)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L88
  16. fix-up_author, claude-opus-5-5 (as launched): changed the text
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
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: The phrase 'both slices cut from the witness files by this lane's builder (MEASURED)' still stands 20 times in the FIXUP rows (5 in W9-001, 2 in W9-002, 2 in W9-003, 6 in W9-004, 3 in W9-005, 0 in W9-006, 2 in W9-007).
        why: Whether a script-cut witness slice is MEASURED or EXTRACTED is a book-wide class question for one sweep; round 1 sent it to the end review and told the fix-up to keep the part's usage. No seam or byte fact depends on the tier word.
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L44
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 17)
        why: (the same text as step 17)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L44
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 17)
        why: (the same text as step 17)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L44
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 17)
        why: (the same text as step 17)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L44
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 17)
        why: (the same text as step 17)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L44
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W9-01]
        ruling: Rom/review/landed/ruling_PB2_W9.json
        tier: TRANSCRIBED
        what: (the same text as step 17)
        why: (the same text as step 17)
        status: open
        (this record speaks of 7 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L44
  language mention (greek_witnesses_differ, device_notes): ...6:20 is a sign site but not a difference verse (from pmarks_Rom.json) (EXTRACTED). At 16:21, outside the row, SBLGNT reads "⸀Ἀσπάζεται ὑμᾶς" (sbl:Rom.16.21) where RP reads "Ἀσπάζονται ὑμᾶς" (rp:Rom.16.21), listed in pmarks_Rom.json ...
  language mention (greek_witnesses_differ, step 5): ...{"field": "device_notes", "old": "imperative in RP, indicative form in SBLGNT", "new": "the same verb in a different form in each witness"}...
  No separate step found for: cross_check, author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

