# W4-009, 7:13-7:17: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 0

## FINDINGS of L1F on this row: 0

## FINDINGS of L2 on this row: 1
id: L2-W4-008
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: tier
evidence:
  - boundary_rationale: 'Close, far side: 8:1 heads with the SEAL formula and the ordinal, Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1), a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED)'. One tier word, EXTRACTED, covers a citation of the strategy and a grammatical reading (that the verb has a new subject).
  - Rev_rp.txt Rev.8.1 reads Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην, ἐγένετο σιγὴ. Layer: rp:Rev.8.1:2 V-AAI-3S (tier REPORTED); the nominative tokens of rp Rev.8.1 are ['rp:Rev.8.1:8 N-NSF'] (s5_build.py over the extract), so no subject is written for the quoted verb, and the one nominative, rp:Rev.8.1:8, follows the next verb.
  - The quoted verb's subject has to be carried from ἤνοιξεν τὸ ἀρνίον (rp Rev.6.1), and the same noun is the subject inside the elder's speech at ὅτι τὸ ἀρνίον (rp Rev.7.17; rp:Rev.7.17:2 N-NSN). The label 'a new subject' is therefore a reading (INFERRED under section 8 rule 3), and the unwritten subject is Greek evidence on the side of the recorded rival that keeps 8:1 with the six seals. The row's medium_low already allows for that rival.
exact_correction: null
no_correction_reason: The sentence joins an extracted citation and a grammatical reading under one tier word; parting them, and saying which verb of 8:1 carries the signal, needs new prose that the bytes do not dictate.


## FINDINGS of L2O on this row: 4
id: L2O-W4-019
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: tier
evidence:
  - Rev_rp.txt Rev.8.1: Καὶ ὅτε ἤνοιξεν -- the verse's first verb, 3rd singular (rp:Rev.8.1:2, V-AAI-3S, REPORTED, A:REV.csv), with no subject expressed
  - Rev_rp.txt Rev.8.1: ἐγένετο σιγὴ -- the main clause, whose subject is the silence (rp:Rev.8.1:8, N-NSF, REPORTED, A:REV.csv)
  - Rev_rp.txt Rev.7.17: ὅτι τὸ ἀρνίον τὸ ἀνὰ μέσον τοῦ θρόνου ποιμαίνει αὐτούς -- the one who opens the seals is named here, in the elder's own last sentence (and as the opener at 6:1), so the unexpressed subject of the first verb of 8:1 is no new one
  - the signal of §8 rule 6 is therefore met by the main clause, or by the return from the elder's speech to narration, and not by the opening verb. Which verb carries it is a reading (INFERRED); the row tags it EXTRACTED and does not say. W4-008 gives the like description of 7:13 the tier INFERRED
  - SBLGNT has the same verbs: Καὶ ⸀ὅταν ἤνοιξεν and ἐγένετο σιγὴ (Rev_sbl.txt Rev.8.1)
exact_correction:
  field: boundary_rationale
  old: , a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED).
  new: , in Rev_rp.txt (EXTRACTED). Its first verb leaves its subject unexpressed, so I take from the main clause, whose subject is the silence, the narrative verb with a new subject that rule 6 of section 8 in book_strategy_Rev.md names as a speech-ending signal (INFERRED).

id: L2O-W4-020
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - §8 rule 9: say what you conclude from each mark separately, and conclude nothing from the absence of a pilcrow at a chapter's first verse. The row joins the absence at 8:1 to the grade C in one sentence and draws no separate conclusion; read together they make the absence count against the seam
  - pmarks_Rev.json rp_paragraph_starts (65 entries) holds no verse numbered 1 of any chapter (s06_an.py), and strategy §4 rules that such an absence counts neither for nor against a seam. W4-001, W4-006, W4-007 and W4-010 write the disclaimer at 6:1, 7:1 and 8:1; this row alone leaves it out
exact_correction:
  field: boundary_rationale
  old: There is no RP pilcrow at 8:1 in pmarks_Rev.json, and book_strategy_Rev.md section 5 grades this parent seam C (EXTRACTED).
  new: There is no RP pilcrow at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). book_strategy_Rev.md section 5 grades this parent seam C (EXTRACTED).

id: L2O-W4-021
row_id: W4-009
field: strongest_rejected_alternative
kind: DEFECT
tier: row
evidence:
  - the rival is described as 7:15-7:17 "with verbs I read as future"; in RP four of the eight indicatives of those verses are present
  - Rev_rp.txt Rev.7.15: εἰσιν -- rp:Rev.7.15:2, V-PAI-3P, present; Rev_rp.txt Rev.7.15: λατρεύουσιν -- rp:Rev.7.15:9, V-PAI-3P, present
  - Rev_rp.txt Rev.7.17: ποιμαίνει -- rp:Rev.7.17:8, V-PAI-3S, present; Rev_rp.txt Rev.7.17: ὁδηγεῖ -- rp:Rev.7.17:11, V-PAI-3S, present
  - future in RP: rp:Rev.7.15:24, rp:Rev.7.16:1, rp:Rev.7.16:4 and rp:Rev.7.17:18 (V-FAI); all parse codes REPORTED, A:REV.csv
  - SBLGNT has futures at both places of 7:17, ⸀ποιμανεῖ and ⸀ὁδηγήσει (Rev_sbl.txt Rev.7.17), and the same two presents in 7:15; the row discloses the first pair of 7:17 only. The description fits 7:16 alone, and it understates how far RP's verses run on in the present of the elder's answer, which favours the row's own extent
exact_correction:
  field: strongest_rejected_alternative
  old: with verbs I read as future,
  new: with present and future verbs by my reading,

id: L2O-W4-022
row_id: W4-009
field: device_notes
kind: CONCERN
tier: tier
evidence:
  - the row says which reading stands behind each sign is UNAVAILABLE and then prints that reading for 7:14 and 7:17
  - Rev_sbl.txt Rev.7.14: καὶ ⸀εἴρηκα αὐτῷ / Rev_rp.txt Rev.7.14: Καὶ εἶπον αὐτῷ
  - Rev_sbl.txt Rev.7.15: καθήμενος ἐπὶ ⸂τοῦ θρόνου⸃ / Rev_rp.txt Rev.7.15: καθήμενος ἐπὶ τῷ θρόνῳ
  - of the six sites in 7:14-7:17 five meet an RP/SBLGNT difference; the sixth, at 7:16, stands without one and is the only one whose content is UNAVAILABLE. strategy §8 rule 10 calls the content of a sign UNAVAILABLE only where the sign stands without a difference; TOOLKIT.md (fabrication classes) says what no staged file gives is WHICH manuscripts stand behind a sign. s08_more.py: of the 41 sign sites in 6:1-8:5, 39 meet an RP/SBLGNT token difference; the two without one are in 7:4 and 7:16
exact_correction:
  field: device_notes
  old: Which reading stands behind each sign is UNAVAILABLE
  new: Which manuscripts stand behind each sign is UNAVAILABLE


## STEP NOTES of L1 on this row
row_id: W4-009
checks:
  - (1)
    step: 1 seam from both sides
    result: seam both sides: onset 7:12/7:13 (AMEN at 7:12; new speaker and speech formula at 7:13 with RP pilcrow); close 7:17/8:1, the C-graded P14/P15 seam: near side the elder's words end on a third-person clause with no closing family, far side SEAL with ordinal at 8:1; no pilcrow at 8:1 and nothing concluded from it
  - (2)
    step: 2 devices
    result: devices: no family in 7:13-7:17 (inventory pairs) and SEAL at 8:1, as named; the writer's claim of no speech form in 7:15-7:17 re-measured true on the skeleton (s3_collate.py)
  - (3)
    step: 3 hymns, speech extent and speakers
    result: hymns/speakers: the elder's speech runs from 7:13; two endings (7:14, 7:17) are named with the signal or its absence for each, as §8 rule 6 requires; Διὰ τοῦτό (rp:Rev.7.15) ties 7:15 to 7:14; this voice-extent question is the one §7 line 269 lists
  - (4)
    step: 4 series, transitions and proclamations
    result: series: the row ends before the seventh SEAL verse and says nothing of what the series contains
  - (5)
    step: 5 parents, typing and confidence
    result: parents/typing/confidence: inside P14; interpretation, whose §6 example is 7:13-7:17; medium_low on a C-graded seam with the recorded rival named (C12 met)
  - (6)
    step: 6 narrated order, reception and allusions
    result: order/reception/allusions: no event-order term in own voice ('after' names a file); the robed ones named by the text's words; no reception or book name
  - (7)
    step: 7 quotations and tiers
    result: quotations/tiers: Greek units byte-exact; SBLGNT wording at 7:14, 7:17 and 8:1 disclosed; tiers carried

## STEP NOTES of L1F on this row
row_id: W4-009
checks:
  - (1)
    step: 1 the seam from both sides
    result: Onset 7:12/7:13: AMEN and DOXOLOGY on 7:12; a reply verb with an elder as subject and a speech formula to the seer at 7:13, RP pilcrow at 7:13. Close 7:17/8:1 (parent seam, graded C): no closing-family pair at 7:17; SEAL_PAIRS holds 8:1; the row states that the chapter-first 8:1 has no RP pilcrow and draws nothing from it. Both sides reported, and the two recorded rivals of section 5 (no seam at 7:17/8:1; a seam at 8:1/8:2) are named.
  - (2)
    step: 2 devices
    result: Signals verified: SEAL 8:1, RP pilcrow 7:13. The 'speech formula at 7:13' is a legein participle and no inventory family, and the row does not call it one. rom_dia_touto, a control key, hits 7:15, the link the row quotes.
  - (3)
    step: 3 hymns, speech extent and speakers
    result: Rule 6 met: the row states two possible ends of the elder's answer, 7:14 and 7:17, with the signal for each (none at 7:14/7:15; the narrative verb of 8:1 after 7:17). s4_verify.py confirms no legein-pattern token and no form of the 7:14 speech verb in 7:15-7:17. Section 7 lists 7:13-7:17 among its voice-extent regions. Not a rule-7 span.
  - (4)
    step: 4 series, transitions and proclamations
    result: Not a septet member; 8:1 is cited as a SEAL verse with its ordinal on the far side only.
  - (5)
    step: 5 parents, typing and confidence
    result: Inside P14 to its last verse 7:17; interpretation is the section 6 type that names 7:13-7:17; medium_low on a C-graded close with the recorded rival named (C12 met).
  - (6)
    step: 6 narrated order, reception and allusions
    result: s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'; the robed ones are named by the text's words and the phrase of 7:14 is not attached to any period.
  - (7)
    step: 7 quotations and tiers
    result: s4_verify.py: 20 Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; 0 WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is 23 Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes. No sentence of the prose fields lacks a tier word (s4_verify.py).

## STEP NOTES of L2 on this row
row_id: W4-009
checks:
  - (1)
    step: 1 Splices
    result: s5_build.py finds 20 Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports 23 by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): 16 bound to an rp token, 4 to an sbl token, 0 unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses 7:13 to 7:17 and their neighbours); failures: 0.
  - (2)
    step: 2 Witness differences
    result: Sign verses in 7:13-7:17 per pmarks_Rev.json sbl_variant_sites: 7:14, 7:15, 7:16, 7:17; the row's device_notes name 7:14, 7:15, 7:16, 7:17. RP-bound quotations: 16; of those at RP/SBLGNT difference verses, 5 fall on a sign or are not contiguous in SBLGNT (7:14 not_contiguous; 7:17 not_contiguous; 8:1 not_contiguous), and for each the row quotes SBLGNT at the same verse (all disclosed). No rival is rejected on a word SBLGNT lacks.
  - (3)
    step: 3 Numbering and the standing clause
    result: span Rev.7.13-Rev.7.17 on the WEB face; 10 distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: 0; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 7:12/7:13: as above, a speaker turn that the Greek bears while tying it to the scene. Close 7:17/8:1: rp Rev.7.17 ends on a future clause, καὶ ἐξαλείψει ὁ θεὸς; rp Rev.8.1 opens Καὶ ὅτε ἤνοιξεν with no written subject. The seal formula bears a seam; the unwritten subject leans back on the seal series (finding L2-W4-008). The Greek is two-faced here, which agrees with the C grade and the row's medium_low.
  - (5)
    step: 5 Marks in both directions
    result: RP verse-start pilcrows from 7:13 through the verse after the row (8:1), per pmarks_Rev.json: 7:13; each is named beside the word pilcrow in the row's prose: yes. Mid-verse pilcrows in span: none. Sentence-level test of every pilcrow claim and denial against the file: no contradiction. 8:1, the verse after the row, is a chapter's first verse; the row records the absence beside the seam's C grade and draws no conclusion from it in words.
  - (6)
    step: 6 The versional face
    result: No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence.
  - (7)
    step: 7 Tiers on Greek claims
    result: 'a narrative verb with a new subject' at 8:1 is tiered EXTRACTED and is a reading (finding L2-W4-008). The future reading at 7:16 and the tense difference at 7:17 are tiered INFERRED and the layer supports both (REPORTED). The MEASURED denial of a speech verb in 7:15-7:17 was re-measured: no hit.
  - (8)
    step: 8 Layer re-check
    result: 7 claims of grammar, lemma or meaning at 7:13-7:17 re-checked against W4_word_study.v1.jsonl: HOLDS 6, CONFLICTS 0, UNAVAILABLE 1 (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: L2-W4-008.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: 7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13)
    tokens:
      - rp:Rev.7.13:1
      - sbl:Rev.7.13:1
      - rp:Rev.7.13:2
      - sbl:Rev.7.13:2
      - rp:Rev.7.13:5
      - sbl:Rev.7.13:5
      - rp:Rev.7.13:7
      - sbl:Rev.7.13:7
    layer_rows:
      - (1)
        row: rp:Rev.7.13:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.13:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.13:2
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.13:2
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: rp:Rev.7.13:5
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (6)
        row: sbl:Rev.7.13:5
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (7)
        row: rp:Rev.7.13:7
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (8)
        row: sbl:Rev.7.13:7
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (9)
        row: G4245
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (10)
        row: G0611
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: the seer answers, Καὶ εἶπον αὐτῷ (rp:Rev.7.14)
    tokens:
      - rp:Rev.7.14:1
      - sbl:Rev.7.14:1
    layer_rows:
      - (1)
        row: rp:Rev.7.14:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.14:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: and the elder speaks again, Καὶ εἶπέν μοι (rp:Rev.7.14)
    tokens:
      - rp:Rev.7.14:8
      - sbl:Rev.7.14:8
    layer_rows:
      - (1)
        row: rp:Rev.7.14:8
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.14:8
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: strongest_rejected_alternative
      text: with verbs I read as future, Οὐ πεινάσουσιν ἔτι (rp:Rev.7.16)
    tokens:
      - rp:Rev.7.16:1
      - sbl:Rev.7.16:1
    layer_rows:
      - (1)
        row: rp:Rev.7.16:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.16:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null
  - (5)
    claim:
      field: device_notes
      text: At 7:17 RP reads ποιμαίνει (rp:Rev.7.17) where SBLGNT reads ⸀ποιμανεῖ (sbl:Rev.7.17), a tense difference by my reading that moves no seam (INFERRED)
    tokens:
      - rp:Rev.7.17:8
      - sbl:Rev.7.17:8
    layer_rows:
      - (1)
        row: rp:Rev.7.17:8
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.17:8
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: HOLDS
    finding_id: null
  - (6)
    claim:
      field: boundary_rationale
      text: the speech ends καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17), a clause about God in the third person
    tokens:
      - rp:Rev.7.17:18
      - sbl:Rev.7.17:18
      - rp:Rev.7.17:20
      - sbl:Rev.7.17:20
    layer_rows:
      - (1)
        row: rp:Rev.7.17:18
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.17:18
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.17:20
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.17:20
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G2316
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (7)
    claim:
      field: boundary_rationale
      text: a narrative verb with a new subject
    tokens:
      - rp:Rev.8.1:2
      - sbl:Rev.8.1:2
      - rp:Rev.8.1:7
      - sbl:Rev.8.1:7
      - rp:Rev.8.1:8
      - sbl:Rev.8.1:8
    layer_rows:
      - (1)
        row: rp:Rev.8.1:2
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.1:2
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.8.1:7
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.8.1:7
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: rp:Rev.8.1:8
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (6)
        row: sbl:Rev.8.1:8
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: UNAVAILABLE
    finding_id: L2-W4-008

## STEP NOTES of L2O on this row
row_id: W4-009
checks:
  - (1)
    step: 1 splices
    result: 20 quoted Greek strings (23 runs by rev_lib GREEK_RUN, the row claims 23), each an exact substring of the verse it cites: rp:Rev.7.12, rp:Rev.7.13, rp:Rev.7.14, rp:Rev.7.15, rp:Rev.7.16, rp:Rev.7.17, rp:Rev.8.1, sbl:Rev.7.14, sbl:Rev.7.17, sbl:Rev.8.1; misses: 0 (s06_an.py)
  - (2)
    step: 2 witness differences (§8 rule 10; C6)
    result: sign verses in the span, with the number of signs: 7:14 (2), 7:15 (1), 7:16 (1), 7:17 (2); the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at 7:14, 7:17, 8:1, and SBLGNT's wording is disclosed at each (s06_an.py)
  - (3)
    step: 3 numbering and the standing clause
    result: span Rev.7.13-Rev.7.17 is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise
  - (4)
    step: 4 the seam in Greek, from both sides
    result: 7:12/7:13. Near: the amen. Far: Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13): bears the onset. Inside: Διὰ τοῦτό (rp:Rev.7.15) ties 7:15 to the answer in both witnesses, so the Greek tells against an end at 7:14. 7:17/8:1. Near: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17), a promise with God as subject, no closing form (neutral). Far: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1): the formula bears the close. Against it, the first verb of 8:1 has no expressed subject, and the last one named who opens seals is the Lamb, subject at the head of 7:17 (finding 019).
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP pilcrow on the first verse 7:13: yes; interior starts: none; mid-verse: none; on the verse after the span, 8:1: no (a chapter's first verse, so nothing follows). The row reports the pilcrow at 7:13 and the absence at 7:14-7:17. It joins the absence at 8:1 to the grade C without the disclaimer the other rows give (finding 020).
  - (6)
    step: 6 the versional face
    result: No departure entry at 7:13-7:17. The footnote mark of 7:14 is named as no evidence. The WEB renders 7:17 in the present (shepherds, leads) with RP; the row quotes RP and SBLGNT.
  - (7)
    step: 7 tiers on Greek claims
    result: Finding 019: a reading of which verb carries the speech-ending signal stands at EXTRACTED. Finding 022: UNAVAILABLE given to readings the witnesses print.
  - (8)
    step: 8 layer re-check (F-03)
    result: 9 grammar, lemma or meaning claims re-checked against the extract: HOLDS 8, CONFLICTS 1, UNAVAILABLE 0. Verbs of 7:15-7:17 in RP: present at rp:Rev.7.15:2, rp:Rev.7.15:9, rp:Rev.7.17:8 and rp:Rev.7.17:11; future at rp:Rev.7.15:24, rp:Rev.7.16:1, rp:Rev.7.16:4 and rp:Rev.7.17:18; subjunctive at rp:Rev.7.16:9. The label future fits 7:16 and not the span (finding 021). No word of 7:15-7:17 has the lemma key of the speech verb of 7:14.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: 7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee
    tokens:
      - rp:Rev.7.13:1
      - rp:Rev.7.13:5
      - rp:Rev.7.13:6
      - rp:Rev.7.13:7
    layer_rows:
      - (1)
        row: rp:Rev.7.13:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.13:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.13:6
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.13:7
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: G0611
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G4245
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: the seer answers, Καὶ εἶπον αὐτῷ (rp:Rev.7.14), and the elder speaks again,
    tokens:
      - rp:Rev.7.14:1
      - rp:Rev.7.14:2
      - rp:Rev.7.14:8
      - rp:Rev.7.14:9
      - sbl:Rev.7.14:1
    layer_rows:
      - (1)
        row: rp:Rev.7.14:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.14:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.14:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.14:9
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: sbl:Rev.7.14:1
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (6)
        row: G3004
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: gen_w4_rows.py finds no legein-pattern form and no form of the speech verb of 7:14 in 7:15-7:17 (MEASURED)
    tokens:
      - rp:Rev.7.14:1
      - rp:Rev.7.14:8
    layer_rows:
      - (1)
        row: rp:Rev.7.14:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.14:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G3004
        field: book_occurrences
        tier: MEASURED
        src: words rows of this book whose lexeme_keys hold the key
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: boundary_rationale
      text: 7:15 is tied to 7:14 by Διὰ τοῦτό (rp:Rev.7.15)
    tokens:
      - rp:Rev.7.15:0
      - rp:Rev.7.15:1
    layer_rows:
      - (1)
        row: rp:Rev.7.15:0
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.15:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G1223
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (4)
        row: G1223
        field: lexicon.abbott_smith
        tier: REPORTED
        src: C:abbott-smith
    verdict: HOLDS
    finding_id: null
  - (5)
    claim:
      field: boundary_rationale
      text: a clause about God in the third person
    tokens:
      - rp:Rev.7.17:18
      - rp:Rev.7.17:20
    layer_rows:
      - (1)
        row: rp:Rev.7.17:18
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.17:20
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: HOLDS
    finding_id: null
  - (6)
    claim:
      field: boundary_rationale
      text: a narrative verb with a new subject, one of the speech-ending signals
    tokens:
      - rp:Rev.8.1:2
      - rp:Rev.8.1:7
      - rp:Rev.8.1:8
      - rp:Rev.7.17:8
    layer_rows:
      - (1)
        row: rp:Rev.8.1:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.1:7
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.8.1:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.17:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: G4602
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: L2O-W4-019
  - (7)
    claim:
      field: strongest_rejected_alternative
      text: 7:15-7:17 stand as a row of their own about the robed ones in the third person, with verbs I read as future, Οὐ πεινάσουσιν ἔτι (rp:Rev.7.16)
    tokens:
      - rp:Rev.7.15:2
      - rp:Rev.7.15:9
      - rp:Rev.7.15:24
      - rp:Rev.7.16:1
      - rp:Rev.7.16:4
      - rp:Rev.7.16:9
      - rp:Rev.7.17:8
      - rp:Rev.7.17:11
      - rp:Rev.7.17:18
      - sbl:Rev.7.17:8
      - sbl:Rev.7.17:11
    layer_rows:
      - (1)
        row: rp:Rev.7.15:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.15:9
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.15:24
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.16:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: rp:Rev.7.16:4
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (6)
        row: rp:Rev.7.16:9
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (7)
        row: rp:Rev.7.17:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (8)
        row: rp:Rev.7.17:11
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (9)
        row: rp:Rev.7.17:18
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (10)
        row: sbl:Rev.7.17:8
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (11)
        row: sbl:Rev.7.17:11
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
    verdict: CONFLICTS
    finding_id: L2O-W4-021
  - (8)
    claim:
      field: boundary_evidence_refs
      text: verbs I read as future, cited for the rival
    tokens:
      - rp:Rev.7.16:1
      - rp:Rev.7.16:4
    layer_rows:
      - (1)
        row: rp:Rev.7.16:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.16:4
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: HOLDS
    finding_id: null
  - (9)
    claim:
      field: device_notes
      text: At 7:17 RP reads ποιμαίνει (rp:Rev.7.17) where SBLGNT reads ⸀ποιμανεῖ (sbl:Rev.7.17), a tense difference by my reading
    tokens:
      - rp:Rev.7.17:8
      - sbl:Rev.7.17:8
    layer_rows:
      - (1)
        row: rp:Rev.7.17:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: sbl:Rev.7.17:8
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
    verdict: HOLDS
    finding_id: null
