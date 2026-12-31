# W2-006, 3:1-3:6: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 1
id: L1-W2-015
row_id: W2-006
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - book_strategy_Rev.md §8 rule 14 reads 'Length and balance are never reasons.' and §6 reads 'A row is a literary unit and never a verse count; length and balance license nothing.' (EXTRACTED, the pinned strategy)
  - book_strategy_Rev.md §6 granularity reads, as guidance only, 'most rows should run from three to nine verses. A proclamation of four to seven verses is one row or two; the two longest (P07, P10) may take three.' (EXTRACTED); it sets no ceiling
exact_correction:
  field: boundary_rationale
  old: Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).
  new: The span runs six verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).


## FINDINGS of L1F on this row: 0

## FINDINGS of L2 on this row: 0

## FINDINGS of L2O on this row: 0

## STEP NOTES of L1 on this row
row_id: W2-006
checks:
  - (1)
    step: 1 seam from both sides (OW-3)
    result: onset 2:29/3:1: HEARING at 2:29; GRAPSON, LETTER_COMMISSION, LETTER_OPENING, OIDA, TADE_LEGEI at 3:1, which has a mid-verse RP pilcrow at [48] and no verse-start one (MEASURED). close 3:6/3:7: HEARING at 3:6, LETTER_OPENING at 3:7 with a verse-start RP pilcrow (MEASURED); both sides argued
  - (2)
    step: 2 devices
    result: the eight family hits in 3:1-3:6 (the letter families and OIDA at 3:1, REPENT 3:3, VICTOR 3:5, HEARING 3:6) are named (MEASURED)
  - (3)
    step: 3 hymns, speech extent and speakers
    result: 2:1-3:22 lies in none of the speaker spans of §8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) (EXTRACTED, book_strategy_Rev.md), so C3 asks no speaker; no hymn in the span and the row is not typed hymn, so C2 does not apply
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: first verse 3:1 LETTER_OPENING, last verse 3:6 HEARING; VICTOR at 3:5 is followed by HEARING at 3:6 inside the row (MEASURED)
  - (5)
    step: 5 parents, typing and confidence
    result: span equals P08 3:1-3:6; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; the 3:3/3:4 rival is rejected on the unity of charge and exception (INFERRED), not on count; a length sentence supports the one-row choice (finding)
  - (6)
    step: 6 narrated order, reception and allusions
    result: no event-order or school word in the row's own voice, no figure identified, no other book named and no allusion claimed; lexicon scan of every string field for sequel, flashback, recapitulat-, parallel account, cycle, restart, chronolog-, preterist, historicist, futurist, idealist, millenn- and 36 book, person and institution names: 0 hits outside the words-of-Jesus layer note; every before/after/then hit is a positional or quotation-order word (MEASURED, s04_analyze.py)
  - (7)
    step: 7 quotations and tiers
    result: 15 Greek runs, each byte-exact in the verse it cites (MEASURED, s04_analyze.py on Rev_rp.txt and Rev_sbl.txt); both attribution lines of §3 stand in device_notes; no WEB quotation

## STEP NOTES of L1F on this row
row_id: W2-006
checks:
  - (1)
    step: 1 seam from both sides
    result: Onset 2:29/3:1: HEARING pair at 2:29; LETTER_OPENING pair at 3:1 with a mid-verse pilcrow before the TADE_LEGEI words and no verse-start pilcrow (a chapter's first verse; nothing concluded); grade A. Close 3:6/3:7: HEARING pair at 3:6; LETTER_OPENING pair and RP verse-start pilcrow at 3:7. Both faces argued.
  - (2)
    step: 2 devices
    result: Inventory pairs in 3:1-3:6: 8, all listed (OIDA shares 3:1 with the commission; REPENT 3:3; VICTOR 3:5; HEARING 3:6); none listed that the inventory lacks.
  - (3)
    step: 3 hymns, speech extent and speakers
    result: No hymn row and no verse of the speaker spans of strategy section 8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) lies in 3:1-3:6; the row calls the voice 'the speaker' of the speech opened at 1:17 and rests nothing on WEB quotation marks.
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: the only row of P08 opens at the commission verse 3:1 and ends at the hearing verse 3:6; the victor saying stands at 3:5, one verse before it, and the row does not end there. Register cited for 3:1; no ordinal given.
  - (5)
    step: 5 parents, typing and confidence
    result: Span 3:1-3:6 equals P08; unit_type proclamation; 6 verses in one row; confidence high on A-graded seams. The 3:3/3:4 rival is rejected because it 'would cut the charge from its exception'; 'three-verse halves' describes the halves and is not the reason given.
  - (6)
    step: 6 narrated order, reception and allusions
    result: Lexical scan of the row (s2_checks.py section H): none of rule 4's order words, no school name, no other biblical book and no allusion claim in 3:1-3:6; the figures of the verses are not identified with anyone. The one personal name in the row is in the layer label 'words-of-Jesus layer' of device_notes, which names no speaker of these verses.
  - (7)
    step: 7 quotations and tiers
    result: Greek runs in the row: 15, each byte-exact in the verse its token cites (s2_checks.py section A and s4_build.py; the suite's normalizer reports ok=142 fixed=0 defects=0 over the file). Both attribution lines of strategy section 3 end device_notes and equal the inventory's attribution strings (s3_followup.py section 4). No WEB quotation. Tiers as claimed; mark denials each in their own sentence.

## STEP NOTES of L2 on this row
row_id: W2-006
checks:
  - (1)
    step: 1 Splices
    result: 15 Greek runs in the row's string fields; 0 failed byte collation against the verse each cites in Rev_rp.txt (or Rev_sbl.txt for an sbl: citation), span Rev.3.1-Rev.3.6 (s4_analyse.py, re-run in s6_build.py).
  - (2)
    step: 2 Witness differences
    result: Sign verses of pmarks_Rev.json in the span: ['3:2', '3:3', '3:4', '3:5']; the row lists ['3:2', '3:3', '3:4', '3:5'] (equal). RP quotations at a difference verse whose words meet a sign or are not contiguous in SBLGNT's skeleton: none. RP quotations with a sign on a quoted word at a verse the witnesses do not differ in: none (rule 10 asks only the bare location there, and the row lists it). No disclosure duty arises.
  - (3)
    step: 3 Numbering and the standing clause
    result: Span Rev.3.1-Rev.3.6 is written on the WEB face and tiles with its neighbours (check_tiling.py GREEN, 51 of 51 verses); citation_sweep.py REFS, TAIL REF and PROSE REF arms report 0 problems and 0 zone_ref_warns; the row holds neither 12:17 nor 13:1 and writes no token at 12:18, so rule 11 does not reach it.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 2:29/3:1: 3:1 opens 'Καὶ τῷ ἀγγέλῳ'; 2:29 opens 'Ὁ ἔχων οὖς ἀκουσάτω' and holds nothing else. Close 3:6/3:7: 3:6 opens 'Ὁ ἔχων οὖς ἀκουσάτω' and holds nothing else; 3:7 opens 'Καὶ τῷ ἀγγέλῳ'. The Greek bears both seams.
  - (5)
    step: 5 Marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrows in the span none; mid-verse pilcrows {'3:1': [48]}; verse after the row 3:7, RP verse-start pilcrow True. Every one is stated in device_notes with its type and recorded offset: True. WEB footnote verses in the span ['3:2'], row states ['3:2'] (equal). check_marks.py GREEN, 0 flags. The recorded mid-verse offset is an offset in the RP body before pilcrow removal (pmarks note), not an index into Rev_rp.txt; see unresolved_uncertainty.
  - (6)
    step: 6 The versional face
    result: No departure verse of rev_web_departures.v1.json lies in Rev.3.1-Rev.3.6 (its entries inside the part: ['Rev.2.27']); the row offers no WEB wording as evidence, and web_quotes is GREEN in the suite.
  - (7)
    step: 7 Tiers on Greek claims
    result: Device signals against the inventory's pair sets: signals not in a pair set none; pairs of the eight letter families inside the span that the signals omit none. Counts and offsets the row gives are tiered EXTRACTED from pmarks_Rev.json and match it; judgments about a seam are tiered INFERRED.
  - (8)
    step: 8 Layer re-check
    result: 2 grammar, lemma or meaning claims re-checked against the W2 word-study extract: HOLDS, HOLDS.
layer_recheck:
  - (1)
    claim:
      field: strongest_rejected_alternative
      text: the call to repent
    tokens:
      - rp:Rev.3.3:9
      - sbl:Rev.3.3:9
    layer_rows:
      - (1)
        row: rp:Rev.3.3:9
        field: parse_code = V-AAM-2S; parse_decoded = Verb/Aorist/Active/Imperative/2nd/Singular
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.3.3:9
        field: parse_code = V- 2AAD-S--; parse_decoded = verb/2nd/aorist/active/imperative/singular
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: strongest_rejected_alternative
      text: 3:4 still speaks to the same assembly
    tokens:
      - rp:Rev.3.4:2
      - sbl:Rev.3.4:1
    layer_rows:
      - (1)
        row: rp:Rev.3.4:2
        field: parse_code = V-PAI-2S; parse_decoded = Verb/Present/Active/Indicative/2nd/Singular
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.3.4:1
        field: parse_code = V- 2PAI-S--; parse_decoded = verb/2nd/present/active/indicative/singular
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W2-006
checks:
  - (1)
    step: 1 splices
    result: All 15 Greek runs of the row are exact substrings of the verse each cites in Rev_rp.txt or Rev_sbl.txt, from 3:1 to 3:6 and the verses beside the span (s09_main.py); none is bad.
  - (2)
    step: 2 witness differences
    result: SBLGNT sign verses in the span: 3:2, 3:3, 3:4, 3:5; the row lists exactly these. RP/SBLGNT difference verses: 3:2, 3:3, 3:4, 3:5. The quotations at the difference verses 3:3 μετανόησον (rp:Rev.3.3) and 3:5 Ὁ νικῶν (rp:Rev.3.5) are contiguous in SBLGNT and off every sign; 3:1 is neither a sign verse nor a difference verse. No duty is missed.
  - (3)
    step: 3 numbering and the standing clause
    result: Span 3:1-3:6 on the WEB face at offset zero; no token at 12:18, 13:1 or 12:17, so the standing clause is not touched; citation_sweep.py and check_tiling.py GREEN; no parent seam is straddled (P08 (To the assembly in Sardis)).
  - (4)
    step: 4 the seam in Greek, from both sides
    result: Onset 2:29/3:1: Καὶ τῷ ἀγγέλῳ (rp:Rev.3.1) with γράψον (rp:Rev.3.1) after the hearing formula that is the whole of 2:29: bears. Close 3:6/3:7: 3:6 is the hearing formula and 3:7 opens Καὶ τῷ ἀγγέλῳ (rp:Rev.3.7): bears. Rival 3:3/3:4: the conjunction Ἀλλ’ (rp:Rev.3.4) and the singular ἔχεις (rp:Rev.3.4) tie 3:4 to 3:3: the Greek is against that seam, as the row holds.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrow at the first verse 3:1: no; interior verse starts: none; mid-verse: 3:1 offset 48; at the next verse 3:7: verse start yes. What the row says of these marks agrees with the file, and it concludes nothing from an absence. WEB footnote verses in the span: 3:2. SBLGNT signs are kept apart from pilcrows.
  - (6)
    step: 6 the versional face
    result: rev_web_departures.v1.json has one entry in this part, at 2:27, outside this span; no departure is missed and the row offers no feature of the WEB as Greek evidence.
  - (7)
    step: 7 tiers on Greek claims
    result: The readings of 3:3 and 3:4 are INFERRED, the device claims at 3:1, 3:3, 3:5 and 3:6 EXTRACTED with the inventory named: right.
  - (8)
    step: 8 layer re-check
    result: 2 grammar, lemma or meaning claims re-checked against W2_word_study.v1.jsonl for 3:1-3:6: 2 HOLDS, 0 CONFLICTS, 0 UNAVAILABLE. Both twins' parses were read for each token.
layer_recheck:
  - (1)
    claim:
      field: strongest_rejected_alternative
      text: the call to repent
    tokens:
      - rp:Rev.3.3:9
      - sbl:Rev.3.3:9
    layer_rows:
      - (1)
        row: rp:Rev.3.3:9
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.3.3:9
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G3340
        field: lexicon.tbesg.text (gloss column: to repent)
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: strongest_rejected_alternative
      text: 3:4 still speaks to the same assembly
    tokens:
      - rp:Rev.3.4:2
      - sbl:Rev.3.4:1
    layer_rows:
      - (1)
        row: rp:Rev.3.4:2
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.3.4:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null

## L1's OPEN POINTS that name this passage
- (1)
  what: W2-001 (2:1), W2-005 and W2-006 (3:1) deny with 'No verse-start pilcrow at ...', a form outside T3B's denial list ('no pilcrow', 'no RP pilcrow', ..., '<mark> is absent'; t3_ruling_t3b.json, EXTRACTED). The listed forms are false or flagged at 2:1 and 3:1, which carry mid-verse RP pilcrows at [41] and [48] (pmarks_Rev.json): a trial rewrite 'A verse-start RP pilcrow is absent at ...' drew check_marks false_mark_absence_claim three times and universals 'absent' three times (MEASURED on work/W2_rows_corrected.jsonl, first build).
  why_it_matters: the T3B denial list has no tool-safe form for a verse with a mid-verse mark and no verse-start mark; the writer's wording is left standing and the gap goes to the binding's next version

## L1F's OPEN POINTS that name this passage
- (1)
  what: How strategy section 8 rule 14 ('Length and balance are never reasons') sits with section 6's numeric guidance. I read a rejection whose stated ground is a verse count as barred.
  why_it_matters: If the BOSS reads citing the guidance as allowed, findings L1F-W2-003, -004, -007, -008, -011 and -012 (three facts, each with a field mirror) fall to wording concerns or away; L1F-W2-006 ('ceiling') stands either way.
- (2)
  what: pmarks_Rev.json records mid-verse offsets 'in the RP body before pilcrow removal'. Measured (s2_checks.py section D): at 2:8, 2:12, 2:18, 3:7 and 3:14, which also carry a verse-start pilcrow, the recorded offset falls one character inside the TADE_LEGEI word of Rev_rp.txt; at 2:1 and 3:1 it falls on its first character.
  why_it_matters: The rows write 'recorded offset' and 'before the TADE_LEGEI words', which is true of the file, so this is no row finding; a consumer who slices Rev_rp.txt by the offset is one character late at five verses.

## L2's OPEN POINTS that name this passage
- (1)
  what: The mid-verse pilcrow offsets the rows repeat (41, 47, 48, 51, 48, 52, 50) are offsets in the RP body before pilcrow removal (pmarks_Rev.json rp_paragraph_midverse_note). Measured against Rev_rp.txt by s4_analyse.py, the offset falls exactly before the word after the commission at 2:1 and 3:1 and one character past its first letter at 2:8, 2:12, 2:18, 3:7 and 3:14, the five verses that also carry a verse-start pilcrow.
  why_it_matters: The rows say 'recorded offset' and tier it EXTRACTED, which is accurate; a reader who uses the number as an index into Rev_rp.txt is off by one at five verses. Whether the rows should say which body the offset counts in is the BOSS's call; I filed no finding.
- (2)
  rule: parse_disagreement
  row_id: W2-006
  tokens:
    - rp:Rev.3.4:11
    - sbl:Rev.3.4:11
  layer_rows:
    - rp:Rev.3.4:11
    - sbl:Rev.3.4:11
  what: The same form at Rev.3.4 word 11 is parsed P-GPN (Personal pronoun/Genitive/Plural/Neuter; Byzantine side, REPORTED, C:TEGMC) and RP ----GPM- (personal pronoun/genitive/plural/masculine; SBLGNT side, REPORTED, F:morphgnt_sblgnt_README); they disagree in gender and this lane chooses neither. No claim of the row rests on the token.

## L2O's OPEN POINTS that name this passage
- (1)
  what: Outside this lens and not counted as findings: W2-004 cites a nine-verse ceiling per book_strategy_Rev.md (EXTRACTED), and that file has no ceiling (the word does not occur in it; section 6 gives three to nine verses as guidance only); W2-004 also gives length as one of two reasons against its chief rival, and six rows (W2-001, W2-002, W2-003, W2-006, W2-007, W2-008) state in boundary_rationale that their verse count fits the guidance range.
  why_it_matters: Strategy section 8 rule 14 says length and balance are never reasons. The literary-form lens owns this; the BOSS may want it checked there.
- (2)
  what: W2-001, W2-005 and W2-006 write No verse-start pilcrow. The T3B ruling's list of denial forms has no such form; its form with is absent would serve (an RP verse-start pilcrow is absent at 2:1). The listed form no RP pilcrow would be false at 2:1 and 3:1, which have mid-verse pilcrows.
  why_it_matters: The rows say something true that the bound list does not allow in those words. I record it and raise no finding; the BOSS may rule the form.
- (3)
  rule: parse_disagreement
  row_id: W2-006
  tokens:
    - rp:Rev.3.4:11
    - sbl:Rev.3.4:11
  layer_rows:
    - rp:Rev.3.4:11
    - sbl:Rev.3.4:11
  what: The two editions parse the identical form differently and this lane chooses neither. rp:Rev.3.4:11 αὐτῶν·: RP P-GPN (Personal pronoun Genitive Plural Neuter), SBLGNT RP ----GPM- (personal pronoun genitive plural masculine). This is the one twin pair of the part whose decoded case, gender or number differs (s06_layer.py).
