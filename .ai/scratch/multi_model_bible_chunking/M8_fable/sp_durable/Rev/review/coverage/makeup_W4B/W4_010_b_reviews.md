# W4-010, 8:1-8:1: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 1
id: L1-W4-001
row_id: W4-010
field: strongest_rejected_alternative
kind: CONCERN
tier: row
evidence:
  - book_strategy_Rev.md line 11 (§1 item 1): the spine does not say that a septet 'contains, or does not contain, what stands between its sixth and seventh members'; §8 rule 12 (line 287): a series row 'does not say what the series contains between members'. Both bound what stands BETWEEN members; 8:2 stands after the seventh
  - book_strategy_Rev.md line 253 (§7) records 8:1-8:2 and 8:1-8:5 as rivals inside P15 and says 'None is pre-decided'; the row rejects both on a ground ('a containment claim') that would bar the strategy's own recorded rivals
  - W4-010 strongest_rejected_alternative paraphrases §1 as 'whether a septet contains what stands between its members' (EXTRACTED), dropping 'sixth and seventh'
  - the discriminating evidence the row already holds: VISION at 8:2 (Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2)), in the cal_no_onset list of strategy_plan_Rev.json, with seven new participants
exact_correction:
  field: strongest_rejected_alternative
  old: I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED).
  new: I reject the rival because 8:2 heads with VISION, Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), and seven angels enter as new participants, while 8:1 carries its own SEAL formula and ordinal (INFERRED).


## FINDINGS of L1F on this row: 1
id: L1F-W4-007
row_id: W4-010
field: boundary_rationale
kind: DEFECT
tier: tier
evidence:
  - pmarks_Rev.json rp_paragraph_starts within 5:14-8:6 (s3_facts.py): Rev.6.3 Rev.6.5 Rev.6.7 Rev.6.9 Rev.6.12 Rev.7.5 Rev.7.6 Rev.7.7 Rev.7.8 Rev.7.9 Rev.7.13 Rev.8.3 Rev.8.6. The file records marks at 7:13 and 8:3 and none at 7:14-7:17, 8:1 or 8:2; it records no paragraph extents.
  - The row writes 'By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it'. A paragraph running from 7:13 through 8:2 is an inference from absences, one of them at 8:1, a chapter's first verse.
  - book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'. Three sentences earlier the same rationale says 'No RP pilcrow stands at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED)'. The row then lets the absence at 8:1 inform its onset seam ('both seams'), against rule 9 and against its own sentence, and tiers the paragraph extent EXTRACTED.
  - What the marks do bear is the absence at 8:2, not a chapter's first verse, which informs the close 8:1/8:2 and the rival 8:1-8:2; the correction keeps that and drops the rest. (Strategy section 5 lists 'no pilcrow at 8:1 or 8:2' under 'against' for P15; that is the strategy's column, and rule 9 binds the row.)
exact_correction:
  field: boundary_rationale
  old: By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).
  new: By pmarks_Rev.json the RP pilcrow before this row is at 7:13 and the next RP pilcrow is at 8:3 (EXTRACTED). That there is no RP pilcrow at 8:2 informs the close of this row against it and decides nothing by itself (INFERRED).


## FINDINGS of L2 on this row: 1
id: L2-W4-009
row_id: W4-010
field: boundary_rationale
kind: DEFECT
tier: tier
evidence:
  - boundary_rationale: 'By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).'
  - pmarks_Rev.json rp_paragraph_starts records paragraph first verses only (its rp_paragraph_note); 0 of its 65 entries stand on a chapter's first verse (s5_build.py), and book_strategy_Rev.md section 8 rule 9 says of that absence 'the cause is UNAVAILABLE' and orders a row to 'conclude nothing from the absence of a pilcrow at a chapter's first verse'. That a paragraph 'runs on' from 7:13 across the chapter start at 8:1 is therefore not in the file: the tier EXTRACTED is stronger than the evidence.
  - The next sentence then uses that layout 'against' both seams of the row, the onset 7:17/8:1 among them, two sentences after the row wrote of the same absence at 8:1 'I conclude nothing from that'. The row contradicts itself and rule 9 on the onset; on the close (8:1/8:2, no chapter start) rule 9 does not bar the remark.
  - For the BOSS to weigh: the strategy's own P15 line (book_strategy_Rev.md line 171) lists 'no pilcrow at 8:1 or 8:2' in its 'against' column, which the row echoes.
exact_correction:
  field: boundary_rationale
  old: By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).
  new: By pmarks_Rev.json the next RP pilcrow after 7:13 is at 8:3 (EXTRACTED). Whether the RP paragraph of 7:13 crosses the chapter start at 8:1 cannot be read from pmarks_Rev.json (UNAVAILABLE). At 8:2 an RP pilcrow is absent, and that decides nothing about the close by itself (INFERRED).


## FINDINGS of L2O on this row: 4
id: L2O-W4-023
row_id: W4-010
field: boundary_rationale
kind: CONCERN
tier: tier
evidence:
  - "The seal's content is one clause" says what the seventh seal holds and tags it EXTRACTED; Rev_rp.txt Rev.8.1 gives the words of the verse, not the extent of the seal, and §8 rule 12 and strategy §1 leave that extent open. The row itself rejects the rival 8:1-8:2 because it would be "a containment claim"; this is the same claim the other way round
  - Rev_rp.txt Rev.8.1: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον -- what the file gives: the main clause of the verse
exact_correction:
  field: boundary_rationale
  old: The seal's content is one clause,
  new: The verse goes on,

id: L2O-W4-024
row_id: W4-010
field: boundary_rationale
kind: DEFECT
tier: row
evidence:
  - the row lets the missing pilcrow at 8:1 count against its seam: the RP paragraph of 7:13 "runs on through 8:2" and "informs both seams of this row against it". §8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse; strategy §4: that absence "counts neither for nor against a seam"
  - pmarks_Rev.json rp_paragraph_starts: 65 entries, none at a chapter's first verse, with the cause UNAVAILABLE (strategy §4), so the file cannot show that the paragraph of 7:13 runs past 7:17; what it shows is the next start after Rev.7.13, Rev.8.3 (s06_an.py)
  - the row contradicts itself: four sentences earlier it writes of the same absence "I conclude nothing from that". For 8:2, no chapter opening, the absence is a fact to disclose and is not counter-evidence
exact_correction:
  field: boundary_rationale
  old: By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).
  new: The next RP pilcrow after 7:13 is at 8:3 in pmarks_Rev.json (EXTRACTED). Since the file has no RP pilcrow at any chapter's first verse, that run counts neither for nor against the seam at 7:17/8:1, and that 8:2 has no RP pilcrow is disclosed here and weighs nothing against the close (INFERRED).

id: L2O-W4-025
row_id: W4-010
field: boundary_evidence_refs
kind: CONCERN
tier: row
evidence:
  - entry 3: "the silence clause completes the seventh seal" at EXTRACTED. boundary_rationale says of the same clause "completes the verse" (INFERRED). Only the second is on the page: that the seal is complete at 8:1 is the question §7 of the strategy leaves to the three rivals inside P15
  - Rev_rp.txt Rev.8.1: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον
exact_correction:
  field: boundary_evidence_refs
  old:
    - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
    - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
    - rp:Rev.8.1 [WARRANT-close:near] the silence clause completes the seventh seal, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
    - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
    - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
  new:
    - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
    - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
    - rp:Rev.8.1 [WARRANT-close:near] the silence clause ends the verse, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
    - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
    - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)

id: L2O-W4-026
row_id: W4-010
field: strongest_rejected_alternative
kind: CONCERN
tier: row
evidence:
  - the rival 8:1-8:2 is said to follow "the RP layout"; pmarks_Rev.json has an RP pilcrow at 7:13 and at 8:3 and none between, so no RP mark opens a unit at 8:1, and the absence at 8:1 is a chapter opening from which nothing follows (§8 rule 9). What RP gives the rival is its far edge, the pilcrow at 8:3
exact_correction:
  field: strongest_rejected_alternative
  old: as one row, following the RP layout, so that
  new: as one row, its far edge on the RP pilcrow at 8:3, so that


## STEP NOTES of L1 on this row
row_id: W4-010
checks:
  - (1)
    step: 1 seam from both sides
    result: seam both sides: onset 7:17/8:1 (C-graded; no closing family at 7:17; SEAL with ordinal at 8:1); close 8:1/8:2 (the silence clause ends 8:1; VISION at 8:2 with seven new participants; no pilcrow at 8:1 or 8:2, the RP paragraph running 7:13-8:2 by pmarks_Rev.json, which the row weighs against both seams)
  - (2)
    step: 2 devices
    result: devices: SEAL at 8:1 and VISION at 8:2 as named; 8:2 is in the cal_no_onset list, 8:3 is not
  - (3)
    step: 3 hymns, speech extent and speakers
    result: hymns/speakers: no speech in 8:1; outside the speaker spans
  - (4)
    step: 4 series, transitions and proclamations
    result: series: 8:1 is the seventh SEAL verse; ordinal τὴν ἑβδόμην (rp:Rev.8.1) with the register cited; transition parent P15
  - (5)
    step: 5 parents, typing and confidence
    result: parents/typing/confidence: P15; a one-verse septet_member row, a §6 candidate (8:1), with both faces warranted; medium_low on a C-graded seam with the recorded rival named; the three §7 rivals are named; the ground given against 8:1-8:2 and 8:1-8:5 over-reads §1 and §8 rule 12 (finding L1-W4-001)
  - (6)
    step: 6 narrated order, reception and allusions
    result: order/reception/allusions: the text's time words are quoted from the WEB, not paraphrased; no event-order, reception or book term
  - (7)
    step: 7 quotations and tiers
    result: quotations/tiers: Greek units byte-exact; 1 WEB quote found; SBLGNT wording at the 8:1 sign disclosed; tiers carried

## STEP NOTES of L1F on this row
row_id: W4-010
checks:
  - (1)
    step: 1 the seam from both sides
    result: Onset 7:17/8:1 (parent seam, graded C): no closing-family pair at 7:17; SEAL heads 8:1. Close 8:1/8:2: the silence clause ends the verse; VISION_PAIRS holds 8:2 (kai_eidon), 8:2 is in cal_no_onset verses_web, and new participants enter. Both faces carry a stated warrant, as section 6 requires of a one-verse row; 8:1 is one of its five named candidates.
  - (2)
    step: 2 devices
    result: Signals verified: SEAL 8:1 (RP hote form; SBLGNT's form disclosed), VISION 8:2. Marks: RP pilcrows in pmarks fall at 7:13 and next at 8:3. The rationale turns that into an RP paragraph 'that starts at 7:13 [and] runs on through 8:2', which crosses the chapter-first verse 8:1, where rule 9 allows no conclusion and where the row has just said it draws none (finding L1F-W4-007).
  - (3)
    step: 3 hymns, speech extent and speakers
    result: No speech in 8:1; not engaged.
  - (4)
    step: 4 series, transitions and proclamations
    result: C4 met: 8:1 in SEAL_PAIRS; register cited; the ordinal is quoted from 8:1; device_notes says the row says nothing of what the series holds between members; the SRA rejects 8:1-8:2 and 8:1-8:5 as containment by grouping, consistent with section 1 item 1.
  - (5)
    step: 5 parents, typing and confidence
    result: Inside the transition parent P15 at its first verse; septet_member; a one-verse row with warrants on both faces; medium_low on a C-graded onset with the recorded rival named (C12 met; the target expects medium_low or low in P15); three facings of 8:1 are recorded for end review.
  - (6)
    step: 6 narrated order, reception and allusions
    result: s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'; the time words of 8:1 are quoted from RP and the WEB and not paraphrased.
  - (7)
    step: 7 quotations and tiers
    result: s4_verify.py: 12 Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; 1 WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is 14 Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes. No sentence of the prose fields lacks a tier word (s4_verify.py).

## STEP NOTES of L2 on this row
row_id: W4-010
checks:
  - (1)
    step: 1 Splices
    result: s5_build.py finds 12 Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports 14 by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): 10 bound to an rp token, 2 to an sbl token, 0 unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses 8:1 to 8:1 and their neighbours); failures: 0.
  - (2)
    step: 2 Witness differences
    result: Sign verses in 8:1-8:1 per pmarks_Rev.json sbl_variant_sites: 8:1; the row's device_notes name 8:1. RP-bound quotations: 10; of those at RP/SBLGNT difference verses, 2 fall on a sign or are not contiguous in SBLGNT (8:1 not_contiguous), and for each the row quotes SBLGNT at the same verse (all disclosed). No rival is rejected on a word SBLGNT lacks.
  - (3)
    step: 3 Numbering and the standing clause
    result: span Rev.8.1-Rev.8.1 on the WEB face; 5 distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: 0; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 7:17/8:1: rp Rev.8.1 opens Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην, word for word the order of 6:5, 6:7 and 6:12, with the subject unwritten; SBLGNT has another temporal word with a sign, Καὶ ⸀ὅταν ἤνοιξεν. Formula bears a seam, the unwritten subject looks back to the series. Close 8:1/8:2: rp Rev.8.2 opens Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους, identical in SBLGNT, the bare vision verb the inventory's usage notes call weak alone: neutral to weak, as the row says.
  - (5)
    step: 5 Marks in both directions
    result: RP verse-start pilcrows from 8:1 through the verse after the row (8:2), per pmarks_Rev.json: none; each is named beside the word pilcrow in the row's prose: yes. Mid-verse pilcrows in span: none. Sentence-level test of every pilcrow claim and denial against the file: claim_no_mark at 8:2. The one hit (8:2 in a positive pilcrow sentence) is the paragraph sentence of finding L2-W4-009: no pilcrow stands at 8:2 and the row itself says so elsewhere.
  - (6)
    step: 6 The versional face
    result: No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence. The WEB quotation of 8:1 stands beside the RP clause as the text's own time words (section 8 rule 4).
  - (7)
    step: 7 Tiers on Greek claims
    result: The mark sentence on the paragraph of 7:13 carries EXTRACTED for what pmarks_Rev.json does not record (finding L2-W4-009, DEFECT). Other Greek claims at 8:1 fit their tiers.
  - (8)
    step: 8 Layer re-check
    result: 3 claims of grammar, lemma or meaning at 8:1-8:1 re-checked against W4_word_study.v1.jsonl: HOLDS 3, CONFLICTS 0, UNAVAILABLE 0 (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: none.
layer_recheck:
  - (1)
    claim:
      field: device_notes
      text: carries the seventh seal here, the text's ἑβδόμην (rp:Rev.8.1)
    tokens:
      - rp:Rev.8.1:6
      - sbl:Rev.8.1:6
    layer_rows:
      - (1)
        row: rp:Rev.8.1:6
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.1:6
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G1442
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: The seal's content is one clause, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (rp:Rev.8.1), in the WEB “there was silence in heaven for about half an hour” (web:Rev.8.1), the text's own time words
    tokens:
      - rp:Rev.8.1:8
      - sbl:Rev.8.1:8
      - rp:Rev.8.1:13
      - sbl:Rev.8.1:13
    layer_rows:
      - (1)
        row: rp:Rev.8.1:8
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.1:8
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.8.1:13
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.8.1:13
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G4602
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G2256
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: strongest_rejected_alternative
      text: so that the trumpets given at 8:2, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2)
    tokens:
      - rp:Rev.8.2:11
      - sbl:Rev.8.2:11
      - rp:Rev.8.2:14
      - sbl:Rev.8.2:14
    layer_rows:
      - (1)
        row: rp:Rev.8.2:11
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.2:11
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.8.2:14
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.8.2:14
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G4536
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W4-010
checks:
  - (1)
    step: 1 splices
    result: 12 quoted Greek strings (14 runs by rev_lib GREEK_RUN, the row claims 14), each an exact substring of the verse it cites: rp:Rev.7.17, rp:Rev.8.1, rp:Rev.8.2, sbl:Rev.8.1; misses: 0 (s06_an.py)
  - (2)
    step: 2 witness differences (§8 rule 10; C6)
    result: sign verses in the span, with the number of signs: 8:1 (1); the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at 8:1, and SBLGNT's wording is disclosed at each (s06_an.py)
  - (3)
    step: 3 numbering and the standing clause
    result: span Rev.8.1-Rev.8.1 is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise
  - (4)
    step: 4 the seam in Greek, from both sides
    result: 7:17/8:1. Near: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17) (neutral). Far: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1), in SBLGNT Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (sbl:Rev.8.1) with another time word: bears the onset. 8:1/8:2. Near: one main clause, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (rp:Rev.8.1) (neutral). Far: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), alike in both witnesses: the first-person verb of seeing and a new object bear the close, weakly; the seven angels come with the article and a relative clause, as known figures, and nothing in 8:2 repeats a word of the seal.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP pilcrow on the first verse 8:1: no (a chapter's first verse, so nothing follows); interior starts: none; mid-verse: none; on the verse after the span, 8:2: no. The row reports no pilcrow at 8:1 or 8:2 and the next one at 8:3, all true of the file. It then counts the run from 7:13 against both its seams, which §8 rule 9 bars at 8:1 (finding 024), and it calls a rival the RP layout on the same ground (finding 026).
  - (6)
    step: 6 the versional face
    result: No departure entry at 8:1 or 8:2. The WEB clause is quoted beside the Greek and carries no argument; its time words render the RP phrase.
  - (7)
    step: 7 tiers on Greek claims
    result: The extent of the seal is stated at EXTRACTED where the file gives the words of the verse (findings 023 and 025).
  - (8)
    step: 8 layer re-check (F-03)
    result: 4 grammar, lemma or meaning claims re-checked against the extract: HOLDS 4, CONFLICTS 0, UNAVAILABLE 0. The silence (G4602) and the half hour (G2256) hold; SBLGNT's time word at sbl:Rev.8.1:1 has another lemma in MorphGNT (REPORTED) than RP's word in TBESG (G3752 by an INFERRED link, beside G3753) and is disclosed.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: 8:1 heads with the SEAL formula and its ordinal
    tokens:
      - rp:Rev.8.1:1
      - rp:Rev.8.1:2
      - rp:Rev.8.1:6
      - sbl:Rev.8.1:1
    layer_rows:
      - (1)
        row: rp:Rev.8.1:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.1:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.8.1:6
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: sbl:Rev.8.1:1
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (5)
        row: G1442
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: in the WEB “there was silence in heaven for about half an hour”
    tokens:
      - rp:Rev.8.1:8
      - rp:Rev.8.1:13
    layer_rows:
      - (1)
        row: rp:Rev.8.1:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.1:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G4602
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (4)
        row: G2256
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: and seven angels enter as new participants
    tokens:
      - rp:Rev.8.2:1
      - rp:Rev.8.2:4
    layer_rows:
      - (1)
        row: rp:Rev.8.2:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.2:4
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G0032
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: strongest_rejected_alternative
      text: the trumpets given at 8:2, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2)
    tokens:
      - rp:Rev.8.2:11
      - rp:Rev.8.2:14
    layer_rows:
      - (1)
        row: rp:Rev.8.2:11
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.2:14
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G4536
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
