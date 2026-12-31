# W4-011, 8:2-8:5: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 1
id: L1-W4-002
row_id: W4-011
field: strongest_rejected_alternative
kind: CONCERN
tier: row
evidence:
  - same scope over-reading as L1-W4-001: §1 item 1 (line 11) and §8 rule 12 (line 287) bound what stands between members, and §7 line 253 records 8:1-8:2 then 8:3-8:5 as an open rival
  - the second ground, that the rival 'would part 8:2 from the 8:6 that resumes it', holds equally of this row: its span Rev.8.2-Rev.8.5 also ends before 8:6, which opens P16 (strategy_plan_Rev.json parents), so it does not discriminate
  - discriminating facts: 8:2 is in the cal_no_onset list of strategy_plan_Rev.json and 8:3 is not; 8:3 holds only KAI_EDOTHE in rev_device_inventory.json (texture, row-internal per book_strategy_Rev.md line 51), and opens Καὶ ἄλλος ἄγγελος ἦλθεν (rp:Rev.8.3)
exact_correction:
  field: strongest_rejected_alternative
  old: I reject this rival because it would put the giving of the trumpets in the seventh seal's row, a containment claim made by grouping, and would part 8:2 from the 8:6 that resumes it (INFERRED).
  new: I reject this rival because 8:2 heads with VISION, Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), with seven new participants and a place in the cal_no_onset list of strategy_plan_Rev.json, while 8:3 heads with no onset family of rev_device_inventory.json and its RP pilcrow informs without deciding (EXTRACTED).


## FINDINGS of L1F on this row: 0

## FINDINGS of L2 on this row: 1
id: L2-W4-010
row_id: W4-011
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - Rev_rp.txt Rev.8.5 reads εἴληφεν ὁ ἄγγελος τὸν λιβανωτόν, then καὶ ἐγέμισεν αὐτὸν ἐκ τοῦ πυρὸς τοῦ θυσιαστηρίου, then καὶ ἔβαλεν εἰς τὴν γῆν (the same words in Rev_sbl.txt).
  - Layer: rp:Rev.8.5:15 V-2AAI-3S; accusative tokens of rp Rev.8.5 after it: ['rp:Rev.8.5:17 T-ASF', 'rp:Rev.8.5:18 N-ASF'] (s5_build.py), that is, only the words of the phrase 'to the earth'. No object is written for the verb; rp:Rev.8.5:5 (N-ASM, TBESG gloss 'censer') is the object of the first verb of the verse.
  - The row says in its own voice 'the angel casts the censer down, καὶ ἔβαλεν εἰς τὴν γῆν (rp:Rev.8.5)', which supplies an object the Greek leaves unwritten (the censer, or the fire that filled it). No seam rests on it.
exact_correction:
  field: boundary_rationale
  old: the angel casts the censer down, 
  new: the angel throws to the earth, 


## FINDINGS of L2O on this row: 2
id: L2O-W4-027
row_id: W4-011
field: boundary_rationale
kind: DEFECT
tier: tier
evidence:
  - one tier word, MEASURED, covers a search result and the conclusion drawn from it: gen_w4_rows.py can find that a phrase recurs, not that "the altar scene keeps the setting that 8:2 names" (§8 rule 3; OW-18)
  - Rev_rp.txt Rev.8.2: ἐνώπιον τοῦ θεοῦ / Rev_rp.txt Rev.8.4: ἐνώπιον τοῦ θεοῦ -- the phrase does recur and ends 8:4 (measured by s06_an.py)
  - Rev_rp.txt Rev.8.3: ἐνώπιον τοῦ θρόνου -- the setting phrase of 8:3 itself is another one, before the throne, which shows that the conclusion is a reading
exact_correction:
  field: boundary_rationale
  old: which gen_w4_rows.py finds on the RP skeleton, so the altar scene keeps the setting that 8:2 names (MEASURED).
  new: which gen_w4_rows.py finds on the RP skeleton (MEASURED). I read the altar scene as keeping the setting that 8:2 names (INFERRED).

id: L2O-W4-028
row_id: W4-011
field: device_notes
kind: CONCERN
tier: tier
evidence:
  - the row says the reading behind the sign at 8:3 is UNAVAILABLE; both forms are in the pinned witnesses
  - Rev_sbl.txt Rev.8.3: ἵνα ⸀δώσει / Rev_rp.txt Rev.8.3: ἵνα δώσῃ
  - strategy §8 rule 10 calls the content of a sign UNAVAILABLE only where the sign stands without a difference; TOOLKIT.md (fabrication classes) says what no staged file gives is WHICH manuscripts stand behind a sign. s08_more.py: of the 41 sign sites in 6:1-8:5, 39 meet an RP/SBLGNT token difference; the two without one are in 7:4 and 7:16
exact_correction:
  field: device_notes
  old: The reading behind that sign is UNAVAILABLE
  new: The manuscript support behind that sign is UNAVAILABLE


## STEP NOTES of L1 on this row
row_id: W4-011
checks:
  - (1)
    step: 1 seam from both sides
    result: seam both sides: onset 8:1/8:2 (the silence clause; VISION at 8:2, called weak alone, with new participants); close 8:5/8:6, the C-graded P15/P16 seam: near side THEOPHANY_CATALOGUE ends 8:5, far side 8:6 resumes 8:2 with no family and an RP pilcrow. W5-001 (context only) reads the same two verses the same way from the far side
  - (2)
    step: 2 devices
    result: devices: VISION 8:2, KAI_EDOTHE 8:3, THEOPHANY_CATALOGUE 8:5 as named; the catalogue's role is the §2 'closing-side texture at 8:5' (line 66); the writer's claims on the repeated phrase of 8:2/8:4 and the angel and trumpet words of 8:2/8:6 re-measured true
  - (3)
    step: 3 hymns, speech extent and speakers
    result: hymns/speakers: no speech in 8:2-8:5; outside the speaker spans
  - (4)
    step: 4 series, transitions and proclamations
    result: series: no numbered member; the row says nothing of what the series contains
  - (5)
    step: 5 parents, typing and confidence
    result: parents/typing/confidence: P15, ending at 8:5 without straddling 8:5/8:6; vision_report; low on a C-graded seam with the 8:2-8:6 rival named; the reasons given against the 8:3-8:5 rival do not discriminate (finding L1-W4-002)
  - (6)
    step: 6 narrated order, reception and allusions
    result: order/reception/allusions: 'again' describes a repeated phrase, not event order; no reception or book name
  - (7)
    step: 7 quotations and tiers
    result: quotations/tiers: Greek units byte-exact; 1 WEB quote found; interior pilcrow at 8:3 and the pilcrow at 8:6 disclosed; tiers carried

## STEP NOTES of L1F on this row
row_id: W4-011
checks:
  - (1)
    step: 1 the seam from both sides
    result: Onset 8:1/8:2: the clause of 8:1 ends its verse with no closing-family pair; VISION heads 8:2 with new participants; no RP pilcrow at 8:2; the row calls the bare formula weak, citing the inventory's usage notes (verified in how_these_are_used). Close 8:5/8:6 (parent seam, graded C): THEOPHANY_CATALOGUE_PAIRS holds 8:5, which section 2 lists as closing-side texture; no inventory formula hits 8:6; RP pilcrow at 8:6; 8:6 repeats the angel and trumpet words of 8:2 (s4_verify.py). Both sides reported and the section 5 rival (8:2-8:6 continuous) named; the seam-context row W5-001 reports the same two faces from the other side.
  - (2)
    step: 2 devices
    result: Signals verified: VISION 8:2, KAI_EDOTHE 8:3 (KAI_EDOTHE_PAIRS do not hold 8:2 and the row does not claim it there), THEOPHANY_CATALOGUE 8:5, RP pilcrows at 8:3 (interior, disclosed) and 8:6. The setting phrase the row cites stands in 8:2 and ends 8:4 (s4_verify.py).
  - (3)
    step: 3 hymns, speech extent and speakers
    result: No speech in 8:2-8:5; not engaged.
  - (4)
    step: 4 series, transitions and proclamations
    result: Not typed septet_member: TRUMPET pairs begin at 8:7, outside this part; the row speaks of the trumpets given at 8:2 and claims no trumpet member; it rejects joining 8:2 to 8:1 as a containment claim.
  - (5)
    step: 5 parents, typing and confidence
    result: Inside P15 to its last verse 8:5; vision_report; low on a C-graded close with the recorded rival named (C12 met; the target expects medium_low or low in P15).
  - (6)
    step: 6 narrated order, reception and allusions
    result: s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'; 'resumes' describes 8:6 taking up the words of 8:2 in narrated order and claims no order of events.
  - (7)
    step: 7 quotations and tiers
    result: s4_verify.py: 15 Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; 1 WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is 15 Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes. No sentence of the prose fields lacks a tier word (s4_verify.py).

## STEP NOTES of L2 on this row
row_id: W4-011
checks:
  - (1)
    step: 1 Splices
    result: s5_build.py finds 15 Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports 15 by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): 15 bound to an rp token, 0 to an sbl token, 0 unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses 8:2 to 8:5 and their neighbours); failures: 0.
  - (2)
    step: 2 Witness differences
    result: Sign verses in 8:2-8:5 per pmarks_Rev.json sbl_variant_sites: 8:3; the row's device_notes name 8:3. RP-bound quotations: 15; of those at RP/SBLGNT difference verses, 0 fall on a sign or are not contiguous in SBLGNT (none), and for each the row quotes SBLGNT at the same verse (all disclosed). No rival is rejected on a word SBLGNT lacks.
  - (3)
    step: 3 Numbering and the standing clause
    result: span Rev.8.2-Rev.8.5 on the WEB face; 7 distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: 0; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 8:1/8:2: the bare vision formula of rp Rev.8.2, weak alone; the object carries the article at its first mention in this part. Close 8:5/8:6: rp Rev.8.5 ends on the catalogue βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός with a full stop; rp Rev.8.6 opens Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας, where the trumpets now carry the article that ἑπτὰ σάλπιγγες lacked at 8:2 (article tokens of rp Rev.8.2 in the extract: ['rp:Rev.8.2:2 τοὺς T-APM', 'rp:Rev.8.2:7 τοῦ T-GSM']; 8:6 lies outside this part's extract, so the article there is read from the bytes, INFERRED). The resumption tells against a strong seam at 8:5/8:6 and the catalogue tells for a close: two-faced, as the row's low confidence and W5-001's own onset argument both say. The W5 row read as context puts the same two facts on the other face and holds the rival 8:2-8:6 open: the two rows agree across the part edge.
  - (5)
    step: 5 Marks in both directions
    result: RP verse-start pilcrows from 8:2 through the verse after the row (8:6), per pmarks_Rev.json: 8:3, 8:6; each is named beside the word pilcrow in the row's prose: yes. Mid-verse pilcrows in span: none. Sentence-level test of every pilcrow claim and denial against the file: claim_no_mark at 8:5; claim_no_mark at 8:2; claim_no_mark at 8:1. The three hits are the verse numbers of the rival's span in a sentence that names the pilcrow at 8:3; the row claims no pilcrow at 8:1, 8:2 or 8:5 and denies one at each elsewhere.
  - (6)
    step: 6 The versional face
    result: No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence. The WEB quotation of 8:5 ends on 'followed', a WEB word for RP's plain verb καὶ ἐγένοντο; the row argues the close from the RP catalogue and not from that word. 8:7, a departure verse, lies in W5.
  - (7)
    step: 7 Tiers on Greek claims
    result: The MEASURED repeats (the setting phrase in 8:2 and 8:4; the angel and trumpet words in 8:2 and 8:6) were re-measured and hold. The object supplied to the verb of 8:5 is the row's own (finding L2-W4-010).
  - (8)
    step: 8 Layer re-check
    result: 4 claims of grammar, lemma or meaning at 8:2-8:5 re-checked against W4_word_study.v1.jsonl: HOLDS 2, CONFLICTS 0, UNAVAILABLE 2 (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: L2-W4-010.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: Inside the row another angel comes, Καὶ ἄλλος ἄγγελος ἦλθεν (rp:Rev.8.3)
    tokens:
      - rp:Rev.8.3:3
      - sbl:Rev.8.3:3
    layer_rows:
      - (1)
        row: rp:Rev.8.3:3
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.3:3
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G2064
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: and stands at the altar, καὶ ἐστάθη ἐπὶ τοῦ θυσιαστηρίου (rp:Rev.8.3)
    tokens:
      - rp:Rev.8.3:5
      - sbl:Rev.8.3:5
      - rp:Rev.8.3:8
      - sbl:Rev.8.3:8
    layer_rows:
      - (1)
        row: rp:Rev.8.3:5
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.3:5
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.8.3:8
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.8.3:8
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G2379
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G2476
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: the angel casts the censer down, καὶ ἔβαλεν εἰς τὴν γῆν (rp:Rev.8.5)
    tokens:
      - rp:Rev.8.5:15
      - sbl:Rev.8.5:15
      - rp:Rev.8.5:5
      - sbl:Rev.8.5:5
    layer_rows:
      - (1)
        row: rp:Rev.8.5:15
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.8.5:15
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.8.5:5
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.8.5:5
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G3031
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G0906
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: UNAVAILABLE
    finding_id: L2-W4-010
  - (4)
    claim:
      field: boundary_rationale
      text: 8:6 resumes the seven angels and their trumpets, Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας (rp:Rev.8.6)
    tokens: []
    layer_rows: []
    verdict: UNAVAILABLE
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W4-011
checks:
  - (1)
    step: 1 splices
    result: 15 quoted Greek strings (15 runs by rev_lib GREEK_RUN, the row claims 15), each an exact substring of the verse it cites: rp:Rev.8.1, rp:Rev.8.2, rp:Rev.8.3, rp:Rev.8.4, rp:Rev.8.5, rp:Rev.8.6; misses: 0 (s06_an.py)
  - (2)
    step: 2 witness differences (§8 rule 10; C6)
    result: sign verses in the span, with the number of signs: 8:3 (1); the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at no verse of the row (s06_an.py). At 8:3 the RP words the row quotes do not meet the sign.
  - (3)
    step: 3 numbering and the standing clause
    result: span Rev.8.2-Rev.8.5 is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise
  - (4)
    step: 4 the seam in Greek, from both sides
    result: 8:1/8:2. Near: the main clause of 8:1 (neutral). Far: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2): bears the onset weakly, as the row says. 8:5/8:6, tested from both sides with W5-001. Near: 8:5 ends καὶ ἐγένοντο βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός (rp:Rev.8.5), a plural verb with its own new subjects after the angel's three acts: closing texture. Far: Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας (rp:Rev.8.6), a new subject and verb, with the articles and the words of 8:2 taken up again: the subject change bears the seam, the resumption tells against it. The Greek is divided, which fits the grade C and the row's low confidence.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP pilcrow on the first verse 8:2: no; interior starts: 8:3; mid-verse: none; on the verse after the span, 8:6: yes. The row reports the interior pilcrow at 8:3, the one at 8:6 and the absence at 8:2, 8:4 and 8:5.
  - (6)
    step: 6 the versional face
    result: No departure entry at 8:2-8:5 (8:7 is the next). The Greek of 8:5 leaves the object of the casting unexpressed, καὶ ἔβαλεν εἰς τὴν (rp:Rev.8.5); the censer is supplied by the WEB (threw it) and by the row. The seam does not turn on it, so it is recorded here and not as a finding.
  - (7)
    step: 7 tiers on Greek claims
    result: One MEASURED covers a search result and an inference from it (finding 027). The sign sentence on 8:3 gives UNAVAILABLE to a reading the witnesses print (finding 028).
  - (8)
    step: 8 layer re-check (F-03)
    result: 6 grammar, lemma or meaning claims re-checked against the extract: HOLDS 4, CONFLICTS 0, UNAVAILABLE 2. The censer holds at rp:Rev.8.3:10 (Abbott-Smith, sense 2, names Re 8:3, 5). The words of 8:6 lie outside the extract; s06_an.py finds the angel and trumpet stems of 8:2 again there. The layer says nothing on the object of rp:Rev.8.5:15.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: they receive καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2)
    tokens:
      - rp:Rev.8.2:11
      - rp:Rev.8.2:12
      - rp:Rev.8.2:14
    layer_rows:
      - (1)
        row: rp:Rev.8.2:11
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.2:12
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.8.2:14
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: G4536
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (2)
    claim:
      field: boundary_rationale
      text: another angel comes, Καὶ ἄλλος ἄγγελος ἦλθεν (rp:Rev.8.3)
    tokens:
      - rp:Rev.8.3:1
      - rp:Rev.8.3:3
    layer_rows:
      - (1)
        row: rp:Rev.8.3:1
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.3:3
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G0243
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (3)
    claim:
      field: boundary_rationale
      text: and stands at the altar, καὶ ἐστάθη ἐπὶ τοῦ θυσιαστηρίου (rp:Rev.8.3)
    tokens:
      - rp:Rev.8.3:5
      - rp:Rev.8.3:8
    layer_rows:
      - (1)
        row: rp:Rev.8.3:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.3:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: G2379
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: boundary_rationale
      text: the angel casts the censer down, καὶ ἔβαλεν εἰς τὴν γῆν (rp:Rev.8.5)
    tokens:
      - rp:Rev.8.5:5
      - rp:Rev.8.5:8
      - rp:Rev.8.5:15
    layer_rows:
      - (1)
        row: rp:Rev.8.5:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.5:8
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.8.5:15
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: G3031
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (5)
        row: G3031
        field: lexicon.abbott_smith
        tier: REPORTED
        src: C:abbott-smith
      - (6)
        row: G0906
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: UNAVAILABLE
    finding_id: null
  - (5)
    claim:
      field: boundary_rationale
      text: gen_w4_rows.py finds the angel and trumpet words of 8:2 again in 8:6 (MEASURED)
    tokens:
      - rp:Rev.8.2:4
      - rp:Rev.8.2:14
    layer_rows:
      - (1)
        row: rp:Rev.8.2:4
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.8.2:14
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: UNAVAILABLE
    finding_id: null
  - (6)
    claim:
      field: literature_type_guess
      text: the altar angel and the censer
    tokens:
      - rp:Rev.8.3:10
    layer_rows:
      - (1)
        row: rp:Rev.8.3:10
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: G3031
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (3)
        row: G3031
        field: lexicon.abbott_smith
        tier: REPORTED
        src: C:abbott-smith
    verdict: HOLDS
    finding_id: null
