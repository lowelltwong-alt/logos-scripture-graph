# W4-008, 7:9-7:12: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 0

## FINDINGS of L1F on this row: 1
id: L1F-W4-006
row_id: W4-008
field: confidence
kind: CONCERN
tier: row
evidence:
  - The row grounds 'high' in one sentence: 'Each edge carries a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other'. At the onset edge 7:8/7:9 that is not so: rev_device_inventory.json has no closing-family pair at 7:8 (AMEN_PAIRS in range 5:14 7:12; DOXOLOGY_PAIRS 7:12), and VISION_META_TAUTA, KAI_IDOU, the new participant and the RP pilcrow (pmarks rp_paragraph_starts Rev.7.9) all stand on 7:9. The 7:8 side has only the end of the list.
  - For the same shape of edge the part's other rows hold lower: W4-006 says 'With no closing device at 6:17 the close leans on the far side's formula, and that is why the row holds medium', and W4-007 says its onset 'rests on the far side's formula, which is one reason the row holds medium'.
  - At the close edge 7:12/7:13 the far side opens Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων (rp:Rev.7.13): a verb of reply, whose subject comes from a group already standing in the scene at 7:11, καὶ τῶν πρεσβυτέρων (rp:Rev.7.11). The scene and its participants continue; what changes is speaker and addressee. s4_verify.py finds the robe stem in 7:9, 7:13 and 7:14, the tie the row's own SRA reports for the rival 7:9-7:17, and W4-009, which shares this edge, holds medium_low.
  - Strategy section 6 names 7:13-7:17 as an interpretation and the close has AMEN and DOXOLOGY at 7:12, so the seam may stand; the concern is the confidence word and the sentence that grounds it.
exact_correction: null
no_correction_reason: Lowering the confidence value would leave the rationale's closing sentence ('which is why the row stands at high') false, and rewriting that sentence is prose the BOSS must weigh: whether a list's end with a three-signal onset and a live 7:9-7:17 rival bears high or medium is a judgement, not a byte fact.


## FINDINGS of L2 on this row: 0

## FINDINGS of L2O on this row: 1
id: L2O-W4-018
row_id: W4-008
field: device_notes
kind: CONCERN
tier: byte
evidence:
  - pmarks_Rev.json sbl_variant_sites Rev.7.9 = {"single_word_variant": 3}: three signs, where the row writes "a sign" and "the sign"
  - Rev_sbl.txt Rev.7.9: ἀριθμῆσαι ⸀αὐτὸν οὐδεὶς / Rev_rp.txt Rev.7.9: ἀριθμῆσαι οὐδεὶς
  - Rev_sbl.txt Rev.7.9: ⸀ἑστῶτες / Rev_rp.txt Rev.7.9: ἑστῶτας
  - Rev_sbl.txt Rev.7.9: ⸀φοίνικες / Rev_rp.txt Rev.7.9: φοίνικας
  - each of the three meets an RP/SBLGNT difference, so the content is on the page and only its manuscript support is UNAVAILABLE. strategy §8 rule 10 calls the content of a sign UNAVAILABLE only where the sign stands without a difference; TOOLKIT.md (fabrication classes) says what no staged file gives is WHICH manuscripts stand behind a sign. s08_more.py: of the 41 sign sites in 6:1-8:5, 39 meet an RP/SBLGNT token difference; the two without one are in 7:4 and 7:16
exact_correction:
  field: device_notes
  old: SBLGNT prints a sign at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED). There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). The content behind the sign is UNAVAILABLE
  new: SBLGNT prints three signs at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED). There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). The manuscript support behind those signs is UNAVAILABLE


## STEP NOTES of L1 on this row
row_id: W4-008
checks:
  - (1)
    step: 1 seam from both sides
    result: seam both sides: onset 7:8/7:9 (list end; VISION_META_TAUTA and KAI_IDOU, new participant, RP pilcrow at 7:9); close 7:12/7:13 (AMEN and DOXOLOGY pairs at 7:12; at 7:13 a narrative verb with a new subject and a speech formula to the seer, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων (rp:Rev.7.13), with an RP pilcrow). Both sides argued
  - (2)
    step: 2 devices
    result: devices: VISION_META_TAUTA, KAI_IDOU and NATIONS_LIST at 7:9 and AMEN and DOXOLOGY at 7:12 are in the inventory pairs as named; the writer's robe-word claim (7:9, 7:13) re-measured true
  - (3)
    step: 3 hymns, speech extent and speakers
    result: hymns/speakers: the acclamations of 7:10 and 7:12 stay in the scene row with their speech introductions (§2 ruling 3, line 87); the end signal named is an amen and a narrative verb with a new subject (§8 rule 6); 7:13 is the verse §7 line 255 lists after a hymn
  - (4)
    step: 4 series, transitions and proclamations
    result: series: no numbered member in 7:9-7:12
  - (5)
    step: 5 parents, typing and confidence
    result: parents/typing/confidence: inside P14; throne_scene is listed for P14 in §6; high with the 7:9-7:17 and 7:9-7:10/7:11-7:12 rivals named and formulae or closing families on each side of both seams; supported
  - (6)
    step: 6 narrated order, reception and allusions
    result: order/reception/allusions: 'before they speak' and 'after an amen' describe narrated order inside 7:11-7:13; no reception or book name; the multitude named by the text's words
  - (7)
    step: 7 quotations and tiers
    result: quotations/tiers: Greek units byte-exact; SBLGNT wording at 7:10, 7:11 and the 7:8 sign disclosed; tiers carried

## STEP NOTES of L1F on this row
row_id: W4-008
checks:
  - (1)
    step: 1 the seam from both sides
    result: Onset 7:8/7:9: no closing-family pair at 7:8, where the list's end is the only close; VISION_META_TAUTA, KAI_IDOU, the new participant and the RP pilcrow all stand on 7:9. Close 7:12/7:13: AMEN_PAIRS and DOXOLOGY_PAIRS hold 7:12 (RP 7:12 has the amen twice, opening and ending the speech); 7:13 opens with a reply verb whose subject is one of the elders, with an RP pilcrow. Both sides reported.
  - (2)
    step: 2 devices
    result: Signals verified: VISION_META_TAUTA 7:9, KAI_IDOU 7:9, NATIONS_LIST 7:9, AMEN 7:12, DOXOLOGY 7:12; no hymn-family key other than amen and the duration phrase hits 7:10-7:12.
  - (3)
    step: 3 hymns, speech extent and speakers
    result: Not typed hymn, so C2 is not engaged; the rule 6 signals are named where they stand: the multitude's speech (legein participle, 7:10) ends at the narrative verbs with a new subject in 7:11, and the angels' speech (legein participle heading 7:12) ends on its closing amen before the narrative verb of 7:13; section 2 ruling 3 keeps both acclamations in the scene's row. No rule-7 span.
  - (4)
    step: 4 series, transitions and proclamations
    result: Not a septet member; no SEAL pair in 7:9-7:12; no series claim made.
  - (5)
    step: 5 parents, typing and confidence
    result: Inside P14; throne_scene is listed for P14 in section 6; four verses. Confidence high: the sentence that grounds it misdescribes the onset edge, and the 7:12/7:13 edge it shares with W4-009 (medium_low) faces a rival, 7:9-7:17, with a measured lexical tie and a reply verb at 7:13 (finding L1F-W4-006).
  - (6)
    step: 6 narrated order, reception and allusions
    result: s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'; 'before they speak' orders clauses inside 7:11-7:12 as narrated.
  - (7)
    step: 7 quotations and tiers
    result: s4_verify.py: 22 Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; 0 WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is 23 Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes. No sentence of the prose fields lacks a tier word (s4_verify.py).

## STEP NOTES of L2 on this row
row_id: W4-008
checks:
  - (1)
    step: 1 Splices
    result: s5_build.py finds 22 Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports 23 by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): 19 bound to an rp token, 3 to an sbl token, 0 unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses 7:9 to 7:12 and their neighbours); failures: 0.
  - (2)
    step: 2 Witness differences
    result: Sign verses in 7:9-7:12 per pmarks_Rev.json sbl_variant_sites: 7:9; the row's device_notes name 7:9. RP-bound quotations: 19; of those at RP/SBLGNT difference verses, 6 fall on a sign or are not contiguous in SBLGNT (7:10 not_contiguous; 7:11 not_contiguous; 7:8 not_contiguous), and for each the row quotes SBLGNT at the same verse (all disclosed). No rival is rejected on a word SBLGNT lacks.
  - (3)
    step: 3 Numbering and the standing clause
    result: span Rev.7.9-Rev.7.12 on the WEB face; 9 distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: 0; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 7:8/7:9: asyndeton and Μετὰ ταῦτα εἶδον, καὶ ἰδού: bears. Close 7:12/7:13: rp Rev.7.12 ends on the amen; rp Rev.7.13 opens Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, connective, aorist verb and a written nominative subject: the Greek bears a turn of speaker. It also looks back: the verb's lemma row gives the sense 'answer' (REPORTED) and the elder's first word is a demonstrative, Οὗτοι οἱ περιβεβλημένοι, pointing at the multitude of 7:9. That backward tie is the rival 7:9-7:17 the row weighs and sets aside.
  - (5)
    step: 5 Marks in both directions
    result: RP verse-start pilcrows from 7:9 through the verse after the row (7:13), per pmarks_Rev.json: 7:9, 7:13; each is named beside the word pilcrow in the row's prose: yes. Mid-verse pilcrows in span: none. Sentence-level test of every pilcrow claim and denial against the file: no contradiction. No mark type stands for another in this row.
  - (6)
    step: 6 The versional face
    result: No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence.
  - (7)
    step: 7 Tiers on Greek claims
    result: 'narrative verbs of a new subject' at 7:11 stands in an EXTRACTED sentence; the layer supports it (nominative plural noun, two indicatives, REPORTED). The same kind of label at 7:13 is tiered INFERRED in this row. No finding.
  - (8)
    step: 8 Layer re-check
    result: 4 claims of grammar, lemma or meaning at 7:9-7:12 re-checked against W4_word_study.v1.jsonl: HOLDS 4, CONFLICTS 0, UNAVAILABLE 0 (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: none.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: Inside the row the multitude cries out, καὶ κράζουσιν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.7.10)
    tokens:
      - rp:Rev.7.10:1
      - sbl:Rev.7.10:1
      - rp:Rev.7.9:5
      - sbl:Rev.7.9:5
    layer_rows:
      - (1)
        row: rp:Rev.7.10:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.10:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.9:5
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.9:5
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G3793
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G2896
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: the angels respond as another group with narrative verbs of a new subject, Καὶ πάντες οἱ ἄγγελοι εἱστήκεισαν (rp:Rev.7.11) and
    tokens:
      - rp:Rev.7.11:3
      - sbl:Rev.7.11:3
      - rp:Rev.7.11:4
      - sbl:Rev.7.11:4
      - rp:Rev.7.11:25
      - sbl:Rev.7.11:25
    layer_rows:
      - (1)
        row: rp:Rev.7.11:3
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.11:3
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.11:4
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.11:4
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: rp:Rev.7.11:25
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (6)
        row: sbl:Rev.7.11:25
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (7)
        row: G0032
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: strongest_rejected_alternative
      text: since the elder's question returns to the robes of 7:9, περιβεβλημένους στολὰς λευκάς (rp:Rev.7.9) and οἱ περιβεβλημένοι τὰς στολὰς τὰς λευκάς (rp:Rev.7.13)
    tokens:
      - rp:Rev.7.9:29
      - sbl:Rev.7.9:30
      - rp:Rev.7.13:12
      - sbl:Rev.7.13:12
    layer_rows:
      - (1)
        row: rp:Rev.7.9:29
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.9:30
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.13:12
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.13:12
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G4749
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: boundary_rationale
      text: after the duration phrase of DOXOLOGY, εἰς τοὺς αἰῶνας τῶν αἰώνων (rp:Rev.7.12)
    tokens:
      - rp:Rev.7.12:27
      - sbl:Rev.7.12:27
    layer_rows:
      - (1)
        row: rp:Rev.7.12:27
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.12:27
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G0165
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W4-008
checks:
  - (1)
    step: 1 splices
    result: 22 quoted Greek strings (23 runs by rev_lib GREEK_RUN, the row claims 23), each an exact substring of the verse it cites: rp:Rev.7.8, rp:Rev.7.9, rp:Rev.7.10, rp:Rev.7.11, rp:Rev.7.12, rp:Rev.7.13, sbl:Rev.7.8, sbl:Rev.7.10, sbl:Rev.7.11; misses: 0 (s06_an.py)
  - (2)
    step: 2 witness differences (§8 rule 10; C6)
    result: sign verses in the span, with the number of signs: 7:9 (3); the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at 7:8, 7:10, 7:11, and SBLGNT's wording is disclosed at each (s06_an.py) At 7:9 the RP words the row quotes meet none of the three signs.
  - (3)
    step: 3 numbering and the standing clause
    result: span Rev.7.9-Rev.7.12 is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise
  - (4)
    step: 4 the seam in Greek, from both sides
    result: 7:8/7:9. Near: φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8): closing force by repetition. Far: Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), no connective, time phrase, new nominative subject: bears the onset strongly. 7:12/7:13. Near: εἰς τοὺς αἰῶνας τῶν αἰώνων. Ἀμήν (rp:Rev.7.12): the amen closes the speech. Far: Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13): kai, a narrative verb with a new nominative subject, and the seer as addressee: bears the close.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP pilcrow on the first verse 7:9: yes; interior starts: none; mid-verse: none; on the verse after the span, 7:13: yes. The row reports the pilcrows at 7:9 and 7:13 and their absence at 7:10-7:12. It writes of one SBL sign at 7:9 where the file records three (finding 018).
  - (6)
    step: 6 the versional face
    result: No departure entry at 7:9-7:12; no WEB wording is argued from.
  - (7)
    step: 7 tiers on Greek claims
    result: The sentence on the content of the signs of 7:9 is handled with finding 018. The description of 7:13 is INFERRED, which is right.
  - (8)
    step: 8 layer re-check (F-03)
    result: 5 grammar, lemma or meaning claims re-checked against the extract: HOLDS 5, CONFLICTS 0, UNAVAILABLE 0. 7:11: rp:Rev.7.11:4, :16 and :25 are 3rd plural with the nominative plural rp:Rev.7.11:3. The robe words of 7:9 and 7:13 share their lemmas (rp:Rev.7.9:28, :29, :30 and rp:Rev.7.13:10, :12, :14). The voice label of the robe participle differs between the two parsing schemes; under the layer rules that is no disagreement.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: the multitude cries out, καὶ κράζουσιν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.7.10)
    tokens:
      - rp:Rev.7.10:1
    layer_rows:
      - (1)
        row: rp:Rev.7.10:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: G2896
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: the angels respond as another group with narrative verbs of a new subject, Καὶ πάντες οἱ ἄγγελοι εἱστήκεισαν (rp:Rev.7.11) and
    tokens:
      - rp:Rev.7.11:3
      - rp:Rev.7.11:4
      - rp:Rev.7.11:16
      - rp:Rev.7.11:25
    layer_rows:
      - (1)
        row: rp:Rev.7.11:3
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.11:4
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.11:16
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.11:25
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: a speech formula addressed to the seer, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13)
    tokens:
      - rp:Rev.7.13:1
      - rp:Rev.7.13:6
      - rp:Rev.7.13:7
    layer_rows:
      - (1)
        row: rp:Rev.7.13:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.13:6
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.13:7
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: G0611
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: strongest_rejected_alternative
      text: whose robe words gen_w4_rows.py finds in both verses (MEASURED)
    tokens:
      - rp:Rev.7.9:28
      - rp:Rev.7.9:29
      - rp:Rev.7.9:30
      - rp:Rev.7.13:10
      - rp:Rev.7.13:12
      - rp:Rev.7.13:14
    layer_rows:
      - (1)
        row: rp:Rev.7.9:28
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.9:29
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.9:30
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.13:10
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: rp:Rev.7.13:12
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (6)
        row: rp:Rev.7.13:14
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (7)
        row: rp:Rev.7.9:28
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (8)
        row: rp:Rev.7.9:29
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (9)
        row: rp:Rev.7.9:30
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (10)
        row: rp:Rev.7.13:10
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (11)
        row: rp:Rev.7.13:12
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (12)
        row: rp:Rev.7.13:14
        field: lemma
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (5)
    claim:
      field: boundary_evidence_refs
      text: the tribe list ends on its framing participle
    tokens:
      - rp:Rev.7.8:15
    layer_rows:
      - (1)
        row: rp:Rev.7.8:15
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: HOLDS
    finding_id: L2O-W4-015
