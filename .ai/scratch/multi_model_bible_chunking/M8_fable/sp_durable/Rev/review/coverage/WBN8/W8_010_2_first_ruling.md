# W8-010, 19:1-19:4: what the first judge decided on this row

finding: L1-W8-012
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md line 255 (boundary risk 'A hymn split from the scene it closes'): the ten listed hymns have verse-after 19:9 for one of them, and 'Hardest: ... 19:1-19:8, whose four speech introductions (19:1 19:4 19:5 19:6) make four turns in one scene' (EXTRACTED)
  - book_strategy_Rev.md §2 ruling 3 (line 87) and §6 Granularity (line 229): a hymn stays in the row of the scene it answers unless its introduction verse opens it and a narrative verb closes the scene after it
  - W8-010 rejects the 19:1-19:8 rival on INFERRED grounds only and does not weigh the strategy's own 'four turns in one scene'; the amen-response at 19:4 (AMEN_PAIRS 19:4, EXTRACTED) is the split's one rule-6 signal
disposition: dismissed
reason: I weighed the concern and keep the seam at 19:4/19:5. Against it: §7 calls 19:1-19:8 the hardest hymn passage because its four speech introductions (19:1 19:4 19:5 19:6) 'make four turns in one scene', and §2 ruling 3 keeps a hymn in the row of the scene it answers. For it: two of rule 6's three end signals stand exactly here, 'an amen or a response by another group' at 19:4 (AMEN_PAIRS holds 19:4 in rev_device_inventory.json, re-read) and 'a narrative verb with a new subject' at 19:5, where a voice comes out from the throne; and each row opens at a speech-introduction verse (19:1; 19:5), as rule 6 asks of a hymn row. §7 says none of these is pre-decided. The lens says the amen is 'the split's one rule-6 signal'; the new subject with its narrative verb at 19:5 is a second. Both rows are medium_low and W8-010 names the one-row reading as its rival. Nothing is wrong enough to order a merge. Full weighing in seam_decision_19_4_19_5.

finding: L2-W8-017
by: L2
kind: CONCERN
field: device_notes
objection:
  - Word-study extract: rp:Rev.19.3:1 parse_code ADV (tier REPORTED, src A:REV.csv) and its twin sbl:Rev.19.3:1 parse_code A- ----ASN- (tier REPORTED, src B:87-Re-morphgnt.txt). The two editions parse the identical form δεύτερον differently, an adverb against an accusative neuter singular adjective; I cite both, they disagree, and I choose neither (LAYER RULES; listed in end_review).
  - Neither parsing is a nominative, and the verb is singular in RP, εἴρηκεν (rp:Rev.19.3:2, V-RAI-3S-ATT), and plural in SBLGNT, ⸀εἴρηκαν (sbl:Rev.19.3:2, V- 3XAI-P--). The WEB's 'A second said' (web:Rev.19.3, found by rev_lib.web_quote_found) makes the word a subject. The row quotes the WEB and says 'whether a second voice or a second saying is meant stays open (INFERRED)' without giving the number of either verb or the form of the word; the layer now reports both, and neither parsing supports a new speaker as subject. rev_web_departures.v1.json does not list 19:3.
disposition: for_fable_end_review
reason: A parse disagreement: the identical form at 19:3 is coded ADV on the RP side (rp:Rev.19.3:1, src A:REV.csv) and A- ----ASN- on the SBLGNT side (sbl:Rev.19.3:1, src B:87-Re-morphgnt.txt); the two word rows are twins (rule W1). Neither code is a nominative, so neither parsing makes the word the subject of the verb that follows, which is singular in RP (rp:Rev.19.3:2, V-RAI-3S-ATT) and plural in SBLGNT (sbl:Rev.19.3:2, V- 3XAI-P--; the two verb rows are not twins because the editions print different forms). The WEB's 'A second said' reads the word as a subject; the row quotes RP, discloses the WEB wording as rule 10 asks, and says the question 'stays open'. The owner's rule sends every disagreement between the two editions' parsings to the end review, and a row may not cite the layer (§8 rule 3: no morphology layer is staged for writers), so I install no text. No boundary rests on the word: it lies inside W8-010, whose edges are the hearing formula at 19:1 and the amen of 19:4. L2O-W8-009 shares this ground and differs on the remedy; that difference is ruled in layer_rulings. What would settle it: The end review's handling of the parse disagreement at rp:Rev.19.3:1 /
sbl:Rev.19.3:1. If either code is accepted the word is not a subject, and the row's note could then say that a second speaker rests on the WEB's rendering and not on the Greek.

finding: L2O-W8-009
by: L2O
kind: CONCERN
field: device_notes
objection:
  - word study extract rp:Rev.19.3:1 parse_code ADV (REPORTED, A:REV.csv); sbl:Rev.19.3:1 parse_code 'A- ----ASN-' (REPORTED, B:87-Re-morphgnt.txt): identical form, two parsings (end_review)
  - rp:Rev.19.3:2 V-RAI-3S-ATT (REPORTED, A:REV.csv); sbl:Rev.19.3:2 'V- 3XAI-P--' (REPORTED, B:87-Re-morphgnt.txt)
  - Rev_web_clean.txt Rev.19.3 holds 'A second said' (analyze.py); §8 rule 10 asks the row to argue from the Greek where the WEB departs in speaker; the row leaves a second-voice reading open on the WEB wording alone
disposition: for_fable_end_review
reason: A parse disagreement: the identical form at 19:3 is coded ADV on the RP side (rp:Rev.19.3:1, src A:REV.csv) and A- ----ASN- on the SBLGNT side (sbl:Rev.19.3:1, src B:87-Re-morphgnt.txt); the two word rows are twins (rule W1). Neither code is a nominative, so neither parsing makes the word the subject of the verb that follows, which is singular in RP (rp:Rev.19.3:2, V-RAI-3S-ATT) and plural in SBLGNT (sbl:Rev.19.3:2, V- 3XAI-P--; the two verb rows are not twins because the editions print different forms). The WEB's 'A second said' reads the word as a subject; the row quotes RP, discloses the WEB wording as rule 10 asks, and says the question 'stays open'. This lens offers a replacement for the row's note that cites both parse codes. The owner's rule sends every disagreement between the two editions' parsings to the end review, and a row may not cite the layer (§8 rule 3: no morphology layer is staged for writers), so I install no text. No boundary rests on the word: it lies inside W8-010, whose edges are the hearing formula at 19:1 and the amen of 19:4. L2-W8-017 shares this ground and offered no correction. What would settle it: The end review's handling of the parse
disagreement at rp:Rev.19.3:1 / sbl:Rev.19.3:1. If either code is accepted the word is not a subject, and the row's note could then say that a second speaker rests on the WEB's rendering and not on the Greek.
