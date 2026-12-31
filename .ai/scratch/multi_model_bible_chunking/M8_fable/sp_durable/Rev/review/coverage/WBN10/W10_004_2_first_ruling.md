# W10-004, 22:1-22:5: what the first judge decided on this row

finding: L1-W10-004
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse (EXTRACTED); Rev.22.1 is chapter 22's first verse and the row's confidence sentence counts 'no ... mark' at its onset against it.
  - The confidence stays supported without it: the close is the C-graded parent seam 22:5/22:6 (book_strategy_Rev.md §5, P37 row, EXTRACTED).
disposition: correction
reason: W10-004 lowers its confidence partly because its onset at 22:1 has no mark. 22:1 is chapter 22's first verse, and §8 rule 9 says to conclude nothing from an absent pilcrow there. Correction 7 removes 'or mark' and nothing else; the other grounds stand as measured: no formula key at 22:1 (work/s4.py) and the C-graded close 22:5/22:6 (strategy §5, line 193). L1's longer wording was not taken because the row already discloses the absent pilcrow in its own sentence.

finding: L1-W10-005
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt prints other forms of the same verb of showing inside this part: Rev.21.9 'δείξω', Rev.22.6 'δεῖξαι', Rev.22.8 'δεικνύοντός' (Robinson-Pierpont, Unlicense); s3_check.py finds the stem in RP 1:1, 4:1, 17:1, 21:9, 22:6 and 22:8 and the aorist form only at 21:10 and 22:1 (MEASURED).
  - The row's own strongest_rejected_alternative calls the 22:8 form 'the showing participle', so the sentence 'a verb that RP prints only at 21:10 and 22:1' is false as written and true only of the form.
disposition: correction
reason: W10-004 calls it 'a verb that RP prints only at 21:10 and 22:1'. Measured over the 404 RP verses (work/s4.py): the word ἔδειξέν is byte-identical at 21:10 and 22:1 and stands in no other verse, while the verb's stem stands in 8 verses (1:1, 4:1, 17:1, 21:9, 21:10, 22:1, 22:6, 22:8), the same 8 the layer counts for lexeme key G1166 (book_occurrences rp, tier MEASURED; work/s5.py). The row's own rejected alternative cites the participle of the same verb at 22:8. The 'only' is true of the form and false of the verb; correction 6 says 'verb form'. The onset 21:27/22:1 leans on this word; SBLGNT prints the same word at both verses, so nothing here turns on a witness difference.

finding: L2-W10-006
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-004 boundary_rationale: 'Onset, near side: 22:1 opens a second showing by the guide, Καὶ ἔδειξέν μοι (rp:Rev.22.1), a verb that RP prints only at 21:10 and 22:1, swept over all 404 verses by w10_measure.py (MEASURED).'
  - Layer (W10_word_study.v1.jsonl): lemma row G1166, book_occurrences tier MEASURED, RP count 8, RP refs Rev.1.1, Rev.4.1, Rev.17.1, Rev.21.9, Rev.21.10, Rev.22.1, Rev.22.6, Rev.22.8.
  - Own sweep of Rev_rp.txt (work/s06_build.py, accent-stripped word equality over all 404 RP verses): the form of rp:Rev.22.1 word 1, ἔδειξέν (rp:Rev.22.1), stands in 21:10, 22:1 only; the same lexeme key G1166 stands on these RP word rows of this part: rp:Rev.21.10:11 (V-AAI-3S); rp:Rev.21.9:24 (V-FAI-1S); rp:Rev.22.1:1 (V-AAI-3S); rp:Rev.22.6:21 (V-AAN); rp:Rev.22.8:20 (V-PAP-GSM).
  - book_strategy_Rev.md line 231 (§6) names the phrase at the two verses, not the verb: 'Under-split risk: 21:9-22:5, one parent of 24 verses, whose rows turn on the guide's actions (καὶ ἔδειξέν μοι at 21:10 and 22:1;'
  - The 'only' is true of the verb form and false of the verb. The row's own strongest_rejected_alternative cites the same verb at 22:8: 'The rival recorded in book_strategy_Rev.md §5 keeps the city vision open to 22:9, where 22:8 names τοῦ ἀγγέλου τοῦ δεικνύοντός μοι ταῦτα (rp:Rev.22.8) with the showing participle (EXTRACTED).'
disposition: correction
reason: W10-004 says 22:1 opens with 'a verb that RP prints only at 21:10 and 22:1' under MEASURED. Measured over the 404 RP verses (work/s4.py): the word ἔδειξέν is byte-identical at 21:10 and 22:1 and stands in no other verse, while the verb's stem stands in 8 verses (1:1, 4:1, 17:1, 21:9, 21:10, 22:1, 22:6, 22:8), the same 8 the layer counts for lexeme key G1166 (book_occurrences rp, tier MEASURED; work/s5.py). The layer rows rp:Rev.21.9:24 (V-FAI-1S), rp:Rev.22.6:21 (V-AAN) and rp:Rev.22.8:20 (V-PAP-GSM) carry the same key at REPORTED. Correction 6 says 'verb form'. The onset 21:27/22:1 leans on this word; SBLGNT prints the same word at both verses, so nothing here turns on a witness difference.

finding: L2-W10-007
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-004 boundary_rationale: 'The confidence is lowered: the onset rests on an act of the guide with no device or mark, and the close is a C-graded parent seam (INFERRED).'
  - The onset is 22:1, the first verse of chapter 22. §8 rule 9, as copied in the brief: 'say what you conclude from each separately, and conclude nothing from the absence of a pilcrow at a chapter's first verse'. The row discloses the absent pilcrow in its own sentence and then draws a lowered confidence from it.
  - pmarks_Rev.json (read by work/s02_struct.py): RP pilcrows in chapters 21-22 stand at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21; none at 22:1. rev_device_inventory.json, citation_sweep_constants (read by work/s06_build.py): the *_PAIRS lists that hold 21:22 are ['PANTOKRATOR_TITLE'] (family_role ['evidence']); the lists that hold 21:15: none; the lists that hold 22:1: none.
disposition: correction
reason: W10-004's confidence sentence says its onset rests on an act of the guide 'with no device or mark'. The onset is 22:1, chapter 22's first verse, where §8 rule 9 says to conclude nothing from an absent pilcrow; pmarks_Rev.json holds no Rev.22.1 and no formula key stands there (work/s4.py). Correction 7 is L2's: it removes 'or mark' and leaves the device ground and the C-graded close.

finding: L2-W10-008
by: L2
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - W10-004 strongest_rejected_alternative, tier word EXTRACTED on a sentence that carries a grammatical label or a lemma identification: 'The rival recorded in book_strategy_Rev.md §5 keeps the city vision open to 22:9, where 22:8 names τοῦ ἀγγέλου τοῦ δεικνύοντός μοι ταῦτα (rp:Rev.22.8) with the showing participle (EXTRACTED).' Layer rows: rp:Rev.22.8:20 parse_code=V-PAP-GSM tier REPORTED (A:REV.csv); sbl:Rev.22.8:20 parse_code=V- -PAPGSM- tier REPORTED (B:87-Re-morphgnt.txt); G1166 lexicon.tbesg=see row tier REPORTED (C:TBESG).
  - §8 rule 3, as copied in the brief: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.' Lens step 7: 'a label of your own is INFERRED'. Lens step 8: 'a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue.
disposition: for_fable_end_review
reason: Tier-form class, not correctable exactly: strongest_rejected_alternative calls the word of 22:8 'the showing participle' in a sentence tiered EXTRACTED. §8 rule 3 makes a grammatical label INFERRED, and the sentence's one tier word is EXTRACTED or MEASURED, the tier of the slice or sweep beside it. Re-measured: rp:Rev.22.8:20 is parsed V-PAP-GSM and sbl:Rev.22.8:20 V- -PAPGSM-, both REPORTED (work/s5.py), agreeing with the label. So the label is not wrong, only carried under a stronger word. No exact correction exists: changing the word to INFERRED would under-tier the slice, and L2O's parenthesis with three tier words is not the one-tier-word form of convention C9. The pattern stands in some 20 sentences of this part and is not peculiar to it, so it needs one ruling on the annotation form and one sweep (a class-level question), which would settle it. No seam rests on the tier word.

finding: L2O-W10-002
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - s04_check.py over Rev_rp.txt (404 verses): the skeleton form of ἔδειξέν stands in 2 verses (Rev.21.10, Rev.22.1), but words of the same verb stem stand in 8 RP verses: Rev.1.1 Rev.4.1 Rev.17.1 Rev.21.9 Rev.21.10 Rev.22.1 Rev.22.6 Rev.22.8 (MEASURED)
  - W10_word_study.v1.jsonl lemma row G1166: book_occurrences rp count 8, refs Rev.1.1 Rev.4.1 Rev.17.1 Rev.21.9 Rev.21.10 Rev.22.1 Rev.22.6 Rev.22.8 (MEASURED in the layer); word row rp:Rev.22.8:20 δεικνύοντός has lexeme key G1166 and parse V-PAP-GSM (A:REV.csv, REPORTED), the participle the same row calls the showing participle
  - the measured fact (the form occurs in 2 verses) stands; the sentence says it of the verb
disposition: correction
reason: W10-004 says 'a verb that RP prints only at 21:10 and 22:1'. Measured over the 404 RP verses (work/s4.py): the word ἔδειξέν is byte-identical at 21:10 and 22:1 and stands in no other verse, while the verb's stem stands in 8 verses (1:1, 4:1, 17:1, 21:9, 21:10, 22:1, 22:6, 22:8), the same 8 the layer counts for lexeme key G1166 (book_occurrences rp, tier MEASURED; work/s5.py). rp:Rev.22.8:20, the participle the same row cites, carries key G1166 with parse V-PAP-GSM at REPORTED. The measured fact holds of the form; correction 6 installs L2O's wording, 'verb form'. The onset 21:27/22:1 leans on this word; SBLGNT prints the same word at both verses, so nothing here turns on a witness difference.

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
