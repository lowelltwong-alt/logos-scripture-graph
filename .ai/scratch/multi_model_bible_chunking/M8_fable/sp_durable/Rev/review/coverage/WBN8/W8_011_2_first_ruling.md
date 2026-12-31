# W8-011, 19:5-19:8: what the first judge decided on this row

finding: L1-W8-013
by: L1
kind: DEFECT
field: boundary_evidence_refs
objection:
  - rev_device_inventory.json formulae.kai_edothe: family vision, verses_rp 19:8 (m_l1w8.py, EXTRACTED); book_strategy_Rev.md device table (line 51): KAI_EDOTHE 'evidence: row-internal'. Neither file says the formula ends a hymn
  - The entry tags 'with its gloss ends the hymn, per rev_device_inventory.json' as EXTRACTED, a reading stated at a file's tier (book_strategy_Rev.md §8 rule 3)
disposition: correction
reason: rev_device_inventory.json lists kai_edothe in its vision family, with 19:8 among its verses, and says nothing about a hymn's end. The refs entry said the formula 'with its gloss ends the hymn, per rev_device_inventory.json (EXTRACTED)': a reading of the row's own, stated at a file's tier (§8 rule 3). Correction 16 installs this lens's exact text: the entry now says the row reads the formula and its gloss as closing the hymn, under INFERRED. The close edge 19:8/19:9 does not rest on this entry alone: the next row opens on the speech formula at the head of 19:9. Whether 19:8 is still the hymn is left open (seam_decision_19_8_19_9).

finding: L1-W8-014
by: L1
kind: CONCERN
field: device_notes
objection:
  - book_strategy_Rev.md §8 rule 6: where two endings remain possible, say so and name the signal for each; WEB quotation marks decide nothing. W8-011 names the two endings without a signal for either, and its strongest_rejected_alternative grounds the 19:7/19:8 ending on the WEB closing mark (m4_l1w8.py: WEB 19:7 ends with a closing double mark, MEASURED)
  - Rev_rp.txt 19:8 opens Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), a narrated verb at the head of the verse; Rev_rp.txt 19:9 opens Καὶ λέγει μοι, Γράψον (rp:Rev.19.9)
disposition: correction
reason: §8 rule 6 says that where two endings of a speech remain possible the row must 'say so and name the signal for each'. W8-011 said so ('at 19:7/19:8 or at 19:8/19:9') and named no signal for either in that place. The signals are in the bytes: 19:8 opens with a third-person verb, rp:Rev.19.8:1 (V-API-3S), after the first-person plural verbs of 19:7 (rp:Rev.19.7:0, rp:Rev.19.7:2, rp:Rev.19.7:4), and 19:9 opens with a speech formula turned to the seer. Correction 17 adds one line naming both. This lens's replacement would also quote 19:9 and add a sentence on WEB quotation marks; the shorter text of L1F-W8-012 was installed, with 'narrative verb' changed to 'third-person verb' because whether 19:8 is narration or still hymn is the very point left open. L1F-W8-012 shares this ground.

finding: L1F-W8-012
by: L1F
kind: DEFECT
field: device_notes
objection:
  - W8-011 device_notes: 'The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).' book_strategy_Rev.md §8 rule 6: 'Where two endings remain possible, or no signal stands where a speech may end (14:11/14:12; 18:23/18:24), say so and name the signal for each.'
  - For the later ending the row names its signal (boundary_rationale: '19:9 has a change of addressee'). For the earlier ending the only ground named is in strongest_rejected_alternative: 'm_w8.py finds that WEB closes its quotation at the end of 19:7 in Rev_web_clean.txt (MEASURED). The main rival ends the hymn there and gives 19:8 to the narrator'. §8 rule 6: 'WEB quotation marks decide nothing'. No signal of the Greek is named for 19:7/19:8.
  - The Greek signal stands in the row's own verses: Rev_rp.txt Rev.19.8 opens Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), a third-person narrative verb (row rp:Rev.19.8:1, V-API-3S; parse_code tier REPORTED, src A:REV.csv), after the first-person plural verbs of 19:7, Χαίρωμεν (rp:Rev.19.7; row rp:Rev.19.7:0, V-PAS-1P) and δῶμεν (rp:Rev.19.7; row rp:Rev.19.7:4, V-2AAS-1P). rev_device_inventory.json lists 19:8 under KAI_EDOTHE, and s03_detail.py finds the same two opening words at the head of six other verses of that family (6:11, 9:5, 11:1, 13:5, 13:7, 13:15; MEASURED).
  - The row cites that verb as its close warrant ('with its gloss ends the hymn') and does not weigh it as the signal of the earlier ending. For its own choice it could also name that third-person verbs already stand in the ground clause of 19:7 (rows rp:Rev.19.7:9, V-2AAI-3S, and rp:Rev.19.7:18, V-AAI-3S); it names neither.
disposition: correction
reason: §8 rule 6 says that where two endings of a speech remain possible the row must 'say so and name the signal for each'. W8-011 said so ('at 19:7/19:8 or at 19:8/19:9') and named no signal for either in that place. The signals are in the bytes: 19:8 opens with a third-person verb, rp:Rev.19.8:1 (V-API-3S), after the first-person plural verbs of 19:7 (rp:Rev.19.7:0, rp:Rev.19.7:2, rp:Rev.19.7:4), and 19:9 opens with a speech formula turned to the seer. Correction 17 installs this lens's added line with one word changed: 'narrative verb' became 'third-person verb', because calling the verb narrative would decide the open question for the earlier ending, while 'third-person' names rule 6's signal (a change of grammatical person) and prejudges nothing. The lens is also right that third-person verbs already stand in the ground clauses of 19:7 (rp:Rev.19.7:9, rp:Rev.19.7:18), which is why the later ending stays possible. L1-W8-014 shares this ground.

finding: L2-W8-018
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - s4_measure.py, word sweep of 19:1-19:8 for the pronoun ἡμῶν: Rev_rp.txt 19:1, 19:5, 19:6; Rev_sbl.txt 19:1, 19:5 only. SBLGNT's 19:6 reads κύριος, ὁ ⸀θεός, ὁ παντοκράτωρ with a sign on the word where RP has the pronoun (κύριος ὁ θεὸς ἡμῶν ὁ παντοκράτωρ); extract row rp:Rev.19.6:23 has no twin (twin: {"value": null, "tier": "MEASURED", "rule": "W1"}).
  - The row gives the three-verse count as MEASURED 'within 19:1-19:8' and names no witness. 19:6 is a sign verse and a difference verse (pmarks_Rev.json), and the count rests on the very word at the sign; section 8 rule 10 asks for SBLGNT's wording there.
disposition: correction
reason: The possessive the row counts stands in Rev_rp.txt at 19:1, 19:5 and 19:6 within 19:1-19:8 and in Rev_sbl.txt at 19:1 and 19:5 only (my sweep of both files); rp:Rev.19.6:23 (P-1GP) has no twin in the extract, and pmarks_Rev.json lists 19:6 among its differences. The row gave the three-verse count as found 'within 19:1-19:8' and named no witness, at a verse where the editions differ on that very word. Correction 15 names RP as the witness of the count and adds, in its own sentence, what Rev_sbl.txt prints at 19:6. The lens's single sentence under MEASURED is not used because it would credit m_w8.py with a sweep of SBLGNT that I cannot confirm that script made. Does a boundary rest on the word? No: the count is offered as a tie between the call of 19:5 and the answer of 19:6 inside the row, and neither edge (19:4/19:5, 19:8/19:9) is argued from it. L2O raised no finding on the count; that difference is ruled in layer_rulings.

finding: L2O-W8-010
by: L2O
kind: CONCERN
field: observed_substrate_signals
objection:
  - Rev_rp.txt Rev.19.6 ends: κύριος ὁ θεὸς ἡμῶν ὁ παντοκράτωρ.
  - rev_device_inventory.json kyrios_ho_theos_ho_pantokrator: verses_rp Rev.4.8, Rev.21.22; verses_sbl adds Rev.19.6 (EXTRACTED); pantokrator_any lists Rev.19.6 in both witnesses (EXTRACTED)
  - '(SBLGNT, not RP)' is true of the family's word sequence only; RP prints the title at 19:6 with a possessive between its words, so the bare signal can read as RP lacking the title
disposition: for_fable_end_review
reason: W8-011 lists the signal 'PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)'. The label reports the inventory correctly: rev_device_inventory.json gives the three-word title sequence at 19:6 for SBLGNT only, because RP prints a possessive between its words (rp:Rev.19.6:23, P-1GP, with no twin). The lens's concern is that the bare label can be read as RP lacking the title at 19:6. The label states no false fact, and rewording it changes none, so OW-40 sends it to the end review and not to a correction. Correction 15 now tells the reader that the possessive at 19:6 is RP's and that Rev_sbl.txt prints none there. No edge rests on the signal. L2 raised nothing here. What would settle it: A class ruling on how a signal should label a family pair that stands in one edition only (the inventory's own constant is PANTOKRATOR_TITLE_SBL_ONLY_PAIRS), applied to every such signal in the book.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W8-018
verses: Rev.19.5-Rev.19.8
finding: boundary_rationale: m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6 within 19:1-19:8 (MEASURED)
what: DISAGREEMENT
ruling: upheld
reason: Both lenses mark the claim HOLDS against the layer; L2 alone raised that the count names no witness. L2 is upheld: rp:Rev.19.6:23 (P-1GP) has no twin, and Rev_sbl.txt has the possessive at 19:1 and 19:5 only within 19:1-19:8. Correction 15. No boundary rests on the word.
