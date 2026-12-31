# W2-007, 3:7-3:13: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 2
id: L1-W2-016
row_id: W2-007
field: strongest_rejected_alternative
kind: DEFECT
tier: tier
evidence:
  - Rev_rp.txt Rev.3.11 holds Ἔρχομαι ταχύ byte-exact (rp:Rev.3.11) (MEASURED, s04_analyze.py)
  - book_strategy_Rev.md §8 rule 3 gives a witness reading its tier word with the file named (EXTRACTED); the sentence states only a reading and tiers it INFERRED
exact_correction:
  field: strongest_rejected_alternative
  old: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11) (INFERRED).
  new: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED).

id: L1-W2-017
row_id: W2-007
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - book_strategy_Rev.md §8 rule 14 reads 'Length and balance are never reasons.' and §6 reads 'A row is a literary unit and never a verse count; length and balance license nothing.' (EXTRACTED, the pinned strategy)
  - book_strategy_Rev.md §6 granularity reads, as guidance only, 'most rows should run from three to nine verses. A proclamation of four to seven verses is one row or two; the two longest (P07, P10) may take three.' (EXTRACTED); it sets no ceiling
exact_correction:
  field: boundary_rationale
  old: Seven verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).
  new: The span runs seven verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).


## FINDINGS of L1F on this row: 1
id: L1F-W2-013
row_id: W2-007
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
evidence:
  - W2_rows.jsonl W2-007 strongest_rejected_alternative: 'The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11) (INFERRED).' The words are a slice of Rev_rp.txt Rev.3.11, byte-exact there (s2_checks.py section A); a witness reading read from the file is EXTRACTED, and the sentence names no file.
  - book_strategy_Rev.md line 278: 'EXTRACTED (name the file)' (the tier list of §8 rule 3). Same case as L1F-W2-002; INFERRED is other than the evidence, in the weaker direction; no fact changes.
exact_correction:
  field: strongest_rejected_alternative
  old: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11) (INFERRED).
  new: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED).


## FINDINGS of L2 on this row: 1
id: L2-W2-006
row_id: W2-007
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
evidence:
  - The sentence ending '(rp:Rev.3.11) (INFERRED)' reports a witness reading; s4_analyse.py found its Greek run as an exact substring of Rev_rp.txt Rev.3.11, so the reading is EXTRACTED from Rev_rp.txt (strategy section 8 rule 3).
exact_correction:
  field: strongest_rejected_alternative
  old: (rp:Rev.3.11) (INFERRED)
  new: (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED)


## FINDINGS of L2O on this row: 1
id: L2O-W2-014
row_id: W2-007
field: strongest_rejected_alternative
kind: DEFECT
tier: tier
evidence:
  - The sentence reports a witness reading and nothing else: Rev_rp.txt rp:Rev.3.11 begins Ἔρχομαι ταχύ (s09_main.py: exact substring).
  - Strategy section 8 rule 3: a witness reading is EXTRACTED with its file named; INFERRED is for a reading of one's own. Row W2-003 tiers the same kind of sentence per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).
exact_correction:
  field: strongest_rejected_alternative
  old: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11) (INFERRED).
  new: The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED).


## STEP NOTES of L1 on this row
row_id: W2-007
checks:
  - (1)
    step: 1 seam from both sides (OW-3)
    result: onset 3:6/3:7: HEARING at 3:6; GRAPSON, LETTER_COMMISSION, LETTER_OPENING, TADE_LEGEI at 3:7 with a verse-start RP pilcrow and a mid-verse one at [52] (MEASURED). close 3:13/3:14: HEARING at 3:13, LETTER_OPENING at 3:14 with a verse-start RP pilcrow (MEASURED); both sides argued
  - (2)
    step: 2 devices
    result: the eight family hits in 3:7-3:13 (letter families 3:7, OIDA 3:8, COMING_SOON 3:11, VICTOR 3:12, HEARING 3:13) are named (MEASURED); the COMING_SOON rival at 3:10/3:11 is weighed
  - (3)
    step: 3 hymns, speech extent and speakers
    result: 2:1-3:22 lies in none of the speaker spans of §8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) (EXTRACTED, book_strategy_Rev.md), so C3 asks no speaker; no hymn in the span and the row is not typed hymn, so C2 does not apply
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: first verse 3:7 LETTER_OPENING, last verse 3:13 HEARING; VICTOR at 3:12 is followed by HEARING at 3:13 inside the row (MEASURED)
  - (5)
    step: 5 parents, typing and confidence
    result: span equals P09 3:7-3:13; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; the rival's rejection names the formulas that follow 3:11 and a 'three-verse tail', the count being descriptive beside that reason; a length sentence supports the one-row choice (finding)
  - (6)
    step: 6 narrated order, reception and allusions
    result: no event-order or school word in the row's own voice, no figure identified, no other book named and no allusion claimed; lexicon scan of every string field for sequel, flashback, recapitulat-, parallel account, cycle, restart, chronolog-, preterist, historicist, futurist, idealist, millenn- and 36 book, person and institution names: 0 hits outside the words-of-Jesus layer note; every before/after/then hit is a positional or quotation-order word (MEASURED, s04_analyze.py)
  - (7)
    step: 7 quotations and tiers
    result: 16 Greek runs, each byte-exact in the verse it cites (MEASURED, s04_analyze.py on Rev_rp.txt and Rev_sbl.txt); both attribution lines of §3 stand in device_notes; no WEB quotation; the 3:11 reading is tiered INFERRED (finding)

## STEP NOTES of L1F on this row
row_id: W2-007
checks:
  - (1)
    step: 1 seam from both sides
    result: Onset 3:6/3:7: HEARING pair at 3:6; LETTER_OPENING pair and RP verse-start pilcrow at 3:7 (grade A). Close 3:13/3:14: HEARING pair at 3:13; LETTER_OPENING pair and RP verse-start pilcrow at 3:14. Both faces argued.
  - (2)
    step: 2 devices
    result: Inventory pairs in 3:7-3:13: 8, all listed. COMING_SOON at 3:11 heads its verse in RP and is weighed as the chief rival and rejected; strategy section 2 lists COMING_SOON among the texture signals that never open a parent.
  - (3)
    step: 3 hymns, speech extent and speakers
    result: No hymn row and no verse of the speaker spans of strategy section 8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) lies in 3:7-3:13; the row calls the voice 'the speaker' of the speech opened at 1:17 and rests nothing on WEB quotation marks.
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: the only row of P09 opens at the commission verse 3:7 and ends at the hearing verse 3:13; the victor saying stands at 3:12, one verse before it. Register cited for 3:7; no ordinal given.
  - (5)
    step: 5 parents, typing and confidence
    result: Span 3:7-3:13 equals P09; unit_type proclamation; 7 verses in one row; confidence high on A-graded seams. The 3:10/3:11 rival is rejected because the tail would be 'cut off from its commission'; 'three-verse' describes the tail.
  - (6)
    step: 6 narrated order, reception and allusions
    result: Lexical scan of the row (s2_checks.py section H): none of rule 4's order words, no school name, no other biblical book and no allusion claim in 3:7-3:13; the figures of the verses are not identified with anyone. The one personal name in the row is in the layer label 'words-of-Jesus layer' of device_notes, which names no speaker of these verses.
  - (7)
    step: 7 quotations and tiers
    result: Greek runs in the row: 16, each byte-exact in the verse its token cites (s2_checks.py section A and s4_build.py; the suite's normalizer reports ok=142 fixed=0 defects=0 over the file). Both attribution lines of strategy section 3 end device_notes and equal the inventory's attribution strings (s3_followup.py section 4). No WEB quotation. Tier: a sliced RP reading at 3:11 carries INFERRED where the file is the evidence (finding L1F-W2-013).

## STEP NOTES of L2 on this row
row_id: W2-007
checks:
  - (1)
    step: 1 Splices
    result: 16 Greek runs in the row's string fields; 0 failed byte collation against the verse each cites in Rev_rp.txt (or Rev_sbl.txt for an sbl: citation), span Rev.3.7-Rev.3.13 (s4_analyse.py, re-run in s6_build.py).
  - (2)
    step: 2 Witness differences
    result: Sign verses of pmarks_Rev.json in the span: ['3:7', '3:9', '3:12']; the row lists ['3:7', '3:9', '3:12'] (equal). RP quotations at a difference verse whose words meet a sign or are not contiguous in SBLGNT's skeleton: none. RP quotations with a sign on a quoted word at a verse the witnesses do not differ in: none (rule 10 asks only the bare location there, and the row lists it). No disclosure duty arises.
  - (3)
    step: 3 Numbering and the standing clause
    result: Span Rev.3.7-Rev.3.13 is written on the WEB face and tiles with its neighbours (check_tiling.py GREEN, 51 of 51 verses); citation_sweep.py REFS, TAIL REF and PROSE REF arms report 0 problems and 0 zone_ref_warns; the row holds neither 12:17 nor 13:1 and writes no token at 12:18, so rule 11 does not reach it.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 3:6/3:7: 3:7 opens 'Καὶ τῷ ἀγγέλῳ'; 3:6 opens 'Ὁ ἔχων οὖς ἀκουσάτω'. Close 3:13/3:14: 3:13 opens 'Ὁ ἔχων οὖς ἀκουσάτω' and holds nothing else; 3:14 opens 'Καὶ τῷ ἀγγέλῳ'. The Greek bears both seams.
  - (5)
    step: 5 Marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrows in the span ['3:7']; mid-verse pilcrows {'3:7': [52]}; verse after the row 3:14, RP verse-start pilcrow True. Every one is stated in device_notes with its type and recorded offset: True. WEB footnote verses in the span none, row states none (equal). check_marks.py GREEN, 0 flags. The recorded mid-verse offset is an offset in the RP body before pilcrow removal (pmarks note), not an index into Rev_rp.txt; see unresolved_uncertainty.
  - (6)
    step: 6 The versional face
    result: No departure verse of rev_web_departures.v1.json lies in Rev.3.7-Rev.3.13 (its entries inside the part: ['Rev.2.27']); the row offers no WEB wording as evidence, and web_quotes is GREEN in the suite.
  - (7)
    step: 7 Tiers on Greek claims
    result: Finding L2-W2-006: a reading sliced from Rev_rp.txt at 3:11 is tiered INFERRED. Device signals against the inventory's pair sets: signals not in a pair set none; pairs of the eight letter families inside the span that the signals omit none. Counts and offsets the row gives are tiered EXTRACTED from pmarks_Rev.json and match it; judgments about a seam are tiered INFERRED.
  - (8)
    step: 8 Layer re-check
    result: The row makes no grammar, lemma or meaning claim: it names devices, quotes formulae and reports marks, and labels no form; layer_recheck is empty.
layer_recheck: []

## STEP NOTES of L2O on this row
row_id: W2-007
checks:
  - (1)
    step: 1 splices
    result: All 16 Greek runs of the row are exact substrings of the verse each cites in Rev_rp.txt or Rev_sbl.txt, from 3:7 to 3:13 and the verses beside the span (s09_main.py); none is bad.
  - (2)
    step: 2 witness differences
    result: SBLGNT sign verses in the span: 3:7, 3:9, 3:12; the row lists exactly these. RP/SBLGNT difference verses: 3:7, 3:8, 3:9, 3:12. The commission quoted at 3:7 is contiguous in SBLGNT and off its signs; at 3:8 and 3:12 the quoted words are contiguous too. 3:8 is a difference verse without a sign, ἀνεῳγμένην (rp:Rev.3.8) against ἠνεῳγμένην (sbl:Rev.3.8), at a word the row does not quote.
  - (3)
    step: 3 numbering and the standing clause
    result: Span 3:7-3:13 on the WEB face at offset zero; no token at 12:18, 13:1 or 12:17, so the standing clause is not touched; citation_sweep.py and check_tiling.py GREEN; no parent seam is straddled (P09 (To the assembly in Philadelphia)).
  - (4)
    step: 4 the seam in Greek, from both sides
    result: Onset 3:6/3:7: Καὶ τῷ ἀγγέλῳ (rp:Rev.3.7) with γράψον (rp:Rev.3.7): bears. Close 3:13/3:14: the hearing formula is the whole of 3:13 and 3:14 opens Καὶ τῷ ἀγγέλῳ (rp:Rev.3.14): bears. Rival 3:10/3:11: Ἔρχομαι ταχύ (rp:Rev.3.11) has no connective in either witness, but κράτει ὃ ἔχεις (rp:Rev.3.11) keeps the second person singular: the Greek is neutral to weakly against that seam.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrow at the first verse 3:7: yes; interior verse starts: none; mid-verse: 3:7 offset 52; at the next verse 3:14: verse start yes. What the row says of these marks agrees with the file, and it concludes nothing from an absence. WEB footnote verses in the span: none. SBLGNT signs are kept apart from pilcrows.
  - (6)
    step: 6 the versional face
    result: rev_web_departures.v1.json has one entry in this part, at 2:27, outside this span; no departure is missed and the row offers no feature of the WEB as Greek evidence.
  - (7)
    step: 7 tiers on Greek claims
    result: Witness reading at 3:11 tiered INFERRED where EXTRACTED is right: L2O-W2-014.
  - (8)
    step: 8 layer re-check
    result: 2 grammar, lemma or meaning claims re-checked against W2_word_study.v1.jsonl for 3:7-3:13: 2 HOLDS, 0 CONFLICTS, 0 UNAVAILABLE. Both twins' parses were read for each token.
layer_recheck:
  - (1)
    claim:
      field: strongest_rejected_alternative
      text: the COMING_SOON formula
    tokens:
      - rp:Rev.3.11:0
      - rp:Rev.3.11:1
      - sbl:Rev.3.11:0
      - sbl:Rev.3.11:1
    layer_rows:
      - (1)
        row: rp:Rev.3.11:0
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: rp:Rev.3.11:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (3)
        row: sbl:Rev.3.11:0
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (4)
        row: sbl:Rev.3.11:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G2064
        field: lexicon.tbesg.text (gloss column: to come/go)
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G5035
        field: lexicon.tbesg.text (gloss column: quickly)
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: The VICTOR promise Ὁ νικῶν (rp:Rev.3.12)
    tokens:
      - rp:Rev.3.12:1
      - sbl:Rev.3.12:1
    layer_rows:
      - (1)
        row: rp:Rev.3.12:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.3.12:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G3528
        field: lexicon.tbesg.text (gloss column: to conquer)
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null

## L1F's OPEN POINTS that name this passage
- (1)
  what: pmarks_Rev.json records mid-verse offsets 'in the RP body before pilcrow removal'. Measured (s2_checks.py section D): at 2:8, 2:12, 2:18, 3:7 and 3:14, which also carry a verse-start pilcrow, the recorded offset falls one character inside the TADE_LEGEI word of Rev_rp.txt; at 2:1 and 3:1 it falls on its first character.
  why_it_matters: The rows write 'recorded offset' and 'before the TADE_LEGEI words', which is true of the file, so this is no row finding; a consumer who slices Rev_rp.txt by the offset is one character late at five verses.

## L2's OPEN POINTS that name this passage
- (1)
  what: The mid-verse pilcrow offsets the rows repeat (41, 47, 48, 51, 48, 52, 50) are offsets in the RP body before pilcrow removal (pmarks_Rev.json rp_paragraph_midverse_note). Measured against Rev_rp.txt by s4_analyse.py, the offset falls exactly before the word after the commission at 2:1 and 3:1 and one character past its first letter at 2:8, 2:12, 2:18, 3:7 and 3:14, the five verses that also carry a verse-start pilcrow.
  why_it_matters: The rows say 'recorded offset' and tier it EXTRACTED, which is accurate; a reader who uses the number as an index into Rev_rp.txt is off by one at five verses. Whether the rows should say which body the offset counts in is the BOSS's call; I filed no finding.

## L2O's OPEN POINTS that name this passage
- (1)
  what: Outside this lens and not counted as findings: W2-004 cites a nine-verse ceiling per book_strategy_Rev.md (EXTRACTED), and that file has no ceiling (the word does not occur in it; section 6 gives three to nine verses as guidance only); W2-004 also gives length as one of two reasons against its chief rival, and six rows (W2-001, W2-002, W2-003, W2-006, W2-007, W2-008) state in boundary_rationale that their verse count fits the guidance range.
  why_it_matters: Strategy section 8 rule 14 says length and balance are never reasons. The literary-form lens owns this; the BOSS may want it checked there.
- (2)
  what: No rule among my inputs says that observed_substrate_signals must list every device pair of the span.
  why_it_matters: L2O-W2-007 rests on the practice of the other seven rows, so it is a CONCERN and not a DEFECT.
- (3)
  rule: parse_disagreement
  row_id: W2-007
  tokens:
    - rp:Rev.3.8:4
    - sbl:Rev.3.8:4
    - rp:Rev.3.9:0
    - sbl:Rev.3.9:0
    - rp:Rev.3.9:17
    - sbl:Rev.3.9:17
  layer_rows:
    - rp:Rev.3.8:4
    - sbl:Rev.3.8:4
    - rp:Rev.3.9:0
    - sbl:Rev.3.9:0
    - rp:Rev.3.9:17
    - sbl:Rev.3.9:17
  what: The two editions parse the identical form differently and this lane chooses neither. rp:Rev.3.8:4 ἰδού,: RP V-2AMM-2S (Verb 2nd Aorist Middle Imperative 2nd Singular), SBLGNT X- -------- (particle); rp:Rev.3.9:0 Ἰδού,: RP V-2AMM-2S (Verb 2nd Aorist Middle Imperative 2nd Singular), SBLGNT X- -------- (particle); rp:Rev.3.9:17 ἰδού,: RP V-2AMM-2S (Verb 2nd Aorist Middle Imperative 2nd Singular), SBLGNT X- -------- (particle)
