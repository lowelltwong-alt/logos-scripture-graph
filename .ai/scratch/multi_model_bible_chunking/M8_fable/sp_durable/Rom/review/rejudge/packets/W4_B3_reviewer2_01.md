# Everything reviewer 2 wrote on this part. It was written on an earlier wording; judge it against the wording above (1 of 2)

## Reviewer 2, finding L2-W4-001
id: L2-W4-001
row_id: W4-003
field: device_notes
kind: CONCERN
tier: wording
- evidence:
  - Rom/writer/W4_rows.jsonl line 3, field span = "Rom.7.1-Rom.7.6": 7:1 is the row's first verse, and the same row's boundary_rationale begins "Onset, near side 7:1"
  - Rom/writer/W4_rows.jsonl line 3, device_notes: "7:1, 7:3, 7:4 and 7:6 are cal_no_onset verses (EXTRACTED); each is row-internal here": for 7:1 the statement contradicts the row's own onset; for 7:3, 7:4 and 7:6 it holds
  - work/s04_check.py on Rom/strategy_plan_Rom.json cal_no_onset.verses_web, range 6:14-8:18 -> 6:15, 6:22, 7:1, 7:3, 7:4, 7:6, 7:7, 7:17, 7:25, 8:12 (the four verses are on the list, so only the 'row-internal' wording for 7:1 is at issue)
- exact_correction:
  field: device_notes
  old: each is row-internal here for the reasons given in the rationale
  new: 7:1 opens the row on the plan's parent seam and 7:3, 7:4 and 7:6 are row-internal here for the reasons given in the rationale

## Reviewer 2, finding L2-W4-002
id: L2-W4-002
row_id: W4-004
field: boundary_rationale
kind: CONCERN
tier: wording
- evidence:
  - Rom/writer/W4_rows.jsonl line 4, boundary_rationale: "διὰ τῆς ἐντολῆς (rp:Rom.7.13) at 7:8 and 7:11 (MEASURED)": the clause locates the phrase at 7:8 and 7:11 and cites it from 7:13, the verse after the row (span Rom.7.7-Rom.7.12)
  - work/s07_build.py: the three-word phrase is an exact substring of Rom_rp.txt Rom.7.8, Rom.7.11 and Rom.7.13 and of Rom_sbl.txt at the same three verses; work/s04_check.py skeleton sweep of chapter 7 -> RP 7:8, 7:11, 7:13; SBL 7:8, 7:11, 7:13
  - The quotation is byte-exact at the cited verse, so this is no splice defect; the token names a verse the clause does not, and the third occurrence, across the row's close seam 7:12/7:13, is stated only in strongest_rejected_alternative. rp:Rom.7.8 already stands in this field.
- exact_correction:
  field: boundary_rationale
  old: διὰ τῆς ἐντολῆς (rp:Rom.7.13) at 7:8 and 7:11
  new: διὰ τῆς ἐντολῆς (rp:Rom.7.8) at 7:8 and 7:11

## Reviewer 2, finding L2-W4-003
id: L2-W4-003
row_id: W4-005
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.7.18 ends οὐχ εὑρίσκω. (rp:Rom.7.18); Rom_sbl.txt Rom.7.18 ends τὸ καλὸν ⸀οὔ· (sbl:Rom.7.18), with no form of that verb in the verse; both witnesses open 7:21 on it: Εὑρίσκω (rp:Rom.7.21) and Εὑρίσκω (sbl:Rom.7.21)
  - work/s04_check.py skeleton sweep 7:7-7:25 for the verb's stem -> RP 7:10, 7:18, 7:21; SBL 7:10, 7:21
  - ../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl line 856 (key G2147) book_occurrences: rp refs in chapter 7 = Rom.7.10, Rom.7.18, Rom.7.21 (tier MEASURED); sbl refs = Rom.7.10, Rom.7.21 (link_tier INFERRED, used as a pointer only; the absence at 7:18 is read from the Rom_sbl.txt bytes)
  - ../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl line 2993 and ../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl line 2993: rp:Rom.7.18:25, lemma and parse V-PAI-1S (REPORTED); no SBLGNT twin carries the lemma in 7:18
  - Rom/writer/W4_rows.jsonl line 5, boundary_rationale: "its verb repeats the verb of 7:18 (MEASURED) (the stem at 7:18 and 7:21)" is given as evidence against the close 7:20/7:21 without a witness limit. 7:18 is a pmarks difference verse and device_notes does print both readings, so C5's letter is met; the MEASURED word link itself holds in RP only.
- exact_correction:
  field: boundary_rationale
  old: (the stem at 7:18 and 7:21)
  new: (the stem at 7:18 and 7:21 in RP; SBLGNT prints no form of that verb at 7:18, as device_notes shows)

## Reviewer 2, finding L2-W4-004
id: L2-W4-004
row_id: W4-006
field: observed_substrate_signals
kind: CONCERN
tier: row
- evidence:
  - work/s05_lex.py on Rom/rom_device_inventory.json formulae: thanksgiving_eucharisto (family epistolary_frame) verses_rp has Rom.7.25 and verses_sbl has no verse of 6:14-8:18; charis_to_theo (family epistolary_frame_control) verses_rp in that range = Rom.6.17 and verses_sbl = Rom.6.17, Rom.7.25
  - Rom_rp.txt Rom.7.25 opens Εὐχαριστῶ τῷ θεῷ (rp:Rom.7.25); Rom_sbl.txt Rom.7.25 opens ⸀χάρις τῷ θεῷ (sbl:Rom.7.25)
  - Rom/writer/W4_rows.jsonl line 6 records the RP-only formula hit in observed_substrate_signals and boundary_rationale and discloses the SBLGNT word, but nowhere records that the inventory's charis_to_theo formula, which W4-001 lists at 6:17, hits 7:25 in SBLGNT only. The thanksgiving on which the row keeps 7:24 with 7:25 therefore stands in both witnesses under two different inventory formulae; the row shows one.
- exact_correction:
  field: observed_substrate_signals
  - old:
    - INFERENTIAL (ara_oun) at 7:25 (EXTRACTED)
    - thanksgiving_eucharisto at 7:25, RP only (EXTRACTED)
    - two-laws phrases at 7:22, 7:23, 7:25 (MEASURED)
    - SBLGNT sign site and difference verses 7:23, 7:25 (EXTRACTED)
  - new:
    - INFERENTIAL (ara_oun) at 7:25 (EXTRACTED)
    - thanksgiving_eucharisto at 7:25, RP only (EXTRACTED)
    - charis_to_theo (epistolary_frame_control) at 7:25, SBLGNT only (EXTRACTED)
    - two-laws phrases at 7:22, 7:23, 7:25 (MEASURED)
    - SBLGNT sign site and difference verses 7:23, 7:25 (EXTRACTED)

## Reviewer 2, finding L2-W4-005
id: L2-W4-005
row_id: W4-007
field: observed_substrate_signals
kind: DEFECT
tier: tier
- evidence:
  - Rom/writer/W4_rows.jsonl line 7, observed_substrate_signals: "grounding chain 8:2-8:7 (MEASURED)"; the same row's boundary_rationale tiers the words MEASURED ("(MEASURED) (the verse-initial words)") and the reading INFERRED ("a grounding chain under the 8:1 statement (INFERRED)")
  - What the bytes measure is the openings only: Ὁ γὰρ (rp:Rom.8.2); Τὸ γὰρ (rp:Rom.8.3); ἵνα τὸ (rp:Rom.8.4); Οἱ γὰρ (rp:Rom.8.5); Τὸ γὰρ (rp:Rom.8.6); διότι τὸ (rp:Rom.8.7) (work/s04_check.py, verse-initial words; SBLGNT agrees on the skeleton)
  - Strategy section 8 rule 8: a grammatical label is INFERRED. That these connectives make one grounding chain is a reading of them, not a count, so the signal's tier word is stronger than its evidence and contradicts the row's own rationale.
- exact_correction:
  field: observed_substrate_signals
  - old:
    - inferential opening ara with nun at 8:1, outside the families (EXTRACTED)
    - grounding chain 8:2-8:7 (MEASURED)
    - SBLGNT sign sites 8:1, 8:2 (EXTRACTED)
    - WEB footnote verse 8:1 (EXTRACTED)
  - new:
    - inferential opening ara with nun at 8:1, outside the families (EXTRACTED)
    - grounding chain 8:2-8:7 (INFERRED), read from the verse-initial words (MEASURED)
    - SBLGNT sign sites 8:1, 8:2 (EXTRACTED)
    - WEB footnote verse 8:1 (EXTRACTED)

## Reviewer 2, finding L2-W4-006
id: L2-W4-006
row_id: W4-008
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.8.3 word 15 (zero-based): τὸν ἑαυτοῦ υἱὸν (rp:Rom.8.3); Rom_sbl.txt Rom.8.3 prints the same three words: τὸν ἑαυτοῦ υἱὸν (sbl:Rom.8.3)
  - ../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl line 3163 (rp:Rom.8.3:15) and line 10339 (sbl:Rom.8.3:15): lemma as at 8:14 (rp:Rom.8.14:7 line 3360), key G5207, tier REPORTED on the RP side; ../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl line 901 (key G5207) book_occurrences rp refs in chapter 8 = Rom.8.3, Rom.8.14, Rom.8.19, Rom.8.29, Rom.8.32 (MEASURED)
  - work/s04_check.py skeleton sweep 8:1-8:17: son stem RP and SBL 8:3, 8:14, 8:15; child stem 8:16, 8:17; heir stem 8:17
  - Rom/writer/W4_rows.jsonl line 8, boundary_rationale: the stems are said to stand "at 8:14, 8:15, 8:16, 8:17 and nowhere in 8:4-8:13 (MEASURED)". The count is true as worded, but the window starts one verse after the stem's occurrence at 8:3 inside the same parent (P16, 8:1-8:17), while the row's other count is made over all of P16 ("second-person plural pronouns stand in P16 at 8:9, 8:10, 8:11 only"). The 8:3 instance has another referent (the Son sent), which is a reading (INFERRED); its presence is a fact the close warrant should show.
- exact_correction:
  field: boundary_rationale
  old: nowhere in 8:4-8:13 (MEASURED)
  new: nowhere in 8:4-8:13, the son stem standing before that window at 8:3 (MEASURED)

## Reviewer 2, finding L2-W4-007
id: L2-W4-007
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.8.3 word 15 (zero-based): τὸν ἑαυτοῦ υἱὸν (rp:Rom.8.3); Rom_sbl.txt Rom.8.3 prints the same three words: τὸν ἑαυτοῦ υἱὸν (sbl:Rom.8.3)
  - ../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl line 3163 (rp:Rom.8.3:15) and line 10339 (sbl:Rom.8.3:15): lemma as at 8:14 (rp:Rom.8.14:7 line 3360), key G5207, tier REPORTED on the RP side; ../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl line 901 (key G5207) book_occurrences rp refs in chapter 8 = Rom.8.3, Rom.8.14, Rom.8.19, Rom.8.29, Rom.8.32 (MEASURED)
  - work/s04_check.py skeleton sweep 8:1-8:17: son stem RP and SBL 8:3, 8:14, 8:15; child stem 8:16, 8:17; heir stem 8:17
  - Rom/writer/W4_rows.jsonl line 9, boundary_rationale: the onset warrant says 8:14 "opens the sonship field" on stems that stand "at 8:14, 8:15, 8:16, 8:17 and nowhere in 8:4-8:13 (MEASURED)"; the window omits the stem's occurrence at 8:3 in the same parent. The seam is not moved by it; the measured claim should not read as if the stem were new to P16 at 8:14.
- exact_correction:
  field: boundary_rationale
  old: nowhere in 8:4-8:13 (MEASURED)
  new: nowhere in 8:4-8:13, the son stem standing before that window at 8:3 (MEASURED)

## Reviewer 2, finding L2-W4-008
id: L2-W4-008
row_id: W4-008
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - Rom/writer/W4_rows.jsonl, row W4-008, boundary_evidence_refs: the entry ending "opens the sonship field (MEASURED)"; W4-009's own boundary_rationale tiers the same statement "opens the sonship field (INFERRED)" and tiers only the stem locations MEASURED
  - work/s04_check.py: the stem locations are measured (son stem 8:3, 8:14, 8:15; child stem 8:16, 8:17; heir stem 8:17, both witnesses); that 8:14 opens a field is a reading of them, and the son stem already stands at 8:3 (finding L2-W4-006)
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.8.9 [WARRANT-onset:near] emphatic second-person plural Ὑμεῖς δὲ (INFERRED)
    - rp:Rom.8.8 [WARRANT-onset:far] close of the third-person antithesis (INFERRED)
    - rp:Rom.8.12 [WARRANT-close:interior] INFERENTIAL formula ara_oun with VOCATIVE, Ἄρα οὖν, ἀδελφοί, a conclusion inside the row (EXTRACTED)
    - rp:Rom.8.13 [WARRANT-close:near] the paired conditions end on life (INFERRED)
    - rp:Rom.8.14 [WARRANT-close:far] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (MEASURED)
    - rp:Rom.8.12 [WARRANT-rival:near] 8.11/8.12 the strategy's recorded rival seam, with an RP pilcrow (EXTRACTED); rejected, no listed closure at 8:11 (INFERRED)
  - new:
    - rp:Rom.8.9 [WARRANT-onset:near] emphatic second-person plural Ὑμεῖς δὲ (INFERRED)
    - rp:Rom.8.8 [WARRANT-onset:far] close of the third-person antithesis (INFERRED)
    - rp:Rom.8.12 [WARRANT-close:interior] INFERENTIAL formula ara_oun with VOCATIVE, Ἄρα οὖν, ἀδελφοί, a conclusion inside the row (EXTRACTED)
    - rp:Rom.8.13 [WARRANT-close:near] the paired conditions end on life (INFERRED)
    - rp:Rom.8.14 [WARRANT-close:far] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (INFERRED)
    - rp:Rom.8.12 [WARRANT-rival:near] 8.11/8.12 the strategy's recorded rival seam, with an RP pilcrow (EXTRACTED); rejected, no listed closure at 8:11 (INFERRED)

## Reviewer 2, finding L2-W4-009
id: L2-W4-009
row_id: W4-009
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - Rom/writer/W4_rows.jsonl, row W4-009, boundary_evidence_refs: the entry ending "opens the sonship field (MEASURED)"; W4-009's own boundary_rationale tiers the same statement "opens the sonship field (INFERRED)" and tiers only the stem locations MEASURED
  - work/s04_check.py: the stem locations are measured (son stem 8:3, 8:14, 8:15; child stem 8:16, 8:17; heir stem 8:17, both witnesses); that 8:14 opens a field is a reading of them, and the son stem already stands at 8:3 (finding L2-W4-007)
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.8.14 [WARRANT-onset:near] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (MEASURED)
    - rp:Rom.8.13 [WARRANT-onset:far] the paired conditions end on life (INFERRED)
    - rp:Rom.8.17 [WARRANT-close:near] the compound pair εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν (INFERRED)
    - rp:Rom.8.18 [WARRANT-close:far] first-person judgment Λογίζομαι γὰρ with a causal particle; parent seam graded C (EXTRACTED)
    - rp:Rom.8.17 [WARRANT-rival:near] 8.16/8.17 the strategy's recorded rival seam (EXTRACTED); rejected, 8:17's condition hangs on 8:16 (INFERRED)
    - rp:Rom.8.9-Rom.8.13 [WARRANT-rival:merge] 8.13/8.14 one row 8:9-8:17; rejected for the sonship field at 8:14 (INFERRED)
  - new:
    - rp:Rom.8.14 [WARRANT-onset:near] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (INFERRED)
    - rp:Rom.8.13 [WARRANT-onset:far] the paired conditions end on life (INFERRED)
    - rp:Rom.8.17 [WARRANT-close:near] the compound pair εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν (INFERRED)
    - rp:Rom.8.18 [WARRANT-close:far] first-person judgment Λογίζομαι γὰρ with a causal particle; parent seam graded C (EXTRACTED)
    - rp:Rom.8.17 [WARRANT-rival:near] 8.16/8.17 the strategy's recorded rival seam (EXTRACTED); rejected, 8:17's condition hangs on 8:16 (INFERRED)
    - rp:Rom.8.9-Rom.8.13 [WARRANT-rival:merge] 8.13/8.14 one row 8:9-8:17; rejected for the sonship field at 8:14 (INFERRED)

## Reviewer 2, notes on the steps for W4-001
row_id: W4-001
- checks:
  [1]
    step: 1 Splices
    result: 21 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 6:14, 6:15, 6:16, 6:17, 6:18, 6:19; SBLGNT 6:15); 0 failures (work/s04_check.py).
  [2]
    step: 2 Witness differences
    result: 6:15 is the span's only pmarks difference verse and only sign site. Word diff at 6:15: the RP verb against SBLGNT's signed verb form, and RP's elided adversative against SBLGNT's full form; both are disclosed in rationale, refs and device_notes. The ti oun question and the me genoito answer the onset rests on stand in both witnesses (inventory ti_oun_bare and me_genoito, verses_rp and verses_sbl both hold 6:15).
  [3]
    step: 3 Numbering and zones
    result: Span Rom.6.15-Rom.6.18 on the WEB face; every rp:/sbl: token names a real verse of 6:14-6:19; no zone verse (14:24-26, 16:25) is named.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 6:15: bare ti oun with its me genoito in the same verse; the oun is inside the question formula, and the question repeats the four-word antithesis of 6:14 byte for byte in RP (script), which the row states against the onset. The Greek bears the seam by the formula and tells against it by the repeated antithesis. Close 6:18/6:19: 6:19 opens asyndetically in both witnesses on a first person singular present and turns to an imperative; the slave stem stands at 6:16, 6:17, 6:18, 6:19, 6:20, 6:22 in both witnesses and crosses the close, as the row says. The Greek bears this close weakly.
  [5]
    step: 5 Marks
    result: Row claims RP pilcrow at 6:15, WEB starts at 6:15 and 6:19, difference verse 6:15, sign verse 6:15: all four lines equal pmarks_Rom.json over the span plus the verse after (s04_check.py, SAME x4). The pilcrow is at the onset verse and is used as information only; no WEB start is used as evidence.
  [6]
    step: 6 The lexical layer
    result: 6:15 verb: RP rp:Rom.6.15:2 parse V-FAI-1P (rom_parsing line 2489), SBLGNT sbl:Rom.6.15:2 parse V- 1AAS-P-- (line 9673), both REPORTED: the witnesses differ in mood at the question, and the row labels no mood, so no claim rests on it. 6:18 verb: aorist passive indicative second plural in both (lines 2544, 9728), matching the row's 'aorist statement'. 6:19: present indicative first singular (lines 2548, 9732) and aorist imperative second plural (lines 2572, 9756). Concordance keys G1401 (line 750) and G1402 (line 770) give the same slave-stem verses as the script.
  [7]
    step: 7 Tiers on Greek claims
    result: The stem list is tiered MEASURED and reproduced by script; formula claims are EXTRACTED and match the inventory (ti_oun_bare family diatribe_question; ouk_oidate_any family diatribe_question_control at 6:16; charis_to_theo family epistolary_frame_control at 6:17 in both witnesses); grammatical labels (aorist, imperative, asyndetic) are INFERRED. No tier word is stronger than its evidence at 6:15-6:19.

## Reviewer 2, notes on the steps for W4-002
row_id: W4-002
- checks:
  [1]
    step: 1 Splices
    result: 15 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 6:18, 6:19, 6:20, 6:21, 6:22, 6:23, 7:1); 0 failures (work/s04_check.py).
  [2]
    step: 2 Witness differences
    result: No verse of 6:19-6:23 is in pmarks rp_sbl_differences and none is a sign site; the script's word diff finds RP and SBLGNT skeleton-equal in all five verses, so the verse-final 'our Lord' phrase of 6:23 and the nyni de of 6:22 stand in both witnesses (last three words of 6:23 equal in both).
  [3]
    step: 3 Numbering and zones
    result: Span Rom.6.19-Rom.6.23 on the WEB face; tokens name 6:15-7:1, all real verses (rp:Rom.6.15-Rom.6.18 is the rival-merge range token); no zone verse.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 6:19: asyndeton, first person present, then the imperative; no connective in either witness; the slave stem crosses the seam (6:18, 6:19) and the row says so. Close 6:23/7:1: 6:23 ends on the 'our Lord' phrase in both witnesses; 7:1 opens on the particle e with agnoeite and the vocative, in both witnesses. Interior 6:21 oun and 6:22 nyni de are tested as conclusions and kept inside. The Greek bears the close at 6:23/7:1 and is weak at the onset.
  [5]
    step: 5 Marks
    result: Row claims no RP pilcrow on 6:19-7:1, WEB starts at 6:19 and 7:1, no difference verse, no sign verse: all four equal pmarks (SAME x4). No mark is used as evidence.
  [6]
    step: 6 The lexical layer
    result: The row's 'only imperative of P13, at 6:19': among the verbs of 6:15-6:23 the parsing output has one imperative per witness, rp:Rom.6.19:25 V-AAM-2P (rom_parsing line 2572) and sbl:Rom.6.19:25 V- 2AAD-P-- (line 9756), REPORTED; the claim holds in both witnesses. 7:1 vocative: both twins parse the noun vocative plural (lines 2647 and 9831).
  [7]
    step: 7 Tiers on Greek claims
    result: 'verse-final our Lord phrase (MEASURED)' is a count of the last three skeleton words of 6:23 and reproduces; the end-word stem at 6:21 and 6:22 (MEASURED) reproduces in both witnesses; NYNI_DE and DIATRIBE_QUESTION claims are EXTRACTED and match the inventory (nyni_de at 6:22, e_agnoeite at 7:1, VOCATIVE pair 7:1). The imperative label is INFERRED. No tier finding.

## Reviewer 2, notes on the steps for W4-003
row_id: W4-003
- checks:
  [1]
    step: 1 Splices
    result: 10 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 7:1, 7:3, 7:4, 7:5, 7:6); 0 failures (work/s04_check.py).
  [2]
    step: 2 Witness differences
    result: No verse of 7:1-7:6 is a pmarks difference verse or a sign site; the script finds RP and SBLGNT skeleton-equal in all six verses, so ara oun (7:3), hoste with the vocative (7:4) and nyni de (7:6) stand in both.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.7.1-Rom.7.6 on the WEB face; tokens name 6:23-7:7; no zone verse.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 7:1: the particle e with agnoeite and the vocative; 6:23 closes on the 'our Lord' phrase; the Greek bears the seam (a question formula with a vocative, new legal subject). Interior: 7:3 ara oun is tested first as a conclusion and read as one; 7:4 hoste with the vocative is consecutive; 7:5 hote gar and 7:6 nyni de pair. Close 7:6/7:7: 7:7 opens ti oun eroumen with me genoito in the same verse, both witnesses; the oun is inside the question formula. The Greek bears the close.
  [5]
    step: 5 Marks
    result: Row claims RP pilcrow at 7:7 (the verse after), WEB starts 7:1 and 7:7, no difference verse, no sign verse: all equal pmarks (SAME x4); WEB footnote verse 7:1 is in pmarks web_footnote_verses. The pilcrow at 7:7 informs only.
  [6]
    step: 6 The lexical layer
    result: Vocatives at 7:1 and 7:4: both twins parse the noun vocative plural masculine (rom_parsing lines 2647 and 9831; 2712 and 9896), REPORTED, so the case does not differ between the parsing schemes. 7:4 hoste is a conjunction in both (lines 2711, 9895).
  [7]
    step: 7 Tiers on Greek claims
    result: Device claims are EXTRACTED and match the inventory (e_agnoeite 7:1, ara_oun 7:3, adelphoi_mou 7:4, nyni_de 7:6, each in both witnesses; cal_no_onset holds 7:1, 7:3, 7:4, 7:6). device_notes calls all four cal_no_onset verses row-internal although 7:1 is the row's onset: finding L2-W4-001.

## Reviewer 2, notes on the steps for W4-004
row_id: W4-004
- checks:
  [1]
    step: 1 Splices
    result: 20 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 7:7, 7:8, 7:9, 7:10, 7:12, 7:13; SBLGNT 7:9, 7:10, 7:13); 0 failures (work/s04_check.py). One token names 7:13 for a phrase the clause places at 7:8 and 7:11: finding L2-W4-002.
  [2]
    step: 2 Witness differences
    result: Difference verses 7:9 and 7:10 (no sign site in the span): the script's word diff shows the same three words closing RP's 7:9 and opening SBLGNT's 7:10, a verse-division difference, as the row says; no warrant rests on it. The close's far side 7:13 is a difference verse and sign site (RP perfect, SBLGNT signed aorist of the same verb) and the row discloses the SBLGNT form; the question and me genoito of 7:13 stand in both.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.7.7-Rom.7.12 on the WEB face; tokens name 7:6-7:13; no zone verse.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 7:7: ti oun eroumen, the question and me genoito in one verse, both witnesses; 7:6 ends on the nyni de antithesis; the Greek bears the seam. Close 7:12/7:13: 7:12 opens hoste with men (a consecutive conclusion, with no answering de in the verse); 7:13 opens to oun agathon, an inferential oun that takes up the adjective of 7:12 (stem at 7:12 and 7:13 in both witnesses) and is answered by me genoito. Tested first as a conclusion, the oun of 7:13 draws its question from 7:12, which tells against the close; the me genoito shape tells for it. The row records both. The phrase 'through the commandment' stands at 7:8, 7:11 and 7:13 in both witnesses, a further link across the close.
  [5]
    step: 5 Marks
    result: Row claims RP pilcrow at 7:7, WEB starts 7:7 and 7:13, difference verses 7:9 and 7:10, no sign verse: all equal pmarks (SAME x4). The pilcrow at the onset informs only.
  [6]
    step: 6 The lexical layer
    result: The row's 'past tenses in 7:8-7:11 (no morphology layer staged)': the parsing output, staged for this review, gives the indicatives of 7:8-7:11 as aorist or imperfect in both witnesses (RP codes ADI; IAI AAI 2AAI; API; AAI AAI; SBLGNT the same tenses under its own verse division), REPORTED; the label holds. 7:7 formula verb: future indicative first plural (rom_parsing line 2783; the SBLGNT token carries contested_keys in the lemma output, line 9967, and no meaning is taken from it). 7:13: RP V-2RAI-3S (line 2887), SBLGNT V- 3AMI-S-- (line 10071).
  [7]
    step: 7 Tiers on Greek claims
    result: ME_GENOITO at 7:7 and 7:13 and the citation formula ho_nomos_legei at 7:7 are EXTRACTED and match the inventory in both witnesses; 7:7 is not in CITATION_PAIRS and 7:13 is not in DIATRIBE_QUESTION_PAIRS, as the row says. Tense labels are INFERRED. The phrase count at 7:8 and 7:11 is MEASURED and true; its token is the subject of finding L2-W4-002.

## Reviewer 2, notes on the steps for W4-005
row_id: W4-005
- checks:
  [1]
    step: 1 Splices
    result: 32 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 7:12, 7:13, 7:14, 7:17, 7:18, 7:19, 7:20, 7:21; SBLGNT 7:13, 7:14, 7:17, 7:18, 7:19, 7:20); 0 failures (work/s04_check.py).
  [2]
    step: 2 Witness differences
    result: Difference verses 7:13, 7:14, 7:17, 7:18, 7:19, 7:20; sign verses 7:13, 7:14, 7:17, 7:18, 7:20. The script's word diff: 7:13 verb form; 7:14 adjective; 7:17, 7:19, 7:20 elided against full adversative; 7:18 RP's two closing words against SBLGNT's one signed word; 7:20 a pronoun RP prints and SBLGNT lacks. Every one is printed in device_notes. The repeated clause of 7:17 and 7:20 stands in both witnesses with the same following words on the skeleton. The verb link 7:18/7:21 stands in RP only: finding L2-W4-003.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.7.13-Rom.7.20 on the WEB face; tokens name 7:12-7:21; no zone verse.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 7:13: inferential oun inside a question answered by me genoito; as a conclusion it draws on 7:12 (adjective stem 7:12, 7:13), evidence against the onset that the row before records and this row leaves to the me genoito shape. Close 7:20/7:21: 7:20 repeats the 7:17 clause; 7:21 opens on a first person present with ara, in both witnesses; ara is first a conclusion from what precedes, and the row says so. The Greek is neutral at both seams: each far side is an inferential drawn from the unit before.
  [5]
    step: 5 Marks
    result: Row claims no RP pilcrow on 7:13-7:21, WEB start at 7:13, six difference verses and five sign verses as listed: all equal pmarks (SAME x4). The sign site at 7:17 marks a participle that reads the same in both witnesses on the skeleton; the row treats the 7:17 difference as the adversative only, which is right.
  [6]
    step: 6 The lexical layer
    result: 7:14 'turns to the present tense': rp:Rom.7.14:10 V-PAI-1S (rom_parsing line 2923) and sbl:Rom.7.14:10 V- 1PAI-S-- (line 10107); from 7:14 to 7:23 every indicative is present or perfect in both witnesses (s05_lex.py tense table), against the aorists and imperfects of 7:8-7:11. 7:18 and 7:21 verb: rom_lemma lines 2993 and 3025 (RP), 10207 (SBLGNT 7:21); concordance key G2147 line 856. The dwelling stem at 7:17, 7:18, 7:20: key G3611 line 878, both witnesses.
  [7]
    step: 7 Tiers on Greek claims
    result: ME_GENOITO 7:13 and NYNI_DE 7:17 are EXTRACTED and match the inventory; 'ara alone is not an inventory INFERENTIAL member' matches family_members (ara_oun, dia_touto). The repeat 7:17/7:20 is MEASURED and reproduces. The MEASURED verb link 7:18/7:21 carries no witness limit: finding L2-W4-003.

## Reviewer 2, notes on the steps for W4-006
row_id: W4-006
- checks:
  [1]
    step: 1 Splices
    result: 22 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 7:21, 7:22, 7:23, 7:24, 7:25, 8:1, 8:2; SBLGNT 7:23, 7:25, 8:2); 0 failures (work/s04_check.py).
  [2]
    step: 2 Witness differences
    result: Difference verses and sign verses 7:23 and 7:25. 7:23: SBLGNT prints a signed preposition RP lacks; 7:25: RP's first-person thanksgiving verb against SBLGNT's signed noun; both disclosed. The two-laws phrases the row's frame rests on stand in both witnesses at 7:22, 7:23 and 7:25 and nowhere else in 7:7-7:25. Across the close, 8:2 has RP's first person singular pronoun against SBLGNT's signed second person singular, disclosed. The inventory's SBLGNT-only formula hit at 7:25 is not recorded: finding L2-W4-004.
  [3]
    step: 3 Numbering and zones
    result: Span Rom.7.21-Rom.7.25 on the WEB face; tokens name 7:13-8:2 (8:2 twice as evidence against the close, 7:13-7:20 as the rival-merge range); no zone verse. 7:25 is kept whole.
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 7:21: first person present with ara, tested first as a conclusion of 7:14-7:20, which the row states against its own onset. Close 7:25/8:1: the second half of 7:25 opens ara oun (both witnesses), a conclusion restating the two laws; 8:1 opens ouden ara nun, a further inferential. Against the close in RP the first person runs on at 8:2; in SBLGNT it does not. The Greek is neutral to against at 7:25/8:1, and the row keeps the seam as the plan's parent seam graded B.
  [5]
    step: 5 Marks
    result: Row claims no RP pilcrow on 7:21-8:1, WEB start at 8:1, difference and sign verses 7:23 and 7:25: all equal pmarks (SAME x4). No mark is used as evidence.
  [6]
    step: 6 The lexical layer
    result: 7:25: RP rp:Rom.7.25:0 V-PAI-1S (rom_parsing line 3089); SBLGNT sbl:Rom.7.25:0 a noun, N- ----NSF- (line 10272), REPORTED: the witnesses differ in word class at the thanksgiving, so SBLGNT's 7:25 has one first-person indicative fewer. 8:2 pronoun: RP P-1AS (line 3139), SBLGNT RP ----AS-- of the second person lemma (line 10315). ara at 7:21, 7:25, 8:1: a particle in the RP scheme and a conjunction in the SBLGNT scheme (lines 3026 and 10208; 3098 and 10281; 3114 and 10297), a scheme difference, not a disagreement.
  [7]
    step: 7 Tiers on Greek claims
    result: INFERENTIAL ara_oun at 7:25 is EXTRACTED and in both witnesses; 'thanksgiving_eucharisto hits RP only and is not a THANKSGIVING member' matches the inventory (family epistolary_frame; THANKSGIVING holds proton_men_eucharisto only). The two-laws distribution is MEASURED and reproduces. Readings of the frame and of the cry and its answer are INFERRED. No tier word is too strong.
