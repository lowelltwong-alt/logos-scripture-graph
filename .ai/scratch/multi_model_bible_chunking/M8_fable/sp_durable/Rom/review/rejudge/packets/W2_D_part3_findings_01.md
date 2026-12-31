# Five findings on part 3 (1 of 2)

Five findings on part 3 that no judge has seen whole. The passages they name are given as they stand now; some numbers changed when passages were joined.

## Finding L2-W3-002, on the passage that is now W3-010
id: L2-W3-002
row_id: W3-012
field: boundary_rationale
kind: CONCERN
tier: byte
- evidence:
  - The rationale says '5:17 closes the series of contrasts on its third a fortiori conditional'. s4_build.py on the skeletons of Rom_rp.txt and Rom_sbl.txt: the conditional particle stands in 5:15-5:17 at rp 5:15, 5:17; sbl 5:15, 5:17 only, and in chapter 5 at rp 5:10, 5:15, 5:17; sbl 5:10, 5:15, 5:17; the a fortiori phrase stands in chapter 5 at rp 5:9, 5:10, 5:15, 5:17; sbl 5:9, 5:10, 5:15, 5:17.
  - Lexical: rp:Rom.5.15:9 (rom_lemma line 2102, lemma tier REPORTED; rom_parsing line 2102, code COND, tier REPORTED), rp:Rom.5.17:0 (rom_lemma line 2156, lemma tier REPORTED; rom_parsing line 2156, code COND, tier REPORTED), twins sbl:Rom.5.15:9 (rom_lemma line 9291, lemma tier REPORTED; rom_parsing line 9291, code C- --------, tier REPORTED), sbl:Rom.5.17:0 (rom_lemma line 9345, lemma tier REPORTED; rom_parsing line 9345, code C- --------, tier REPORTED). The series of contrasts (5:15-5:17) therefore holds two a fortiori conditionals, and 5:17 is its second; it is the third only if 5:10, outside the series and the parent, is counted.
  - Kept a CONCERN because 'third' is true on the chapter-wide count; the possessive 'its' ties the count to the series, where the bytes give two.
- exact_correction:
  field: boundary_rationale
  old: on its third a fortiori conditional
  new: on its second a fortiori conditional

## Finding L2-W3-005, on the passage that is now W3-013
id: L2-W3-005
row_id: W3-015
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
- evidence:
  - The field says 'the second person plural begins at 6:11, not 6:12 (MEASURED)'. What the script measure supports is the pronoun: second-plural pronouns on the RP skeleton in 6:1-6:14 stand at 6:11, 6:12, 6:13, 6:14 (s4_build.py), first at 6:11, rp:Rom.6.11 "ὑμεῖς".
  - A second-plural verb stands earlier in the same parent, at 6:3: rp:Rom.6.3:1 (rom_lemma line 2295, lemma tier REPORTED; rom_parsing line 2295, code V-PAI-2P, tier REPORTED) and sbl:Rom.6.3:1 (rom_lemma line 9484, lemma tier REPORTED; rom_parsing line 9484, code V- 2PAI-P--, tier REPORTED), present active indicative second plural in both twins. The MEASURED word covers more than was measured; the row's own rationale and W3-014 word the same fact as 'pronouns'. The rival's rejection (6:11 against 6:12) is not changed.
- exact_correction:
  field: strongest_rejected_alternative
  old: the second person plural begins at 6:11
  new: the second person plural pronouns begin at 6:11

## Finding L2-W3-006, on the passage that is now W3-006
id: L2-W3-006
row_id: W3-008
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - Refs entry 2: 'verse-final aorist repeats that of 5:6, an inclusio (MEASURED)'. The measured fact is the repeated last skeleton word of 5:6 and 5:8 (s3_checks.py: the same word ends both verses in RP and in SBLGNT). 'An inclusio' is a reading, which the row's own rationale and rejected-alternative field tier INFERRED; 'aorist' is a grammatical label (strategy section 8 rule 8: INFERRED).
  - Lexical support for the label, at its producer's tier: rp:Rom.5.6:10 (rom_lemma line 1934, lemma tier REPORTED; rom_parsing line 1934, code V-2AAI-3S, tier REPORTED), rp:Rom.5.8:17 (rom_lemma line 1967, lemma tier REPORTED; rom_parsing line 1967, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.6:11 (rom_lemma line 9123, lemma tier REPORTED; rom_parsing line 9123, code V- 3AAI-S--, tier REPORTED), sbl:Rom.5.8:17 (rom_lemma line 9156, lemma tier REPORTED; rom_parsing line 9156, code V- 3AAI-S--, tier REPORTED).
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)
    - rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)
    - rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)
    - rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)
    - rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)
  - new:
    - rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)
    - rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)
    - rp:Rom.5.8 [WARRANT-close:near] verse-final verb repeats that of 5:6 (MEASURED)
    - rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)
    - rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)

## Finding L2-W3-008, on the passage that is now W3-004
id: L2-W3-008
row_id: W3-006
field: boundary_evidence_refs
kind: CONCERN
tier: wording
- evidence:
  - Refs entry 3 is 'web:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun; parent seam graded B (EXTRACTED)'. The warrant is Greek: the rationale argues it from the RP verse (rp:Rom.5.1 "Δικαιωθέντες οὖν"), and the noun and participle are rp:Rom.4.25:10 (rom_lemma line 1840, lemma tier REPORTED; rom_parsing line 1840, code N-ASF, tier REPORTED) and rp:Rom.5.1:0 (rom_lemma line 1842, lemma tier REPORTED; rom_parsing line 1842, code V-APP-NPM, tier REPORTED) (twins sbl:Rom.4.25:10 (rom_lemma line 9028, lemma tier REPORTED; rom_parsing line 9028, code N- ----ASF-, tier REPORTED), sbl:Rom.5.1:0 (rom_lemma line 9030, lemma tier REPORTED; rom_parsing line 9030, code V- -APPNPM-, tier REPORTED)). Every other close:far entry of the part's fifteen rows cites rp:.
  - The one tier word EXTRACTED also covers 'the participle resumes the justification noun', which the rationale tiers INFERRED; only the grade B is EXTRACTED from the strategy table. The correction changes the token only; the tier split is left to the BOSS because a refs entry in these rows carries one tier word.
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.4.23 [WARRANT-onset:near] contrast clause applies the writing beyond Abraham (INFERRED)
    - rp:Rom.4.22 [WARRANT-onset:far] dio conclusion of the row before (INFERRED)
    - rp:Rom.4.25 [WARRANT-close:near] relative-clause confessional formula closes the parent (REPORTED)
    - web:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun; parent seam graded B (EXTRACTED)
    - rp:Rom.4.22-Rom.5.1 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)
  - new:
    - rp:Rom.4.23 [WARRANT-onset:near] contrast clause applies the writing beyond Abraham (INFERRED)
    - rp:Rom.4.22 [WARRANT-onset:far] dio conclusion of the row before (INFERRED)
    - rp:Rom.4.25 [WARRANT-close:near] relative-clause confessional formula closes the parent (REPORTED)
    - rp:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun; parent seam graded B (EXTRACTED)
    - rp:Rom.4.22-Rom.5.1 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)

## Finding L2-W3-009, on the passage that is now W3-013
id: L2-W3-009
row_id: W3-015
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - Class of one pattern, filed once. Strategy section 8 rule 8 tiers a grammatical label INFERRED. Where a clause carries a sliced quotation and a label, several rows write '(EXTRACTED) [sliced]' with no note that the label is INFERRED: W3-015 rationale at 6:12 ('opens with a prohibition and oun'), W3-004 rationale at 4:13 ('a negated gar clause'), W3-013 rationale at 6:5 ('opens a conditional with gar'), W3-014 rationale at 6:5 and 6:8 ('conditionals'), and the refs entries W3-005[0] ('relative pronoun ... (EXTRACTED)') and W3-015[2] ('prohibition with oun ... (EXTRACTED)'). Other clauses of the same rows do add the note ('[sliced; mood label (INFERRED)]').
  - Every one of these labels agrees with the lexical layer at REPORTED, for example rp:Rom.6.12:2 (rom_lemma line 2432, lemma tier REPORTED; rom_parsing line 2432, code V-PAM-3S, tier REPORTED) and sbl:Rom.6.12:2 (rom_lemma line 9618, lemma tier REPORTED; rom_parsing line 9618, code V- 3PAD-S--, tier REPORTED) (imperative third singular), rp:Rom.4.18:0 (rom_lemma line 1728, lemma tier REPORTED; rom_parsing line 1728, code R-NSM, tier REPORTED) (relative pronoun), rp:Rom.6.5:0 (rom_lemma line 2334, lemma tier REPORTED; rom_parsing line 2334, code COND, tier REPORTED) (conditional particle). No label is wrong; the tier word is stronger than rule 8 allows for a label without a source line.
exact_correction: null
no_correction_reason: A class-level convention question across five rows (does '(EXTRACTED) [sliced]' cover only the quotation?); the remedy is one sweep of the bracket notes or a BOSS ruling that the convention stands, not a single-string change.

## The same reviewer's notes on the steps for the passage that is now W3-004
row_id: W3-006
- checks:
  [1]
    step: 1 Splices
    result: 5 token-quoted Greek strings (rp 5, sbl 0), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:4:23, rp:4:24, rp:4:25, rp:5:1. No Greek stands outside a token-quoted string.
  [2]
    step: 2 Witness differences
    result: pmarks sign verses in the span: none; rp_sbl_differences verses in the span: none; each is written as a bare C:V location in device_notes (script test true). No sign site and no difference verse in 4:23-4:25 (pmarks); the row says none.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.4.23-Rom.4.25 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:5.1, rp:4.22, rp:5.1, web:5.1; no sbl: token on 14:24-14:26 and nothing names 16:25.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 4:22/4:23: de with a change of referent (see W3-005). Close 4:25/5:1: the last noun of 4:25, rp:Rom.4.25:10 (rom_lemma line 1840, lemma tier REPORTED; rom_parsing line 1840, code N-ASF, tier REPORTED), is taken up by the participle rp:Rom.5.1:0 (rom_lemma line 1842, lemma tier REPORTED; rom_parsing line 1842, code V-APP-NPM, tier REPORTED) with rp:Rom.5.1:1 (rom_lemma line 1843, lemma tier REPORTED; rom_parsing line 1843, code CONJ, tier REPORTED); twins sbl:Rom.4.25:10 (rom_lemma line 9028, lemma tier REPORTED; rom_parsing line 9028, code N- ----ASF-, tier REPORTED), sbl:Rom.5.1:0 (rom_lemma line 9030, lemma tier REPORTED; rom_parsing line 9030, code V- -APPNPM-, tier REPORTED). The participle is aorist passive, nominative plural masculine in both twins. A stem link with an inferential oun tells against the seam as a break; the plan grades it B and the row says the link counts against it.
  [5]
    step: 5 Marks
    result: pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): none; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated.
  [6]
    step: 6 The lexical layer
    result: Noun and participle are two lexemes of one stem: G1347 (rom_concordance_by_lemma line 632; rp refs 4.25,5.18; sbl refs 4.25,5.18, link tier INFERRED) and G1344 (rom_concordance_by_lemma line 523; rp refs 2.13,3.4,3.20,3.24,3.26,3.28,3.30,4.2,4.5,5.1,5.9,6.7,8.30,8.30,8.33; sbl refs 2.13,3.4,3.20,3.24,3.26,3.28,3.30,4.2,4.5,5.1,5.9,6.7,8.30,8.30,8.33, link tier INFERRED). The row's 'stem' is right; a lemma link would not be.
  [7]
    step: 7 Tiers on Greek claims
    result: Confessional-formula status carried at REPORTED/INFERRED; grade B EXTRACTED from the strategy table. The far-side refs entry carries a web: token and one EXTRACTED tier over a Greek grammatical label: finding L2-W3-008.

## The same reviewer's notes on the steps for the passage that is now W3-006
row_id: W3-008
- checks:
  [1]
    step: 1 Splices
    result: 6 token-quoted Greek strings (rp 5, sbl 1), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:5:6, rp:5:8, rp:5:9, sbl:5:6. No Greek stands outside a token-quoted string.
  [2]
    step: 2 Witness differences
    result: pmarks sign verses in the span: 5:6; rp_sbl_differences verses in the span: 5:6; each is written as a bare C:V location in device_notes (script test true). Onset at difference verse 5:6: the first two words stand in both witnesses (SBLGNT inside a sign pair) and SBLGNT repeats the adverb later at a sign; the row says so and slices it. The verse-final verb of 5:6 and 5:8 stands in both.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.5.6-Rom.5.8 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:5.9, rp:5.5, rp:5.9; no sbl: token on 14:24-14:26 and nothing names 16:25.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 5:5/5:6: gar (against, as the row says). Close 5:8/5:9: 5:9 opens dative adjective, oun, adverb, rp:Rom.5.9:1 (rom_lemma line 1969, lemma tier REPORTED; rom_parsing line 1969, code CONJ, tier REPORTED), sbl:Rom.5.9:1 (rom_lemma line 9158, lemma tier REPORTED; rom_parsing line 9158, code C- --------, tier REPORTED). Tested as a conclusion first, the oun draws the a fortiori inference out of the death named in 5:8, so the Greek tells against this close; the row keeps the merge 5:6-5:11 as its main rival and holds medium_low.
  [5]
    step: 5 Marks
    result: pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): none; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated.
  [6]
    step: 6 The lexical layer
    result: The verse-final verbs are one lexeme and one parse in both twins: rp:Rom.5.6:10 (rom_lemma line 1934, lemma tier REPORTED; rom_parsing line 1934, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.6:11 (rom_lemma line 9123, lemma tier REPORTED; rom_parsing line 9123, code V- 3AAI-S--, tier REPORTED), rp:Rom.5.8:17 (rom_lemma line 1967, lemma tier REPORTED; rom_parsing line 1967, code V-2AAI-3S, tier REPORTED), sbl:Rom.5.8:17 (rom_lemma line 9156, lemma tier REPORTED; rom_parsing line 9156, code V- 3AAI-S--, tier REPORTED) (aorist active indicative third singular; the two editions spell the lemma differently, one key, rule 4). The a fortiori phrase MEASURED in chapter 5 at rp 5:9, 5:10, 5:15, 5:17; sbl 5:9, 5:10, 5:15, 5:17.
  [7]
    step: 7 Tiers on Greek claims
    result: Rationale and rejected-alternative fields separate the MEASURED repetition from the INFERRED frame; refs entry 2 does not (finding L2-W3-006).

## The same reviewer's notes on the steps for the passage that is now W3-010
row_id: W3-012
- checks:
  [1]
    step: 1 Splices
    result: 3 token-quoted Greek strings (rp 3, sbl 0), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:5:18, rp:5:21, rp:6:1. No Greek stands outside a token-quoted string.
  [2]
    step: 2 Witness differences
    result: pmarks sign verses in the span: none; rp_sbl_differences verses in the span: none; each is written as a bare C:V location in device_notes (script test true). No sign site and no difference verse in 5:18-5:21 (pmarks); the row says none. The far-side verse 6:1 is a difference verse outside the span; the row quotes only its first three words, which both print.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.5.18-Rom.5.21 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:6.1, rp:5.17, rp:6.1; no sbl: token on 14:24-14:26 and nothing names 16:25.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 5:17/5:18: ara oun, tested first as a conclusion by the row. Close 5:21/6:1: 6:1 opens the question formula, rp:Rom.6.1:1 (rom_lemma line 2274, lemma tier REPORTED; rom_parsing line 2274, code CONJ, tier REPORTED), rp:Rom.6.1:2 (rom_lemma line 2275, lemma tier REPORTED; rom_parsing line 2275, code V-FAI-1P, tier REPORTED), twins sbl:Rom.6.1:1 (rom_lemma line 9463, lemma tier REPORTED; rom_parsing line 9463, code C- --------, tier REPORTED), sbl:Rom.6.1:2 (rom_lemma line 9464, lemma tier REPORTED; rom_parsing line 9464, code V- 1FAI-P--, tier REPORTED). The objection of 6:1 is built from the wording of 5:20-5:21 (see step 6), a link across the seam; the formula with the me genoito of 6:2 bears it (grade A).
  [5]
    step: 5 Marks
    result: pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): none; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated.
  [6]
    step: 6 The lexical layer
    result: Word links across 5:21/6:1: the abounding verb at 5:20 twice and 6:1, G4121 (rom_concordance_by_lemma line 701; rp refs 5.20,5.20,6.1; sbl refs 5.20,5.20,6.1, link tier INFERRED); the grace noun on the skeleton at 5:20, 5:21, 6:1, 6:14, 6:15 (MEASURED, s4_build.py). Reign lexeme at 5:14, 5:17, 5:21 and 6:12: G0936 (rom_concordance_by_lemma line 682; rp refs 5.14,5.17,5.17,5.21,5.21,6.12; sbl refs 5.14,5.17,5.17,5.21,5.21,6.12, link tier INFERRED), matching the row's MEASURED list.
  [7]
    step: 7 Tiers on Greek claims
    result: The verse-final phrase at 5:21 is MEASURED by the strategy's generator (book_strategy_Rom.md line 53) and re-sliced by the row; the rationale counts 'its third a fortiori conditional' (finding L2-W3-002).

## The same reviewer's notes on the steps for the passage that is now W3-013
row_id: W3-015
- checks:
  [1]
    step: 1 Splices
    result: 15 token-quoted Greek strings (rp 10, sbl 5), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:6:11, rp:6:12, rp:6:13, rp:6:14, rp:6:15, sbl:6:11, sbl:6:12, sbl:6:13, sbl:6:14. No Greek stands outside a token-quoted string.
  [2]
    step: 2 Witness differences
    result: pmarks sign verses in the span: 6:11, 6:12, 6:13; rp_sbl_differences verses in the span: 6:11, 6:12, 6:13, 6:14; each is written as a bare C:V location in device_notes (script test true). 6:11, 6:12, 6:13 and 6:14 are sliced in both witnesses. The verse-final 'our Lord' phrase of 6:11 is RP only (MEASURED: last-three-word test true in RP, false in SBLGNT, s3_checks.py), and the row says the strategy's signal there is RP only; the rival 6:11/6:12 is not rejected on that word but on the person change and the non-family status of 6:12. The 6:14 antithesis stands in both (elided against full adversative).
  [3]
    step: 3 Numbering and zones
    result: Span Rom.6.11-Rom.6.14 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:6.15, rp:6.10, rp:6.15; no sbl: token on 14:24-14:26 and nothing names 16:25.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 6:10/6:11 as in W3-014. Interior 6:12: negative, oun and a third-singular imperative, rp:Rom.6.12:1 (rom_lemma line 2431, lemma tier REPORTED; rom_parsing line 2431, code CONJ, tier REPORTED), rp:Rom.6.12:2 (rom_lemma line 2432, lemma tier REPORTED; rom_parsing line 2432, code V-PAM-3S, tier REPORTED), twin sbl:Rom.6.12:2 (rom_lemma line 9618, lemma tier REPORTED; rom_parsing line 9618, code V- 3PAD-S--, tier REPORTED). Close 6:14/6:15: 6:14 gives its reason with gar, rp:Rom.6.14:1 (rom_lemma line 2475, lemma tier REPORTED; rom_parsing line 2475, code CONJ, tier REPORTED); 6:15 opens the bare question with its own me genoito (inventory ti_oun_bare and me_genoito at 6:15), and the last five skeleton words of 6:14 return inside 6:15 (MEASURED, s4_build.py: True): the objection is generated from 6:14, a link, while the formula with its answer bears the seam (grade A), as the carried W4 row also states.
  [5]
    step: 5 Marks
    result: pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): 6:12, 6:15; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated.
  [6]
    step: 6 The lexical layer
    result: The 6:11 verb is imperative second plural in both twins, rp:Rom.6.11:3 (rom_lemma line 2413, lemma tier REPORTED; rom_parsing line 2413, code V-PNM-2P, tier REPORTED), sbl:Rom.6.11:3 (rom_lemma line 9602, lemma tier REPORTED; rom_parsing line 9602, code V- 2PMD-P--, tier REPORTED); the row holds the mood label at INFERRED. The rejected-alternative field says 'the second person plural begins at 6:11' as MEASURED, but a second-plural verb stands at 6:3 (rp:Rom.6.3:1 (rom_lemma line 2295, lemma tier REPORTED; rom_parsing line 2295, code V-PAI-2P, tier REPORTED), sbl:Rom.6.3:1 (rom_lemma line 9484, lemma tier REPORTED; rom_parsing line 9484, code V- 2PAI-P--, tier REPORTED)): finding L2-W3-005.
  [7]
    step: 7 Tiers on Greek claims
    result: Mark claims EXTRACTED and right (pilcrows at 6:12 and 6:15); 6:12 as a non-family oun onset is EXTRACTED from the strategy (line 59). The rationale puts 'prohibition' under EXTRACTED [sliced] (class finding L2-W3-009).

## Passage W3-004, 4:23-4:25
decision_id: W3-004
book: Rom
model_id: M8
chunk_index_in_book: 21
span: Rom.4.23-Rom.4.25
boundary_rationale: Onset 4:23, the verse after the seam: rp:Rom.4.23 "Οὐκ ἐγράφη δὲ δι’ αὐτὸν μόνον," sets a contrast that 4:24 completes with rp:Rom.4.24 "ἀλλὰ καὶ δι’ ἡμᾶς," (EXTRACTED) [sliced], moving the reckoning from Abraham to the readers (INFERRED). The verse before the seam: 4:22 concludes with dio and the quotation's wording (INFERRED). Close 4:25, near side: a relative-clause confessional formula in two balanced members, rp:Rom.4.25 "ὃς παρεδόθη διὰ τὰ παραπτώματα ἡμῶν," and rp:Rom.4.25 "καὶ ἠγέρθη διὰ τὴν δικαίωσιν ἡμῶν." (EXTRACTED) [sliced; formula status (REPORTED) by the strategy's hardness entry, (INFERRED) here]. Far side: 5:1 resumes the last noun of 4:25 with an aorist participle and oun, rp:Rom.5.1 "Δικαιωθέντες οὖν ἐκ πίστεως,", and turns to the first person plural of peace with God (INFERRED); the plan sets the parent seam 4:25/5:1 here and grades it B (EXTRACTED) [book_strategy_Rom.md section 5]. The word link across the seam counts against it (INFERRED).
- boundary_evidence_refs:
  - rp:Rom.4.23 [WARRANT-onset:near] contrast clause applies the writing beyond Abraham (INFERRED)
  - rp:Rom.4.22 [WARRANT-onset:far] dio conclusion of the row before (INFERRED)
  - rp:Rom.4.25 [WARRANT-close:near] relative-clause confessional formula closes the parent (REPORTED)
  - rp:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun (INFERRED); parent seam graded B (EXTRACTED)
  - rp:Rom.4.22-Rom.5.1 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)
strongest_rejected_alternative: No seam at 4:25/5:1, carrying the row on into 5:1-5:2 on the word link of the justification stem (MEASURED) [that stem stands in 4:25 and 5:1]. Rejected: 4:25/5:1 is a parent seam of the plan and a hard row boundary (EXTRACTED) [strategy section 8 rule 1]; which of 5:1, 5:12 or 6:1 is the macro hinge is a class question for MODEL, not this row's (EXTRACTED) [strategy section 1].
literature_type_guess: application to the readers closed by a confessional formula
confidence: medium
strong_or_hebrew_tags_used: (none)
wj_or_red_letter_considered: False
frontier_flag_considered: True
non_authorizing: True
review_status: candidate_review_complete
candidate_hold_state: null
candidate_hold_basis: null
parent_collection: P09 (Abraham)
unit_type: argument
writer_part: W3
writer_decision_id: W3-6
writer_attempt_id: rom_writer_W3_a1
- observed_substrate_signals:
  - confessional formula (4:25)
  - first person plural turn (4:24-4:25)
device_notes: Reception note: readings of the two members of 4:25 differ among readers and are not adjudicated here (ASSUMED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE). The macro hinge at 5:1 is disclosed, not decided (EXTRACTED) [strategy section 1]. SBLGNT signs inside this row: none (EXTRACTED) [sign list read by script from pmarks_Rom.json]. Difference verses inside this row: none (EXTRACTED) [difference list read by script from pmarks_Rom.json]. RP pilcrows: none at the front seam, none inside, none at the end seam (EXTRACTED). Licence attribution, carried as the brief requires and claiming nothing (EXTRACTED): Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
language: G

## Passage W3-006, 5:6-5:8
decision_id: W3-006
book: Rom
model_id: M8
chunk_index_in_book: 23
span: Rom.5.6-Rom.5.8
boundary_rationale: Onset 5:6, the verse after the seam: rp:Rom.5.6 "Ἔτι γὰρ χριστός," opens a statement about Christ's death for the ungodly (EXTRACTED) [sliced]. The verse before the seam: 5:5 ends the chain on the gift of the Spirit (INFERRED). The gar ties 5:6 to the love named in 5:5 and weakens the seam (INFERRED). Interior: 5:6 and 5:8 both end on the same verb, rp:Rom.5.6 "ὑπὲρ ἀσεβῶν ἀπέθανεν." closing 5:6, and at the close of the second verse named, rp:Rom.5.8 "χριστὸς ὑπὲρ ἡμῶν ἀπέθανεν." (MEASURED) [the last skeleton word of both verses is the same aorist], an inclusio round the maxim of 5:7 (INFERRED). Close 5:8, near side: Christ's death on behalf of the speakers is named as the proof of God's love (INFERRED). Far side: 5:9 opens an a fortiori inference with oun, rp:Rom.5.9 "Πολλῷ οὖν μᾶλλον," (EXTRACTED) [sliced]; the phrase much more stands at 5:10, 5:15 and 5:17 as well (MEASURED), so the a fortiori form opens a new step (INFERRED).
- boundary_evidence_refs:
  - rp:Rom.5.6 [WARRANT-onset:near] gar clause on Christ's death for the ungodly (INFERRED)
  - rp:Rom.5.5 [WARRANT-onset:far] the chain ends on the gift of the Spirit (INFERRED)
  - rp:Rom.5.8 [WARRANT-close:near] verse-final verb repeats that of 5:6 (MEASURED)
  - rp:Rom.5.9 [WARRANT-close:far] a fortiori inference with oun opens the next step (INFERRED)
  - rp:Rom.5.5-Rom.5.9 [ANCHOR] the span with its seam context, read from both sides (EXTRACTED)
strongest_rejected_alternative: A row 5:6-5:11 running to the OU_MONON_DE close of the parent, on the ground that 5:9-5:10 argue from the death named in 5:6-5:8 (INFERRED). Rejected: the repeated verse-final verb of 5:6 and 5:8 closes a frame (MEASURED) [(INFERRED) as a frame] and 5:9 opens with an inferential form that starts a new step (INFERRED); the merge stays the main rival (INFERRED).
literature_type_guess: argument on Christ's death for the weak, framed by a repeated verb
confidence: medium_low
strong_or_hebrew_tags_used: (none)
wj_or_red_letter_considered: False
frontier_flag_considered: True
non_authorizing: True
review_status: candidate_review_complete
candidate_hold_state: null
candidate_hold_basis: null
parent_collection: P10 (Peace and hope of the justified)
unit_type: argument
writer_part: W3
writer_decision_id: W3-8
writer_attempt_id: rom_writer_W3_a1
- observed_substrate_signals:
  - verse-final repeated aorist (5:6, 5:8)
  - SBLGNT sign site 5:6
  - difference verse 5:6
device_notes: 5:6 is a difference verse at this row's onset: RP opens with the particle pair and the name, and SBLGNT prints the pair inside a sign span and repeats the adverb later in the verse (EXTRACTED) [sliced below]; the onset rests on the subject change, which both print (INFERRED). Sign sites (SBLGNT, variant marking only, never a seam driver) in the span: 5:6 (EXTRACTED) [the variant-site key of the pmarks file]. Verses where RP and SBLGNT wording differ on the skeleton: 5:6 (EXTRACTED) [the difference key of the pmarks file], and every one is sliced in both witnesses below (EXTRACTED). No RP pilcrow falls on the first verse, inside, or on the verse after the last of this row (EXTRACTED). 5:6: rp:Rom.5.6 "ἀσθενῶν, κατὰ καιρὸν" and SBLGNT reads sbl:Rom.5.6 "ἀσθενῶν ⸀ἔτι κατὰ" (EXTRACTED) [sliced]. What follows is the licence attribution, which asserts nothing about the text (EXTRACTED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
language: G
