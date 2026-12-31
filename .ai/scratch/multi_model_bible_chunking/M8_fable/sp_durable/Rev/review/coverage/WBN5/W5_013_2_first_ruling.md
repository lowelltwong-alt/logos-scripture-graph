# W5-013, 11:14-11:14: what the first judge decided on this row

finding: L1-W5-012
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - W5-013 boundary_rationale joins an extracted fact (11:14 is among the strategy's expected one-verse candidates: book_strategy_Rev.md granularity paragraph, confirmed by s05_verify.py) to the writer's purpose ('so that the row claims nothing about how far the second woe reaches') under one tier word, EXTRACTED; the purpose is the writer's reasoning, not a reading of a file.
  - book_strategy_Rev.md section 8 rule 3 (tier per claim).
disposition: fixup_order
reason: Upheld. The purpose clause is the row's reasoning and stands under EXTRACTED.

finding: L1F-W5-012
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - W5-013 boundary_rationale: "book_strategy_Rev.md lists 11:14 among its one-verse candidates, and the notice stands alone here so that the row claims nothing about how far the second woe reaches (EXTRACTED)." The purpose clause is the row's own reason for its shape and is INFERRED; it stands under EXTRACTED (s03_flags_tiers.py).
  - The strategy fact holds: section 6 (line 229): 'the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21'.
disposition: fixup_order
reason: Upheld; see L1-W5-012.

finding: L1F-W5-013
by: L1F
kind: CONCERN
field: unit_type
objection:
  - unit_type is vision_report; book_strategy_Rev.md section 6 defines it as 'a first-person report of what was seen'. Rev_rp.txt Rev.11.14 opens Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν (rp:Rev.11.14) and holds no first-person seeing or hearing form (s02_checks.py: none in span); rev_device_inventory.json files only WOE and WOE_DEPARTED there.
  - The row says so itself in device_notes: 'The unit type chosen here is ASSUMED, since no type in the list is made for a notice (ASSUMED).'
  - The other woe notice, 9:12, takes the type of the septet_member row it closes (W5-006), so the two WOE_DEPARTED verses of the section 5 register carry two different unit types in this part.
disposition: for_fable_end_review
reason: The fact holds: no first-person seeing or hearing form stands at 11:14 in either witness and the row itself tiers its type ASSUMED. No value of the section 6 list is made for a notice, so no exact correction exists and no writer can supply one; choosing among the listed types or adding one is a ruling on the strategy's vocabulary.

finding: L2-W5-009
by: L2
kind: CONCERN
field: unit_type
objection:
  - book_strategy_Rev.md section 6 (copied in the brief): vision_report is 'a first-person report of what was seen'
  - layer scan of every word row of Rev.11.14 in both witnesses (s04_build.py): tokens with parse_decoded person 1st: 0; verb tokens: rp:Rev.11.14:4[V-2AAI-3S], rp:Rev.11.14:9[V-2AMM-2S], rp:Rev.11.14:10[V-PNI-3S], sbl:Rev.11.14:4[V- 3AAI-S--], sbl:Rev.11.14:10[V- 3PMI-S--] (REPORTED); neither witness has a first-person form or a seeing verb in the verse
  - rev_device_inventory.json citation_sweep_constants: VISION_PAIRS and AUDITION_PAIRS do not hold 11:14 (s02_dossier.py); the row's own device_notes says 'The unit type chosen here is ASSUMED, since no type in the list is made for a notice'
  - the Greek of the verse does not meet the type's definition; the sibling notice at 9:12 sits inside a septet_member row, so the two notices carry different types
disposition: for_fable_end_review
reason: Same matter as L1F-W5-013: the type does not fit a notice, the row says so at ASSUMED, and the list offers no fitting value.
