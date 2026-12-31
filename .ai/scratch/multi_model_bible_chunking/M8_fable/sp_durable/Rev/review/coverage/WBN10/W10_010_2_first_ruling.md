# W10-010, 22:21-22:21: what the first judge decided on this row

finding: L1F-W10-009
by: L1F
kind: CONCERN
field: confidence
objection:
  - book_strategy_Rev.md section 7 (line 258): 'Expected low for 22:6-22:7 and 22:18-22:19, medium_low elsewhere in P37 and P38'. Row W10-010 is 22:21 in P38 and carries 'medium'; the part validator's confidence_spread counts it among 2 medium rows (work/t_part.txt).
  - The row's own boundary_rationale says a joint close with 22:20 is 'a live reading', and its speaker is INFERRED from the frame at 1:4, not from a signal in 22:21 (Rev_rp.txt Rev.22.21 opens 'Ἡ χάρις τοῦ κυρίου'; the amen that ends it is RP's alone, SBLGNT printing none at sbl:Rev.22.21, work/s4.py). The row does not say why it stands above the strategy's expectation.
  - For the higher grade: GRACE_BENEDICTION is a closing_candidate family at 22:21, an RP pilcrow stands there, and section 6 names 22:21 a one-verse candidate. The expectation is not a rule, so this is for the BOSS to weigh.
disposition: dismissed
reason: Strategy §7 line 258 ('medium_low elsewhere in P37 and P38') states an expectation, not a cap, and C12 binds only rows on a C-graded parent seam, which 22:20/22:21 is not. W10-010's onset has the firmest device ground in the epilogue: Ἡ χάρις τοῦ κυρίου, the GRACE_BENEDICTION formula (role closing_candidate, GRACE_BENEDICTION_PAIRS [22, 21]), at the head of 22:21, an RP pilcrow at 22:21, and strategy §6 naming 22:21 a one-verse candidate; its close is the book's last verse. The witnesses differ here: RP alone prints the final Ἀμήν; the seam does not rest on that word and would stand without it. The row says why it is not higher (a joint close with 22:20 stays a live reading). If the end review reads the §7 expectation as binding, the value becomes medium_low; nothing else would change.

finding: L1F-W10-010
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Row W10-010 device_notes write 'Speaker: John (INFERRED)' on the signal 'Ἡ χάρις τοῦ κυρίου' (Rev_rp.txt Rev.22.21). Those bytes are a benediction in the third person: no speech formula, no first-person form and no self-naming stands in Rev.22.21 (verse read by work/s4.py). The naming rests on the sender named at 1:4, which the row itself tiers INFERRED.
  - Section 8 rule 7: 'A speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it.' Whether the frame's sender at 1:4 is such a signal for 22:21 is a reading the row does not argue; the closed list would otherwise require 'contested' with two candidates.
disposition: for_fable_end_review
reason: W10-010 writes 'Speaker: John (INFERRED)' on the signal Ἡ χάρις τοῦ κυρίου, which names no speaker; the naming rests on the sender named at 1:4, outside the verse. RP 22:21 holds no speech formula, no first-person form and no finite verb (no rp:Rev.22.21 token has a verb parse in the layer; work/g2.py). §8 rule 7 writes a speaker inferred from content alone as contested unless a signal of the Greek supports it. Whether the letter frame's sender at 1:4 is such a signal for the closing grace is a reading of rule 7 that bears on every frame verse of the book, not only this row, and the rule's alternative needs a second candidate the bytes of 22:21 do not supply. A ruling on whether a frame verse with no speech form needs an in-verse speaker signal would settle it. No seam rests on the speaker.

finding: L2-W10-016
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-010 boundary_rationale, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'It is a benediction in the third person over μετὰ πάντων τῶν ἁγίων (rp:Rev.22.21), where SBLGNT prints μετὰ ⸀πάντων (sbl:Rev.22.21), sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED).' Layer rows: rp:Rev.22.21:0 parse_code=T-NSF tier REPORTED (A:REV.csv); rp:Rev.22.21:1 parse_code=N-NSF tier REPORTED (A:REV.csv); rp:Rev.22.21:2 parse_code=T-GSM tier REPORTED (A:REV.csv); rp:Rev.22.21:3 parse_code=N-GSM tier REPORTED (A:REV.csv); rp:Rev.22.21:4 parse_code=N-GSM tier REPORTED (A:REV.csv); rp:Rev.22.21:5 parse_code=N-GSM tier REPORTED (A:REV.csv); rp:Rev.22.21:6 parse_code=PREP tier REPORTED (A:REV.csv); rp:Rev.22.21:7 parse_code=A-GPM tier REPORTED (A:REV.csv) (and 10 more).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
  - 22:21 has no verb in either edition and no token of the verse carries grammatical person in the layer, so 'in the third person' is a reading of the clause; the layer verdict is UNAVAILABLE, which is never evidence against the claim.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: boundary_rationale calls 22:21 'a benediction in the third person' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. RP 22:21 prints no finite verb and no rp:Rev.22.21 token has a verb parse in the layer (work/g2.py), so the layer is silent on person here (UNAVAILABLE), which is no evidence against the reading. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-008
by: L2O
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.22.21: Ἡ χάρις τοῦ κυρίου Ἰησοῦ χριστοῦ μετὰ πάντων τῶν ἁγίων. Ἀμήν carries no first-person form, no speech formula and no self-naming; the layer gives no token of rp:Rev.22.21 a verb parse (MEASURED, s08_build.py over W10_word_study.v1.jsonl)
  - §8 rule 7: a speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it; the row's signal is the grace formula, which names no speaker, and its sender reading rests on 1:4, outside the verse
disposition: for_fable_end_review
reason: W10-010 names John as the speaker of 22:21 on the grace formula Ἡ χάρις τοῦ κυρίου, which carries no speaker signal; the sender reading rests on 1:4. RP 22:21 has no first-person form, no speech formula and no finite verb (no verb parse on any rp:Rev.22.21 token; work/g2.py). §8 rule 7 would write a content-only speaker as contested with two candidates, and the verse supplies no second candidate. Whether the frame's sender at 1:4 counts as a signal of the Greek for the frame's last verse is a reading of rule 7 that reaches beyond this part. A ruling on frame verses would settle it; the row's span and confidence do not depend on it.

finding: L2O-W10-013
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - §8 rule 3: the label third person is INFERRED; the sentence is tagged EXTRACTED
  - Rev_rp.txt Rev.22.21 prints no finite verb, and no token of rp:Rev.22.21 has a verb parse in the layer (MEASURED, s08_build.py), so the layer has nothing on person here (UNAVAILABLE)
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: boundary_rationale calls 22:21 'a benediction in the third person' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. RP 22:21 prints no finite verb and no rp:Rev.22.21 token has a verb parse in the layer (work/g2.py): the layer is silent on person here (UNAVAILABLE). So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.
