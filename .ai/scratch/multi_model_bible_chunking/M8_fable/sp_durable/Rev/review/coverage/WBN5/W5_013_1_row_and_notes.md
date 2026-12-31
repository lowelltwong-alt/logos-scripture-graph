# W5-013, 11:14-11:14: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W5-014 Rev.11.14-Rev.11.14, every field
decision_id: W5-014
book: Rev
model_id: M8_fable
chunk_index_in_book: 14
span: Rev.11.14-Rev.11.14
boundary_rationale: Onset, far side: 11:13 ends with the survivors' response, καὶ ἔδωκαν δόξαν τῷ θεῷ τοῦ οὐρανοῦ (rp:Rev.11.13) (INFERRED). Onset, near side: 11:14 opens Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν (rp:Rev.11.14), filed as WOE and WOE_DEPARTED in rev_device_inventory.json (EXTRACTED). The verse then announces the third, ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ (rp:Rev.11.14), where SBLGNT reads ⸂ἰδοὺ ἡ οὐαὶ ἡ τρίτη⸃ ἔρχεται ταχύ (sbl:Rev.11.14), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). Close, near side: the notice is complete within 11:14 (INFERRED). Close, far side: 11:15 opens Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν (rp:Rev.11.15), TRUMPET with its ordinal in rev_device_inventory.json, and book_strategy_Rev.md grades the parent seam 11:14/11:15 A (EXTRACTED). book_strategy_Rev.md lists 11:14 among its one-verse candidates (EXTRACTED). The notice stands alone here so that the row claims nothing about how far the second woe reaches (INFERRED).
boundary_evidence_refs:
  - web:Rev.11.14-Rev.11.14 [ANCHOR] this row's span on the WEB face (INFERRED)
  - rp:Rev.11.13 [WARRANT-onset:far] καὶ ἔδωκαν δόξαν τῷ θεῷ τοῦ οὐρανοῦ, the response that ends the narrative, sliced from Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.14 [WARRANT-onset:near] WOE_DEPARTED, Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν, in rev_device_inventory.json (EXTRACTED)
  - rp:Rev.11.14 [WARRANT-close:near] the announcement ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ completes the notice, sliced from Rev_rp.txt (EXTRACTED)
  - sbl:Rev.11.14 [DISCLOSURE-note] ⸂ἰδοὺ ἡ οὐαὶ ἡ τρίτη⸃ ἔρχεται ταχύ, sliced from Rev_sbl.txt (EXTRACTED)
  - rp:Rev.11.15 [WARRANT-close:far] TRUMPET with its ordinal, Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν, in rev_device_inventory.json (EXTRACTED)
  - rp:Rev.9.12 [DISCLOSURE-note] Ἡ οὐαὶ ἡ μία ἀπῆλθεν, the other notice, held inside its trumpet row (INFERRED)
  - web:Rev.11.3-Rev.11.13 [DISCLOSURE-note] the narrative the rival would join to the notice (INFERRED)
strongest_rejected_alternative: 11:7-11:14 or 11:3-11:14, the notice closing the witnesses' narrative (INFERRED). It is set aside because the notice tells no event of that narrative, and joining them would make the row say which events the second woe holds, which the series register leaves unsaid (INFERRED). Joining 11:14 to the seventh sounding is barred by the parent seam that strategy_plan_Rev.json draws at 11:14/11:15 (EXTRACTED).
literature_type_guess: notice: the second woe past and the third announced
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P19 (The angel with the small scroll, the measuring, the two witnesses)
unit_type: vision_report
writer_part: W5
writer_decision_id: W5-014
writer_attempt_id: rev_writer_W5_a1
observed_substrate_signals:
  - WOE 11:14
  - WOE_DEPARTED 11:14
  - TRUMPET 11:15
  - RP pilcrow 11:14
  - RP pilcrow 11:15
  - SBLGNT sign 11:14
device_notes: SBLGNT sign verses in this span: 11:14 (EXTRACTED), from the sbl_variant_sites list in pmarks_Rev.json. pmarks_Rev.json gives RP a pilcrow at 11:14 (EXTRACTED). The pilcrow at 11:14 informs this onset and decides nothing by itself (INFERRED). pmarks_Rev.json gives RP a pilcrow at 11:15 (EXTRACTED). The pilcrow at 11:15 informs the close, with the numbered formula there (INFERRED). Read from pmarks_Rev.json: no RP pilcrow at 9:12 (EXTRACTED). So RP sets the notice at 9:12 inside a paragraph and starts a new one with the notice at 11:14, which informs the different handling of the two notices in these rows and decides nothing (INFERRED). In the series register of book_strategy_Rev.md, 11:14 is a woe notice: the text numbers the departed woe δευτέρα (rp:Rev.11.14) and announces the next as τρίτη (rp:Rev.11.14) (EXTRACTED). The unit type chosen here is ASSUMED, since no type in the list is made for a notice (ASSUMED). Question for Fable's end review: the notice as its own row here against the notice held inside its trumpet row at 9:12 (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution
terms travel with any quotation.
language: G

## STEP NOTES of L2O that the first judge was not shown (23 texts; field names as in the reviewer's file)
- step 1 Splices: 13 Greek runs across the rationale, refs, rejected alternative and device notes; each is an exact substring of the RP or SBLGNT verse its token or entry names (verses 9.12, 11.13, 11.14, 11.15; work/s05_collate.py, 0 failures).
- step 2 Witness differences: Sign verse 11:14 listed. RP ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ is not contiguous in SBLGNT, and SBLGNT's order, ⸂ἰδοὺ ἡ οὐαὶ ἡ τρίτη⸃ ἔρχεται ταχύ, is disclosed beside it in the rationale and the refs.
- step 3 Numbering and the standing clause: Span Rev.11.14-Rev.11.14 on the WEB face; 2 web:, 11 rp: and 2 sbl: tokens, each a verse on its own face at offset zero; no token at 12:18 or 13:1, and the standing clause lies outside this row.
- step 4 The seam in Greek, from both sides: 11:13/11:14: no connective at the head of 11:14 in either witness, which sets the notice off; borne. 11:14/11:15: connective, ordinal, noun and aorist, Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν; borne. The notice itself is two verbs, one past and one present, with no event narrated.
- step 5 Marks in both directions: RP pilcrows at 11:14 (onset) and 11:15 (next verse) confirmed and named; none at 9:12, true, and 9:12 is no chapter head, so the remark that RP sets that notice inside a paragraph is allowed.
- step 6 The versional face: No departure entry at 11:14; no WEB quoted.
- step 7 Tiers on Greek claims: Readings and order are EXTRACTED from the two witness files; the unit type is marked ASSUMED.
- step 8 Layer re-check (F-03): 4 claims re-checked against the part's extract: 4 HOLDS, 0 CONFLICTS, 0 UNAVAILABLE. Verses touched: 11.13, 11.14.
- layer_recheck[0].tokens[0]: rp:Rev.11.13:25
- layer_recheck[0].tokens[1]: sbl:Rev.11.13:25
- layer_recheck[0].tokens[2]: rp:Rev.11.13:29
- layer_recheck[0].tokens[3]: sbl:Rev.11.13:29
- layer_recheck[0].layer_rows[0].row: rp:Rev.11.13:25
- layer_recheck[0].layer_rows[1].row: sbl:Rev.11.13:25
- layer_recheck[0].layer_rows[2].row: rp:Rev.11.13:29
- layer_recheck[0].layer_rows[3].row: sbl:Rev.11.13:29
- layer_recheck[1].tokens[1]: sbl:Rev.11.14:9
- layer_recheck[1].layer_rows[1].row: sbl:Rev.11.14:9
- layer_recheck[2].tokens[1]: sbl:Rev.11.14:3
- layer_recheck[2].layer_rows[1].row: sbl:Rev.11.14:3
- layer_recheck[3].tokens[1]: sbl:Rev.11.14:9
- layer_recheck[3].layer_rows[1].row: sbl:Rev.11.14:9
