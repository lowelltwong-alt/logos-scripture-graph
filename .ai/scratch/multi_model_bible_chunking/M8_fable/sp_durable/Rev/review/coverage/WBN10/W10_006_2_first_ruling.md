# W10-006, 22:8-22:9: what the first judge decided on this row

finding: L1-W10-007
by: L1
kind: DEFECT
field: boundary_evidence_refs
objection:
  - rev_device_inventory.json citation_sweep_constants family_role: BEATITUDE onset_candidate (s3_check.py, MEASURED); book_strategy_Rev.md §2 device table: BEATITUDE 'opens no parent ... the other five are interior' (EXTRACTED).
  - That the beatitude at Rev.22.7 closes the coming saying is the row's reading of 'Μακάριος ὁ τηρῶν' (Rev_rp.txt, Robinson-Pierpont, Unlicense), not a fact any pinned file states, so EXTRACTED is stronger than its evidence (§8 rule 3).
  - Entry 0 of boundary_evidence_refs.
disposition: correction
reason: W10-006 refs entry 0 says the BEATITUDE of 22:7 (Μακάριος ὁ τηρῶν) 'closes the coming saying' under EXTRACTED. The inventory gives the family the role onset_candidate (family_role, BEATITUDE_PAIRS [22, 7]; work/s4.py); the closing is the row's reading, INFERRED under §8 rule 3. Correction 9 states the file's role and carries INFERRED as the entry's one tier word.

finding: L1-W10-009
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - strategy_plan_Rev.json cal_no_onset.rule: a formula of the onset families 'may open a ROW when it stands at the head of its verse and the row before it has closed ... the device alone never decides' (EXTRACTED).
  - The rival is the whole transition parent P37 (22:6-22:9, strategy_plan_Rev.json parents); the rejection sentence rests on list membership only, while the near side (the beatitude ending 22:7) and the RP pilcrow at 22:8 (pmarks_Rev.json) stand in the row's own rationale.
disposition: for_fable_end_review
reason: W10-006 strongest_rejected_alternative rejects one row 22:6-22:9 (the whole of P37) on the cal_no_onset list membership of 22:8 alone. The fact cited is true (22:8 is in the list; it opens Κἀγὼ Ἰωάννης), but the list's rule says the device alone never decides. The row's rationale already holds the other grounds: the RP pilcrow at 22:8 and the first-person narrative verbs of 22:8. Moving them into the rejection is authored argument and changes no fact. One sentence would settle it. The seam stands; see seam_decision_22:7_22:8.

finding: L1-W10-010
by: L1
kind: CONCERN
field: confidence
objection:
  - book_strategy_Rev.md §7 stress list: '22:5/22:6 and 22:9/22:10 (P37). §1, paired cities. Expected low for any row that takes 22:6-22:9 with either neighbour's argument' (EXTRACTED).
  - W10-006 lies in P37 and argues its close with the paired-cities refusal (22:9 sharing 13 skeleton words with 19:10, reproduced by s3_check.py, MEASURED), the P36-side rival's argument, and its close is the C-graded seam 22:9/22:10 (§5 P38 row, EXTRACTED); the row is medium_low, one step above the stated expectation, and gives no reason for the difference.
disposition: dismissed
reason: Strategy §7 line 270 expects low for a row that 'takes 22:6-22:9 with either neighbour's argument', that is, a row that gives the transition parent to P36 or to P38. W10-006 is 22:8-22:9 inside P37 and does neither: it records the 13-skeleton-word run that 22:9 shares with 19:10 as a measurement and holds the no-seam rival at 22:9/22:10 open. Line 258 of the same section expects 'medium_low elsewhere in P37 and P38' outside 22:6-22:7 and 22:18-22:19, which is what the row carries. C12 is met: the row sits on the C-graded seam 22:9/22:10, is not above medium, and names the rival.

finding: L2-W10-010
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-006 boundary_rationale, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'In the same verse the seer narrates in the first person, Καὶ ὅτε ἤκουσα καὶ ἔβλεψα (rp:Rev.22.8) and ἔπεσον προσκυνῆσαι (rp:Rev.22.8), where SBLGNT prints ἔπεσα προσκυνῆσαι (sbl:Rev.22.8), sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED).' Layer rows: rp:Rev.22.8:9 parse_code=V-AAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.8:9 parse_code=V- 1AAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:11 parse_code=V-AAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.8:11 parse_code=V- 1AAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:12 parse_code=V-2AAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.8:12 parse_code=V- 1AAI-S-- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-006 boundary_evidence_refs, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'sbl:Rev.22.8 [DISCLOSURE-note] SBLGNT prints ἔπεσα προσκυνῆσαι, the other form of the verb of falling (Rev_sbl.txt) (EXTRACTED)' Layer rows: rp:Rev.22.8:12 parse_code=V-2AAI-1S tier REPORTED (A:REV.csv); sbl:Rev.22.8:12 parse_code=V- 1AAI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:12 lemma=see row tier REPORTED (C:TBESG); sbl:Rev.22.8:12 lemma=see row tier REPORTED (B:87-Re-morphgnt.txt); sbl:Rev.22.8:12 strongs=see row tier INFERRED (C:TBESG).
  - W10-006 strongest_rejected_alternative, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'It is rejected here because the refusal ends in an imperative that answers the worship of 22:8, and the spine sets a parent seam at 22:9/22:10 that a row never straddles, per strategy_plan_Rev.json (EXTRACTED).' Layer rows: rp:Rev.22.9:24 parse_code=V-AAM-2S tier REPORTED (A:REV.csv); sbl:Rev.22.9:24 parse_code=V- 2AAD-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:13 parse_code=V-AAN tier REPORTED (A:REV.csv); sbl:Rev.22.8:13 parse_code=V- -AAN---- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-006 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Κἀγὼ Ἰωάννης (rp:Rev.22.8), a first-person self-naming sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.8:0 parse_code=P-1NS-K tier REPORTED (A:REV.csv); sbl:Rev.22.8:0 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.8:1 parse_code=N-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.8:1 parse_code=N- ----NSM- tier REPORTED (B:87-Re-morphgnt.txt).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: four sentences in four fields carry labels under EXTRACTED: first-person narration and self-naming at 22:8, 'the other form of the verb of falling' for SBLGNT's word at 22:8, and the imperative of 22:9. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.8:0 is P-1NS-K at REPORTED (work/s5.py); the lens reports rp:Rev.22.8:9, :11 and :12 as first person singular and rp:Rev.22.9:24 as V-AAM-2S, all REPORTED, agreeing with the labels. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-005
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.22.6 opens Καὶ λέγει μοι; Rev_sbl.txt Rev.22.6 opens Καὶ ⸀εἶπέν μοι; Rev.22.9 opens Καὶ λέγει μοι (RP) and καὶ λέγει μοι (SBLGNT). The formula of 22:9 is the formula of 22:6 in RP only (s04_check.py)
  - book_strategy_Rev.md §7 line 258 names the same three-word formula at 22:9 and 22:10, not at 22:6 (EXTRACTED)
disposition: correction
reason: W10-006 says the angel's answer at 22:9 is 'opened by the speech formula of 22:6'. RP prints Καὶ λέγει μοι at the head of both verses; SBLGNT prints Καὶ ⸀εἶπέν μοι at 22:6 and the RP wording at 22:9 (work/s4.py), and this row nowhere discloses that. Correction 12 ties the identity to RP and names the SBLGNT difference as a byte fact (§8 rule 10). The close 22:9/22:10 does not depend on it: the formula at 22:9 and 22:10 is the same three words in both witnesses.

finding: L2O-W10-009
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - §8 rule 3: a grammatical label (person) is INFERRED; the sentence that labels the narration first person is tagged EXTRACTED
  - layer: rp:Rev.22.8:9 V-AAI-1S, rp:Rev.22.8:11 V-AAI-1S, rp:Rev.22.8:12 V-2AAI-1S (A:REV.csv, REPORTED) agree with the label
  - the same pattern stands in device_notes: 'a first-person self-naming sliced from Rev_rp.txt (EXTRACTED)' (rp:Rev.22.8:0 P-1NS-K, A:REV.csv, REPORTED)
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: boundary_rationale says the seer 'narrates in the first person' at 22:8 in a sentence tiered EXTRACTED (and device_notes repeat the pattern). §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. The lens reports rp:Rev.22.8:9, :11 and :12 as first person singular at REPORTED; re-measured rp:Rev.22.8:0 is P-1NS-K at REPORTED (work/s5.py). L2O's exact replacement is sound in substance. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W10-005
verses: Rev.22.8-Rev.22.9
finding: boundary_rationale: 'opened by the speech formula of 22:6'
what: DISAGREEMENT
ruling: upheld
reason: L2O gives the finding and L2 none. Same layer rows as for W10-005: SBLGNT's second word at 22:6 has another tense code than at 22:9 and than RP's (work/s5.py). Correction 12.
