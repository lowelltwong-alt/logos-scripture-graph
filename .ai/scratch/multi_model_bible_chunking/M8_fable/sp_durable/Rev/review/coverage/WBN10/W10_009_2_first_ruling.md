# W10-009, 22:18-22:20: what the first judge decided on this row

finding: L1-W10-014
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.22.20 'Λέγει ὁ μαρτυρῶν ταῦτα' and Rev.22.18 'Μαρτυρῶ ἐγὼ' (Robinson-Pierpont, Unlicense): the participle repeats the verb; the row's rationale says it 'takes up the verb of 22:18' (INFERRED).
  - device_notes write 22:18-22:19 'contested (Jesus or John)' and 22:20 'Jesus'; if the participle named the one who testifies in 22:18, the 22:18 speaker would follow, so the rejection sentence asserts an identification the speaker record withholds (§8 rule 7).
disposition: correction
reason: W10-009's rejection says the participle of 22:20 (Λέγει ὁ μαρτυρῶν ταῦτα) 'names the one who testifies in 22:18' (Μαρτυρῶ ἐγὼ). That fixes the speaker of 22:18, whom the row's own speaker record leaves contested (Jesus or John). The bytes bear only that the stem recurs: in the part it stands at 22:16, 22:18 and 22:20 (work/s4.py). Correction 15 installs the rationale's own wording, 'takes up the verb of 22:18'; the rejection of a seam at 22:19/22:20 still follows from the amen and response of 22:20.

finding: L1-W10-015
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 9: disclose the first-verse, interior and next-verse RP pilcrows and 'say what you conclude from each separately' (EXTRACTED).
  - Read in work/rows_dump.txt (from the row copy): W10-009 discloses RP pilcrows at 22:18, 22:20 and 22:21 with no conclusion for any; the same holds at 22:6 (W10-004), 22:6 and 22:8 (W10-005), 22:8 and 22:10 (W10-006), 22:10 and 22:16 (W10-007), 22:16 and 22:18 (W10-008) and 22:21 (W10-010): 13 sites in 7 rows. W10-001 (21:9) and W10-008 (22:17) state one. check_marks.py is GREEN because it tests disclosure, not conclusion.
disposition: for_fable_end_review
reason: 13 disclosed RP pilcrows in rows W10-004 to W10-010 (22:6, 22:8, 22:10, 22:16, 22:18, 22:20, 22:21, most of them disclosed by the two rows they divide) carry no stated conclusion, against §8 rule 9 ('say what you conclude from each separately'). Only W10-001 (21:9) and W10-008 (22:17) state one. The marks themselves are disclosed correctly: pmarks_Rev.json rp_paragraph_starts in the part are 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21 (work/s4.py), and check_marks.py passes. A sentence of conclusion is authored wording that changes no fact, and the clause bears on every part alike, so it is one sweep and not a part fix. A ruling on whether silent disclosure of a mark that agrees with the row's seam satisfies rule 9 would settle it.

finding: L1F-W10-007
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Row W10-009 device_notes name the speaker of 22:18-22:19 'contested (Jesus or John)' on 'Μαρτυρῶ ἐγὼ' (Rev_rp.txt Rev.22.18) and the speaker of the saying in 22:20 'Jesus' on 'Λέγει ὁ μαρτυρῶν ταῦτα' (Rev_rp.txt Rev.22.20). The rejected alternative says the participle of 22:20 'names the one who testifies in 22:18': if it does, the speaker of 22:18 is the row's Jesus and is not contested. The field asserts an identity that the row's speaker naming leaves open.
  - The boundary_rationale of the same row says only that the participle 'takes up the verb of 22:18'; work/s4.py finds the stem in 22:16, 22:18 and 22:20 within 21:9-22:21. That wording is what the bytes bear.
disposition: correction
reason: W10-009's rejected alternative says the participle of 22:20 (Λέγει ὁ μαρτυρῶν ταῦτα) names the one who testifies in 22:18 (Μαρτυρῶ ἐγὼ). If it did, the speaker of 22:18 would be the row's Jesus and not contested, as the row's own record has it. The bytes bear a shared stem only (22:16, 22:18, 22:20 in the part; work/s4.py). Correction 15 installs the rationale's own phrase, 'takes up the verb of 22:18'; L1F's variant says the same and differs by three words.

finding: L1F-W10-008
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - The rejected seam 22:19/22:20 is weighed on a change of person only. Two further signals stand at 22:20 and are not weighed against the rejection: pmarks_Rev.json rp_paragraph_starts holds Rev.22.20 (work/s4.py; the row discloses the mark in boundary_rationale and concludes nothing from it, against section 8 rule 9), and Rev_rp.txt Rev.22.20 opens with a third-person speech formula with a named subject, bytes 'Λέγει ὁ μαρτυρῶν ταῦτα', which is the first end signal of section 8 rule 6 (a narrative verb with a new subject) for the first-person speech of 22:18-22:19.
  - The row is already held low, and book_strategy_Rev.md section 6 warns that a turn per RP pilcrow over-splits the epilogue; the concern is that the rival is under-stated, not that the seam is wrong.
disposition: for_fable_end_review
reason: W10-009 rejects a seam at 22:19/22:20 on the change of person only; it does not weigh the RP pilcrow at 22:20 or that Λέγει ὁ μαρτυρῶν ταῦτα is a speech formula with a named subject, the first end signal of §8 rule 6 for the first-person speech of 22:18-22:19. Both signals are real: pmarks_Rev.json holds Rev.22.20 and RP 22:20 opens with that formula (work/s4.py). They make the rival stronger than the field says, but the row is already low, and strategy §6 (line 231) warns that a turn per RP pilcrow over-splits the epilogue. Weighing them is new prose and adopting the rival would split the row; neither is an exact correction. This lane lets the span stand at low; see seam_decision_22:19_22:20. It is settled by ruling whether a rule 6 end signal inside the epilogue makes a row seam or only a turn within a row.

finding: L2-W10-014
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W10-009 boundary_rationale: 'pmarks_Rev.json records an RP pilcrow at 22:20, inside the row (EXTRACTED).'
  - §8 rule 9, as copied in the brief: 'say what you conclude from each separately, and conclude nothing from the absence of a pilcrow at a chapter's first verse'. No conclusion is stated for the interior mark at 22:20.
  - A mark at verse N divides N-1 from N, so this mark lies on the seam 22:19/22:20 that the row's strongest_rejected_alternative weighs and rejects without naming the mark: 'A seam at 22:19/22:20 was weighed: the person changes from the first-person testimony to the third-person formula Λέγει ὁ μαρτυρῶν ταῦτα (rp:Rev.22.20) (INFERRED).'
  - Row W10-008 states a conclusion for its interior mark: 'pmarks_Rev.json records an RP pilcrow at 22:17 as well, an interior mark that informs and does not decide (EXTRACTED).'
  - Class note (work/s06_build.py, sentences 'records an RP pilcrow at C:V' with no conclusion in or after them): 13 such disclosures in the part, W10-004 22:6; W10-005 22:6; W10-005 22:8; W10-006 22:8; W10-006 22:10; W10-007 22:10; W10-007 22:16; W10-008 22:16; W10-008 22:18; W10-009 22:18; W10-009 22:20; W10-009 22:21; W10-010 22:21; a conclusion is stated only at W10-001 21:9; W10-008 22:17. They are reported here once and listed in unresolved_uncertainty.
disposition: for_fable_end_review
reason: W10-009 discloses the RP pilcrow at 22:20, inside the row, and states no conclusion from it (§8 rule 9); the mark lies on the seam 22:19/22:20 that the row rejects without naming the mark. The disclosure is true (pmarks_Rev.json holds Rev.22.20; work/s4.py). L2's exact sentence, 'an interior mark that informs and does not decide', is what row W10-008 says of 22:17 and is sound, but it is wording that changes no fact, and it would fix one of 13 silent disclosures in the part (the class of L1-W10-015). It is left for one sweep. A ruling that rule 9 needs a conclusion at every disclosed mark would settle it, and this sentence is then the one to install here.

finding: L2-W10-015
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-009 boundary_rationale, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Onset, near side: 22:18 opens with Μαρτυρῶ ἐγὼ παντὶ τῷ ἀκούοντι (rp:Rev.22.18), a first-person verb of testimony addressed to the hearers, sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.18:0 parse_code=V-PAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.18:0 parse_code=V- 1PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.18:4 parse_code=V-PAP-DSM tier REPORTED (A:REV.csv); sbl:Rev.22.18:4 parse_code=V- -PAPDSM- tier REPORTED (B:87-Re-morphgnt.txt); G3140 lexicon.tbesg=see row tier REPORTED (C:TBESG).
  - W10-009 boundary_rationale, tier word MEASURED on a sentence that carries a grammatical label or a lemma identification: '22:20 opens with a speech formula in the third person, Λέγει ὁ μαρτυρῶν ταῦτα (rp:Rev.22.20), whose participle takes up the verb of 22:18, and within 21:9-22:21 w10_measure.py finds the stem in 22:16, 22:18 and 22:20 (MEASURED).' Layer rows: rp:Rev.22.20:0 parse_code=V-PAI-3S tier REPORTED (A:REV.csv); sbl:Rev.22.20:0 parse_code=V- 3PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.20:2 parse_code=V-PAP-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.20:2 parse_code=V- -PAPNSM- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.18:0 parse_code=V-PAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.18:0 parse_code=V- 1PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); G3140 book_occurrences=see row tier MEASURED (none given by the row for this field).
  - W10-009 boundary_evidence_refs, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'rp:Rev.22.18 [WARRANT-onset:near] first-person testimony Μαρτυρῶ ἐγὼ παντὶ τῷ ἀκούοντι (Rev_rp.txt) (EXTRACTED)' Layer rows: rp:Rev.22.18:0 parse_code=V-PAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.18:0 parse_code=V- 1PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-009 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Μαρτυρῶ ἐγὼ (rp:Rev.22.18) for 22:18-22:19, a first-person verb with no name, sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.18:0 parse_code=V-PAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.18:0 parse_code=V- 1PAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.18:1 parse_code=P-1NS tier REPORTED (A:REV.csv); sbl:Rev.22.18:1 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-009 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Λέγει ὁ μαρτυρῶν ταῦτα (rp:Rev.22.20) with the saying Ναί, ἔρχομαι ταχύ (rp:Rev.22.20), answered by a vocative that names Jesus, sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.20:10 parse_code=N-VSM tier REPORTED (A:REV.csv); rp:Rev.22.20:11 parse_code=N-VSM tier REPORTED (A:REV.csv); sbl:Rev.22.20:9 parse_code=N- ----VSM- tier REPORTED (B:87-Re-morphgnt.txt); sbl:Rev.22.20:10 parse_code=N- ----VSM- tier REPORTED (B:87-Re-morphgnt.txt); sbl:Rev.22.20:9 parse_decoded.assumed_elements.case=see row tier ASSUMED (K_B_DECODE_CASE_V_ASSUMED); sbl:Rev.22.20:10 parse_decoded.assumed_elements.case=see row tier ASSUMED (K_B_DECODE_CASE_V_ASSUMED).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: five sentences in three fields carry labels under EXTRACTED or MEASURED: first-person testimony at 22:18, the third-person formula and its participle at 22:20, and the vocative of 22:20. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.18:0 is V-PAI-1S at REPORTED (work/s5.py); the lens reports rp:Rev.22.20:0 as V-PAI-3S and :2 as V-PAP-NSM at REPORTED, and the case element of SBLGNT's two vocative tokens at ASSUMED. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-012
by: L2O
kind: CONCERN
field: device_notes
objection:
  - §8 rule 3: the label first-person is INFERRED; the sentence is tagged EXTRACTED
  - layer: rp:Rev.22.18:0 V-PAI-1S and rp:Rev.22.18:1 P-1NS (A:REV.csv, REPORTED) agree with the label
  - the same pattern stands in boundary_rationale ('a first-person verb of testimony addressed to the hearers, sliced from Rev_rp.txt (EXTRACTED)') and in the boundary_evidence_refs entry for rp:Rev.22.18
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: device_notes call the head of 22:18 'a first-person verb with no name' in a sentence tiered EXTRACTED (and the rationale and one refs entry repeat the pattern). §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.18:0 is V-PAI-1S at REPORTED (work/s5.py), agreeing with the label. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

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
