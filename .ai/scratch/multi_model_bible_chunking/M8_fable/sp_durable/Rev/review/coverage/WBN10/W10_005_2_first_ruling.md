# W10-005, 22:6-22:7: what the first judge decided on this row

finding: L1-W10-006
by: L1
kind: DEFECT
field: boundary_evidence_refs
objection:
  - rev_device_inventory.json citation_sweep_constants family_role: BEATITUDE onset_candidate (s3_check.py, MEASURED); book_strategy_Rev.md §2 device table: BEATITUDE 'opens no parent ... the other five are interior' (EXTRACTED).
  - That the beatitude at Rev.22.7 closes the coming saying is the row's reading of 'Μακάριος ὁ τηρῶν' (Rev_rp.txt, Robinson-Pierpont, Unlicense), not a fact any pinned file states, so EXTRACTED is stronger than its evidence (§8 rule 3).
  - Entry 4 of boundary_evidence_refs; the rationale's matching sentence keeps EXTRACTED only for the listing, which is right.
disposition: correction
reason: W10-005 refs entry 4 says the BEATITUDE of 22:7 (Μακάριος ὁ τηρῶν) 'closes the coming saying' under EXTRACTED. The inventory lists the family at 22:7 (BEATITUDE_PAIRS [22, 7]) with the role onset_candidate (family_role; work/s4.py); that it closes here is the row's reading, INFERRED under §8 rule 3. Correction 8 states the role the file gives and carries INFERRED as the entry's one tier word. L1's two-tier wording was not taken, to keep one tier word per entry.

finding: L1-W10-008
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - strategy_plan_Rev.json cal_no_onset.rule: a formula of the onset families 'may open a ROW when it stands at the head of its verse and the row before it has closed ... the device alone never decides' (EXTRACTED).
  - The rival is the whole transition parent P37 (22:6-22:9, strategy_plan_Rev.json parents); the rejection sentence rests on list membership only, while the near side (the beatitude ending 22:7) and the RP pilcrow at 22:8 (pmarks_Rev.json) stand in the row's own rationale.
disposition: for_fable_end_review
reason: W10-005 strongest_rejected_alternative rejects one row 22:6-22:9 (the whole of P37) on the cal_no_onset list membership of 22:8 alone. No fact is wrong: 22:8 opens with Κἀγὼ Ἰωάννης at the head of the verse (KAGO_IOANNES_PAIRS [22, 8]), RP has a pilcrow at 22:8, and the verse turns to first-person narration. But strategy_plan_Rev.json's own rule says the device alone never decides, and the other grounds stand only in the rationale. Adding them to this field is authored argument, not an exact fix. One sentence naming the beatitude close of 22:7 and the pilcrow would settle it. The seam itself stands; see seam_decision_22:7_22:8.

finding: L2-W10-009
by: L2
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - W10-005 strongest_rejected_alternative, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'A row 22:6-22:9 was also weighed and rejected because 22:8 carries a first-person self-naming that the cal_no_onset list of strategy_plan_Rev.json names as an onset verse (EXTRACTED).' Layer rows: rp:Rev.22.8:0 parse_code=P-1NS-K tier REPORTED (A:REV.csv); sbl:Rev.22.8:0 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:1 parse_code=N-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.8:1 parse_code=N- ----NSM- tier REPORTED (B:87-Re-morphgnt.txt).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: strongest_rejected_alternative calls the head of 22:8 'a first-person self-naming' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.8:0 is parsed P-1NS-K at REPORTED (work/s5.py), agreeing with the label. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-004
by: L2O
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.22.6 opens Καὶ λέγει μοι and Rev.22.9 opens Καὶ λέγει μοι: the same formula in RP
  - Rev_sbl.txt Rev.22.6 opens Καὶ ⸀εἶπέν μοι (a sign and another verb form; lexeme G3004 in the layer, sbl:Rev.22.6:1 parse V- 3AAI-S--, B:87-Re-morphgnt.txt, REPORTED) while Rev.22.9 opens καὶ λέγει μοι: the identity the speaker signal leans on holds in RP only (s04_check.py C6 test: NOT_CONTIGUOUS_IN_SBL at 22:6)
  - §8 rule 10 and TOOLKIT.md: where RP and SBLGNT differ, disclose both and argue from neither alone; the row discloses the SBLGNT verb elsewhere but this speaker sentence does not say its identity is RP's
disposition: correction
reason: W10-005's speaker signal says 'the same formula at 22:9' as at 22:6. That identity holds in RP only: RP opens 22:6 and 22:9 alike with Καὶ λέγει μοι, while SBLGNT opens 22:6 with Καὶ ⸀εἶπέν μοι and prints the RP wording at 22:9 (work/s4.py). The layer gives both second words the lemma key G3004 with different tense codes (rp:Rev.22.6:1 V-PAI-3S, sbl:Rev.22.6:1 V- 3AAI-S--, REPORTED; work/s5.py). Under §8 rule 10 a signal that leans on a word the witnesses print differently says so; correction 11 adds that as a byte fact ('a different second word'). The speaker stays contested and no seam moves: the onset 22:5/22:6 rests on a speech formula in either witness.

finding: L2O-W10-006
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md §5 line 193, the P37 row, against column: rivals: the epilogue opens at 22:6 and runs on; or the city vision runs to 22:9, as 17:1-19:10 runs to its refusal (EXTRACTED). It does not say that 22:6 closes the city account or that the true-words formula answers the showing; the row tags that content REPORTED from §5
disposition: correction
reason: W10-005 reports from strategy §5 that the rival at 22:5/22:6 'makes 22:6 the close of the city account, the true-words formula answering the showing'. The P37 row of §5 (book_strategy_Rev.md line 193, read by work/s4.py) says: 'rivals: the epilogue opens at 22:6 and runs on; or the city vision runs to 22:9, as 17:1-19:10 runs to its refusal'. It says nothing of 22:6 closing the account or of the formula answering the showing, so the REPORTED sentence gives the file words it does not hold. Correction 10 installs the file's second rival in its own words, which is also what row W10-004 reports; L2O's added clause on which way 22:6 faces was left out as authored.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W10-004
verses: Rev.22.6-Rev.22.7
finding: device_notes: 'the same formula at 22:9'
what: DISAGREEMENT
ruling: upheld
reason: L2O gives the finding and L2 none on this field. Re-measured: rp:Rev.22.6:1 V-PAI-3S and rp:Rev.22.9:1 V-PAI-3S against sbl:Rev.22.6:1 V- 3AAI-S-- and sbl:Rev.22.9:1 V- 3PAI-S--, lemma key G3004 on all four (REPORTED on the RP side; the SBLGNT Strong's link INFERRED) (work/s5.py). The identity holds in RP only. Correction 11.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W10-006
verses: Rev.22.6-Rev.22.7
finding: strongest_rejected_alternative: the rival reported from strategy §5
what: DISAGREEMENT
ruling: upheld
reason: L2O gives the finding and L2 none. No layer row is involved: the test is book_strategy_Rev.md line 193, which does not hold the reported words (work/s4.py). Correction 10.
