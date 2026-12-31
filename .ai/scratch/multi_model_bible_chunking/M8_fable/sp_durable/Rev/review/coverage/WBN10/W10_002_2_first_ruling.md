# W10-002, 21:15-21:21: what the first judge decided on this row

finding: L1-W10-001
by: L1
kind: DEFECT
field: observed_substrate_signals
objection:
  - s3_check.py (work/s3_check.py) on work/W10_rows.jsonl with rev_device_inventory.json: formula keys at Rev.21.22 in both witnesses are kyrios_ho_theos_ho_pantokrator (family hymn), pantokrator_any (hymn_control) and eidon_any (vision_control); citation_sweep_constants PANTOKRATOR_TITLE_PAIRS holds [21, 22] and family_role gives PANTOKRATOR_TITLE: evidence (MEASURED).
  - Rev_rp.txt Rev.21.22: 'ὁ παντοκράτωρ' (Robinson-Pierpont, Unlicense); row W10-003 itself names PANTOKRATOR_TITLE at 21:22, so the two rows disagree on the same verse.
  - No formula key stands at Rev.21.15 (s3_check.py), so the 21:15 half of the signal is right.
disposition: correction
reason: Row W10-002's signal 'no device family at 21:15 or 21:22' is false for 21:22: rev_device_inventory.json PANTOKRATOR_TITLE_PAIRS holds [21, 22] (family_role evidence) and RP 21:22 prints ὁ παντοκράτωρ; no formula key and no family pair stands at 21:15 (work/s4.py). Correction 1 keeps the true half and names the family on the verse after the row. L1's four-entry list was not taken only because the three-entry shape of the field is kept.

finding: L1F-W10-001
by: L1F
kind: DEFECT
field: observed_substrate_signals
objection:
  - rev_device_inventory.json citation_sweep_constants (read by work/s4.py): PANTOKRATOR_TITLE_PAIRS holds [21, 22], and family_role gives PANTOKRATOR_TITLE as 'evidence'; work/s4.py printed '21:22 [PANTOKRATOR_TITLE]' and no family at 21:15.
  - Rev_rp.txt Rev.21.22 holds the title, bytes 'ὁ παντοκράτωρ'; the signal entry 'no device family at 21:15 or 21:22' is contradicted at 21:22.
  - Row W10-003 of the same part names the family at 21:22 in its boundary_rationale and in a DISCLOSURE-device entry.
disposition: correction
reason: Row W10-002's signal 'no device family at 21:15 or 21:22' is false for 21:22: rev_device_inventory.json PANTOKRATOR_TITLE_PAIRS holds [21, 22] (family_role evidence) and RP 21:22 prints ὁ παντοκράτωρ; no formula key and no family pair stands at 21:15 (work/s4.py). Correction 1 keeps the true half and names the family on the verse after the row. The wording installed is L1F's.

finding: L1F-W10-002
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - rev_device_inventory.json citation_sweep_constants (read by work/s4.py): PANTOKRATOR_TITLE_PAIRS holds [21, 22], the far-side verse of this row's close (Rev_rp.txt Rev.21.22, bytes 'ὁ παντοκράτωρ'); the sentence says neither edge carries a device family.
  - The same inventory lists no onset_candidate or closing_candidate family at 21:14, 21:15, 21:21 or 21:22 (work/s4.py, families by verse), so the narrowed wording is what the bytes bear.
disposition: correction
reason: W10-002's rationale says neither edge carries a device family. The far edge of its close, 21:22, carries PANTOKRATOR_TITLE (PANTOKRATOR_TITLE_PAIRS [21, 22], role evidence; RP ὁ παντοκράτωρ). Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:14, 21:15, 21:21 or 21:22 and no RP pilcrow at 21:15 or 21:22, so the sentence is true once narrowed to the two seam roles, and the lowered confidence keeps its ground. Correction 2 uses the inventory's own role names. The close does not turn on a witness difference: Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ stands in both RP and SBLGNT at 21:22.

finding: L2-W10-001
by: L2
kind: DEFECT
field: observed_substrate_signals
objection:
  - W10-002 observed_substrate_signals entry 1 reads 'no device family at 21:15 or 21:22'.
  - rev_device_inventory.json, citation_sweep_constants (read by work/s06_build.py): the *_PAIRS lists that hold 21:22 are ['PANTOKRATOR_TITLE'] (family_role ['evidence']); the lists that hold 21:15: none; the lists that hold 22:1: none.
  - Rev_rp.txt Rev.21.22 holds the title words that row W10-003 quotes for PANTOKRATOR_TITLE: W10-003 boundary_evidence_refs entry 2 is 'rp:Rev.21.22 [DISCLOSURE-device] PANTOKRATOR_TITLE ὁ παντοκράτωρ, an evidence family, per rev_device_inventory.json (EXTRACTED)'; exact-substring test of its Greek run against rp:Rev.21.22 by work/s06_build.py: True.
  - book_strategy_Rev.md line 64, the device matrix row of this family: '| PANTOKRATOR_TITLE | evidence | 4:8 11:17 15:3 16:7 21:22 | evidence inside hymns; SBLGNT alone has the nominative form at 19:6 |'
  - The denial holds for 21:15 and fails for 21:22, the verse after the row.
disposition: correction
reason: Row W10-002's signal 'no device family at 21:15 or 21:22' is false for 21:22: rev_device_inventory.json PANTOKRATOR_TITLE_PAIRS holds [21, 22] (family_role evidence) and RP 21:22 prints ὁ παντοκράτωρ; no formula key and no family pair stands at 21:15 (work/s4.py). Correction 1 keeps the true half and names the family on the verse after the row. L2's wording is the same fact without the family's role; the role (evidence) is kept because the inventory states it.

finding: L2-W10-002
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-002 boundary_rationale: 'Neither edge of this row carries a device family or an RP pilcrow, so both rest on the acts of the guide and the change of subject, and the confidence of the row is lowered (INFERRED).'
  - rev_device_inventory.json, citation_sweep_constants (read by work/s06_build.py): the *_PAIRS lists that hold 21:22 are ['PANTOKRATOR_TITLE'] (family_role ['evidence']); the lists that hold 21:15: none; the lists that hold 22:1: none.
  - The far edge of the row's close is 21:22. Row W10-003 says of that verse: 'The same verse carries the PANTOKRATOR_TITLE ὁ παντοκράτωρ (rp:Rev.21.22), an evidence family in rev_device_inventory.json that marks no seam by itself (EXTRACTED).'
  - Same fact as L2-W10-001, standing in a second field as the stated basis of the lowered confidence; the family is an evidence family, so the confidence itself may stand.
disposition: correction
reason: W10-002 gives 'neither edge carries a device family' as the basis of its lowered confidence, but 21:22, the far edge of its close, carries PANTOKRATOR_TITLE (role evidence; RP ὁ παντοκράτωρ). Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:14, 21:15, 21:21 or 21:22. Correction 2 installs L2's wording with the inventory's role names; the confidence stands because an evidence family marks no seam. Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ, the far-side ground of the close, is printed by both witnesses.

finding: L2-W10-003
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W10-002 boundary_rationale, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Onset, near side: 21:15 names the guide by his speech, Καὶ ὁ λαλῶν μετ’ ἐμοῦ (rp:Rev.21.15), taking up ἐλάλησεν μετ’ ἐμοῦ (rp:Rev.21.9), and gives him a new object with a purpose clause, μέτρον κάλαμον χρυσοῦν, ἵνα μετρήσῃ (rp:Rev.21.15), sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.21.15:9 parse_code=CONJ tier REPORTED (A:REV.csv); sbl:Rev.21.15:9 parse_code=C- -------- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.21.15:10 parse_code=V-AAS-3S tier REPORTED (A:REV.csv); sbl:Rev.21.15:10 parse_code=V- 3AAS-S-- tier REPORTED (B:87-Re-morphgnt.txt).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
  - The label is a syntactic function ('purpose clause'), not one of the four kinds §8 rule 3 names, so this is a CONCERN: the layer supports the construction (a conjunction and a subjunctive) at REPORTED, and 'purpose' is a reading of it.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: boundary_rationale calls the clause at 21:15 a 'purpose clause' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. The lens reports the layer parses of rp:Rev.21.15:9 (CONJ) and :10 (V-AAS-3S) at REPORTED, which fit the construction; 'purpose' is a reading of it. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-001
by: L2O
kind: DEFECT
field: observed_substrate_signals
objection:
  - rev_device_inventory.json citation_sweep_constants: PANTOKRATOR_TITLE_PAIRS = [[21, 22]]; the family role map gives PANTOKRATOR_TITLE the role evidence (MEASURED, s05_layer.py over the pinned file)
  - rev_device_inventory.json formulae: kyrios_ho_theos_ho_pantokrator (family hymn), pantokrator_any (hymn_control) and eidon_any (vision_control) each list Rev.21.22 (MEASURED, s04_check.py)
  - row W10-003 itself discloses the same hit: rp:Rev.21.22 [DISCLOSURE-device] PANTOKRATOR_TITLE ὁ παντοκράτωρ
disposition: correction
reason: Row W10-002's signal 'no device family at 21:15 or 21:22' is false for 21:22: rev_device_inventory.json PANTOKRATOR_TITLE_PAIRS holds [21, 22] (family_role evidence) and RP 21:22 prints ὁ παντοκράτωρ; no formula key and no family pair stands at 21:15 (work/s4.py). Correction 1 keeps the true half and names the family on the verse after the row. L2O's wording differs only by leaving out that 21:22 is the verse after the row.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W10-002
  - L2-W10-007
  - L2-W10-011
  - L2-W10-014
verses: null
finding: L2-only findings on fields where L2O has none: 'device family' (W10-002 rationale), 'no device or mark' (W10-004), the absent pilcrow at 22:12 (W10-007), the pilcrow at 22:20 (W10-009)
what: DISAGREEMENT
ruling: upheld
reason: None rests on a layer row; each was re-measured against rev_device_inventory.json and pmarks_Rev.json (work/s4.py). L2-W10-002 and L2-W10-007 are upheld as corrections 2 and 7; L2-W10-011 is dismissed (rule 9 bars the conclusion only at a chapter's first verse, and 22:12 is not one); L2-W10-014 goes to the end review with the class of silent mark disclosures. L2O's silence on them is not a contrary reading.
