# W10-003, 21:22-21:27: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W10-003 Rev.21.22-Rev.21.27, every field
decision_id: W10-003
book: Rev
model_id: M8_fable
chunk_index_in_book: 3
span: Rev.21.22-Rev.21.27
boundary_rationale: Onset, far side: 21:21 ends the account of materials with the street, ἡ πλατεῖα τῆς πόλεως χρυσίον καθαρόν (rp:Rev.21.21), sliced from Rev_rp.txt (EXTRACTED). Onset, near side: 21:22 opens with Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ (rp:Rev.21.22), a first-person verb of seeing that I read as negated, and with it the text turns to what the city lacks (INFERRED). The same verse carries the PANTOKRATOR_TITLE ὁ παντοκράτωρ (rp:Rev.21.22), an evidence family in rev_device_inventory.json that marks no seam by itself (EXTRACTED). pmarks_Rev.json shows no RP pilcrow at 21:22 (EXTRACTED). Inside the row the lacks run on, Καὶ ἡ πόλις οὐ χρείαν ἔχει τοῦ ἡλίου (rp:Rev.21.23) and νὺξ γὰρ οὐκ ἔσται ἐκεῖ (rp:Rev.21.25), with the nations and their glory between them (INFERRED). Close, near side: 21:27 ends on who may enter, εἰ μὴ οἱ γεγραμμένοι ἐν τῷ βιβλίῳ τῆς ζωῆς τοῦ ἀρνίου (rp:Rev.21.27), sliced from Rev_rp.txt (EXTRACTED). Close, far side: 22:1 opens with the showing verb of the guide, Καὶ ἔδειξέν μοι (rp:Rev.22.1), whose form stands in 2 RP verses, 21:10 and 22:1, swept over all 404 by w10_measure.py (MEASURED). pmarks_Rev.json shows no RP pilcrow at 22:1 (EXTRACTED). In
book_strategy_Rev.md §6 the acts of the guide are named as the turns of this parent, and the row follows them (REPORTED). Its confidence is lowered because neither edge carries an onset_candidate or closing_candidate family (INFERRED).
boundary_evidence_refs:
  - rp:Rev.21.21 [WARRANT-onset:far] the street ends the account of materials, ἡ πλατεῖα τῆς πόλεως χρυσίον καθαρόν (Rev_rp.txt) (EXTRACTED)
  - rp:Rev.21.22 [WARRANT-onset:near] Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ turns the account to what the city lacks (Rev_rp.txt) (INFERRED)
  - rp:Rev.21.22 [DISCLOSURE-device] PANTOKRATOR_TITLE ὁ παντοκράτωρ, an evidence family, per rev_device_inventory.json (EXTRACTED)
  - rp:Rev.21.27 [WARRANT-close:near] ends on who may enter, εἰ μὴ οἱ γεγραμμένοι ἐν τῷ βιβλίῳ τῆς ζωῆς τοῦ ἀρνίου (Rev_rp.txt) (EXTRACTED)
  - rp:Rev.22.1 [WARRANT-close:far] the showing verb of the guide, Καὶ ἔδειξέν μοι, its form in 2 RP verses by w10_measure.py (MEASURED)
strongest_rejected_alternative: One row 21:22-22:5 was weighed: 22:5 takes up the lacks of this row, νὺξ οὐκ ἔσται ἐκεῖ (rp:Rev.22.5) beside νὺξ γὰρ οὐκ ἔσται ἐκεῖ (rp:Rev.21.25), a shared run of 3 skeleton words by w10_measure.py (MEASURED). SBLGNT prints νὺξ οὐκ ἔσται ⸀ἔτι (sbl:Rev.22.5) there, with a sign, in Rev_sbl.txt (EXTRACTED). It is rejected because 22:1 opens a second showing by the guide with the verb that 21:10 also narrates (INFERRED).
literature_type_guess: vision report: what the city lacks and who enters
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P36 (The bride city shown)
unit_type: vision_report
writer_part: W10
writer_decision_id: W10-3
writer_attempt_id: rev_writer_W10_a1
observed_substrate_signals:
  - first-person seeing verb under negation at 21:22
  - PANTOKRATOR_TITLE (21:22)
  - showing verb at 22:1
  - SBLGNT signs at 21:24, 21:27
device_notes: SBLGNT sign verses in this span (pmarks_Rev.json): 21:24, 21:27 (EXTRACTED). RP and SBLGNT wording differs at 21:24 and 21:27 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED). No apparatus is staged, so what the two signs stand for is UNAVAILABLE (UNAVAILABLE). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
language: G

## STEP NOTES of L1 that the first judge was not shown (12 texts; field names as in the reviewer's file)
- step 1 seam from both sides: Onset 21:21/21:22: the street clause ends the materials; 21:22 opens the negated first-person seeing and turns to what the city lacks; no RP pilcrow at 21:22. Close 21:27/22:1: 21:27 ends on who may enter; 22:1 opens the guide's second showing, which strategy §6 names as a turn of P36 (EXTRACTED, line on under-split risk). 22:1 is a chapter's first verse.
- step 2 devices: PANTOKRATOR_TITLE at 21:22 confirmed (role evidence); the eidon_any control hit at 21:22 is not named but the row weighs the verb itself; the confidence sentence says neither edge carries a device family though the row names PANTOKRATOR_TITLE at 21:22 (L1-W10-002).
- step 3 hymns, speech extent and speakers: No hymn; outside the speaker spans.
- step 4 series, transitions and proclamations: No series member or proclamation.
- step 5 parents, typing and confidence: Inside P36; vision_report; medium_low, but the stated reason counts the absence of a pilcrow at 22:1, a chapter's first verse, which §8 rule 9 bars (L1-W10-002).
- step 6 narrated order, reception and allusions: s3_check.py lexicon: no hit; the nations and kings of 21:24 are named by the text's words.
- step 7 quotations and tiers: Greek runs collate; the 22:5 RP quotation not contiguous in SBLGNT carries the sbl:Rev.22.5 disclosure; the 3-word 22:5~21:25 run reproduced (MEASURED); the 2-verse count of the showing verb holds only case-folded (L1-W10-003).

## STEP NOTES of L1F that the first judge was not shown (12 texts; field names as in the reviewer's file)
- step 1 seam from both sides: 21:21/21:22: both sides given; the onset rests on the verb at the head of 21:22 alone. 21:27/22:1: both sides given; the far side is the showing verb at the head of 22:1, which stands in 2 RP verses, 21:10 and 22:1 (re-measured, work/s4.py).
- step 2 devices: PANTOKRATOR_TITLE at 21:22 is in the inventory and is disclosed as evidence that marks no seam; the last sentence of the rationale then denies any device family at either edge (finding 003). The 3-word skeleton run shared by 22:5 and 21:25 re-measured: 3.
- step 3 hymns, speech extent and speakers: No hymn row; 21:22-21:27 is first-person report with no speech; outside the rule 7 spans.
- step 4 series, transitions and proclamations: No septet member, no series word, no proclamation in 21:22-21:27.
- step 5 parents, typing and confidence: Parent P36; unit_type vision_report is listed; confidence medium_low. Six verses. The rejected alternative is the merge forward (21:22-22:5); the rival of no seam at 21:21/21:22 is not named in either row (finding 004).
- step 6 narrated order, reception and allusions: work/s5.py lexicon sweep: no event-order word of rule 4, no school or referent name of rule 5 and no name of another biblical book in this row; 'before' and 'after' occur only of position in the text.
- step 7 quotations and tiers: All 15 Greek runs of this row collate byte for byte at the verse each cites (work/s4.py; 163 runs in the part, 0 misses); the row holds no WEB quotation (suite web_quotes: 0 quotes checked) and carries both attribution lines of section 3; every prose sentence but those two lines ends on a tier word (work/s5.py). The quotation of 22:5 in the rejected alternative is not contiguous in SBLGNT and the row discloses the SBLGNT wording with its sign (rule 10).

## STEP NOTES of L2 that the first judge was not shown (21 texts; field names as in the reviewer's file)
- step 1 Splices: 15 Greek runs (SBLGNT signs kept inside a run) in the row's text fields and refs, each bound to the rp: or sbl: verse it cites: 15 exact substrings of that verse line in Rev_rp.txt or Rev_sbl.txt, 0 misses (work/s06_build.py). RP verses quoted: 21:21, 21:22, 21:23, 21:25, 21:27, 22:1, 22:5.
- step 2 Witness differences (§8 rule 10; C6): Span Rev.21.22-Rev.21.27: SBLGNT sign verses by pmarks_Rev.json: 21:24, 21:27; the row lists the same verses. RP/SBLGNT difference verses by pmarks: 21:24, 21:27; the row lists the same verses. 7 RP quotations stand at sign or difference verses; 1 of them fall on a sign or are not contiguous in SBLGNT (at 22:5), and for each the row prints SBLGNT's wording under an sbl: token of that verse (undisclosed: 0). No rival is rejected on a word SBLGNT lacks.
- step 3 Numbering and the standing clause: Span Rev.21.22-Rev.21.27 is written on the WEB face at offset zero; its first and last verses exist on all three faces (True). 14 rp: tokens, 1 sbl: tokens and 0 web: tokens, each naming a verse its witness prints; none names 12:18. The two offset zones (12:18, 13:1) and the standing clause lie outside chapters 21-22, where web, RP and SBLGNT number alike (chapter 22 has 21 verses on each face).
- step 4 The seam in Greek, from both sides: Close of the unit before (21:21): a description ending ὡς ὕελος διαυγής (rp:Rev.21.21). Onset (21:22): Καὶ ναὸν οὐκ εἶδον (rp:Rev.21.22): the connective, a fronted object, the particle rp:Rev.21.22:2 (PRT-N) and rp:Rev.21.22:3 (V-2AAI-1S; twin sbl:Rev.21.22:3, V- 1AAI-S--), first person singular in both editions' parsing. First-person verbs in RP 21:15-21:21 by the layer: none. The Greek bears the seam moderately, by the return of the narrator's own verb and the change of topic, with no formula.
- step 5 Marks in both directions (§8 rule 9; C8): Disclosure set Rev.21.22-Rev.21.27 plus the verse after, 22:1: RP pilcrows by pmarks_Rev.json at none; the row records pilcrows at none and denies one at 21:22, 22:1; every claim matches, and no mid-verse pilcrow stands in the part. A mark at verse N divides N-1 from N. SBLGNT signs are listed apart from pilcrows (step 2). The row draws a lowered confidence from the absent pilcrow at 22:1, a chapter's first verse: L2-W10-005.
- step 6 The versional face: No verse of Rev.21.22-Rev.21.27 is on the WEB departure list (rev_web_departures.v1.json: 9 entries, none inside 21:9-22:21, the nearest at 21:7; work/s04_analysis.py). The row holds 0 web: tokens and offers no WEB wording as Greek evidence; RP is quoted as printed.
- step 7 Tiers on Greek claims (§8 rule 3; C9): No person, mood or case label stands under EXTRACTED or MEASURED in this row: its grammatical labels carry INFERRED (4 labelled sentences re-checked in step 8). Counts name w10_measure.py and readings name their file. The 2-verse count for the showing verb is MEASURED on the verb form, not on the verb: L2-W10-004. The row's citation of §6 for the guide's acts is confirmed: book_strategy_Rev.md line 231 names the phrase at 21:10 and 22:1.
- step 8 Layer re-check (F-03): 4 grammar, lemma or meaning claims re-checked against the word-study extract: 2 HOLDS, 2 CONFLICTS, 0 UNAVAILABLE. Tokens read: rp:Rev.21.10:11, rp:Rev.21.22:2, rp:Rev.21.22:3, rp:Rev.22.1:1. CONFLICTS: lemma row G1166 gives the lexeme 8 RP occurrences in the book (tier MEASURED), against the row's count of 2: L2-W10-004. Bound: an English content word beside a quotation is re-checked only where one quoted word is glossed; signals entries restate rationale claims and are covered by those records.
- layer_recheck[0].tokens[0]: rp:Rev.21.22:2
- layer_recheck[0].tokens[1]: rp:Rev.21.22:3
- layer_recheck[0].layer_rows[0].row: rp:Rev.21.22:2
- layer_recheck[0].layer_rows[1].row: sbl:Rev.21.22:2
- layer_recheck[0].layer_rows[2].row: rp:Rev.21.22:3
- layer_recheck[0].layer_rows[3].row: sbl:Rev.21.22:3

## STEP NOTES of L2O that the first judge was not shown (18 texts; field names as in the reviewer's file)
- step 1 splices: 15 Greek runs, all exact
- step 2 witness differences (§8 rule 10; C6): signs 21:24 21:27 and differences 21:24 21:27 listed; the RP quotation at 21:27 is contiguous in SBLGNT with no sign; the 22:5 quotation of strongest_rejected_alternative is not contiguous in SBLGNT and the SBLGNT wording is disclosed (s04_check.py C6)
- step 3 numbering and the standing clause (§8 rules 1, 11; C5, C10): span on the WEB face at offset zero; every token rp: or sbl: inside 21:8-22:21; no web: or rp: token at 12:18; the part touches neither 12:17 nor 13:1, so rule 11 does not apply (s04_check.py; citation_sweep.py GREEN, zone_ref_warns 0)
- step 4 the seam in Greek, from both sides: onset as W10-002's close. close: 21:27 ends an exceptive clause; 22:1 opens Καὶ ἔδειξέν μοι, the guide's verb repeated from 21:10: the Greek bears the seam
- step 5 marks in both directions (§8 rule 9; C8): no RP start at 21:22-21:27 or at 22:1, as the row says (pmarks_Rev.json)
- step 6 the versional face (§8 rules 10, 13): rev_web_departures.v1.json lists no departure in 21:9-22:21 (its only chapter 21-22 ref is Rev.21.7, outside the part; s03_probe.py); the row quotes no WEB words and offers no WEB feature as Greek evidence
- step 7 tiers on Greek claims (§8 rule 3; C9): the 2-verse count of the showing verb's form and the 3-word run 22:5/21:25 are MEASURED and my script measures the same; the edge denial wording is finding L2O-W10-003
- step 8 layer re-check (F-03): 2 claims re-checked; both hold
- layer_recheck[0].tokens[0]: rp:Rev.21.22:3
- layer_recheck[0].tokens[1]: sbl:Rev.21.22:3
- layer_recheck[0].layer_rows[0].row: rp:Rev.21.22:3
- layer_recheck[0].layer_rows[1].row: sbl:Rev.21.22:3
