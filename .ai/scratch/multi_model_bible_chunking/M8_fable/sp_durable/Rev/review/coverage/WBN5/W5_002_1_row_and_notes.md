# W5-002, 8:8-8:9: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W5-003 Rev.8.8-Rev.8.9, every field
decision_id: W5-003
book: Rev
model_id: M8_fable
chunk_index_in_book: 3
span: Rev.8.8-Rev.8.9
boundary_rationale: Onset, far side: 8:7 closes the opening sounding on καὶ πᾶς χόρτος χλωρὸς κατεκάη (rp:Rev.8.7), as Rev_rp.txt prints it (EXTRACTED). Onset, near side: rev_device_inventory.json lists TRUMPET at 8:8, where Καὶ ὁ δεύτερος ἄγγελος ἐσάλπισεν (rp:Rev.8.8) heads the verse (EXTRACTED). 8:9 goes on with the sea's losses, ἐν τῇ θαλάσσῃ (rp:Rev.8.9), under the same sounding and with no new formula (INFERRED). Close, near side: 8:9 closes on the ships, καὶ τὸ τρίτον τῶν πλοίων (rp:Rev.8.9) and its verb, in Rev_rp.txt (EXTRACTED). Close, far side: 8:10 opens Καὶ ὁ τρίτος ἄγγελος ἐσάλπισεν (rp:Rev.8.10), the next TRUMPET verse with its ordinal in rev_device_inventory.json (EXTRACTED). A numbered formula stands on both edges, so the extent follows the text's own count (INFERRED). Medium rather than high confidence, because one row per sounding against one row for the four is a grain the text leaves open (INFERRED).
boundary_evidence_refs:
  - web:Rev.8.8-Rev.8.9 [ANCHOR] this row's span on the WEB face (INFERRED)
  - rp:Rev.8.7 [WARRANT-onset:far] καὶ πᾶς χόρτος χλωρὸς κατεκάη ends the opening sounding, sliced from Rev_rp.txt (EXTRACTED)
  - rp:Rev.8.8 [WARRANT-onset:near] TRUMPET with its ordinal, Καὶ ὁ δεύτερος ἄγγελος ἐσάλπισεν, in rev_device_inventory.json (EXTRACTED)
  - rp:Rev.8.9 [WARRANT-close:near] καὶ τὸ τρίτον τῶν πλοίων and its verb close the verse, sliced from Rev_rp.txt (EXTRACTED)
  - rp:Rev.8.10 [WARRANT-close:far] TRUMPET with its ordinal, Καὶ ὁ τρίτος ἄγγελος ἐσάλπισεν, in rev_device_inventory.json (EXTRACTED)
  - web:Rev.8.6-Rev.8.12 [DISCLOSURE-note] the grouped rival that takes the four soundings as one row (INFERRED)
strongest_rejected_alternative: One row for 8:6-8:12, the four soundings told with one repeated formula (INFERRED). pmarks_Rev.json gives RP pilcrows at 8:7, 8:8, 8:10 and 8:12 (EXTRACTED). This row keeps the second sounding apart, since its formula carries an ordinal of its own and its scene is the sea (INFERRED). A narrower split, 8:8 alone, is set aside because 8:9 has no formula and carries the same plague on (INFERRED).
literature_type_guess: septet member: the second trumpet
confidence: medium
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P16 (The first four trumpets)
unit_type: septet_member
writer_part: W5
writer_decision_id: W5-003
writer_attempt_id: rev_writer_W5_a1
observed_substrate_signals:
  - TRUMPET 8:8
  - TRUMPET 8:10
  - RP pilcrow 8:8
  - RP pilcrow 8:10
  - SBLGNT sign 8:8
  - SBLGNT sign 8:9
device_notes: pmarks_Rev.json, under sbl_variant_sites, puts an SBLGNT sign at 8:8, 8:9 inside this row (EXTRACTED). An RP pilcrow stands at 8:8 in rp_paragraph_starts of pmarks_Rev.json (EXTRACTED). This pilcrow at 8:8 informs the onset and agrees with the formula, deciding nothing alone (INFERRED). In pmarks_Rev.json there is no RP pilcrow at 8:9 (EXTRACTED). An RP pilcrow stands at 8:10 in rp_paragraph_starts of pmarks_Rev.json (EXTRACTED). The pilcrow at 8:10 informs the close (INFERRED). Series register (book_strategy_Rev.md): 8:8 is a trumpet verse, and the text gives its ordinal as δεύτερος (rp:Rev.8.8) (EXTRACTED). Question for Fable's end review: one row per numbered sounding, or one row for 8:6-8:12 (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation.
language: G

## STEP NOTES of L2O that the first judge was not shown (21 texts; field names as in the reviewer's file)
- step 1 Splices: 10 Greek runs across the rationale, refs, rejected alternative and device notes; each is an exact substring of the RP or SBLGNT verse its token or entry names (verses 8.7, 8.8, 8.9, 8.10; work/s05_collate.py, 0 failures).
- step 2 Witness differences: Sign verses 8:8 and 8:9 listed. No quotation falls on a sign, but the close names 8:9's last word only as 'its verb', and that word is the signed difference: RP διεφθάρη, SBLGNT ⸀διεφθάρησαν (L2O-W5-002).
- step 3 Numbering and the standing clause: Span Rev.8.8-Rev.8.9 on the WEB face; 2 web:, 10 rp: and 0 sbl: tokens, each a verse on its own face at offset zero; no token at 12:18 or 13:1, and the standing clause lies outside this row.
- step 4 The seam in Greek, from both sides: 8:7/8:8 and 8:9/8:10: each far side opens on the connective, an ordinal, the noun and the aorist (Καὶ ὁ δεύτερος ἄγγελος ἐσάλπισεν, and Καὶ ὁ τρίτος ἄγγελος ἐσάλπισεν), the same in both witnesses. 8:9 opens on a lower-case connective in RP and continues the sentence. The Greek bears both seams and tells against a cut at 8:8/8:9.
- step 5 Marks in both directions: RP pilcrows at 8:8 (onset) and 8:10 (next verse) are in rp_paragraph_starts and named; 8:9 has none and the row says so; the four pilcrows of the rejected alternative (8:7, 8:8, 8:10, 8:12) are all in the list.
- step 6 The versional face: No entry of rev_web_departures.v1.json falls in 8:8-8:9; the row quotes no WEB.
- step 7 Tiers on Greek claims: Labels are plain (ordinal, verb); tiers match sources.
- step 8 Layer re-check (F-03): 3 claims re-checked against the part's extract: 3 HOLDS, 0 CONFLICTS, 0 UNAVAILABLE. Verses touched: 8.8, 8.9, 8.10.
- layer_recheck[0].tokens[0]: rp:Rev.8.9:16
- layer_recheck[0].tokens[1]: rp:Rev.8.9:17
- layer_recheck[0].tokens[2]: sbl:Rev.8.9:17
- layer_recheck[0].tokens[3]: sbl:Rev.8.9:18
- layer_recheck[0].layer_rows[0].row: rp:Rev.8.9:16
- layer_recheck[0].layer_rows[1].row: rp:Rev.8.9:17
- layer_recheck[0].layer_rows[2].row: sbl:Rev.8.9:17
- layer_recheck[0].layer_rows[3].row: sbl:Rev.8.9:18
- layer_recheck[1].tokens[1]: sbl:Rev.8.8:2
- layer_recheck[1].layer_rows[1].row: sbl:Rev.8.8:2
- layer_recheck[2].tokens[1]: sbl:Rev.8.10:2
- layer_recheck[2].layer_rows[1].row: sbl:Rev.8.10:2
