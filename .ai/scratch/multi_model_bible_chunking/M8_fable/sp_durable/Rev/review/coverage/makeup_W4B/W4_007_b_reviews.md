# W4-007, 7:1-7:8: WHAT THE FOUR REVIEWERS SAID

## FINDINGS of L1 on this row: 0

## FINDINGS of L1F on this row: 1
id: L1F-W4-005
row_id: W4-007
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
evidence:
  - book_strategy_Rev.md section 6, over-split risks: 'the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units'. The file speaks of the eight mid-verse pilcrows.
  - pmarks_Rev.json (s3_facts.py): rp_paragraph_starts holds Rev.7.5, Rev.7.6, Rev.7.7 and Rev.7.8 as verse-start pilcrows, apart from rp_paragraph_midverse_offsets Rev.7.5 [48, 83], Rev.7.6 [33, 71], Rev.7.7 [35, 68], Rev.7.8 [37, 71]. The rival the SRA answers stands on the verse-start pilcrow of 7:5, which section 6 does not mention.
  - The SRA says section 6 'reads the pilcrows of the tribe list as list items (EXTRACTED)': wider than the file. Extending the file's reading to the verse-start mark of 7:5 is the row's own step (INFERRED); device_notes already tiers its own reading of these pilcrows INFERRED.
exact_correction:
  field: strongest_rejected_alternative
  old: A second rival puts a boundary at the RP pilcrow of 7:5, but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED).
  new: A second rival puts a boundary at 7:5, where pmarks_Rev.json records a verse-start RP pilcrow (EXTRACTED). book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of 7:5-7:8 as list items and not units (EXTRACTED). I read the verse-start RP pilcrow of 7:5 the same way, as the mark of the first list item (INFERRED).


## FINDINGS of L2 on this row: 3
id: L2-W4-005
row_id: W4-007
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - Rev_rp.txt Rev.7.3 reads Μὴ ἀδικήσητε τὴν γῆν and later ἄχρι οὗ σφραγίσωμεν τοὺς δούλους.
  - Layer: rp:Rev.7.3:13 V-AAS-1P (Verb Aorist Active Subjunctive 1st Plural; tier REPORTED) and its twin sbl:Rev.7.3:12 V- 1AAS-P--; the verb that stands with the negative at the head of the speech is rp:Rev.7.3:2 V-AAS-2P (Verb Aorist Active Subjunctive 2nd Plural).
  - The row calls the quoted first-person plural subjunctive clause 'The command': 'The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)'. In the bytes the order given to the four angels is the prohibition; the sealing clause states until when. The stem link from 7:3 to 7:4 that the sentence goes on to measure stands either way (s5_build.py: the stem is in both verses).
exact_correction:
  field: boundary_rationale
  old: The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)
  new: The sealing awaited in σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)

id: L2-W4-006
row_id: W4-007
field: strongest_rejected_alternative
kind: CONCERN
tier: wording
evidence:
  - strongest_rejected_alternative: '7:4 counts the sealed whom 7:3 orders to be sealed'. Rev_rp.txt Rev.7.3 orders the angels not to harm, Μὴ ἀδικήσητε, and names the sealing in a first-person plural clause, ἄχρι οὗ σφραγίσωμεν; SBLGNT prints ⸀ἄχρι σφραγίσωμεν.
  - Layer: rp:Rev.7.3:13 V-AAS-1P (Verb Aorist Active Subjunctive 1st Plural; tier REPORTED) and its twin sbl:Rev.7.3:12 V- 1AAS-P--; the verb that stands with the negative at the head of the speech is rp:Rev.7.3:2 V-AAS-2P (Verb Aorist Active Subjunctive 2nd Plural).
exact_correction:
  field: strongest_rejected_alternative
  old: whom 7:3 orders to be sealed
  new: whose sealing 7:3 awaits

id: L2-W4-007
row_id: W4-007
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
evidence:
  - book_strategy_Rev.md line 231 (Over-split risks): 'the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units'. The sentence speaks of the eight mid-verse pilcrows.
  - The rival the row rejects with it is 'a boundary at the RP pilcrow of 7:5', which as a row boundary is the verse-start pilcrow (pmarks_Rev.json rp_paragraph_starts holds Rev.7.5; rp_paragraph_midverse_offsets Rev.7.5 = [48, 83]). The strategy's sentence is EXTRACTED for the mid-verse marks only; applying it to the verse-start mark is the row's own reading.
  - Rev_rp.txt Rev.7.5 opens Ἐκ φυλῆς Ἰούδα, the first of the twelve items, so the reading is a fair one; the tier word is what overreaches.
exact_correction:
  field: strongest_rejected_alternative
  old: but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED)
  new: but book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). The verse-start pilcrow of 7:5 stands on the first item of that list, and I read it the same way (INFERRED)


## FINDINGS of L2O on this row: 5
id: L2O-W4-013
row_id: W4-007
field: boundary_rationale
kind: CONCERN
tier: wording
evidence:
  - Rev_rp.txt Rev.6.16: καὶ λέγουσιν -- plural verb of speech with no subject of its own; its subject is the whole list of 6:15
  - Rev_rp.txt Rev.6.15: καὶ πᾶς δοῦλος καὶ ἐλεύθερος, ἔκρυψαν ἑαυτοὺς -- the list ends on every slave and free, not on the kings
  - the same shorthand stands in boundary_evidence_refs entry 2 of this row
exact_correction:
  field: boundary_rationale
  old: the kings' speech ends on its question,
  new: the speech of those named in 6:15 ends on its question,

id: L2O-W4-014
row_id: W4-007
field: boundary_rationale
kind: DEFECT
tier: row
evidence:
  - Rev_rp.txt Rev.7.3: λέγων, Μὴ ἀδικήσητε τὴν γῆν -- the command: rp:Rev.7.3:2 is V-AAS-2P (REPORTED, A:REV.csv), a prohibition addressed to the four angels
  - Rev_rp.txt Rev.7.3: ἄχρι οὗ σφραγίσωμεν τοὺς δούλους -- the words the row calls the command: rp:Rev.7.3:13 is V-AAS-1P, aorist subjunctive, FIRST person plural (REPORTED, A:REV.csv; twin sbl:Rev.7.3:12 1AAS-P--, REPORTED, B:87-Re-morphgnt.txt), inside the "until" clause (lemma row G0891, gloss "until", REPORTED, C:TBESG)
  - so 7:3 orders that harm wait; it does not order the sealing, and the sealers are "we", the speaker's own party. The row's entry 7 of boundary_evidence_refs has it right ("the command to wait for the sealing"). The tie 7:3 to 7:4 stands on the shared lemma G4972 and not on a command obeyed
  - SBLGNT has the same verb form in the same clause: ⸀ἄχρι σφραγίσωμεν τοὺς δούλους (Rev_sbl.txt Rev.7.3)
exact_correction:
  field: boundary_rationale
  old: The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3) is answered by the number heard at 7:4,
  new: The command of 7:3 holds until a sealing, σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3), and the number heard at 7:4 counts the sealed,

id: L2O-W4-015
row_id: W4-007
field: boundary_rationale
kind: CONCERN
tier: tier
evidence:
  - "the same participle ... as gen_w4_rows.py confirms on the skeleton (MEASURED)": a skeleton comparison measures that the two words are the same, not that they are participles; participle is a grammatical label, INFERRED under §8 rule 3 (the layer gives it at REPORTED: rp:Rev.7.5:5 and rp:Rev.7.8:15, V-RPP-NPF, A:REV.csv)
  - the same label stands at EXTRACTED in boundary_evidence_refs entry 3 of this row and entry 2 of W4-008 ("framing participle, in Rev_rp.txt (EXTRACTED)")
  - Rev_rp.txt Rev.7.5: ἐσφραγισμέναι / Rev_rp.txt Rev.7.8: ἐσφραγισμέναι -- the same word at both ends, measured by s06_an.py
exact_correction:
  field: boundary_rationale
  old: The tribe list opens and closes on the same participle,
  new: The tribe list opens and closes on the same word,

id: L2O-W4-016
row_id: W4-007
field: strongest_rejected_alternative
kind: DEFECT
tier: row
evidence:
  - "7:4 counts the sealed whom 7:3 orders to be sealed": 7:3 orders no sealing
  - Rev_rp.txt Rev.7.3: Μὴ ἀδικήσητε τὴν γῆν -- what 7:3 orders, 2nd person plural (rp:Rev.7.3:2, V-AAS-2P, REPORTED, A:REV.csv)
  - Rev_rp.txt Rev.7.3: ἄχρι οὗ σφραγίσωμεν τοὺς δούλους -- the sealing, 1st person plural, in the "until" clause (rp:Rev.7.3:13, V-AAS-1P, REPORTED, A:REV.csv)
  - the rejection of the rival at 7:3/7:4 does not need the order: the shared lemma G4972 in 7:3 and 7:4 carries it
exact_correction:
  field: strongest_rejected_alternative
  old: whom 7:3 orders to be sealed
  new: whose sealing 7:3 names

id: L2O-W4-017
row_id: W4-007
field: strongest_rejected_alternative
kind: CONCERN
tier: tier
evidence:
  - the row sets aside a boundary at "the RP pilcrow of 7:5" on what book_strategy_Rev.md section 6 says of "the pilcrows of the tribe list", tagged EXTRACTED; that section speaks of one mark type only: "the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units"
  - the pilcrow a boundary at 7:4/7:5 would rest on is a verse-start one: pmarks_Rev.json rp_paragraph_starts holds Rev.7.5; the mid-verse ones of 7:5 stand at offsets 48 and 83 (rp_paragraph_midverse_offsets)
  - the reading may well hold for the verse-start pilcrow too, but it is then the writer's reading and not an extract
exact_correction:
  field: strongest_rejected_alternative
  old: section 6 reads the pilcrows of the tribe list as list items (EXTRACTED).
  new: section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). I read the verse-start RP pilcrow at 7:5 in the same way, since the list spells out the number of 7:4 (INFERRED).


## STEP NOTES of L1 on this row
row_id: W4-007
checks:
  - (1)
    step: 1 seam from both sides
    result: seam both sides: onset 6:17/7:1 as in W4-006 from the near side (question, no closing family) and VISION_META_TAUTA with four new participants at 7:1; close 7:8/7:9, the tribe list ends at 7:8 and 7:9 heads with VISION_META_TAUTA and KAI_IDOU, a new participant and an RP verse-start pilcrow. Both sides argued
  - (2)
    step: 2 devices
    result: devices: VISION_META_TAUTA 7:1, VISION 7:2, AUDITION 7:4 as named; 7:2 kept row-internal under limit (a) of the §2 device-onset decision (book_strategy_Rev.md line 93), 7:4 under the §2 AUDITION role; the writer's MEASURED stem and tribe-item claims re-measured true by s3_collate.py (three items per verse; each mid-verse offset at the head of the second or third item once pilcrow characters are counted)
  - (3)
    step: 3 hymns, speech extent and speakers
    result: hymns/speakers: the command of 7:2-7:3 is introduced by speech forms; no hymn; outside the speaker spans
  - (4)
    step: 4 series, transitions and proclamations
    result: series: no numbered member in 7:1-7:8; the row makes no claim about what lies between the sixth and seventh seals
  - (5)
    step: 5 parents, typing and confidence
    result: parents/typing/confidence: inside P14; vision_report in the §6 list; medium on a B-graded parent seam with three rivals named; the 7:5-7:8 pilcrows read as list items as §6 states
  - (6)
    step: 6 narrated order, reception and allusions
    result: order/reception/allusions: no event-order term in own voice; the tribes are named only in quoted Greek; no reception or book name
  - (7)
    step: 7 quotations and tiers
    result: quotations/tiers: Greek units byte-exact; 1 WEB quote found; all 4 verse-start and 8 mid-verse RP pilcrows disclosed with offsets; tiers carried

## STEP NOTES of L1F on this row
row_id: W4-007
checks:
  - (1)
    step: 1 the seam from both sides
    result: Onset 6:17/7:1 (parent seam, graded B): the faces are as at the close of W4-006, and the row says the onset rests on the formula and new participants of 7:1. Close 7:8/7:9: 7:8 ends the tribe list on the participle that ends the first item of 7:5 (s4_verify.py: 7:5 opens with that item, 7:8 ends with it); VISION_META_TAUTA and KAI_IDOU head 7:9 with an RP pilcrow. Both sides reported.
  - (2)
    step: 2 devices
    result: Signals verified: VISION_META_TAUTA 7:1, VISION 7:2 (row-internal under limit (a) of the device-onset rule, since 7:2 addresses the four angels of 7:1), AUDITION 7:4. Marks: verse-start RP pilcrows at 7:5 7:6 7:7 7:8 and mid-verse offsets [48,83] [33,71] [35,68] [37,71] match pmarks_Rev.json; s4_verify.py finds three list items per verse, the second and third starting at 47/81, 32/69, 34/66 and 36/69, each within 3 characters of its offset. The SRA cites section 6 for 'the pilcrows of the tribe list', but section 6 speaks of the eight mid-verse pilcrows (finding L1F-W4-005).
  - (3)
    step: 3 hymns, speech extent and speakers
    result: The command of 7:3 ends where 7:4 opens with kai_ekousa (AUDITION_PAIRS 7:4), a first-person narrative verb; no hymn; no rule-7 span.
  - (4)
    step: 4 series, transitions and proclamations
    result: Not a septet member and not typed as one; no SEAL pair falls in 7:1-7:8; the row does not place the passage inside or outside the seal series.
  - (5)
    step: 5 parents, typing and confidence
    result: Inside P14 from its first verse; vision_report is in the section 6 list; eight verses; rivals at 7:3/7:4, at 7:4/7:5 and the whole chapter are named; medium with its reason stated (the onset rests on one side).
  - (6)
    step: 6 narrated order, reception and allusions
    result: s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'; the tribes are named by the text's words only (7:5-7:8).
  - (7)
    step: 7 quotations and tiers
    result: s4_verify.py: 23 Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; 1 WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is 25 Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes. No sentence of the prose fields lacks a tier word (s4_verify.py).

## STEP NOTES of L2 on this row
row_id: W4-007
checks:
  - (1)
    step: 1 Splices
    result: s5_build.py finds 23 Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports 25 by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): 18 bound to an rp token, 5 to an sbl token, 0 unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses 7:1 to 7:8 and their neighbours); failures: 0.
  - (2)
    step: 2 Witness differences
    result: Sign verses in 7:1-7:8 per pmarks_Rev.json sbl_variant_sites: 7:1, 7:3, 7:4, 7:5, 7:8; the row's device_notes name 7:1, 7:3, 7:4, 7:5, 7:8. RP-bound quotations: 18; of those at RP/SBLGNT difference verses, 8 fall on a sign or are not contiguous in SBLGNT (7:1 not_contiguous; 7:4 not_contiguous; 7:5 not_contiguous; 7:8 not_contiguous), and for each the row quotes SBLGNT at the same verse (all disclosed). No rival is rejected on a word SBLGNT lacks.
  - (3)
    step: 3 Numbering and the standing clause
    result: span Rev.7.1-Rev.7.8 on the WEB face; 15 distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: 0; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise.
  - (4)
    step: 4 The seam in Greek, from both sides
    result: Onset 6:17/7:1: as above; the formula stands in both witnesses and RP alone prefixes the connective. Inside, rp Rev.7.4 ends on a full stop and rp Rev.7.5 opens with a capital, Ἐκ φυλῆς Ἰούδα, while SBLGNT runs 7:4 into 7:5 (edition punctuation, no evidence by itself). Close 7:8/7:9: rp Rev.7.8 ends on the participle ἐσφραγισμέναι and rp Rev.7.9 opens without a connective in both witnesses, Μετὰ ταῦτα εἶδον: asyndeton with the after-these formula bears the seam.
  - (5)
    step: 5 Marks in both directions
    result: RP verse-start pilcrows from 7:1 through the verse after the row (7:9), per pmarks_Rev.json: 7:5, 7:6, 7:7, 7:8, 7:9; each is named beside the word pilcrow in the row's prose: yes. Mid-verse pilcrows in span: {"7:5": [48, 83], "7:6": [33, 71], "7:7": [35, 68], "7:8": [37, 71]}. Sentence-level test of every pilcrow claim and denial against the file: no contradiction. The offsets the row gives for 7:5-7:8 equal the file's; s5_build.py puts each within three characters of the head of the second or third list item once the pilcrows are allowed for.
  - (6)
    step: 6 The versional face
    result: No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence. The one WEB quotation (the number at 7:4) stands beside the RP and SBLGNT wording as a gloss.
  - (7)
    step: 7 Tiers on Greek claims
    result: Two MEASURED claims (the sealing stem in 7:3 and 7:4; the mid-verse offsets at 7:5-7:8) were re-measured by s5_build.py and hold. The strategy sentence on the tribe-list pilcrows is EXTRACTED beyond its reach (finding L2-W4-007).
  - (8)
    step: 8 Layer re-check
    result: 5 claims of grammar, lemma or meaning at 7:1-7:8 re-checked against W4_word_study.v1.jsonl: HOLDS 3, CONFLICTS 2, UNAVAILABLE 0 (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: L2-W4-005, L2-W4-006.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)
    tokens:
      - rp:Rev.7.3:13
      - sbl:Rev.7.3:12
      - rp:Rev.7.3:2
      - sbl:Rev.7.3:2
    layer_rows:
      - (1)
        row: rp:Rev.7.3:13
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.3:12
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.3:2
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.3:2
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G4972
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: CONFLICTS
    finding_id: L2-W4-005
  - (2)
    claim:
      field: strongest_rejected_alternative
      text: 7:4 counts the sealed whom 7:3 orders to be sealed
    tokens:
      - rp:Rev.7.3:13
      - sbl:Rev.7.3:12
      - rp:Rev.7.3:2
      - sbl:Rev.7.3:2
    layer_rows:
      - (1)
        row: rp:Rev.7.3:13
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.3:12
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.3:2
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.3:2
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
    verdict: CONFLICTS
    finding_id: L2-W4-006
  - (3)
    claim:
      field: boundary_rationale
      text: The tribe list opens and closes on the same participle, Ἐκ φυλῆς Ἰούδα, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.5) and ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8)
    tokens:
      - rp:Rev.7.5:5
      - rp:Rev.7.8:15
      - sbl:Rev.7.5:5
      - sbl:Rev.7.8:15
    layer_rows:
      - (1)
        row: rp:Rev.7.5:5
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: rp:Rev.7.8:15
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (3)
        row: sbl:Rev.7.5:5
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (4)
        row: sbl:Rev.7.8:15
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G4972
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (4)
    claim:
      field: boundary_rationale
      text: the four angels of 7:1 continue as the ones addressed, τοῖς τέσσαρσιν ἀγγέλοις (rp:Rev.7.2)
    tokens:
      - rp:Rev.7.2:18
      - sbl:Rev.7.2:18
    layer_rows:
      - (1)
        row: rp:Rev.7.2:18
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.2:18
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: G0032
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (5)
    claim:
      field: boundary_rationale
      text: is answered by the number heard at 7:4, Καὶ ἤκουσα τὸν ἀριθμὸν τῶν ἐσφραγισμένων (rp:Rev.7.4)
    tokens:
      - rp:Rev.7.4:1
      - sbl:Rev.7.4:1
      - rp:Rev.7.4:3
      - sbl:Rev.7.4:3
    layer_rows:
      - (1)
        row: rp:Rev.7.4:1
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (2)
        row: sbl:Rev.7.4:1
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (3)
        row: rp:Rev.7.4:3
        field: parse_decoded
        tier: REPORTED
        src: C:TEGMC
      - (4)
        row: sbl:Rev.7.4:3
        field: parse_decoded
        tier: REPORTED
        src: F:morphgnt_sblgnt_README
      - (5)
        row: G0706
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: G0191
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null

## STEP NOTES of L2O on this row
row_id: W4-007
checks:
  - (1)
    step: 1 splices
    result: 23 quoted Greek strings (25 runs by rev_lib GREEK_RUN, the row claims 25), each an exact substring of the verse it cites: rp:Rev.6.17, rp:Rev.7.1, rp:Rev.7.2, rp:Rev.7.3, rp:Rev.7.4, rp:Rev.7.5, rp:Rev.7.8, rp:Rev.7.9, sbl:Rev.7.1, sbl:Rev.7.4, sbl:Rev.7.5, sbl:Rev.7.8; misses: 0 (s06_an.py)
  - (2)
    step: 2 witness differences (§8 rule 10; C6)
    result: sign verses in the span, with the number of signs: 7:1 (2), 7:3 (1), 7:4 (2), 7:5 (1), 7:8 (1); the row lists the same verses. RP quotations that meet a sign or are not contiguous in SBLGNT stand at 7:1, 7:4, 7:5, 7:8, and SBLGNT's wording is disclosed at each (s06_an.py)
  - (3)
    step: 3 numbering and the standing clause
    result: span Rev.7.1-Rev.7.8 is on the WEB face at offset zero; every web:, rp: and sbl: token names a verse of its face (citation_sweep.py GREEN on the copy); the part holds neither 12:17, 12:18 nor 13:1, so §8 rule 11 does not arise
  - (4)
    step: 4 the seam in Greek, from both sides
    result: 6:17/7:1. Near: the question (neutral). Far: Καὶ μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (rp:Rev.7.1) / ⸀Μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (sbl:Rev.7.1): bears the onset. Inside: 7:2 Καὶ εἶδον ἄλλον ἄγγελον (rp:Rev.7.2) keeps the four angels as addressees; 7:4 Καὶ ἤκουσα τὸν ἀριθμὸν (rp:Rev.7.4) turns to hearing with the participants of 7:3; 7:5 opens with no connective, as the items of a list. 7:8/7:9. Near: the list ends on the word it began with, φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), which frames it: some closing force. Far: Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), with no connective in either witness: bears the close strongly.
  - (5)
    step: 5 marks in both directions
    result: pmarks_Rev.json: RP pilcrow on the first verse 7:1: no (a chapter's first verse, so nothing follows); interior starts: 7:5, 7:6, 7:7, 7:8; mid-verse: 7:5 at [48, 83], 7:6 at [33, 71], 7:7 at [35, 68], 7:8 at [37, 71]; on the verse after the span, 7:9: yes. The row reports the verse-start pilcrows at 7:5-7:8 and 7:9, the mid-verse ones with the offsets of the file, and the absence at 7:1-7:4. Measured (s06_an.py): each recorded offset lies one or two characters after the head of the second or third item, so the row's within three characters holds. In strongest_rejected_alternative the verse-start pilcrow at 7:5 is dismissed on a sentence of the strategy about the mid-verse ones (finding 017).
  - (6)
    step: 6 the versional face
    result: No departure entry at 7:1-7:8. The WEB number at 7:4 is quoted beside both Greek forms and carries no argument.
  - (7)
    step: 7 tiers on Greek claims
    result: A skeleton comparison is made to carry a grammatical label (finding 015). The counts and offsets are MEASURED with gen_w4_rows.py named, and I reproduce them.
  - (8)
    step: 8 layer re-check (F-03)
    result: 7 grammar, lemma or meaning claims re-checked against the extract: HOLDS 5, CONFLICTS 2, UNAVAILABLE 0. 7:3: the command is rp:Rev.7.3:2 (V-AAS-2P with the negative); the sealing verb is rp:Rev.7.3:13 (V-AAS-1P) in the until-clause, with the same parse in SBLGNT. Two claims conflict (findings 014 and 016). The list participle is feminine in RP and masculine in SBLGNT, each the same at both ends.
layer_recheck:
  - (1)
    claim:
      field: boundary_rationale
      text: the four angels of 7:1 continue as the ones addressed, τοῖς τέσσαρσιν ἀγγέλοις (rp:Rev.7.2)
    tokens:
      - rp:Rev.7.2:13
      - rp:Rev.7.2:18
    layer_rows:
      - (1)
        row: rp:Rev.7.2:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.2:18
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
  - (2)
    claim:
      field: boundary_rationale
      text: The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3)
    tokens:
      - rp:Rev.7.3:2
      - rp:Rev.7.3:11
      - rp:Rev.7.3:12
      - rp:Rev.7.3:13
      - sbl:Rev.7.3:11
      - sbl:Rev.7.3:12
    layer_rows:
      - (1)
        row: rp:Rev.7.3:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.3:11
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.3:12
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.3:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (5)
        row: sbl:Rev.7.3:11
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (6)
        row: sbl:Rev.7.3:12
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (7)
        row: G4972
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
      - (8)
        row: G0891
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: CONFLICTS
    finding_id: L2O-W4-014
  - (3)
    claim:
      field: strongest_rejected_alternative
      text: 7:4 counts the sealed whom 7:3 orders to be sealed
    tokens:
      - rp:Rev.7.3:2
      - rp:Rev.7.3:13
      - rp:Rev.7.4:5
    layer_rows:
      - (1)
        row: rp:Rev.7.3:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.3:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.4:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: G4972
        field: lexicon.tbesg
        tier: REPORTED
        src: C:TBESG
    verdict: CONFLICTS
    finding_id: L2O-W4-016
  - (4)
    claim:
      field: boundary_rationale
      text: gen_w4_rows.py finds the sealing stem in both verses on the RP skeleton (MEASURED)
    tokens:
      - rp:Rev.7.3:13
      - rp:Rev.7.4:5
      - rp:Rev.7.4:11
    layer_rows:
      - (1)
        row: rp:Rev.7.3:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.4:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: rp:Rev.7.4:11
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (4)
        row: rp:Rev.7.3:13
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (5)
        row: rp:Rev.7.4:5
        field: lemma
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: null
  - (5)
    claim:
      field: boundary_rationale
      text: The tribe list opens and closes on the same participle
    tokens:
      - rp:Rev.7.5:5
      - rp:Rev.7.8:15
      - sbl:Rev.7.5:5
      - sbl:Rev.7.8:15
    layer_rows:
      - (1)
        row: rp:Rev.7.5:5
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.8:15
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (3)
        row: sbl:Rev.7.5:5
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (4)
        row: sbl:Rev.7.8:15
        field: parse_code
        tier: REPORTED
        src: B:87-Re-morphgnt.txt
      - (5)
        row: rp:Rev.7.5:5
        field: lemma
        tier: REPORTED
        src: C:TBESG
      - (6)
        row: rp:Rev.7.8:15
        field: lemma
        tier: REPORTED
        src: C:TBESG
    verdict: HOLDS
    finding_id: L2O-W4-015
  - (6)
    claim:
      field: boundary_evidence_refs
      text: the list ends on its framing participle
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
  - (7)
    claim:
      field: boundary_evidence_refs
      text: the command to wait for the sealing
    tokens:
      - rp:Rev.7.3:2
      - rp:Rev.7.3:13
    layer_rows:
      - (1)
        row: rp:Rev.7.3:2
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
      - (2)
        row: rp:Rev.7.3:13
        field: parse_code
        tier: REPORTED
        src: A:REV.csv
    verdict: HOLDS
    finding_id: null
