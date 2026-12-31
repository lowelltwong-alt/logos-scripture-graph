# W10-010, 22:21-22:21: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W10-010 Rev.22.21-Rev.22.21, every field
decision_id: W10-010
book: Rev
model_id: M8_fable
chunk_index_in_book: 10
span: Rev.22.21-Rev.22.21
boundary_rationale: Onset, far side: 22:20 ends with the response Ναί, ἔρχου, κύριε Ἰησοῦ (rp:Rev.22.20), SBLGNT ⸀ἔρχου, κύριε Ἰησοῦ (sbl:Rev.22.20), after an amen, sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED). Onset, near side: 22:21 opens with the GRACE_BENEDICTION formula Ἡ χάρις τοῦ κυρίου (rp:Rev.22.21), listed for 22:21 in rev_device_inventory.json (EXTRACTED). It is a benediction in the third person over μετὰ πάντων τῶν ἁγίων (rp:Rev.22.21), where SBLGNT prints μετὰ ⸀πάντων (sbl:Rev.22.21), sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 22:21 (EXTRACTED). Close: 22:21 ends the book in RP, SBLGNT and WEB alike, chapter 22 holding 21 verses in each of the LAST_VERSE tables of rev_lib.py (EXTRACTED). Convention C1 tests a one-verse row at 22:21 as a close, and book_strategy_Rev.md §6 names 22:21 among its one-verse candidates, so both faces carry a stated warrant (REPORTED). The confidence stays moderate because the amen of 22:20 and the RP amen of 22:21 keep a joint close with 22:20 a live reading (INFERRED).
boundary_evidence_refs:
  - rp:Rev.22.20 [WARRANT-onset:far] the response Ναί, ἔρχου, κύριε Ἰησοῦ after the amen (Rev_rp.txt) (EXTRACTED)
  - sbl:Rev.22.20 [DISCLOSURE-note] SBLGNT ⸀ἔρχου, κύριε Ἰησοῦ (Rev_sbl.txt) (EXTRACTED)
  - rp:Rev.22.21 [WARRANT-onset:near] GRACE_BENEDICTION Ἡ χάρις τοῦ κυρίου at the head of the verse (Rev_rp.txt) (EXTRACTED)
  - rp:Rev.22.21 [WARRANT-close:near] the closing verse of the book in RP, SBLGNT and WEB, per the LAST_VERSE tables of rev_lib.py (EXTRACTED)
  - sbl:Rev.22.21 [DISCLOSURE-note] SBLGNT Ἡ χάρις τοῦ κυρίου ⸀Ἰησοῦ μετὰ ⸀πάντων, with neither the amen nor the second name that RP prints (Rev_sbl.txt) (EXTRACTED)
strongest_rejected_alternative: A closing row 22:20-22:21 that keeps the answered saying with the grace was weighed, since the AMEN family stands in both verses in rev_device_inventory.json (EXTRACTED). It is rejected because the grace turns from the exchange of sayings to a benediction over the hearers, the epistolary frame that book_strategy_Rev.md §6 assigns to 22:21 (INFERRED).
literature_type_guess: closing benediction of the letter frame
confidence: medium
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: true
frontier_flag_considered: false
non_authorizing: true
review_status: pending
parent_collection: P38 (The closing sayings and the grace)
unit_type: epistolary_frame
writer_part: W10
writer_decision_id: W10-10
writer_attempt_id: rev_writer_W10_a1
observed_substrate_signals:
  - GRACE_BENEDICTION (22:21)
  - AMEN (22:21, RP only)
  - RP pilcrow at 22:21
  - SBLGNT sign at 22:21
device_notes: SBLGNT sign verses in this span (pmarks_Rev.json): 22:21 (EXTRACTED). At 22:21 SBLGNT prints Ἡ χάρις τοῦ κυρίου ⸀Ἰησοῦ μετὰ ⸀πάντων (sbl:Rev.22.21) where RP prints Ἡ χάρις τοῦ κυρίου Ἰησοῦ χριστοῦ μετὰ πάντων τῶν ἁγίων (rp:Rev.22.21), sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED). The AMEN hit at 22:21 is RP's alone, as book_strategy_Rev.md §2 reports (REPORTED). Speaker: John (INFERRED). Signal: Ἡ χάρις τοῦ κυρίου (rp:Rev.22.21), the grace formula of the letter frame, sliced from Rev_rp.txt (EXTRACTED). The frame names John as its sender at 1:4, the EPISTOLARY_FRAME verse in rev_device_inventory.json, and the row reads the grace as the close of that frame (INFERRED). No words-of-Jesus layer is staged (WJ_SPACE_VERSES is empty in rev_lib.py), so the speaker is named from the Greek signal alone (EXTRACTED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
language: G

## STEP NOTES of L1 that the first judge was not shown (12 texts; field names as in the reviewer's file)
- step 1 seam from both sides: Onset 22:20/22:21: the amen and response close 22:20; GRACE_BENEDICTION heads 22:21 with an RP pilcrow. Close: the book's last verse, LAST_VERSE, GREEK_LAST_VERSE and SBL_LAST_VERSE all give 21 for chapter 22 (s3_check.py via rev_lib).
- step 2 devices: GRACE_BENEDICTION (closing_candidate) at 22:21 confirmed; the AMEN key hits 22:21 in RP and not in SBLGNT, as the row says; EPISTOLARY_FRAME_PAIRS holds 1:4 only, as the row says.
- step 3 hymns, speech extent and speakers: Speaker John, INFERRED from the letter frame of 1:4 with the grace formula quoted; the signal is a frame formula rather than a speech formula or self-naming, which the row states; accepted as INFERRED.
- step 4 series, transitions and proclamations: No series member.
- step 5 parents, typing and confidence: Last row of P38; epistolary_frame, which §6 assigns to the grace at 22:21; a one-verse row that §6 lists as a candidate, tested as a close under C1; medium, with the 22:20-22:21 rival argued.
- step 6 narrated order, reception and allusions: 'after an amen' is a text position; no school, referent or other book.
- step 7 quotations and tiers: Greek runs collate; SBLGNT's 22:21 wording disclosed with its signs; sign verse 22:21 listed; attribution lines present.

## STEP NOTES of L1F that the first judge was not shown (12 texts; field names as in the reviewer's file)
- step 1 seam from both sides: 22:20/22:21: far side the response after the amen at 22:20, near side GRACE_BENEDICTION at the head of 22:21 with an RP pilcrow. Close: 22:21 is the last verse of chapter 22 in the WEB, RP and SBLGNT tables of rev_lib (21, 21, 21; work/s4.py).
- step 2 devices: GRACE_BENEDICTION and AMEN at 22:21 are in the inventory pairs; the amen is RP's alone (SBLGNT's 22:21 prints none; verse read by work/s4.py). A one-verse row at 22:21 opening on a closing family is the case C1 tests as a close.
- step 3 hymns, speech extent and speakers: Speaker: John, tiered INFERRED, on the grace formula and the sender named at 1:4; the verse holds no speech formula, first-person form or self-naming (finding 010).
- step 4 series, transitions and proclamations: No septet member; no proclamation; the last row of the book.
- step 5 parents, typing and confidence: Parent P38; unit_type epistolary_frame, which section 6 assigns to the grace at 22:21; a one-verse row that section 6 lists as a candidate. Confidence medium, above the medium_low that section 7 expects elsewhere in P38 (finding 009). The joint close 22:20-22:21 is weighed.
- step 6 narrated order, reception and allusions: work/s5.py lexicon sweep: no event-order word of rule 4, no school or referent name of rule 5 and no name of another biblical book in this row; 'before' and 'after' occur only of position in the text.
- step 7 quotations and tiers: All 12 Greek runs of this row collate byte for byte at the verse each cites (work/s4.py; 163 runs in the part, 0 misses); the row holds no WEB quotation (suite web_quotes: 0 quotes checked) and carries both attribution lines of section 3; every prose sentence but those two lines ends on a tier word (work/s5.py). RP's 22:21 is quoted with SBLGNT's shorter wording and two signs disclosed.

## STEP NOTES of L2 that the first judge was not shown (38 texts; field names as in the reviewer's file)
- step 1 Splices: 12 Greek runs (SBLGNT signs kept inside a run) in the row's text fields and refs, each bound to the rp: or sbl: verse it cites: 12 exact substrings of that verse line in Rev_rp.txt or Rev_sbl.txt, 0 misses (work/s06_build.py). RP verses quoted: 22:20, 22:21.
- step 2 Witness differences (§8 rule 10; C6): Span Rev.22.21-Rev.22.21: SBLGNT sign verses by pmarks_Rev.json: 22:21; the row lists the same verses. RP/SBLGNT difference verses by pmarks: 22:21; the row lists none as a bare list: the difference at 22:21 is shown by quoting both wordings. 7 RP quotations stand at sign or difference verses; 4 of them fall on a sign or are not contiguous in SBLGNT (at 22:20, 22:21), and for each the row prints SBLGNT's wording under an sbl: token of that verse (undisclosed: 0). No rival is rejected on a word SBLGNT lacks.
- step 3 Numbering and the standing clause: Span Rev.22.21-Rev.22.21 is written on the WEB face at offset zero; its first and last verses exist on all three faces (True). 8 rp: tokens, 5 sbl: tokens and 0 web: tokens, each naming a verse its witness prints; none names 12:18. The two offset zones (12:18, 13:1) and the standing clause lie outside chapters 21-22, where web, RP and SBLGNT number alike (chapter 22 has 21 verses on each face).
- step 4 The seam in Greek, from both sides: Close of the unit before (22:20): the token rp:Rev.22.20:7 (code HEB, not decoded from the layer) and the response whose last two words are parsed vocative (rp:Rev.22.20:10 N-VSM, rp:Rev.22.20:11 N-VSM; the case element of the SBLGNT twins is ASSUMED in the layer). Onset (22:21): Ἡ χάρις (rp:Rev.22.21): no connective, article and noun in the nominative (rp:Rev.22.21:0 T-NSF, rp:Rev.22.21:1 N-NSF) and no verb in either edition (11 RP tokens, 7 SBLGNT tokens in the layer). The Greek bears the seam: a verbless benediction after a vocative response.
- step 5 Marks in both directions (§8 rule 9; C8): Disclosure set Rev.22.21-Rev.22.21 (the book's last verse; none after): RP pilcrows by pmarks_Rev.json at 22:21; the row records pilcrows at 22:21 and denies one at none; every claim matches, and no mid-verse pilcrow stands in the part. A mark at verse N divides N-1 from N. SBLGNT signs are listed apart from pilcrows (step 2).
- step 6 The versional face: No verse of Rev.22.21-Rev.22.21 is on the WEB departure list (rev_web_departures.v1.json: 9 entries, none inside 21:9-22:21, the nearest at 21:7; work/s04_analysis.py). The row holds 0 web: tokens and offers no WEB wording as Greek evidence; RP is quoted as printed.
- step 7 Tiers on Greek claims (§8 rule 3; C9): 1 sentence(s) carry a grammatical label or a lemma identification under the tier word EXTRACTED or MEASURED (fields: boundary_rationale), where §8 rule 3 makes such a label INFERRED and the layer gives it at REPORTED at most: L2-W10-016. Counts in the row name their script and readings name their file.
- step 8 Layer re-check (F-03): 2 grammar, lemma or meaning claims re-checked against the word-study extract: 1 HOLDS, 0 CONFLICTS, 1 UNAVAILABLE. Tokens read: rp:Rev.22.21:0, rp:Rev.22.21:1, rp:Rev.22.21:2, rp:Rev.22.21:3, rp:Rev.22.21:4, rp:Rev.22.21:5, rp:Rev.22.21:6, rp:Rev.22.21:7, rp:Rev.22.21:8, rp:Rev.22.21:9, rp:Rev.22.21:10, sbl:Rev.22.21:0, sbl:Rev.22.21:1, sbl:Rev.22.21:2 and more. No token of 22:21 carries grammatical person in either edition; rp:Rev.22.21:10 carries code HEB, which the layer does not decode. Bound: an English content word beside a quotation is re-checked only where one quoted word is glossed; signals entries restate rationale claims and are covered by those records.
- layer_recheck[0].tokens[8]: rp:Rev.22.21:8
- layer_recheck[0].tokens[9]: rp:Rev.22.21:9
- layer_recheck[0].tokens[10]: rp:Rev.22.21:10
- layer_recheck[0].tokens[11]: sbl:Rev.22.21:0
- layer_recheck[0].tokens[12]: sbl:Rev.22.21:1
- layer_recheck[0].tokens[13]: sbl:Rev.22.21:2
- layer_recheck[0].tokens[14]: sbl:Rev.22.21:3
- layer_recheck[0].tokens[15]: sbl:Rev.22.21:4
- layer_recheck[0].tokens[16]: sbl:Rev.22.21:5
- layer_recheck[0].tokens[17]: sbl:Rev.22.21:6
- layer_recheck[0].layer_rows[8].row: rp:Rev.22.21:8
- layer_recheck[0].layer_rows[9].row: rp:Rev.22.21:9
- layer_recheck[0].layer_rows[10].row: rp:Rev.22.21:10
- layer_recheck[0].layer_rows[11].row: sbl:Rev.22.21:0
- layer_recheck[0].layer_rows[12].row: sbl:Rev.22.21:1
- layer_recheck[0].layer_rows[13].row: sbl:Rev.22.21:2
- layer_recheck[0].layer_rows[14].row: sbl:Rev.22.21:3
- layer_recheck[0].layer_rows[15].row: sbl:Rev.22.21:4
- layer_recheck[0].layer_rows[16].row: sbl:Rev.22.21:5
- layer_recheck[0].layer_rows[17].row: sbl:Rev.22.21:6
- layer_recheck[1].tokens[1]: rp:Rev.22.21:10
- layer_recheck[1].layer_rows[1].row: rp:Rev.22.21:10
- layer_recheck[1].layer_rows[3].row: rp:Rev.22.21:10

## STEP NOTES of L2O that the first judge was not shown (17 texts; field names as in the reviewer's file)
- step 1 splices: 12 Greek runs, all exact
- step 2 witness differences (§8 rule 10; C6): sign 22:21 and difference 22:21 listed; RP quotations at 22:20 and 22:21 are disclosed with SBLGNT's signed wording
- step 3 numbering and the standing clause (§8 rules 1, 11; C5, C10): span on the WEB face at offset zero; every token rp: or sbl: inside 21:8-22:21; no web: or rp: token at 12:18; the part touches neither 12:17 nor 13:1, so rule 11 does not apply (s04_check.py; citation_sweep.py GREEN, zone_ref_warns 0); chapter 22 has 21 verses in LAST_VERSE, GREEK_LAST_VERSE and SBL_LAST_VERSE (s04_check.py), as the row says
- step 4 the seam in Greek, from both sides: onset as W10-009's close; close: the end of the book in all three witnesses
- step 5 marks in both directions (§8 rule 9; C8): RP start at 22:21 disclosed; no verse follows (pmarks_Rev.json)
- step 6 the versional face (§8 rules 10, 13): rev_web_departures.v1.json lists no departure in 21:9-22:21 (its only chapter 21-22 ref is Rev.21.7, outside the part; s03_probe.py); the row quotes no WEB words and offers no WEB feature as Greek evidence
- step 7 tiers on Greek claims (§8 rule 3; C9): the third-person label carried under EXTRACTED (finding L2O-W10-013); speaker John rests on no Greek signal of 22:21 (finding L2O-W10-008)
- step 8 layer re-check (F-03): 1 claim re-checked; UNAVAILABLE from the layer
- layer_recheck[0].tokens[8]: rp:Rev.22.21:8
- layer_recheck[0].tokens[9]: rp:Rev.22.21:9
- layer_recheck[0].tokens[10]: rp:Rev.22.21:10
