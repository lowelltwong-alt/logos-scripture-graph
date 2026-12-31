# W10-007, 22:10-22:15: what the first judge decided on this row

finding: L1-W10-011
by: L1
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.22.7 'Καὶ ἰδού, ἔρχομαι ταχύ' and Rev.22.12 'Ἰδού, ἔρχομαι ταχύ' (Robinson-Pierpont, Unlicense): the same refrain, each after an unnamed speech formula (Rev.22.6 and Rev.22.10 both open 'Καὶ λέγει μοι') and each with no new formula; s3_check.py finds the formula in 21:9-22:21 at 22:6, 22:9 and 22:10 only (MEASURED).
  - W10-005 device_notes write 22:7 'contested (Jesus or the angel)' while citing the answer at Rev.22.20 'ἔρχου, κύριε Ἰησοῦ'; W10-007 names Jesus at 22:12 on that same answer. One signal, two speaker records (§8 rule 7, C3).
disposition: for_fable_end_review
reason: One refrain, two speaker records: W10-005 writes the speaker of 22:7 contested (Jesus or the angel), W10-007 writes the speaker of 22:12 Jesus, both on the answer at 22:20. RP prints Καὶ ἰδού, ἔρχομαι ταχύ at 22:7 and Ἰδού, ἔρχομαι ταχύ at 22:12, each with no speech formula of its own after an unnamed Καὶ λέγει μοι (22:6, 22:10); the only byte difference is the connective at 22:7. The split follows the strategy's own list (§7 line 258 counts 22:7 among the contested verses and not 22:12), so neither row breaks a binding rule, but the two records do not rest on different signals. Choosing one is a ruling on a divided reading, which this lane may not make. A campaign ruling on whether the answer at 22:20 is a rule 7 signal for every earlier occurrence of the refrain, or for none, would settle it.

finding: L1-W10-012
by: L1
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.22.13 'Ἐγὼ τὸ Ἄλφα καὶ τὸ Ὦ' (Robinson-Pierpont, Unlicense), a first-person title the row itself says is spoken at 21:6 by the speaker introduced at 21:5; the row records that rival and leaves the speaker of 22:13 'not decided'.
  - book_strategy_Rev.md §8 rule 7: in 22:6-22:21 every row names its speaker from the closed list or 'contested (with the two candidates)' (EXTRACTED); God is on the closed list.
disposition: for_fable_end_review
reason: W10-007 device_notes name Jesus 'at 22:12' and for 22:13 (Ἐγὼ τὸ Ἄλφα καὶ τὸ Ὦ) only record that a reader may hear God, 'recorded, not decided'; 22:13 has no closed-list speaker of its own. L1's exact wording, contested (Jesus or God), would write a new speaker record on a divided reading; strategy §7 line 258 does not list 22:13 among the contested verses, and no speech formula stands between 22:12 and 22:13 in RP. C3 is met at row level (the row names speakers from the closed list with quoted signals), so this is not a hard defect. It is settled together with the 22:7/22:12 question of L1-W10-011: once the speaker of the refrain is ruled, 22:13 follows or is written contested.

finding: L1F-W10-005
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Row W10-007 boundary_rationale keeps 22:12 in the row because 'under section 8 rule 6 a change of person inside a speech that goes on ends nothing by itself', that is, the speech opened at Rev_rp.txt Rev.22.10 ('Καὶ λέγει μοι') goes on. Its device_notes then name the speaker of 22:10-22:11 'contested (the angel or Jesus)' and the speaker at 22:12 'Jesus': a change of speaker, which is not a speech that goes on.
  - The signal given for Jesus at 22:12 is the saying 'Ἰδού, ἔρχομαι ταχύ' (Rev_rp.txt Rev.22.12) answered at 22:20. Row W10-005 gives the same saying at Rev.22.7 ('Καὶ ἰδού, ἔρχομαι ταχύ') with the same 22:20 argument and writes 'contested (Jesus or the angel)'. work/s4.py: the two skeleton words of the saying stand in RP at 3:11, 22:7, 22:12 and 22:20.
  - For 22:13 ('Ἐγὼ τὸ Ἄλφα καὶ τὸ Ὦ', Rev_rp.txt Rev.22.13) the notes record a rival speaker, God, as 'recorded, not decided', and write no speaker from the closed list of section 8 rule 7 for that verse; rule 7 writes an undecided pair as contested with its two candidates.
  - book_strategy_Rev.md section 7 (line 258) lists 22:6, 22:7, 22:10-22:11, 22:14-22:15 and 22:18-22:19 as contested and does not list 22:12-22:13, so the row's outcome has the strategy's support; the row's own two arguments do not agree with each other.
disposition: for_fable_end_review
reason: W10-007 keeps 22:12 in the row because 'a change of person inside a speech that goes on ends nothing', yet its speaker record changes from contested (the angel or Jesus) at 22:10-22:11 to Jesus at 22:12; and 22:13 has no closed-list speaker. The two arguments of the row pull against each other: if the speaker changes at 22:12 (Ἰδού, ἔρχομαι ταχύ), the speech of 22:10 does not go on and the rejected split 22:11/22:12 gains a ground; if the speech goes on, 22:12 is as contested as 22:10-22:11. The outcome has the strategy's support (§7 line 258 lists 22:10-22:11 and not 22:12-22:13 as contested), and RP has no speech formula and no pilcrow at 22:12 (work/s4.py), so the span stands. Which argument the row should keep is a speaker ruling on a divided reading; see seam_decision_22:11_22:12. It is settled by the same ruling as L1-W10-011.

finding: L1F-W10-006
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Row W10-007 device_notes give a verse extent for its first two speakers ('for 22:10-22:11', 'at 22:12') and none for the third, 'contested (Jesus or John)', whose signal is quoted from Rev_rp.txt Rev.22.14 only; 22:15, the last verse of the row, has no stated speaker. Section 8 rule 7 and convention C3 ask for a speaker in every row of 22:6-22:21; book_strategy_Rev.md section 7 (line 258) names 22:14-22:15 together as contested.
  - Rev_rp.txt Rev.22.15 carries no speech formula and no first-person form at its head (bytes read by work/s4.py), so the extent 22:14-22:15 is what the row's own signal covers.
disposition: correction
reason: W10-007 gives a verse extent for its first two speakers ('for 22:10-22:11', 'at 22:12') and none for the third, whose signal is quoted from 22:14 only, so 22:15 has no stated speaker. RP 22:15 opens Ἔξω and holds no speech formula and no first-person form (verse read by work/s4.py), so the voice of 22:14 runs on through it, and strategy §7 line 258 names 22:14-22:15 together as contested. Correction 13 adds the extent 'for 22:14-22:15'; it decides no speaker. RP and SBLGNT differ in 22:14 after the first two words, which the row discloses; the extent does not depend on that wording.

finding: L2-W10-011
by: L2
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W10-007 strongest_rejected_alternative: 'That split is rejected because 22:12 carries no speech formula and pmarks_Rev.json shows no RP pilcrow there (EXTRACTED).'
  - Lens step 5 of the brief: 'the absence of a mark is never counter-evidence'. The rival seam 22:11/22:12 is rejected partly on the absent RP pilcrow at 22:12 (pmarks_Rev.json: RP pilcrows at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21).
  - The other ground stands without it: Rev_rp.txt Rev.22.12 opens Ἰδού, ἔρχομαι ταχύ (rp:Rev.22.12) and holds no word of saying (work/s04_analysis.py section D: none in RP 22:7, 22:12, 22:14, 22:18). The rationale already discloses the absent mark in its own sentence: 'pmarks_Rev.json shows no RP pilcrow at 22:12 (EXTRACTED).'
  - §8 rule 9 forbids a conclusion from an absent pilcrow only at a chapter's first verse, so the row may stand; the correction removes the mark from the grounds of rejection and keeps the wording row W10-005 uses for the same ground.
disposition: dismissed
reason: W10-007 rejects a split at 22:11/22:12 because 22:12 has no speech formula and no RP pilcrow. Both facts are true: RP 22:12 opens Ἰδού, ἔρχομαι ταχύ with no word of saying, and pmarks_Rev.json holds no Rev.22.12 (work/s4.py). §8 rule 9, the rule binding on this lane, bars a conclusion from an absent pilcrow only at a chapter's first verse, and 22:12 is not one; the lens grants that the row may stand. The rejection holds on the missing speech formula without the mark, so removing the mark would change no outcome. Dismissed as a correction; the wider question of what a row may say about a mark is carried under L1-W10-015.

finding: L2-W10-012
by: L2
kind: DEFECT
field: boundary_evidence_refs
objection:
  - W10-007 boundary_evidence_refs, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'rp:Rev.22.16 [WARRANT-close:far] first-person self-naming Ἐγὼ Ἰησοῦς (Rev_rp.txt) (EXTRACTED)' Layer rows: rp:Rev.22.16:0 parse_code=P-1NS tier REPORTED (A:REV.csv); sbl:Rev.22.16:0 parse_code=RP ----NS-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.16:1 parse_code=N-NSM tier REPORTED (A:REV.csv); sbl:Rev.22.16:1 parse_code=N- ----NSM- tier REPORTED (B:87-Re-morphgnt.txt).
  - W10-007 device_notes, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'Signal: Μακάριοι οἱ ποιοῦντες (rp:Rev.22.14), a third-person beatitude with no speech formula before it, sliced from Rev_rp.txt (EXTRACTED).' Layer rows: rp:Rev.22.14:7 parse_code=V-FDI-3S tier REPORTED (A:REV.csv); sbl:Rev.22.14:7 parse_code=V- 3FMI-S-- tier REPORTED (B:87-Re-morphgnt.txt); rp:Rev.22.14:19 parse_code=V-2AAS-3P tier REPORTED (A:REV.csv); sbl:Rev.22.14:19 parse_code=V- 3AAS-P-- tier REPORTED (B:87-Re-morphgnt.txt).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: refs entry 7 calls the head of 22:16 a 'first-person self-naming' and device_notes call 22:14 'a third-person beatitude', each under EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.16:0 is P-1NS at REPORTED; at 22:14 rp:Rev.22.14:2 is a participle, V-PAP-NPM, with no person, and the finite verbs rp:Rev.22.14:7 (V-FDI-3S) and :19 (V-2AAS-3P) are third person (work/s5.py), so 'third-person' is a reading of the clause. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-010
by: L2O
kind: CONCERN
field: device_notes
objection:
  - §8 rule 3: the label third-person is INFERRED; the sentence is tagged EXTRACTED
  - layer: rp:Rev.22.14:2 V-PAP-NPM (A:REV.csv, REPORTED), a participle, which carries no person; the label is the reader's (UNAVAILABLE from the layer)
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: device_notes call 22:14 'a third-person beatitude' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.14:2 is a participle, V-PAP-NPM, which carries no person; the finite verbs of the verse, rp:Rev.22.14:7 (V-FDI-3S) and :19 (V-2AAS-3P), are third person (work/s5.py). The label is the reader's. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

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
