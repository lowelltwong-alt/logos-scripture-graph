# W10-008, 22:16-22:17: what the first judge decided on this row

finding: L1-W10-013
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - s3_check.py (work/s3_check.py) on work/W10_rows.jsonl with rev_device_inventory.json: formula key rom_ego_eimi (family rom_control) hits Rev.22.16 in both witnesses; rom_control has no entry in citation_sweep_constants family_role (MEASURED).
  - Rev_rp.txt Rev.22.16 'Ἐγώ εἰμι' (Robinson-Pierpont, Unlicense), the second first-person self-predication of the verse; it bears on the speaker signal the row already names and on no seam by itself (INFERRED).
disposition: correction
reason: W10-008 says the inventory lists no family at 22:16. Measured (work/s4.py): no family pair holds [22, 16], but the formula key rom_ego_eimi, family rom_control, lists 22:16, where RP prints Ἐγώ εἰμι. Correction 14 says exactly that. The onset 22:15/22:16 rests on Ἐγὼ Ἰησοῦς at the head of 22:16, which RP and SBLGNT both print, and stands either way.

finding: L2-W10-013
by: L2
kind: DEFECT
field: boundary_evidence_refs
objection:
  - W10-008 boundary_evidence_refs, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'rp:Rev.22.16 [WARRANT-onset:near] first-person self-naming Ἐγὼ Ἰησοῦς ἔπεμψα (Rev_rp.txt) (EXTRACTED)' Layer rows: rp:Rev.22.16:0 parse_code=P-1NS tier REPORTED (A:REV.csv); sbl:Rev.22.16:0 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.16:1 parse_code=N-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.16:1 parse_code=N- ----NSM- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.16:2 parse_code=V-AAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.16:2 parse_code=V- 1AAI-S-- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-008 boundary_evidence_refs, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'rp:Rev.22.18 [WARRANT-close:far] first-person testimony Μαρτυρῶ ἐγὼ (Rev_rp.txt) (EXTRACTED)' Layer rows: rp:Rev.22.18:0 parse_code=V-PAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.18:0 parse_code=V- 1PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.18:1 parse_code=P-1NS tier REPORTED (A:REV.csv); sbl:Rev.22.18:1 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-008 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Ἐγὼ Ἰησοῦς (rp:Rev.22.16), a first-person self-naming sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.16:0 parse_code=P-1NS tier REPORTED (A:REV.csv); sbl:Rev.22.16:0 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.16:1 parse_code=N-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.16:1 parse_code=N- ----NSM- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-008 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Καὶ ὁ ἀκούων εἰπάτω, Ἔρχου (rp:Rev.22.17) and the bidding of the thirsty after it, third-person imperatives with no named speaker, sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.17:11 parse_code=V-2AAM-3S tier REPORTED (A:REV.csv); sbl:Rev.22.17:11 parse_code=V- 3AAD-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.17:16 parse_code=V-PNM-3S tier REPORTED (A:REV.csv); sbl:Rev.22.17:16 parse_code=V- 3PMD-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.17:19 parse_code=V-2AAM-3S tier REPORTED (A:REV.csv); sbl:Rev.22.17:19 parse_code=V- 3AAD-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.17:12 parse_code=V-PNM-2S tier REPORTED (A:REV.csv); sbl:Rev.22.17:12 parse_code=V- 2PMD-S-- tier REPORTED (B:87-Re-morphgnt.txt).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: four sentences in two fields carry labels under EXTRACTED: first-person self-naming at 22:16, first-person testimony at 22:18, and third-person imperatives at 22:17. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.16:0 is P-1NS and rp:Rev.22.18:0 V-PAI-1S at REPORTED (work/s5.py); the lens reports the imperatives of 22:17 as third person singular at REPORTED. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-007
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - rev_device_inventory.json formulae: rom_ego_eimi (family rom_control, gloss 'John ego eimi (a Romans john_control)') lists Rev.22.16 among its RP verses (MEASURED, s05_layer.py); no citation_sweep_constants family pair names 22:16 (MEASURED, s05_layer.py). The control formula is a family member of the inventory, so 'no family' is true only of the onset, closing and evidence families
disposition: correction
reason: W10-008 says the inventory lists no family at 22:16. Measured (work/s4.py): no onset, closing or evidence family pair holds [22, 16]; the one hit is the control key rom_ego_eimi (family rom_control), for Ἐγώ εἰμι. Correction 14 installs L2O's wording. The onset rests on Ἐγὼ Ἰησοῦς, printed by both witnesses, and is unaffected.

finding: L2O-W10-011
by: L2O
kind: CONCERN
field: device_notes
objection:
  - §8 rule 3: the label first-person is INFERRED; the sentence is tagged EXTRACTED
  - layer: rp:Rev.22.16:0 P-1NS and rp:Rev.22.16:2 V-AAI-1S (A:REV.csv, REPORTED) agree with the label
  - the same pattern stands in this row's boundary_evidence_refs entries for rp:Rev.22.16 and rp:Rev.22.18 (first-person ... (EXTRACTED)) and in device_notes 'third-person imperatives with no named speaker, sliced from Rev_rp.txt (EXTRACTED)'
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: device_notes call the head of 22:16 'a first-person self-naming' in a sentence tiered EXTRACTED (and two refs entries and one more device_notes sentence repeat the pattern). §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.16:0 is P-1NS at REPORTED (work/s5.py), agreeing with the label. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W10-007
verses: Rev.22.16-Rev.22.17
finding: boundary_rationale: 'lists no family at 22:16'
what: DISAGREEMENT
ruling: upheld
reason: L2O gives the finding and L2 none. No layer row is involved: rev_device_inventory.json lists the control key rom_ego_eimi (family rom_control) at 22:16 and no family pair (work/s4.py). Correction 14.
