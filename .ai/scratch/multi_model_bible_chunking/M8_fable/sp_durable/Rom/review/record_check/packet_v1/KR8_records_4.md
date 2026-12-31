# KR8: records, file 4 of 7

## W9-004, Romans 16:3-16:16 (its view goes on)

        checks: [{"step": "1 seam from both sides", "result": "Opening 16:15/16:16: a change of the imperative's object and an added third-person greeting, \"Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι τοῦ χριστοῦ.\" (rp:Rom.16.16); no C1 issue (16:16 is not on the list). Closing 16:16/16:17: the parent seam, APPEAL with VOCATIVE \"Παρακαλῶ δὲ ὑμᾶς, ἀδελφοί,\" (rp:Rom.16.17)."}, {"step": "2 devices", "result": "philema_hagion, greeting_aspasasthe and greeting_aspazontai all hit RP 16:16 (confirmed)."}, {"step": "3 voice extent", "result": "Paul's command, then the churches' greeting reported in the third person; no contested extent."}, {"step": "4 citations and catenae", "result": "None."}, {"step": "5 parents, typing, granularity, confidence", "result": "A one-verse row that is neither doxology, benediction nor thesis: outside section 6's allowance (finding L1-W9-008), justified by a misstatement of section 6 (finding L1-W9-007); medium_low and frontier flag set."}, {"step": "6 disputed passages and reception", "result": "None at 16:16."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Greek quotations verified; sign site 16:16 listed bare; difference verse 16:16 disclosed with the SBLGNT slice."}]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /rows_checked/4
   5. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "18 token-cited Greek quotations, from 16:3 to 16:16, each an exact substring of the verse it cites, the two forms of the name at 16:7 included (RP \"Ἰουνίαν\", SBLGNT \"⸀Ἰουνίαν\": the same letters and the same accent, the SBLGNT one behind a sign; code points printed by s2_checks.py)."}, {"step": "2 Witness differences", "result": "Sign verses 16:5, 16:6, 16:7, 16:8, 16:11, 16:14 listed and equal to pmarks; difference verses 16:5, 16:6, 16:7, 16:8, 16:14 each have an sbl: reading; 16:11 is rightly a sign site only. 16:7 is a difference verse through its last verb, not through the name, and the row says exactly that. No rival is rejected on a word SBLGNT lacks: the 16:7/16:8 rival names 'a region' where the witnesses differ at 16:5."}, {"step": "3 Numbering and zones", "result": "Span Rom.16.3-Rom.16.15 on the WEB face, 13 verses. No token names 14:24, 14:25, 14:26 or 16:25 (s2_checks.py zone scan over the whole row: no hit); every rp: and sbl: token names a verse that witness prints."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 16:2/16:3: bears (see W9-003). Close 16:15/16:16: 16:16 opens with the same imperative form that heads 16:6-16:15, which tells against a seam; its object \"ἀλλήλους\" is a reciprocal pronoun and a third-person form follows inside the verse, which is the change of kind strategy section 6 names. The Greek is weak here and the rows grade it so (W9-005 medium_low)."}, {"step": "5
~ Marks", "result": "RP pilcrow at 16:3, none at 16:4-16:16; WEB start at 16:3 only in the span and a WEB footnote mark at 16:14 (pmarks). All stated correctly."}, {"step": "6 The lexical layer", "result": "16:3 and 16:16 head on the same form: rom_parsing lines 6867 and 7047 (V-ADM-2P) with SBLGNT twins 13924 and 14104. The name at 16:7: line 6926 (RP, N-ASF) and line 13983 (SBLGNT, code 'N- ----ASF-'), the twins agreeing on gender; the lemma values differ after NFC (rom_lemma lines 6926 and 13983), which is two editions' lemma conventions and no textual difference; both carry key G2458 (SBLGNT number INFERRED). No contested_keys or alternative_parses field on either token. The row rests nothing on the gender, and this check chooses no reading."}, {"step": "7 Tiers on Greek claims", "result": "greeting_aspasasthe holds 16:3 and 16:5-16:16 in both witnesses and thanksgiving_eucharisto holds 16:4 (rom_device_inventory.json): EXTRACTED stands. One REPORTED tag covers a sourced claim and an unsourced one (finding L2-W9-005). 5 MEASURED tags on slices (finding L2-W9-007)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /rows_checked/3
   6. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "4 token-cited Greek quotations, all at 16:16, each an exact substring of the verse it cites, and the refs-entry runs at 16:16 and 16:17 likewise; the SBLGNT reading of 16:16 is quoted with its sign."}, {"step": "2 Witness differences", "result": "Sign verse 16:16 listed and equal to pmarks; 16:16 is a difference verse (SBLGNT adds one word before the genitive) and the reading is disclosed. The words the one-verse row rests on, \"Ἀσπάσασθε ἀλλήλους\" and \"Ἀσπάζονται\", stand in both witnesses."}, {"step": "3 Numbering and zones", "result": "Span Rom.16.16-Rom.16.16 on the WEB face, 1 verse, written X-X. No token names 14:24, 14:25, 14:26 or 16:25 (s2_checks.py zone scan over the whole row: no hit); every rp: and sbl: token names a verse that witness prints."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 16:15/16:16: weak, as in W9-004 (the same imperative form; only its object changes). Close 16:16/16:17: a third-person greeting ends the verse and 16:17 opens with the appeal formula and a vocative: the Greek bears the seam, which is the parent seam."}, {"step": "5 Marks", "result": "No RP pilcrow at 16:16, one at 16:17; WEB start at 16:17 (pmarks). Stated correctly; the absence at 16:16 is not used as counter-evidence."}, {"step": "6 The lexical layer", "result": "rom_parsing line 7047 (V-ADM-2P), line 7048 (reciprocal pronoun, C-APM) and line 7052 (V-PNI-3P), all REPORTED, support the row's reading: a
~ second-person imperative with a reciprocal object, then a third-person indicative."}, {"step": "7 Tiers on Greek claims", "result": "philema_hagion, greeting_aspasasthe and greeting_aspazontai hold 16:16 in both witnesses: EXTRACTED stands. The EXTRACTED claim about a 'review prompt' names strategy section 6, which does not hold those words (finding L2-W9-008). 1 MEASURED tag on slices (finding L2-W9-007)."}]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /rows_checked/4
   7. L1, claude-opus-5-5: OBJECTED [L1-W9-006]
        kind: DEFECT
        tier: tier
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "and the phrase \"ἐπίσημοι ἐν τοῖς ἀποστόλοις,\" (rp:Rom.16.7) is read by some as counting the pair among the apostles and by others as saying the apostles held them in esteem (as a divided reading in strategy sections 7 and 8) (REPORTED)", "new": "and the strategy lists 16:7 as a divided reading (strategy sections 7 and 8) (REPORTED), while the description here of the phrase \"εἰσιν ἐπίσημοι ἐν τοῖς\" (rp:Rom.16.7), read by some as counting the pair among the apostles and by others as saying the apostles held them in esteem, rests on no staged source (ASSUMED)"}
        evidence: ["book_strategy_Rom.md section 7 supports the accent point at 16:7 (RP \"Ἰουνίαν\" (rp:Rom.16.7), SBLGNT \"⸀Ἰουνίαν\" (sbl:Rom.16.7)) and section 8 rule 7 names 16:7 as divided; neither describes readings of \"εἰσιν ἐπίσημοι ἐν τοῖς\" (rp:Rom.16.7)", "the description of that phrase's two readings has no staged source, so REPORTED is other than its evidence (section 8 rule 8; OW-18)"]
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /findings/5
   8. L1, claude-opus-5-5: OBJECTED [L1-W9-007]
        kind: DEFECT
        tier: row
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "a one-verse row other than a doxology, benediction or thesis is a review prompt (strategy section 6) (EXTRACTED)", "new": "strategy section 6 allows a one-verse row only for a doxology, a benediction or the thesis (EXTRACTED), and 16:16 is none of these (INFERRED)"}
        evidence: ["book_strategy_Rom.md section 6 (binding, copied in the brief): 'a one-verse row is allowed for a doxology, a benediction or the thesis'; it calls no other one-verse row a review prompt", "the row restates a restriction as a prompt and tags the restatement EXTRACTED; its own justification for existing rests on that restatement"]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /findings/6
   9. L1, claude-opus-5-5: OBJECTED [L1-W9-008]
        kind: CONCERN
        tier: row
        field: span
        evidence: ["16:16 holds \"Ἀσπάσασθε ἀλλήλους ἐν φιλήματι ἁγίῳ.\" (rp:Rom.16.16) and \"Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι τοῦ χριστοῦ.\" (rp:Rom.16.16): a command and a third-person greeting, neither a doxology, a benediction nor the thesis", "section 6 both restricts one-verse rows to those three kinds and names 16:16 as the place where the greeting run changes kind; since 16:16/16:17 is a parent seam, a split at 16:16 can only make a one-verse row, so the strategy is in tension with itself here", "section 5 describes P37 as ending on the holy-kiss command and the churches' greeting at 16:16, a closing item of the greeting run, which on the literary-form reading supports the merge rival 16:3-16:16 that the row itself calls strong"]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W9.json /findings/7
  10. L2, claude-fable-5-2: OBJECTED [L2-W9-005]
        kind: CONCERN
        tier: tier
        field: device_notes
        evidence: ["Row text tiers two claims with one REPORTED 'as a divided reading in strategy sections 7 and 8': that the accent decides the gender of the name at 16:7, and that the phrase after it is read by some as counting the pair among the apostles and by others as the apostles' esteem of them.", "book_strategy_Rom.md line 177 (section 7) reports the first claim ('the accent is what a masculine or feminine reading turns on'); neither line 177 nor line 195 (section 8 rule 7) states the two readings of the phrase. The second claim has no staged source, and the row says no reception source is staged.", "../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl line 2102 (key G1978) stores only the adjective's lexicon senses ('notable, illustrious: Rom.16:7', TBESG, REPORTED); no pinned output reports either reading of the phrase."]
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /findings/4
  11. L2, claude-fable-5-2: OBJECTED [L2-W9-008]
        kind: CONCERN
        tier: tier
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "is a review prompt (strategy section 6) (EXTRACTED)", "new": "is a review prompt (from the writer brief; strategy section 6 allows a one-verse row for a doxology, a benediction or the thesis) (EXTRACTED)"}
        evidence: ["Row text: 'a one-verse row other than a doxology, benediction or thesis is a review prompt (strategy section 6) (EXTRACTED)'.", "book_strategy_Rom.md section 6 says only that 'a one-verse row is allowed for a doxology, a benediction or the thesis' and that the greeting run is split 'only where the greeting changes kind, as at 16:16'. The words 'a review prompt, not a rule' stand in writer_lanes/BRIEF_W.template.md lines 123-124. The EXTRACTED claim names the wrong source. Outside the Greek lens; recorded because both files are pinned and the bytes settle it."]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W9.json /findings/7
  12. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W9.json
        why: PB2 accepts part W9 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/80
  13. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-006]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. W9-004 device_notes now splits the 16:7 note into four tiered claims: the two witness slices EXTRACTED, the rule 7 listing EXTRACTED, the strategy section 7 statement on the accent REPORTED, the description of the phrase after the names ASSUMED, and no reception source UNAVAILABLE. No reading is adopted.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/5
  14. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-007]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. The one-verse row at 16:16 is removed and its claim that such a row is a review prompt is carried nowhere (string sweep: no row holds 'review prompt'). W9-004 now states strategy section 6's restriction as the strategy words it (line 163).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/6
  15. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-008]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. W9-004 now spans 16:3-16:16, the whole of parent P37, and records the change of kind at 16:16 inside the row (order FX-W9-01, class ruling S6-c). The greeting stem stands in every verse of 16:3-16:16 except 16:4 and twice at 16:16, in both witnesses.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/7
  16. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-005]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. Same remedy as L1-W9-006: one tier word no longer covers two claims at 16:7.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/14
  17. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-008]
        disposition: dismissed
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. The row that carried the claim is removed and the claim is carried nowhere (see L1-W9-007).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /rulings/17
  18. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W9-006]
        disposition: fixup_order
        reason: Upheld under class R: the reception note at 16:7 is split by tier when the row is rewritten for the merge.
        ref: FX-W9-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/5
  19. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W9-007]
        disposition: fixup_order
        reason: Upheld: the 16:16 material is written into the merged greeting row with its change of kind recorded inside; the one-verse row is removed (FX-W9-02).
        ref: FX-W9-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/6
  20. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W9-008]
        disposition: fixup_order
        reason: Upheld under class ruling S6-c: a one-verse greeting row at 16:16 is refused and merges into the greeting row before it. A span changes, so this is an order and not a correction.
        ref: FX-W9-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/7
  21. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W9-005]
        disposition: fixup_order
        reason: Upheld: the 16:7 note is split by tier in the rewritten greeting row; the name is sliced from each witness and no reading is adopted.
        ref: FX-W9-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/14
  22. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W9-008]
        disposition: fixup_order
        reason: Same defect as L1-W9-008: the one-verse 16:16 row merges into the greeting row.
        ref: FX-W9-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /rulings/17
  23. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-006]
        reason: (the same text as step 13)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/5
  24. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-007]
        reason: (the same text as step 14)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/6
  25. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W9-008]
        reason: (the same text as step 15)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/7
  26. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-005]
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. Same remedy as L1-W9-006: one tier word no longer covers two claims at 16:7.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/14
  27. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W9-008]
        reason: Resolved by the FIXUP rows (sha256 9616aabb...daadc); re-measured by work/s3.py on the pinned files. The row that carried the claim is removed and the claim is carried nowhere (see L1-W9-007).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W9.json /dismissed/16
  28. disputes record: stated its reason
        listed_because: ["Rom.16.17-Rom.16.19: the boundary moved", "Rom.16.3-Rom.16.16: the boundary moved", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The first reviewer sent the conflict inside the plan up to the boss; the other only gave the true source of the softer rule. The question was whether “section 6's 'as at 16:16' licenses this one-verse row”.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Joined into one passage, 16:3-16, at medium confidence. Before: 16:3-15 and 16:16.", "reason": "The boss (claude-fable-5-2) answered: ‘The one-verse limit governs: a one-verse row is for a doxology, a benediction or the thesis only. 'As at 16:16' names where the greeting changes kind; it does not license a one-verse row’. The order for the passage gave the fact behind it: in RP the greeting word ‘stands in every verse of 16:3-16:16 except 16:4, and twice in 16:16’.", "evidence": "Rom/review/landed/ruling_PB_W9.json; Rom/review/landed/ruling_TB_BOOK.json"}
        outcome: The boundary moved. Before: 16:3-15 and 16:16. After: 16:3-16 at medium confidence, where the one-verse passage had stood at fairly low. The boundary 16:16/16:17, where Παρακαλῶ δὲ ὑμᾶς (16:17, RP) ("now I urge you") opens the warning, is the plan's own and did not move.
        before_after: (part of the text of step 28, word for word)
        still_open: The wording of the plan, “section 6's 'as at 16:16' against its own one-verse limit”, waits for its next version (routed item ROM-FE-TB-03). Whether the plan's grade for the break before 16:17 may stand, since nothing on the list of closing signs stands in the verse before, is routed item ROM-FE-TB-01; the first reviewer had put this to the boss among the open doubts, and the second had noted it too.
        would_change_it: UNAVAILABLE
        story: After thirteen verses of greetings to named people, 16:16 tells the readers to greet one another with a holy kiss, and adds a greeting from the churches. The writer gave that verse a passage of its own, because the kind of greeting changes there. One reviewer replied that the plan allows a one-verse passage only for a hymn of praise, a blessing or the letter's theme sentence, and 16:16 is none of these. The other reviewer showed that the writer had quoted the plan for a softer rule that stands in a different file. The writer's best case was the plan itself, which names 16:16 as the place where the greetings change. The boss ruled that the limit on one-verse passages wins and that the change is to be noted inside the list. The greetings now run unbroken from 16:3 to 16:16, and the plan's two sentences still need to be made to agree.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/44
  29. part_boss, claude-fable-5-2: ordered a change [FX-W9-01]
        order: Extend this row to Rom.16.3-Rom.16.16, the whole of parent P37, and rewrite its fields from the bytes (class ruling S6-c: a one-verse greeting row at 16:16 is refused and merges into the greeting row before it). Inside the row record the change of kind at 16:16: a second-person plural command to greet one another, then a third-person greeting from the churches, both on the greeting stem of the list. State the close from both sides: near side 16:16, far side the appeal with vocative at 16:17 across the plan's parent seam 16:16/16:17. Carry over from W9-005 the SBLGNT disclosure and the sign site at 16:16. Do not carry over the claim that a one-verse row is a review prompt. At 16:7 split the tiers of the reception note under class R: the division is listed by strategy section 8 rule 7 (EXTRACTED); what the strategy itself says of the accent is REPORTED with strategy section 7 named; any description of the two readings of the phrase after the names beyond the strategy's words is ASSUMED and names no tradition, or is dropped; keep the statement that no reception source is staged (UNAVAILABLE). Adopt no reading. Confidence not above medium.
        exact_spans: ["Rom.16.3-Rom.16.15", "The accusative name at 16:7 reads \"Ἰουνίαν\" (rp:Rom.16.7) in RP and \"⸀Ἰουνίαν\" (sbl:Rom.16.7) in SBLGNT (EXTRACTED); the accent decides whether the name is read as feminine or masculine, and the phrase \"ἐπίσημοι ἐν τοῖς ἀποστόλοις,\" (rp:Rom.16.7) is read by some as counting the pair among the apostles and by others as saying the apostles held them in esteem (as a divided reading in strategy sections 7 and 8) (REPORTED), and because no reception source is staged the attribution to particular traditions is not available here (UNAVAILABLE)."]
        fact: Strategy section 5 gives P37 as 16:3-16:16. In RP the greeting stem stands in every verse of 16:3-16:16 except 16:4, and twice in 16:16, whose two sentences are a second-person plural command and a third-person greeting. 16:7 is on the strategy's rule 7 list; the accusative name there is printed with an SBLGNT sign in Rom_sbl.txt and without one in Rom_rp.txt.
        verse: 16:16
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /fixup_orders/0
  30. part_boss, claude-fable-5-2: ordered a change [FX-W9-02]
        order: Remove this row. Its one verse, 16:16, is carried by W9-004 under FX-W9-01 (class ruling S6-c: a one-verse row is kept only for a doxology, a benediction or a thesis). Renumber chunk_index_in_book for the rows after it.
        exact_spans: ["Rom.16.16-Rom.16.16", "a one-verse row other than a doxology, benediction or thesis is a review prompt (strategy section 6) (EXTRACTED)"]
        fact: W9-005 is a one-verse greeting_list row at 16:16 inside parent P37 (16:3-16:16); 16:16 is neither a doxology, a benediction nor a thesis.
        verse: 16:16
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/ruling_PB_W9.json /fixup_orders/1
  31. measured from the saved versions: BOUNDARY MOVED
        boundary_change: merged
        before: ["Rom.16.3-Rom.16.15", "Rom.16.16-Rom.16.16"]
        after: ["Rom.16.3-Rom.16.16"]
        from_version: sp_durable/Rom/writer/draft_rows_combined.jsonl
        to_version: sp_durable/Rom/rows_v1_final.jsonl
        decided in step(s): 13, 18, 19, 20, 21, 22, 23
        (tied to this unit by: span overlap between two saved versions)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L86
  32. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: span
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: Rom.16.3-Rom.16.15
        after: Rom.16.3-Rom.16.16
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/6
  33. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: boundary_rationale
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: Onset, near side: 16:2 ends the commendation on its grounding gar clause (INFERRED) at the parent seam 16:2/16:3 (from plan) (EXTRACTED). Onset, far side: 16:3 opens the second-person GREETING imperative, "Ἀσπάσασθε Πρίσκαν καὶ Ἀκύλαν" (rp:Rom.16.3) (GREETING verse list holds 16:3) (EXTRACTED); an RP pilcrow stands at 16:3 and informs only (from pmarks_Rom.json) (EXTRACTED). Interior: the same imperative heads or recurs in every verse from 16:5 to 16:15 (GREETING verse list holds 16:3 and 16:5 to 16:15) (EXTRACTED), each with a named person or household and a short relation tag (INFERRED); 16:4 is a relative clause on Prisca and Aquila and carries a thanksgiving verb, "μόνος εὐχαριστῶ," (rp:Rom.16.4), inside that clause, which opens nothing (INFERRED), and the formula hit is listed in rom_device_inventory.json (EXTRACTED) and its role here is my reading (INFERRED). Close, near side: 16:15 ends the run of greetings to named persons with a group, "τοὺς σὺν αὐτοῖς πάντας ἁγίους." (rp:Rom.16.15) (INFERRED). Close, far side: 16:16 changes the kind of greeting, to a reciprocal command, "Ἀσπάσασθε ἀλλήλους ἐν φιλήματι ἁγίῳ." (rp:Rom.16.16), and then a third-person greeting from the churches, "Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι τοῦ χριστοῦ." (rp:Rom.16.16) (from the RP bytes) (INFERRED), the reciprocal phrase being the inventory's philema_hagion formula at 16:16 (EXTRACTED). Strategy section 6 names 16:16 as the place where the greeting changes kind (EXTRACTED). 16:5,
~ 16:6, 16:7, 16:8 and 16:14 are difference verses whose SBLGNT readings are named in device_notes (EXTRACTED). This row is 13 verses, above the expected two to eight: it is one unit because the single imperative formula runs unbroken and no text signal inside it changes the kind of greeting (INFERRED).
        after: Onset, near side: 16:2 ends the commendation on its grounding gar clause (INFERRED) at the parent seam 16:2/16:3 (from plan) (EXTRACTED). Onset, far side: 16:3 opens on the GREETING formula, "Ἀσπάσασθε Πρίσκαν καὶ Ἀκύλαν" (rp:Rom.16.3) (GREETING verse list holds 16:3) (EXTRACTED), a second-person plural command (INFERRED); an RP pilcrow stands at 16:3 and informs only (from pmarks_Rom.json) (EXTRACTED). The row is the whole of parent P37 (from plan) (EXTRACTED). Interior: the greeting stem stands in every verse from 16:3 to 16:16 except 16:4, in both witnesses (MEASURED); from 16:3 to 16:15 each greeting goes to a named person, a household or a group, most with a short relation tag (INFERRED); 16:4 is a relative clause on Prisca and Aquila and carries a thanksgiving verb, "μόνος εὐχαριστῶ," (rp:Rom.16.4), inside that clause, which opens nothing (INFERRED), and the formula hit is listed in rom_device_inventory.json (EXTRACTED). Change of kind inside the row: 16:16 first gives a second-person plural command to greet one another, "Ἀσπάσασθε ἀλλήλους ἐν φιλήματι ἁγίῳ." (rp:Rom.16.16) (the inventory's philema_hagion formula) (EXTRACTED), whose object is the addressees themselves (INFERRED), and then a third-person greeting from the churches, "Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι τοῦ χριστοῦ." (rp:Rom.16.16) (greeting_aspazontai formula hit) (EXTRACTED), the person of each verb being my reading (INFERRED); both sentences stand on the greeting stem of the list, which occurs
~ twice at 16:16 (MEASURED). Strategy section 6 names 16:16 as the place where the greeting changes kind (EXTRACTED); the change is recorded here and opens no row, because 16:16 alone would be a one-verse row and holds none of the three kinds strategy section 6 allows at that length, a doxology, a benediction or the thesis (INFERRED). Close, near side: 16:16 ends the greeting run on the greeting sent by the churches (INFERRED). Close, far side: 16:17 opens the APPEAL formula with VOCATIVE, "Παρακαλῶ δὲ ὑμᾶς, ἀδελφοί," (rp:Rom.16.17) (APPEAL and VOCATIVE verse lists hold 16:17) (EXTRACTED), a turn from greeting to warning (INFERRED), across the plan's parent seam 16:16/16:17 (from plan) (EXTRACTED). 16:5, 16:6, 16:7, 16:8, 16:14 and 16:16 are difference verses whose SBLGNT readings are named in device_notes (EXTRACTED). This row is 14 verses, above the expected two to eight: it is one unit because one greeting stem runs through it and the only change of kind stands in its last verse (INFERRED).
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/7
  34. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: boundary_evidence_refs
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: ["rp:Rom.16.3 (GREETING imperative Ἀσπάσασθε Πρίσκαν καὶ Ἀκύλαν; onset) (EXTRACTED)", "rp:Rom.16.4 (thanksgiving_eucharisto formula hit μόνος εὐχαριστῶ, inside a relative clause; row-internal) (EXTRACTED)", "rp:Rom.16.15 (close: last greeting to named persons) (INFERRED)", "rp:Rom.16.16 (far side: reciprocal command and third-person greeting Ἀσπάσασθε ἀλλήλους ἐν φιλήματι ἁγίῳ.) (EXTRACTED)"]
        after: ["rp:Rom.16.3 (GREETING formula Ἀσπάσασθε Πρίσκαν καὶ Ἀκύλαν; onset) (EXTRACTED)", "rp:Rom.16.4 (thanksgiving_eucharisto formula hit μόνος εὐχαριστῶ, inside a relative clause; row-internal) (EXTRACTED)", "rp:Rom.16.15 (last greeting to named persons; row-internal) (INFERRED)", "rp:Rom.16.16 (philema_hagion formula Ἀσπάσασθε ἀλλήλους ἐν φιλήματι ἁγίῳ. and greeting_aspazontai formula Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι τοῦ χριστοῦ.; change of kind inside the row, and near side of the close) (EXTRACTED)", "rp:Rom.16.17 (far side of the close: APPEAL formula with VOCATIVE Παρακαλῶ δὲ ὑμᾶς, ἀδελφοί,) (EXTRACTED)"]
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/8
  35. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: strongest_rejected_alternative
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: A row seam at 16:7/16:8: the greetings of 16:3-7 carry long relation clauses that tie the persons to Paul's own history (fellow workers, the first convert of a region, kin and fellow prisoners), while 16:8-15 carry short tags (from the RP bytes) (INFERRED). Rejected because the change is one of length and content, not of formula or speech act, and strategy section 6 warns that splitting the greeting run except where the kind of greeting changes is an over-split (from strategy section 6) (EXTRACTED). The merge rival, one row for the whole parent 16:3-16:16, is weighed in W9-005 (INFERRED).
        after: Two rows, 16:3-16:15 and 16:16 alone, with an edge where the greeting changes kind: 16:16 turns to a command whose object is the addressees themselves and adds a greeting sent by the churches (INFERRED), and strategy section 6 names 16:16 as a place where the run may be split (EXTRACTED). Rejected because the second row would be one verse and holds no doxology, no benediction and not the thesis, the kinds strategy section 6 allows as a one-verse row (EXTRACTED), and because 16:16 keeps the greeting stem of the list (MEASURED) and reads as the closing item of one greeting run (INFERRED). A second rival, a row seam at 16:7/16:8: the greetings of 16:3-7 carry long relation clauses that tie the persons to Paul's own history (fellow workers, the first convert of a region, kin and fellow prisoners), while 16:8-15 carry short tags (from the RP bytes) (INFERRED). Rejected because the change is one of length and content, not of formula or speech act, and strategy section 6 warns that splitting the greeting run except where the kind of greeting changes is an over-split (from strategy section 6) (EXTRACTED). 
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/9
  36. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: observed_substrate_signals
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: ["GREETING (16:3, 16:5-16:15) (EXTRACTED)", "thanksgiving_eucharisto formula hit (16:4, row-internal) (EXTRACTED)", "RP pilcrow at 16:3 (EXTRACTED)", "SBLGNT sign sites (EXTRACTED)", "RP/SBLGNT difference verses (EXTRACTED)", "divided reception at 16:7 (EXTRACTED)"]
        after: ["GREETING (16:3, 16:5-16:16) (EXTRACTED)", "philema_hagion formula (16:16, row-internal) (EXTRACTED)", "greeting_aspazontai formula (16:16, row-internal) (EXTRACTED)", "thanksgiving_eucharisto formula hit (16:4, row-internal) (EXTRACTED)", "APPEAL and VOCATIVE (16:17, far side) (EXTRACTED)", "RP pilcrow at 16:3 (EXTRACTED)", "RP pilcrow at 16:17 (far side) (EXTRACTED)", "SBLGNT sign sites (EXTRACTED)", "RP/SBLGNT difference verses (EXTRACTED)", "divided reception at 16:7 (EXTRACTED)"]
        -> sp_durable/Rom/review/landed/fixup_W9_changes.json /changes/10
  37. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: device_notes
        order: FX-W9-01
        evidence: work/build.py measure.json: greeting stem in RP and SBLGNT 16:3-16:16 at every verse but 16:4, twice at 16:16; strategy sections 5, 6, 7, 8 read; inventory verse lists
        before: Mark disclosure set (from pmarks_Rom.json) (EXTRACTED): an RP pilcrow at 16:3, the front seam, with no interior RP pilcrow and none at 16:16 (EXTRACTED). The WEB extract starts a paragraph at 16:3 only in this span and carries a footnote mark at 16:14 (EXTRACTED), and neither drives a seam (INFERRED). SBLGNT sign-site verses in this span, as bare locations: 16:5, 16:6, 16:7, 16:8, 16:11, 16:14 (from pmarks_Rom.json sbl_variant_sites) (EXTRACTED); a sign marks a variant site only and drives no seam here (INFERRED). At 16:5 RP reads "ἀπαρχὴ τῆς Ἀχαΐας" (rp:Rom.16.5) and SBLGNT reads "ἀπαρχὴ τῆς ⸀Ἀσίας" (sbl:Rom.16.5): the region named for the first fruits differs, as I gloss it (INFERRED), listed in pmarks_Rom.json rp_sbl_differences (EXTRACTED), both slices cut from the witness files by this lane's builder (MEASURED). At 16:6 RP reads "εἰς ἡμᾶς." (rp:Rom.16.6) and SBLGNT reads "εἰς ⸀ὑμᾶς." (sbl:Rom.16.6): first against second person plural pronoun, as I gloss it (INFERRED), listed in pmarks_Rom.json rp_sbl_differences (EXTRACTED), both slices cut from the witness files by this lane's builder (MEASURED). At 16:7 RP reads "πρὸ ἐμοῦ γεγόνασιν" (rp:Rom.16.7) and SBLGNT reads "πρὸ ἐμοῦ ⸀γέγοναν" (sbl:Rom.16.7): the perfect verb form differs, as I gloss it (INFERRED), listed in pmarks_Rom.json rp_sbl_differences (EXTRACTED), both slices cut from the witness files by this lane's builder (MEASURED). At 16:8 RP reads "Ἀμπλίαν" (rp:Rom.16.8) and SBLGNT reads
