# W8-007, 18:11-18:16: what the first judge decided on this row

finding: L1-W8-009
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W8-007 places all of 18:17 in the next row because 'its larger part' belongs to the third group, a proportion reason; book_strategy_Rev.md §8 rule 14: length and balance are never reasons
  - book_strategy_Rev.md §6 over-split risks (line 231): the three laments of 18:9-18:19 'which their woe refrains (18:10 18:16 18:19) divide into rows'; WOE_PAIRS 18:10 18:16 18:19 (rev_device_inventory.json citation_sweep_constants, m2_l1w8.py, EXTRACTED)
disposition: correction
reason: Rev_rp.txt prints two sentences in 18:17: the first ends at a full stop after its seventh word and completes the merchants' cry of 18:16, and the second opens with the shipmasters and runs on into 18:18. Rev_sbl.txt divides the verse at the same word, and pmarks_Rev.json records neither a sign nor a difference at 18:17, so no edition difference bears on the point. W8-007 said all of 18:17 goes with the next row because 'its larger part' belongs to the third group: a proportion, which rule 14 bars ('Length and balance are never reasons'). Correction 10 replaces the proportion with the sentence division the bytes show ('its second sentence'). This lens's replacement also cites the strategy's refrain division; that ground is true and is what decides the seam, and it is recorded in seam_decision_18_16_18_17 rather than added to the row. L1F-W8-009 and L2-W8-010 share this ground.

finding: L1F-W8-009
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W8-007 strongest_rejected_alternative: 'It is not taken because 18:17 cannot be divided, and its larger part, from' ... 'onward, belongs to the third group (INFERRED).'
  - book_strategy_Rev.md §8 rule 14: 'Length and balance are never reasons.' Which side an undivided verse joins is argued here from the size of its parts.
  - Rev_rp.txt Rev.18.17 prints two sentences: ὅτι μιᾷ ὥρᾳ ἠρημώθη ὁ τοσοῦτος πλοῦτος (rp:Rev.18.17) ends at a full stop (the seventh token of the verse line), and the second opens Καὶ πᾶς κυβερνήτης (rp:Rev.18.17) and is not closed inside the verse, whose last word ἔστησαν (rp:Rev.18.17) is followed by a comma (MEASURED for the stops, s03_detail.py TOKEN INDEX; the reading is INFERRED). The text signal is that the second sentence names the new group and runs on into 18:18.
disposition: correction
reason: Rev_rp.txt prints two sentences in 18:17: the first ends at a full stop after its seventh word and completes the merchants' cry of 18:16, and the second opens with the shipmasters and runs on into 18:18. Rev_sbl.txt divides the verse at the same word, and pmarks_Rev.json records neither a sign nor a difference at 18:17, so no edition difference bears on the point. W8-007 argued which side the undivided verse joins from the size of its parts ('its larger part'), and §8 rule 14 says 'Length and balance are never reasons'. Correction 10 installs this lens's exact text, 'its second sentence', which states the division Rev_rp.txt prints. The seam is kept; seam_decision_18_16_18_17. L1-W8-009 and L2-W8-010 share this ground.

finding: L2-W8-010
by: L2
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.18.16 ends καὶ λίθῳ τιμίῳ καὶ μαργαρίταις and Rev.18.17 opens with a subordinate clause, ὅτι μιᾷ ὥρᾳ ἠρημώθη ὁ τοσοῦτος πλοῦτος, which completes the cry of 18:16; the next sentence starts inside the verse at Καὶ πᾶς κυβερνήτης. The seam 18:16/18:17 therefore cuts a dependent clause from its cry: the Greek tells against the seam at the verse line. The row discloses the straddle.
  - The other two laments keep the one-hour clause in the refrain verse: ὅτι μιᾷ ὥρᾳ ἦλθεν ἡ κρίσις σου at 18:10 and ὅτι μιᾷ ὥρᾳ ἠρημώθη at 18:19 (s4_measure.py: the phrase stands at 18:10, 18:17, 18:19).
  - The row rejects the rival 18:11-18:17 because the verse's 'larger part' belongs to the third group; that is a reason of length (rule 14). A Greek signal for the new start inside 18:17 that the row does not cite: the group verb is future at 18:15, στήσονται (extract row rp:Rev.18.15:9, V-FDI-3P), and aorist at 18:17, ἔστησαν (extract row rp:Rev.18.17:25, V-2AAI-3P), tier REPORTED.
disposition: correction
reason: Rev_rp.txt prints two sentences in 18:17: the first ends at a full stop after its seventh word and completes the merchants' cry of 18:16, and the second opens with the shipmasters and runs on into 18:18. Rev_sbl.txt divides the verse at the same word, and pmarks_Rev.json records neither a sign nor a difference at 18:17, so no edition difference bears on the point. The lens is right on each point: the first sentence of 18:17 completes the cry of 18:16, the other two laments keep their one-hour clause in the refrain verse (my sweep: the phrase stands at 18:10, 18:17, 18:19), and 'its larger part' is a reason of length, barred by rule 14. Correction 10 removes the length reason. The lens's uncited signal is confirmed in the extract: the third group's verb rp:Rev.18.17:25 is an aorist (V-2AAI-3P) where the merchants' rp:Rev.18.15:9 is a future (V-FDI-3P); it supports the row's reading of the second sentence and is recorded in the seam decision, not written into the row. The Greek does not settle which verse seam is better, and the seam is kept on the strategy's refrain division: seam_decision_18_16_18_17. L1-W8-009 and L1F-W8-009 share the ground about 'larger part'.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W8-010
verses: Rev.18.11-Rev.18.16
finding: strongest_rejected_alternative: and its larger part, from
what: DISAGREEMENT
ruling: upheld
reason: L2 alone raised that the Greek does not settle 18:16/18:17 and that 'larger part' is a reason of length. Upheld as to the wording (correction 10). The extract confirms the lens's signal: rp:Rev.18.17:25 V-2AAI-3P against rp:Rev.18.15:9 V-FDI-3P. The seam is kept: seam_decision_18_16_18_17.
