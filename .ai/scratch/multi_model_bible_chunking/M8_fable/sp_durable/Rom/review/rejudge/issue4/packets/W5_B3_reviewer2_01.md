# Everything reviewer 2 wrote on this part. It was written on an earlier wording; judge it against the wording above (1 of 3)

## Reviewer 2, finding L2-W5-001
id: L2-W5-001
row_id: W5-008
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - Rom_rp.txt Rom.9.19 opens "Ἐρεῖς οὖν μοι" (rp:Rom.9.19); Rom_sbl.txt Rom.9.19 opens "Ἐρεῖς ⸂μοι οὖν⸃" (sbl:Rom.9.19): the same three words in another order, inside a pair of signs.
  - work/s2_verify.py section I (input: the private copy of the rows, Rom_rp.txt, Rom_sbl.txt, pmarks_Rom.json; rom_lib.skeleton on both): the RP quotation at 9:19 in W5-008 boundary_rationale is not a word-bounded run of the SBLGNT verse skeleton; it is the only RP quotation in a warrant field of W5-008 that fails that test.
  - pmarks_Rom.json: Rom.9.19 is in rp_sbl_differences and in sbl_variant_sites. rom_device_inventory.json ereis_oun: verses_rp holds 9.19, verses_sbl does not, witness_disagreements holds 9.19.
  - W5-008 device_notes says the row's edges rest on 9:13, 9:14, 9:18 and 9:19 words and concludes 'so no edge rests on a difference (INFERRED)', and it gives no SBLGNT reading at 9:19; the close of the row rests on the RP wording quoted there. Strategy section 8 rule 5 requires the SBLGNT reading where a row's argument rests on wording at a difference verse.
  - rom_parsing.v1.jsonl line 4053 (RP, code V-FAI-2S, REPORTED) and line 11225 (SBLGNT, code 'V- 2FAI-S--', REPORTED): the second person singular verb stands in both witnesses, so the seam itself survives the disclosure.
- exact_correction:
  field: device_notes
  old: so no edge rests on a difference (INFERRED)
  new: so no edge rests on a word SBLGNT lacks (INFERRED). At 9:19, the verse after the row, SBLGNT reads "Ἐρεῖς ⸂μοι οὖν⸃" (sbl:Rom.9.19) where RP reads "Ἐρεῖς οὖν μοι" (rp:Rom.9.19) (EXTRACTED), an order difference at a sign site (EXTRACTED); the second-person verb the close rests on stands in both witnesses (INFERRED)

## Reviewer 2, finding L2-W5-002
id: L2-W5-002
row_id: W5-002
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt: the verb of intercession in Rom.8.26 is "ὑπερεντυγχάνει" (rp:Rom.8.26) (word 21) and in Rom.8.27 it is "ἐντυγχάνει" (rp:Rom.8.27) (word 14): two different words, a compound and its simplex.
  - rom_lemma.v1.jsonl line 3553 (rp:Rom.8.26:21, lexeme key G5241, lemma tier REPORTED) against line 3572 (rp:Rom.8.27:14, lexeme key G1793, lemma tier REPORTED); SBLGNT side lines 10728 and 10745 carry the same two keys (the SBLGNT key link is INFERRED by the layer).
  - The row says 'the intercession verb of 8:26 returns' at 8:27. On the bytes 8:26's verb does not return; its simplex stands at 8:27 and again at 8:34, "ἐντυγχάνει" (rp:Rom.8.34) (rom_lemma.v1.jsonl line 3690, key G1793). The cognate link is real, so the close may stand; the wording overstates it.
  - boundary_evidence_refs entry [2] carries the same phrase ('intercession verb of 8:26 returns') and needs the same change: 'rp:Rom.8.27 (the simplex of 8:26's compound intercession verb stands here, unit closes) (INFERRED)'.
- exact_correction:
  field: boundary_rationale
  old: the intercession verb of 8:26 returns
  new: the simplex of 8:26's compound intercession verb stands here

## Reviewer 2, finding L2-W5-003
id: L2-W5-003
row_id: W5-003
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt: the knowledge verb that opens Rom.8.28, "Οἴδαμεν" (rp:Rom.8.28), also stands at Rom.8.26, "οἴδαμεν" (rp:Rom.8.26), and at Rom.8.27, "οἶδεν" (rp:Rom.8.27); the three tokens have the same skeleton in Rom_sbl.txt (work/s5_build.py, rom_lib.skeleton).
  - rom_lemma.v1.jsonl lines 3548, 3563 and 3575 (RP side) share lexeme key G1492 (lemma tier REPORTED). The SBLGNT twins, lines 10723, 10736 and 10748, carry no lexeme key and contested_keys G1492 and G6063, so no SBLGNT-side key is chosen here; the SBLGNT side of the link rests on the bytes.
  - The verb therefore links 8:26 and 8:27 (inside W5-002) to 8:28 across the 8:27/8:28 seam. W5-003 names no evidence against its opening seam beyond the missing formula and pilcrow, and W5-002 names only the repeat of 8:22's opener. The onset particle of 8:28 is the weak adversative in both witnesses, so the Greek does not bear this seam.
  - W5-002 holds this same seam at medium_low; W5-003 calls it 'the row's weaker edge' and stands at medium. Whether that confidence should follow is left to the BOSS.
- exact_correction:
  field: boundary_rationale
  old: so the opening seam is the row's weaker edge (INFERRED)
  new: so the opening seam is the row's weaker edge (INFERRED); the knowledge verb of 8:28 also stands at 8:26 and 8:27 (Rom_rp.txt) (EXTRACTED), a word link across this seam that counts against it (INFERRED)

## Reviewer 2, finding L2-W5-004
id: L2-W5-004
row_id: W5-010
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.9.25 opens "Ὡς καὶ" (rp:Rom.9.25); Rom_sbl.txt Rom.9.25 opens "ὡς καὶ" (sbl:Rom.9.25) in lower case, after Rom.9.24 ends on "ἐθνῶν;—" (sbl:Rom.9.24) (a question mark and a dash) where RP ends on "ἐθνῶν;" (rp:Rom.9.24). 9:24 and 9:25 are not in pmarks_Rom.json rp_sbl_differences and their skeletons are equal (work/s5_build.py), so the two editions differ here in punctuation and capitalisation only.
  - rom_lemma.v1.jsonl lines 4156 (RP) and 11329 (SBLGNT): the first word of 9:25 carries lexeme key G5613 in both. rom_parsing.v1.jsonl line 4156 labels it ADV (RP side, REPORTED) and line 11329 labels it 'C- --------' (SBLGNT side, REPORTED): the two schemes label the part of speech differently, and neither is given here as the parse. On either label it is a particle of comparison that attaches the citation to the statement of 9:24.
  - The row's onset evidence for 9:25 names the citation formula and the strategy's catena rule; neither W5-010 nor W5-009 names the opening particle as a link back across 9:24/9:25. The lens asks for the Greek signal at the onset and whether it bears the seam: here it tells against it.
  - Both rows already hold medium_low and record the rival (one row 9:19-9:29) for the end review, and strategy section 7 names 9:25 as a row candidate, so the row may stand.
- exact_correction:
  field: boundary_rationale
  old: (a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED), and 9:25-9:29 is held whole
  new: (a sweep citation form, book_strategy_Rom.md section 2) (EXTRACTED); its opening comparative particle ties the citation back to 9:24 and counts against the seam (INFERRED); 9:25-9:29 is held whole

## Reviewer 2, finding L2-W5-005
id: L2-W5-005
row_id: W5-005
field: observed_substrate_signals
kind: CONCERN
tier: byte
- evidence:
  - Rom_rp.txt: the love verb stands at Rom.9.13, "ἠγάπησα" (rp:Rom.9.13) (word 4), and twice at Rom.9.25, "ἠγαπημένην" (rp:Rom.9.25) (words 16 and 17); both verses lie inside the range the row gives for its sweep ('in 8:17-9:30', boundary_rationale).
  - rom_lemma.v1.jsonl lines 3975, 4172 and 4173 carry lexeme key G0025, the key of line 3579 (Rom.8.28) and line 3734 (Rom.8.37) (lemma tier REPORTED); the noun stands at 8:35 and 8:39 (lines 3698, 3766). SBLGNT side: lines 11147, 11345, 11346.
  - Entry [3] lists 'love stem 8:28, 8:35, 8:37, 8:39' as MEASURED by the writer's sweep. The list reaches outside the row's parent to 8:28 but omits 9:13 and 9:25. The omitted forms are augmented or reduplicated, so their first letter differs from the stem's; whether that is why the sweep missed them cannot be said, because the writer's script is not an input of this lane.
  - No seam moves: 9:13 and 9:25 lie outside P18, and the rationale's own claim (the love stem of 8:35 and 8:37 returns at 8:39) is true on the bytes. The correction scopes the list to the verses where it is complete (measured here: no other form of either lexeme in 8:17-8:39).
- exact_correction:
  field: observed_substrate_signals
  - old:
    - CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)
    - verse-final 'our Lord' phrase at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED)
    - no RP pilcrow at 8:35, 8:37 or 9:1 (EXTRACTED)
    - separation stem 8:35, 8:39 and love stem 8:28, 8:35, 8:37, 8:39 (w5_sweep.py) (MEASURED)
  - new:
    - CITATION at 8:36 (kathos_gegraptai, RP and SBLGNT) (EXTRACTED)
    - verse-final 'our Lord' phrase at 8:39 (book_strategy_Rom.md section 2) (EXTRACTED)
    - no RP pilcrow at 8:35, 8:37 or 9:1 (EXTRACTED)
    - separation stem 8:35, 8:39 and love stem 8:28, 8:35, 8:37, 8:39, listed for 8:17-8:39 only (w5_sweep.py) (MEASURED)

## Reviewer 2, finding L2-W5-006
id: L2-W5-006
row_id: W5-009
field: boundary_evidence_refs
kind: DEFECT
tier: tier
- evidence:
  - W5-009 boundary_evidence_refs [4] reads 'rp:Rom.9.24 (close: the unfinished conditional ends on a question) (EXTRACTED)'. W5-010 boundary_evidence_refs [0] makes the same claim on the same verse in the same words and tiers it INFERRED, and W5-009's own boundary_rationale tiers the unfinished conditional of 9:22-9:24 INFERRED.
  - Strategy section 8 rule 8: a grammatical label is INFERRED. No pinned lexical line states that the conditional lacks its apodosis; rom_parsing.v1.jsonl gives word parses only (9:24's verb: line 4146 RP, line 11319 SBLGNT, aorist third singular, REPORTED).
  - What the witness bytes do give at EXTRACTED is the punctuation alone: Rom_rp.txt Rom.9.24 ends "ἐθνῶν;" (rp:Rom.9.24) and Rom_sbl.txt Rom.9.24 ends "ἐθνῶν;—" (sbl:Rom.9.24). The syntactic reading is the writer's.
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.9.18 (near side: INFERENTIAL ara_oun conclusion) (EXTRACTED)
    - rp:Rom.9.19 (far side: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change, RP pilcrow informs only) (EXTRACTED)
    - sbl:Rom.9.19 (SBLGNT order and extra particle, DIATRIBE_QUESTION in SBLGNT only) (EXTRACTED)
    - rp:Rom.9.20 (APOSTROPHE o_anthrope, row-internal) (EXTRACTED)
    - rp:Rom.9.24 (close: the unfinished conditional ends on a question) (EXTRACTED)
    - rp:Rom.9.25 (verse after the row: catena formula, a sweep citation form) (EXTRACTED)
  - new:
    - rp:Rom.9.18 (near side: INFERENTIAL ara_oun conclusion) (EXTRACTED)
    - rp:Rom.9.19 (far side: DIATRIBE_OBJECTOR ereis_oun, RP only, addressee change, RP pilcrow informs only) (EXTRACTED)
    - sbl:Rom.9.19 (SBLGNT order and extra particle, DIATRIBE_QUESTION in SBLGNT only) (EXTRACTED)
    - rp:Rom.9.20 (APOSTROPHE o_anthrope, row-internal) (EXTRACTED)
    - rp:Rom.9.24 (close: the unfinished conditional ends on a question) (INFERRED)
    - rp:Rom.9.25 (verse after the row: catena formula, a sweep citation form) (EXTRACTED)

## Reviewer 2, finding L2-W5-007
id: L2-W5-007
row_id: W5-003
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - W5-003 boundary_rationale: 'the chain of aorist verbs (8:29 two, 8:30 three) ends on' a quotation, and the only tier word that follows is EXTRACTED; boundary_evidence_refs [1] puts 'last aorist of the chain' under MEASURED. A grammatical label is INFERRED under strategy section 8 rule 8, and neither place names a parsing source.
  - rom_parsing.v1.jsonl (REPORTED): Rom.8.29 holds two aorist indicatives, lines 3593 (V-2AAI-3S) and 3595 (V-AAI-3S); Rom.8.30 holds six, lines 3612, 3615, 3618, 3621, 3624 and 3627 (each V-AAI-3S). The SBLGNT twins agree: lines 10766, 10768, 10785, 10788, 10791, 10794, 10797, 10800 (each 'V- 3AAI-S--').
  - rom_lemma.v1.jsonl: the six forms of 8:30 belong to four lexemes, three of them new in 8:30 (lines 3615, 3621, 3627), so the row's 'three' counts new links of the chain, not aorist forms. The count is right in that sense and unclear as written.
  - With the parsing lines cited the label could stand at REPORTED; as the row stands, INFERRED is the tier its rule gives.
- exact_correction:
  field: boundary_rationale
  old: the chain of aorist verbs (8:29 two, 8:30 three) ends on
  new: the chain of aorist verbs (8:29 two, 8:30 three new ones) (INFERRED) ends on

## Reviewer 2, finding L2-W5-008
id: L2-W5-008
row_id: W5-001
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - Class finding over the part, filed once. In these boundary_evidence_refs entries a grammatical or syntactic reading of the Greek stands under the entry's single tier word, which is EXTRACTED or MEASURED: W5-001 [1] 'EXTRACTED' (first-person judgment with gar); W5-001 [4] 'EXTRACTED' (comparative connective, new subject); W5-002 [1] 'EXTRACTED' (the Spirit as subject); W5-002 [3] 'EXTRACTED' (knowledge clause on a new subject); W5-003 [0] 'EXTRACTED' (knowledge clause on God's purpose); W5-003 [1] 'MEASURED' (last aorist of the chain); W5-004 [0] 'EXTRACTED' (the aorist chain ends); W5-005 [4] 'EXTRACTED' (asyndetic first-person oath); W5-006 [1] 'EXTRACTED' (asyndetic first-person oath); W5-006 [3] 'EXTRACTED' (negated thesis with de); W5-007 [1] 'EXTRACTED' (negated thesis with de); W5-008 [4] 'EXTRACTED' (addressee change); W5-009 [1] 'EXTRACTED' (addressee change). Each was checked by work/s5_build.py against the rows at their digest.
  - Strategy section 8 rule 8 tiers a grammatical label INFERRED; the boundary_rationale of the same rows does tier these readings INFERRED (for example W5-001 'the subject reading is INFERRED', W5-005 'INFERRED as a new subject'), so the refs entries are stronger than the rows' own prose.
  - rom_parsing.v1.jsonl would carry some of the labels at REPORTED if cited: first person singular at Rom.8.18 (line 3407) and Rom.9.1 (line 3777), second person singular at Rom.9.19 (lines 4053 and 11225), nominative singular neuter for the onset noun of Rom.8.26 in both twins (lines 3536 and 10711). 'New subject', 'asyndetic', 'negated thesis' and 'addressee change' remain readings.
  - W5-009 [4] is the one entry where a sibling row tiers the identical words differently; it is filed separately as L2-W5-006.
exact_correction: null
no_correction_reason: The refs grammar allows one tier word per entry, so the remedy is a class choice (tier each such entry by its weakest claim, or split the reading out of the entry) that touches thirteen entries in nine rows; that is the BOSS's to order, not a single exact replacement.

## Reviewer 2, finding L2-W5-009
id: L2-W5-009
row_id: W5-001
field: device_notes
kind: DEFECT
tier: wording
- evidence:
  - W5-001 device_notes writes the primary witness's siglum as 'rP' ('rP prints', before the 8:24 quotation). Strategy section 3 and the row's own attribution line name the witness Robinson-Pierpont, written RP everywhere else in the row; the lower-case first letter is a sentence-case slip and names no witness. No fact changes.
- exact_correction:
  field: device_notes
  old: rP prints
  new: RP prints

## Reviewer 2, finding L2-W5-010
id: L2-W5-010
row_id: W5-002
field: device_notes
kind: DEFECT
tier: wording
- evidence:
  - W5-002 device_notes writes the secondary witness's siglum as 'sBLGNT' ('sBLGNT's', before the second 8:26 reading). The witness is SBLGNT in strategy section 3, in the row's attribution line and everywhere else in the row. No fact changes.
- exact_correction:
  field: device_notes
  old: sBLGNT's
  new: SBLGNT's

## Reviewer 2, finding L2-W5-011
id: L2-W5-011
row_id: W5-004
field: device_notes
kind: DEFECT
tier: wording
- evidence:
  - W5-004 device_notes reads 'At 8:34 rP prints' and then repeats 'at 8:34' after the quotation: the primary witness's siglum is miscased and the verse is named twice in one clause. No fact changes.
- exact_correction:
  field: device_notes
  old: At 8:34 rP prints
  new: RP prints

## Reviewer 2, notes on the steps for W5-001
row_id: W5-001
- checks:
  [1]
    step: 1 splices
    result: 10 quoted Greek strings in the row's fields (7 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.18-Rom.8.25 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.8.18-Rom.8.25: 8:20, 8:23, 8:24; device_notes lists each as a bare location. Difference verses in the span: 8:20, 8:23, 8:24; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.8.18-Rom.8.25 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 15 witness tokens (12 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:17/8:18: 8:18 opens "Λογίζομαι γὰρ" (rp:Rom.8.18), a first person verb followed by the causal particle, the same in both witnesses (8:18 is no difference verse); the particle ties 8:18 to 8:17, so the Greek tells against this C-graded seam, as the row and the carried W4-009 row both say. Close 8:25/8:26: 8:26 opens "Ὡσαύτως δὲ καὶ" (rp:Rom.8.26), an adverb of likeness with two particles, the same in both witnesses; it turns to a new subject and also links back, so the Greek is neutral to slightly against, and the row records the groaning link at 8:22, 8:23 and 8:26.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.8.18-Rom.8.25 and the verse after it (8:26): RP pilcrows at 8:18, 8:26; WEB paragraph starts at 8:18, 8:26. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: rom_lemma.v1.jsonl confirms the row's stem lists over 8:17-9:30: the waiting verb at 8:19, 8:23, 8:25 only (lines 3435, 3500, 3531, one lexeme); the hope noun and verb at 8:20, 8:24, 8:25 only (lines 3449, 3508, 3510, 3515, 3522, 3528); groaning forms at 8:22, 8:23, 8:26 (lines 3476, 3498, 3556, three lexemes of one stem). 8:18's first word is parsed first person singular (rom_parsing.v1.jsonl line 3407, REPORTED).
  [7]
    step: 7 tiers on Greek claims
    result: Counts carry MEASURED with the writer's script named, mark claims carry EXTRACTED, and the grammatical readings in the rationale carry INFERRED. boundary_evidence_refs [1] and [4] put a grammatical reading under one EXTRACTED with mark and strategy facts (finding L2-W5-008). device_notes miscases the primary witness's siglum once (finding L2-W5-009).

## Reviewer 2, notes on the steps for W5-002
row_id: W5-002
- checks:
  [1]
    step: 1 splices
    result: 13 quoted Greek strings in the row's fields (9 cited rp, 4 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.26-Rom.8.27 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.8.26-Rom.8.27: 8:26; device_notes lists each as a bare location. Difference verses in the span: 8:26, 8:27; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 4, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.8.26-Rom.8.27 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 17 witness tokens (13 rp, 4 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:25/8:26: "Ὡσαύτως δὲ καὶ" (rp:Rom.8.26) turns and links, as under W5-001; neutral to slightly against. Close 8:27/8:28: 8:28 opens "Οἴδαμεν δὲ" (rp:Rom.8.28), the knowledge verb with the weak adversative particle, the same in both witnesses; the same verb stands inside this row at 8:26, "οἴδαμεν" (rp:Rom.8.26), and at 8:27, "οἶδεν" (rp:Rom.8.27), a link across the seam that neither row names; the Greek tells mildly against (finding L2-W5-003).
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.8.26-Rom.8.27 and the verse after it (8:28): RP pilcrows at 8:26; WEB paragraph starts at 8:26, 8:28. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 8:26's verb of intercession, "ὑπερεντυγχάνει" (rp:Rom.8.26) (rom_lemma.v1.jsonl line 3553, key G5241), and 8:27's, "ἐντυγχάνει" (rp:Rom.8.27) (line 3572, key G1793), are two lexemes, so 8:26's verb does not itself return at 8:27 (finding L2-W5-002); the simplex stands again at 8:34 (line 3690). The onset noun of 8:26 is parsed nominative singular neuter by both twins (rom_parsing.v1.jsonl lines 3536 and 10711), which supports the subject reading. The Spirit noun stands at 8:23, 8:26, 8:27 inside P17 (lines 3491, 3536, 3552, 3568), as the row lists, and next at 9:1 (line 3788), outside the parent.
  [7]
    step: 7 tiers on Greek claims
    result: The unit-closing reading at 8:27 is tiered INFERRED in refs [2]; UNAVAILABLE on the manuscript readings behind the 8:26 signs fits the unread apparatus; refs [1] and [3] put a subject reading under EXTRACTED (finding L2-W5-008); device_notes miscases SBLGNT once (finding L2-W5-010).

## Reviewer 2, notes on the steps for W5-003
row_id: W5-003
- checks:
  [1]
    step: 1 splices
    result: 8 quoted Greek strings in the row's fields (6 cited rp, 2 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.28-Rom.8.30 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.8.28-Rom.8.30: 8:28; device_notes lists each as a bare location. Difference verses in the span: 8:28; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 2, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.8.28-Rom.8.30 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 11 witness tokens (9 rp, 2 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:27/8:28: "Οἴδαμεν δὲ" (rp:Rom.8.28); no formula; the knowledge verb links back to 8:26 and 8:27 (finding L2-W5-003); the Greek is neutral to mildly against, and the row calls this its weaker edge. Close 8:30/8:31: 8:31 opens "Τί οὖν ἐροῦμεν" (rp:Rom.8.31), the question formula with the inferential particle, the same in both witnesses; tested first as a conclusion, the particle and the demonstrative phrase after it look back over the chain, and the formula with the turn to questions bears the A-graded parent seam.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.8.28-Rom.8.30 and the verse after it (8:31): RP pilcrows at 8:31; WEB paragraph starts at 8:28, 8:31. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: rom_parsing.v1.jsonl gives two aorist indicatives at 8:29 (lines 3593, 3595) and six at 8:30 (lines 3612, 3615, 3618, 3621, 3624, 3627), all REPORTED, with the SBLGNT twins agreeing; rom_lemma.v1.jsonl shows four lexemes at 8:30, three of them new, so the row's 'three' counts links, not forms (finding L2-W5-007). The glory noun and verbs stand at 8:17, 8:18, 8:21, 8:30 and at no verse of 8:22-8:29, as the row says (lines 3406, 3420, 3465, 3627); calling forms inside P17 stand at 8:28 and 8:30 (lines 3589, 3615, 3618).
  [7]
    step: 7 tiers on Greek claims
    result: The aorist label stands under EXTRACTED in the rationale and under MEASURED in refs [1], with no parsing line named (finding L2-W5-007); the reception note on election at 8:28-8:30 is ASSUMED with no reception source staged, which fits; the unknown reading behind the 8:28 sign is UNAVAILABLE, which fits.

## Reviewer 2, notes on the steps for W5-004
row_id: W5-004
- checks:
  [1]
    step: 1 splices
    result: 12 quoted Greek strings in the row's fields (9 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.31-Rom.8.34 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.8.31-Rom.8.34: 8:34; device_notes lists each as a bare location. Difference verses in the span: 8:32, 8:34; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.8.31-Rom.8.34 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 16 witness tokens (13 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:30/8:31: "Τί οὖν ἐροῦμεν" (rp:Rom.8.31), as under W5-003; the formula bears the seam, and the row itself reports that 8:30 offers none of the closure kinds C1 lists and sends that to the end review. Close 8:34/8:35: 8:35 opens "Τίς" (rp:Rom.8.35) with no connective, the interrogative that also opens 8:33 and 8:34; alone it marks no break and tells mildly against, as the row says. The for-us phrase stands in RP at 8:26, 8:31, 8:32, 8:34 and in SBLGNT at 8:31, 8:32, 8:34 (work/s5_build.py on the skeleton), which is what the row reports.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.8.31-Rom.8.34 and the verse after it (8:35): RP pilcrows at 8:31; WEB paragraph starts at 8:31, 8:35. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 8:34's participle is "κατακρίνων" (rp:Rom.8.34) in RP and "⸀κατακρινῶν" (sbl:Rom.8.34) in SBLGNT, an accent difference at a sign, which the row discloses; rom_parsing.v1.jsonl labels both present active participle (lines 3673 and 10846, REPORTED), so the layer reports no tense difference although the accents differ (see unresolved_uncertainty). The verb that closes 8:34 is the simplex of 8:27 (rom_lemma.v1.jsonl lines 3572 and 3690, key G1793).
  [7]
    step: 7 tiers on Greek claims
    result: The phrase counts carry MEASURED with the script named; the courtroom reading carries INFERRED; refs [0] puts 'the aorist chain ends' under EXTRACTED (finding L2-W5-008); device_notes miscases RP once and names 8:34 twice (finding L2-W5-011).

## Reviewer 2, notes on the steps for W5-005
row_id: W5-005
- checks:
  [1]
    step: 1 splices
    result: 8 quoted Greek strings in the row's fields (7 cited rp, 1 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.35-Rom.8.39 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.8.35-Rom.8.39: 8:38; device_notes lists each as a bare location. Difference verses in the span: 8:38; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 2, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.8.35-Rom.8.39 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 13 witness tokens (12 rp, 1 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:34/8:35: "Τίς" (rp:Rom.8.35) with no connective; neutral to mildly against, as the row records. Close 8:39/9:1: 9:1 opens "Ἀλήθειαν λέγω" (rp:Rom.9.1) with no connective and a first person singular verb after the first person plural of 8:35-8:39, the same in both witnesses; the Greek bears the B-graded parent seam.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.8.35-Rom.8.39 and the verse after it (9:1): RP pilcrows at none; WEB paragraph starts at 8:35, 8:37, 9:1. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only. The suite's one mark_symmetry flag (an RP claim at 8:35) falls on the row's denial of a pilcrow there, which pmarks confirms.
  [6]
    step: 6 lexical layer
    result: The separation verb stands at 8:35 and 8:39 only in 8:17-9:30 (rom_lemma.v1.jsonl lines 3695, 3763), as the row says. The love verb and noun stand at 8:28, 8:35, 8:37, 8:39 (lines 3579, 3698, 3734, 3766), and the verb also at 9:13 and 9:25 (lines 3975, 4172, 4173, the same key G0025), which the row's list omits (finding L2-W5-005). 9:1's verb is first person singular (rom_parsing.v1.jsonl line 3777).
  [7]
    step: 7 tiers on Greek claims
    result: The inclusio count carries MEASURED with the script named; UNAVAILABLE on the source wording of the 8:36 citation fits the staged files; refs [4] puts 'asyndetic first-person oath' under EXTRACTED (finding L2-W5-008); the love-stem list is tiered MEASURED and is incomplete over the row's stated sweep range (finding L2-W5-005).
