# W5-010, 11:1-11:2: what the first judge decided on this row

finding: L1-W5-007
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - rev_device_inventory.json citation_sweep_constants.family_role: KAI_EDOTHE 'evidence' (not onset_candidate). strategy_plan_Rev.json cal_no_onset names the onset families (KAI_EDOTHE is not among them) and its verse list does not hold 11:1 (s05_verify.py CAL W5-010 first=11:1 in_cal_no_onset=False).
  - book_strategy_Rev.md section 7: 'At 10:11/11:1: no parent seam; the seer acts on both sides ..., so the chapter number alone would make a seam there ... Expected medium_low at 10:11/11:1'. W5-010 cites the KAI_EDOTHE hit at 11:1 as its WARRANT-onset:near, and W5-009 cites it as WARRANT-close:far, without saying the family carries no onset role; the confidence (medium_low) stays within the strategy's expectation.
disposition: for_fable_end_review
reason: The fact is right (family_role KAI_EDOTHE is evidence; 11:1 is not in cal_no_onset verses_web; work/s3_rows.py) and the row states nothing false: it names the hit and rests the onset on the new object and the speech form with it, at medium_low as section 7 expects. Whether an evidence-role family may stand in a WARRANT-onset entry without its role being said is a wording question of the class, not a byte, row or tier defect.

finding: L1F-W5-009
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W5-010 strongest_rejected_alternative: "It is set aside because 11:3 turns from measuring to the two witnesses, who then stay the subject through 11:13, and book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED)." The turn of subject matter is the judgment that decides the seam 11:2/11:3, which the row itself places inside one speech; it stands under EXTRACTED (s03_flags_tiers.py).
  - The strategy fact holds: section 6, unit_type prophetic_act: 'an act the seer is told to perform (10:8-10:11, 11:1-11:2)'.
disposition: fixup_order
reason: Upheld. The turn of subject matter stands under EXTRACTED beside a strategy fact.

finding: L2O-W5-010
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - Row text: the two witnesses 'then stay the subject through 11:13', inside a sentence tiered EXTRACTED
  - Nominatives of the finite verbs, both witnesses, from the extract: 11:5 rp:Rev.11.5:2 and rp:Rev.11.5:6; 11:7 rp:Rev.11.7:7; 11:10 rp:Rev.11.10:2; 11:11 rp:Rev.11.11:7 and rp:Rev.11.11:22; 11:13 rp:Rev.11.13:6. The grammatical subject changes at each, so the statement fails as grammar, and section 8 rule 6 uses 'new subject' as a grammatical signal
  - No file says it: book_strategy_Rev.md supplies only the example 11:1-11:2. The statement is the writer's reading and INFERRED (section 8 rule 3)
disposition: fixup_order
reason: Upheld as to the tier: the judgment stands under EXTRACTED. The change of "stay the subject" to "stay in view" is wording and goes to the end review with L2O-W5-013.

finding: L2O-W5-011
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - Entry 4 of the list: 'first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)'
  - book_strategy_Rev.md section 8 rule 3 names person among the labels that are INFERRED; that the speech is the same one is also a reading, and the row's own rationale tiers both INFERRED for the same verse
  - Extract rows rp:Rev.11.3:1 (V-FAI-1S) and sbl:Rev.11.3:1 (V- 1FAI-S--) support the person at REPORTED
disposition: for_fable_end_review
reason: Every boundary_evidence_refs entry of the part closes its quotation and gloss with one tier word for the slice, and many glosses carry a reading (this entry's person label among them). Whether an entry may carry a second tier word is a question of the entry grammar for the whole part and campaign, which this lane cannot settle or correct exactly; the row's rationale already tiers the same reading INFERRED.
