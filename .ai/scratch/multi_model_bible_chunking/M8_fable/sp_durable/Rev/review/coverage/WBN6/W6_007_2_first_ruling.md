# W6-007, 13:11-13:18: what the first judge decided on this row

finding: L1-W6-016
by: L1
kind: CONCERN
field: device_notes
objection:
  - rev_device_inventory.json citation_sweep_constants KAI_EDOTHE_PAIRS include 13:15 (s4_check.py); formulae kai_edothe positions_rp Rev.13.15 = sentence_start (s6_more.py)
  - Rev_rp.txt Rev.13.15 opens: Καὶ ἐδόθη αὐτῷ πνεῦμα δοῦναι τῇ εἰκόνι τοῦ θηρίου
  - book_strategy_Rev.md §2 line 51: KAI_EDOTHE 'evidence: row-internal'; W6-006 names the family at 13:5 and 13:7 and argues from it, W6-007 names neither the hit nor its status
disposition: correction
reason: KAI_EDOTHE_PAIRS in rev_device_inventory.json holds 13:15 with 13:5 and 13:7, the formula kai_edothe gives Rev.13.15 as sentence_start, and RP 13:15 opens with the same three words as 13:5 and 13:7. The string KAI_EDOTHE stands nowhere in W6-007 (asserted by work/s06_build.py), though W6-006 names and weighs the family at 13:5 and 13:7. The device list of the row is incomplete, one verse before the rival seam 13:15/13:16 that the row weighs. The span stands: line 51 of the strategy types the family as row-internal evidence. L1's two sentences are installed in device_notes (correction 34); correction 35 adds the family to observed_substrate_signals.

finding: L1F-W6-010
by: L1F
kind: CONCERN
field: device_notes
objection:
  - work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): rev_device_inventory.json citation_sweep_constants KAI_EDOTHE_PAIRS holds 13:15 as well as 13:5 and 13:7 (MEASURED); book_strategy_Rev.md section 2 table lists KAI_EDOTHE at '... 13:5 13:7 13:15 ...'. work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): Rev_rp.txt Rev.13.15 opens with the same three-word formula that opens 13:5 and 13:7, and the string KAI_EDOTHE occurs nowhere in W6-007 (MEASURED).
  - The device stands inside the row's span, one verse before the rival seam 13:15/13:16 that the row weighs, and goes unnamed in device_notes and observed_substrate_signals, although W6-006 names and weighs the same family at 13:5 and 13:7. It is an evidence family (row-internal in the strategy's table), so the span stands; the device list is incomplete.
disposition: correction
reason: KAI_EDOTHE_PAIRS in rev_device_inventory.json holds 13:15 with 13:5 and 13:7, the formula kai_edothe gives Rev.13.15 as sentence_start, and RP 13:15 opens with the same three words as 13:5 and 13:7. The string KAI_EDOTHE stands nowhere in W6-007 (asserted by work/s06_build.py), though W6-006 names and weighs the family at 13:5 and 13:7. The device list of the row is incomplete, one verse before the rival seam 13:15/13:16 that the row weighs. The span stands: line 51 of the strategy types the family as row-internal evidence. L1F's sentence is the first of the two installed (correction 34, L1's text, which adds the strategy's typing). L1F also noted the gap in observed_substrate_signals; correction 35 closes it.

finding: L2O-W6-028
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.13.12 τὴν ἐξουσίαν τοῦ πρώτου θηρίου πᾶσαν ποιεῖ ἐνώπιον αὐτοῦ (rp:Rev.13.12): the genitive the row quotes depends on the noun for authority, and the relation the verse states is the preposition at token 8
  - lemma row G1799, lexicon.abbott_smith and lexicon.tbesg (REPORTED): 'before, in the presence of'; lexicon.lsj (REPORTED): 'face to face', 'in person'; none of the three entries gives 'on behalf of'
  - the row's own strongest_rejected_alternative says the second beast 'acts in its presence' at the same verse
disposition: correction
reason: 'Works on behalf of' is not what the verse says. RP 13:12 has the second beast exercise the first beast's authority and names the relation with the preposition at token 8 (rp:Rev.13.12:8, G1799, REPORTED; the SBLGNT twin has the same word). The lemma row G1799 stores three lexicon entries (Abbott-Smith by K_AS_STRONG, TBESG, LSJ), each REPORTED and each that lexicon's own claim; the string 'behalf' occurs nowhere in that lemma row (work/s05_layer_rows.py), and TBESG's gloss column reads 'before'. The row's own rival field says 'in its presence' at the same verse, so the row disagreed with itself. L2 did not test this sentence, and L1F ran before the extract was installed. Correction 32 replaces the gloss with the text's own words. No boundary rests on this word; the sentence is about the row's inner coherence.

finding: L2O-W6-029
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.13.15: the second beast is only the recipient, token 2; the subject named for the two verbs that follow is ἡ εἰκὼν τοῦ θηρίου (rp:Rev.13.15), in λαλήσῃ ἡ εἰκὼν τοῦ θηρίου, καὶ ποιήσῃ (rp:Rev.13.15)
  - word row rp:Rev.13.15:2: parse P-DSN (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.13.15:13: parse N-NSF (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.13.15:17: parse V-AAS-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.13.16:1: parse V-PAI-3S (tier REPORTED, src A:REV.csv)
  - 13:16 has no expressed subject, so 'the subject of 13:16 is the subject of 13:12-13:15' is a reading that 13:15 does not support as written; it is the ground on which the rival at 13:15/13:16 is declined
disposition: correction
reason: The rival at 13:15/13:16 is declined because 'the subject of 13:16 is the subject of 13:12-13:15'. In 13:15 the second beast is the recipient (rp:Rev.13.15:2, P-DSN) and the noun in the nominative is the image (rp:Rev.13.15:13, N-NSF), with two third-singular subjunctives (rp:Rev.13.15:11 and rp:Rev.13.15:17, V-AAS-3S); 13:16 opens with a third-singular verb and no expressed subject (rp:Rev.13.16:1, V-PAI-3S). All REPORTED, and the SBLGNT twins agree in case and number. L2 returned UNAVAILABLE because the layer has no syntax, and that is right as far as it goes: the layer cannot say who the subject of 13:16 is. L2O is right that the row's flat statement passes over a nominative that 13:15 names. Correction 33 makes the row say that it reads the subject as the beast of 13:12-13:14 and names the image as the subject expressed last before it. It chooses no reading of 13:15 or 13:16; who acts there stays the row's INFERRED reading. No seam of the part rests on it: the rival is inside the row.
