# W2-003, 2:12-2:17: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 2
id: L1-W2-006
row_id: W2-003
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

id: L1-W2-007
row_id: W2-003
field: observed_substrate_signals
kind: CONCERN
tier: row
evidence:
  - rev_device_inventory.json COMING_SOON_PAIRS holds [2, 16] (MEASURED, s04_analyze.py); RP 2:16 reads ἔρχομαί σοι ταχύ (rp:Rev.2.16)
  - the row names REPENT at 2:16 and argues its rival from that verse, but names no COMING_SOON there, while W2-001 names COMING_SOON at 2:5 and W2-007 at 3:11 (row texts); COMING_SOON is texture under §2 and moves no seam here (INFERRED), so the omission is one of disclosure
exact_correction:
  field: observed_substrate_signals
  old:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17
  new:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - COMING_SOON 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17


## FINDINGS of L1F on this row: 1
id: L1F-W2-005
row_id: W2-003
field: observed_substrate_signals
kind: CONCERN
tier: wording
evidence:
  - rev_device_inventory.json citation_sweep_constants.COMING_SOON_PAIRS holds [2, 16]; Rev_rp.txt Rev.2.16 reads ἔρχομαί σοι ταχύ (rp:Rev.2.16), after the REPENT word that heads the verse (s2_checks.py section C: 'W2-003 inventory hits in span: 10 ... in span, not in signals list: [(COMING_SOON, 2:16, family name in prose: False)]').
  - The family name stands nowhere in row W2-003 (s4_build.py: the string COMING_SOON is absent from the row's JSON), while W2-001 lists 'COMING_SOON 2:5' and W2-007 lists 'COMING_SOON 3:11' and weighs it as its chief rival. Every other inventory pair in the eight spans is listed by its row (60 pairs, 59 listed).
  - book_strategy_Rev.md line 91: 'Texture signals (KAI_IDOU, KAI_EDOTHE, NATIONS_LIST, THEOPHANY_CATALOGUE, COMING_SOON, SEAL_ERCHOU, the hode sayings) never open a parent.' The hit is mid-verse and bears on no seam of this row; the list is incomplete, and no seam claim is wrong. The refs entry for 2:16 names REPENT only.
exact_correction:
  field: observed_substrate_signals
  old:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17
  new:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - COMING_SOON 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17


## FINDINGS of L2 on this row: 1
id: L2-W2-004
row_id: W2-003
field: observed_substrate_signals
kind: CONCERN
tier: wording
evidence:
  - rev_device_inventory.json citation_sweep_constants.COMING_SOON_PAIRS holds [2, 16]; formulae.coming_soon_any verses_sbl holds Rev.2.16 too. Rev_rp.txt Rev.2.16 words 5-7: 'ἔρχομαί σοι ταχύ' (sliced by s6_build.py).
  - The row's signals and refs name no COMING_SOON at 2:16, while W2-001 lists 'COMING_SOON 2:5' and W2-007 'COMING_SOON 3:11' (s4_analyse.py: the one inventory pair of the armed letter families inside any row's span that its signals omit).
exact_correction:
  field: observed_substrate_signals
  old:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17
  new:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - COMING_SOON 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17


## FINDINGS of L2O on this row: 2
id: L2O-W2-007
row_id: W2-003
field: observed_substrate_signals
kind: CONCERN
tier: row
evidence:
  - The list omits a device hit of the span: Rev_rp.txt rp:Rev.2.16 has ἔρχομαί σοι ταχύ and Rev_sbl.txt sbl:Rev.2.16 has ἔρχομαί σοι ταχύ. rev_device_inventory.json, COMING_SOON_PAIRS, holds [2, 16] (both witnesses).
  - s09_main.py compared every _PAIRS family of the inventory with the signals of all eight rows: this is the one pair of the part that no signal list names. W2-001 lists COMING_SOON 2:5 and W2-007 lists COMING_SOON 3:11. No other field of W2-003 names it.
exact_correction:
  field: observed_substrate_signals
  old:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17
  new:
    - LETTER_OPENING 2:12
    - LETTER_COMMISSION 2:12
    - TADE_LEGEI 2:12
    - GRAPSON 2:12
    - OIDA 2:13
    - ALLA_ECHO 2:14
    - REPENT 2:16
    - COMING_SOON 2:16
    - VICTOR 2:17
    - HEARING 2:17
    - RP pilcrow verse-start 2:12
    - RP pilcrow mid-verse 2:12
    - RP pilcrow verse-start 2:18 (next verse)
    - SBLGNT signs 2:13 2:14 2:15 2:17
    - WEB footnotes 2:15 2:17

id: L2O-W2-008
row_id: W2-003
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - The hearing formula is not what ends 2:11. Rev_rp.txt rp:Rev.2.11 opens with Ὁ ἔχων οὖς ἀκουσάτω and ends with the victor promise Ὁ νικῶν οὐ μὴ ἀδικηθῇ. The order is the same in Rev_sbl.txt sbl:Rev.2.11, ὁ νικῶν οὐ μὴ ἀδικηθῇ.
  - Strategy section 2 ruling 1 and the parent table (HEARING and VICTOR in 2:11) name both; the row names only the first on the far side.
exact_correction:
  field: boundary_rationale
  old: 2:11 ends the prior proclamation with Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11)
  new: 2:11 ends the prior proclamation, carrying Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11) and after it the victor promise Ὁ νικῶν (rp:Rev.2.11)


## STEP NOTES of L1 on this row
row_id: W2-003
checks:
  - (1)
    step: 1 seam from both sides (OW-3)
    result: onset 2:11/2:12: HEARING and VICTOR at 2:11, GRAPSON, LETTER_COMMISSION, LETTER_OPENING, TADE_LEGEI at 2:12 with a verse-start RP pilcrow (MEASURED). close 2:17/2:18: HEARING, VICTOR at 2:17, LETTER_OPENING at 2:18 with a verse-start RP pilcrow (MEASURED); both sides argued
  - (2)
    step: 2 devices
    result: nine of the ten family hits in 2:12-2:17 are named; COMING_SOON at 2:16 is not (MEASURED; finding); the ALLA_ECHO rival at 2:13/2:14 is weighed with its SBLGNT wording disclosed
  - (3)
    step: 3 hymns, speech extent and speakers
    result: 2:1-3:22 lies in none of the speaker spans of §8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) (EXTRACTED, book_strategy_Rev.md), so C3 asks no speaker; no hymn in the span and the row is not typed hymn, so C2 does not apply
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: first verse 2:12 LETTER_OPENING, last verse 2:17 HEARING with VICTOR (MEASURED); Proclamations line cited, no ordinal
  - (5)
    step: 5 parents, typing and confidence
    result: span equals P06 2:12-2:17; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; a length sentence supports the one-row choice (finding)
  - (6)
    step: 6 narrated order, reception and allusions
    result: no event-order or school word in the row's own voice, no figure identified, no other book named and no allusion claimed; lexicon scan of every string field for sequel, flashback, recapitulat-, parallel account, cycle, restart, chronolog-, preterist, historicist, futurist, idealist, millenn- and 36 book, person and institution names: 0 hits outside the words-of-Jesus layer note; every before/after/then hit is a positional or quotation-order word (MEASURED, s04_analyze.py)
  - (7)
    step: 7 quotations and tiers
    result: 18 Greek runs, each byte-exact in the verse it cites (MEASURED, s04_analyze.py on Rev_rp.txt and Rev_sbl.txt); both attribution lines of §3 stand in device_notes; no WEB quotation; the RP/SBLGNT wording at 2:14 is disclosed with sbl:Rev.2.14

## STEP NOTES of L1F on this row
row_id: W2-003
checks:
  - (1)
    step: 1 seam from both sides
    result: Onset 2:11/2:12: HEARING and VICTOR pairs at 2:11; LETTER_OPENING pair and RP verse-start pilcrow at 2:12 (grade A). Close 2:17/2:18: HEARING and VICTOR pairs at 2:17; LETTER_OPENING pair and RP verse-start pilcrow at 2:18. Both faces argued.
  - (2)
    step: 2 devices
    result: Inventory pairs in 2:12-2:17: 10; 9 are listed. COMING_SOON has a pair at 2:16 and the RP bytes carry the formula there, after the REPENT word that heads the verse; the family name stands nowhere in the row: finding L1F-W2-005. OIDA at 2:13 is named without a quotation; the inventory records that the longer OIDA formula (letter_oida_ta_erga_sou) hits RP only at 2:13 while the family (oida_any) stands in both witnesses, so the family claim holds.
  - (3)
    step: 3 hymns, speech extent and speakers
    result: No hymn row and no verse of the speaker spans of strategy section 8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) lies in 2:12-2:17; the row calls the voice 'the speaker' of the speech opened at 1:17 and rests nothing on WEB quotation marks.
  - (4)
    step: 4 series, transitions and proclamations
    result: C14: the only row of P06 opens at the commission verse 2:12 and ends at the hearing verse 2:17, where the victor saying follows the hearing formula in the same verse. Register cited for 2:12; no ordinal given.
  - (5)
    step: 5 parents, typing and confidence
    result: Span 2:12-2:17 equals P06; unit_type proclamation; 6 verses in one row; confidence high on A-graded seams with families on both faces. The 2:13/2:14 rival (ALLA_ECHO, an evidence family, row-internal in strategy section 2) is rejected on the argument's continuity into the REPENT word of 2:16, not on length.
  - (6)
    step: 6 narrated order, reception and allusions
    result: Lexical scan of the row (s2_checks.py section H): none of rule 4's order words, no school name, no other biblical book and no allusion claim in 2:12-2:17; the figures of the verses are not identified with anyone. The one personal name in the row is in the layer label 'words-of-Jesus layer' of device_notes, which names no speaker of these verses.
  - (7)
    step: 7 quotations and tiers
    result: Greek runs in the row: 18, each byte-exact in the verse its token cites (s2_checks.py section A and s4_build.py; the suite's normalizer reports ok=142 fixed=0 defects=0 over the file). Both attribution lines of strategy section 3 end device_notes and equal the inventory's attribution strings (s3_followup.py section 4). No WEB quotation. At the difference verse 2:14 the row quotes RP's elided form and discloses SBLGNT's full form with an sbl: token (rule 10). Tiers as claimed.

## STEP NOTES of L2 on this row
row_id: W2-003
checks:
  - (1)
    step: 1 Splices
    result: 18 Greek runs in the row's string fields; 0 failed byte collation against the verse each cites in Rev_rp.txt (or Rev_sbl.txt for an sbl: citation), span Rev.2.12-Rev.2.17 (s4_analyse.py, re-run in s6_build.py).
  - (2)
    step: 2 Witness differences
    result: Sign verses of pmarks_Rev.json in the span: ['2:13', '2:14', '2:15', '2:17']; the row lists ['2:13', '2:14', '2:15', '2:17'] (equal). RP quotations at a difference verse whose words meet a sign or are not contiguous in SBLGNT's skeleton: [{'verse': '2:14', 'contiguous_in_sbl': False, 'sign_on_words': False, 'sbl_token_in_row': True}]. RP quotations with a sign on a quoted word at a verse the witnesses do not differ in: ['2:18'] (rule 10 asks only the bare location there, and the row lists it). Every duty listed is met by an sbl: entry of the row.
  - (3)
    step: 3 Numbering and the standing clause
    result: Span Rev.2.12-Rev.2.17 is written on the WEB face and tiles with its neighbours (check_tiling.py GREEN, 51 of 51 verses); citation_sweep.py REFS, TAIL REF and PROSE REF arms report 0 problems and 0 zone_ref_warns; the row holds neither 12:17 nor 13:1 and writes no token at 12:18, so rule 11 does not reach it.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 2:11/2:12: 2:12 opens 'Καὶ τῷ ἀγγέλῳ' (the witnesses agree; no sign in 2:12); 2:11 opens 'Ὁ ἔχων οὖς ἀκουσάτω'. Close 2:17/2:18: 2:17 opens 'Ὁ ἔχων οὖς ἀκουσάτω'; 2:18 opens 'Καὶ τῷ ἀγγέλῳ'. The Greek bears both seams.
  - (5)
    step: 5 Marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrows in the span ['2:12']; mid-verse pilcrows {'2:12': [48]}; verse after the row 2:18, RP verse-start pilcrow True. Every one is stated in device_notes with its type and recorded offset: True. WEB footnote verses in the span ['2:15', '2:17'], row states ['2:15', '2:17'] (equal). check_marks.py GREEN, 0 flags. The recorded mid-verse offset is an offset in the RP body before pilcrow removal (pmarks note), not an index into Rev_rp.txt; see unresolved_uncertainty.
  - (6)
    step: 6 The versional face
    result: No departure verse of rev_web_departures.v1.json lies in Rev.2.12-Rev.2.17 (its entries inside the part: ['Rev.2.27']); the row offers no WEB wording as evidence, and web_quotes is GREEN in the suite.
  - (7)
    step: 7 Tiers on Greek claims
    result: Device signals against the inventory's pair sets: signals not in a pair set none; pairs of the eight letter families inside the span that the signals omit [('COMING_SOON', '2:16')] (finding L2-W2-004). Counts and offsets the row gives are tiered EXTRACTED from pmarks_Rev.json and match it; judgments about a seam are tiered INFERRED.
  - (8)
    step: 8 Layer re-check
    result: 1 grammar, lemma or meaning claims re-checked against the W2 word-study extract: HOLDS.
layer_recheck:
  - (1)
    claim:
      field: strongest_rejected_alternative
      text: (rp:Rev.2.16), the call that answers it
    tokens:
      - rp:Rev.2.16:0
      - sbl:Rev.2.16:0
    layer_rows:
      - (1)
        row: rp:Rev.2.16:0
        field: parse_code = V-AAM-2S; parse_decoded = Verb/Aorist/Active/Imperative/2nd/Singular
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.2.16:0
        field: parse_code = V- 2AAD-S--; parse_decoded = verb/2nd/aorist/active/imperative/singular
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W2-003
checks:
  - (1)
    step: 1 splices
    result: All 18 Greek runs of the row are exact substrings of the verse each cites in Rev_rp.txt or Rev_sbl.txt, from 2:12 to 2:17 and the verses beside the span (s09_main.py); none is bad.
  - (2)
    step: 2 witness differences
    result: SBLGNT sign verses in the span: 2:13, 2:14, 2:15, 2:17; the row lists exactly these. RP/SBLGNT difference verses: 2:13, 2:14, 2:15. At 2:14 the RP turn Ἀλλ’ ἔχω κατὰ σοῦ (rp:Rev.2.14) is not contiguous in SBLGNT, and the row discloses ἀλλὰ ἔχω κατὰ σοῦ (sbl:Rev.2.14) in two fields: duty met. At 2:13 the row names OIDA without a quotation; SBLGNT reads ⸀Οἶδα ποῦ (sbl:Rev.2.13) where RP has Οἶδα τὰ ἔργα σου (rp:Rev.2.13), and the family OIDA holds in both.
  - (3)
    step: 3 numbering and the standing clause
    result: Span 2:12-2:17 on the WEB face at offset zero; no token at 12:18, 13:1 or 12:17, so the standing clause is not touched; citation_sweep.py and check_tiling.py GREEN; no parent seam is straddled (P06 (To the assembly in Pergamum)).
  - (4)
    step: 4 the seam in Greek, from both sides
    result: Onset 2:11/2:12: Καὶ τῷ ἀγγέλῳ (rp:Rev.2.12) with γράψον (rp:Rev.2.12) after the victor promise that ends 2:11: bears. Close 2:17/2:18: 2:17 ends εἰ μὴ ὁ λαμβάνων (rp:Rev.2.17) and 2:18 opens Καὶ τῷ ἀγγέλῳ (rp:Rev.2.18): bears. Rival 2:13/2:14: the conjunction Ἀλλ’ (rp:Rev.2.14) ties the charge to the praise, and Μετανόησον οὖν (rp:Rev.2.16) draws the consequence: the row's rejection stands in the Greek.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP verse-start pilcrow at the first verse 2:12: yes; interior verse starts: none; mid-verse: 2:12 offset 48; at the next verse 2:18: verse start yes. What the row says of these marks agrees with the file, and it concludes nothing from an absence. WEB footnote verses in the span: 2:15, 2:17. SBLGNT signs are kept apart from pilcrows.
  - (6)
    step: 6 the versional face
    result: rev_web_departures.v1.json has one entry in this part, at 2:27, outside this span; no departure is missed and the row offers no feature of the WEB as Greek evidence.
  - (7)
    step: 7 tiers on Greek claims
    result: The two witness readings at 2:14 are EXTRACTED with both files named; the judgment on 2:16 is INFERRED: right.
  - (8)
    step: 8 layer re-check
    result: 2 grammar, lemma or meaning claims re-checked against W2_word_study.v1.jsonl for 2:12-2:17: 2 HOLDS, 0 CONFLICTS, 0 UNAVAILABLE. Both twins' parses were read for each token.
layer_recheck:
  - (1)
    claim:
      field: strongest_rejected_alternative
      text: (rp:Rev.2.16), the call that answers it
    tokens:
      - rp:Rev.2.16:0
      - sbl:Rev.2.16:0
    layer_rows:
      - (1)
        row: rp:Rev.2.16:0
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.2.16:0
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
      text: ALLA_ECHO turns from praise to charge
    tokens:
      - rp:Rev.2.14:0
    layer_rows:
      - (1)
        row: rp:Rev.2.14:0
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: G0235
        field: lexicon.tbesg.text (gloss column: but)
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null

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
  what: Length as a reason. Beside finding L2-W2-003 (W2-002), W2-004 rejects the one-row rival because 'twelve verses exceed the nine-verse guidance' (with a second reason) and calls the guidance a 'nine-verse ceiling', and W2-005 rejects the merge 'as above the nine-verse guidance' alone. The strategy's Granularity paragraph says the range is guidance only and that length and balance license nothing; it also lets P07 take up to three rows.
  why_it_matters: This is the literary-form lens's ground, so I filed only the one case where a Greek signal at the rival seam goes unnamed. The BOSS may want the other two weighed under section 8 rule 14.

## L2O's OPEN POINTS that name this passage
- (1)
  what: Outside this lens and not counted as findings: W2-004 cites a nine-verse ceiling per book_strategy_Rev.md (EXTRACTED), and that file has no ceiling (the word does not occur in it; section 6 gives three to nine verses as guidance only); W2-004 also gives length as one of two reasons against its chief rival, and six rows (W2-001, W2-002, W2-003, W2-006, W2-007, W2-008) state in boundary_rationale that their verse count fits the guidance range.
  why_it_matters: Strategy section 8 rule 14 says length and balance are never reasons. The literary-form lens owns this; the BOSS may want it checked there.
