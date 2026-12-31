# W8-006, 18:9-18:10: what the first judge decided on this row

finding: L1-W8-006
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt 18:8: m2_l1w8.py token scan finds no second-person-shaped token (MEASURED); its verbs and pronouns speak of the city in the third person (INFERRED). The last second-person form before the seam is δότε (rp:Rev.18.7) (INFERRED)
  - Rev_rp.txt 18:9 opens Καὶ κλαύσουσιν καὶ κόψονται ἐπ’ αὐτὴν οἱ βασιλεῖς τῆς γῆς (rp:Rev.18.9): a new subject with its own verbs, so no change of person stands at 18:8/18:9 (INFERRED)
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. A change of grammatical person is one of rule 6's end signals, and W8-006 claimed it as its onset signal ('addressed in the second person', 'a change of person'); the seam does not have it. Correction 8 removes the first phrase and replaces the second with a new subject whose verbs stay in the third person. This lens's own replacement would add a quotation from 18:7; L1F-W8-007's was installed because it adds no ref token and no Greek the row had not already quoted. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1F-W8-007, L2-W8-007 and L2O-W8-006 share this ground.

finding: L1-W8-007
by: L1
kind: DEFECT
field: observed_substrate_signals
objection:
  - Same bytes as L1-W8-006: Rev_rp.txt 18:8 carries no second-person-shaped token (m2_l1w8.py, MEASURED), so the signal 'change of person at 18:9' is not at the seam
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006's signal 'change of person at 18:9' repeats in the signal list the claim that correction 8 removes from the rationale. Correction 9 replaces it with 'new subject at 18:9'. This lens's 'new subject with verbs of weeping at 18:9' says the same; the shorter label was installed. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1F-W8-008, L2-W8-008 and L2O-W8-007 share this ground.

finding: L1-W8-008
by: L1
kind: DEFECT
field: device_notes
objection:
  - t3_ruling_t3b.json writer_brief_bindings[1]: write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; W8-006 writes 'no SBLGNT sign'
  - pmarks_Rev.json sbl_variant_sites: no site at 18:9 or 18:10 (m_l1w8.py, EXTRACTED), so the denial itself is true
disposition: for_fable_end_review
reason: t3_ruling_t3b.json writer_brief_bindings[1] allows a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'. W8-006 device_notes writes 'no SBLGNT sign'. The fact is right: pmarks_Rev.json records no sign verse at 18:9 or 18:10 (re-read). Only the spelling of the bound form differs, and replacing it changes no fact, so OW-40 routes it to the end review and not to a correction. No edge rests on it. L2-W8-009 shares this ground. What would settle it: A class ruling on whether 'no SBLGNT sign' is an accepted spelling of the bound form 'no SBL sign'; if it is not, one mechanical replacement across the book.

finding: L1F-W8-007
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - W8-006 boundary_rationale says of 18:8 'addressed in the second person (INFERRED)' and of 18:9 'a change of person (INFERRED)'.
  - W8_word_study.v1.jsonl rp word rows (parse_code tier REPORTED, src A:REV.csv): the last second-person verb before 18:9 is δότε (rp:Rev.18.7; row rp:Rev.18.7:6, V-2AAM-2P); 18:8 has ἥξουσιν (rp:Rev.18.8; row rp:Rev.18.8:5, V-FAI-3P) and κατακαυθήσεται (rp:Rev.18.8; row rp:Rev.18.8:17, V-FPI-3S); 18:9 has κλαύσουσιν (rp:Rev.18.9; row rp:Rev.18.9:1, V-FAI-3P) and κόψονται (rp:Rev.18.9; row rp:Rev.18.9:3, V-FDI-3P). The two pronouns of 18:8 are third person as well (rows rp:Rev.18.8:8, P-GSF, and rp:Rev.18.8:25, P-ASF).
  - No second-person form stands in Rev.18.8, so the verse is not addressed in the second person, and third-person future verbs stand on both sides of 18:8/18:9: the person does not change there. A change of grammatical person is an end signal of §8 rule 6 that this seam cannot claim; what 18:9 brings is a new group as subject (the parse labels are REPORTED from the layer; the reading is INFERRED).
  - The seam itself is the strategy's (§6 gives 18:4-18:8 as an audition example and the target divides the laments by their refrains); the defect is in the stated signal. The row's second rival ('A second rival joins 18:9-18:10 to the voice of 18:4') gains the continuity of the futures as evidence the row does not weigh.
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006 said of 18:8 'addressed in the second person' and of 18:9 'a change of person'; neither is in the Greek at this seam, and a change of person is a rule 6 end signal the seam cannot claim. Correction 8 installs this lens's exact text, copied by script from the lens file; its `old` matched once. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-006, L2-W8-007 and L2O-W8-006 share this ground.

finding: L1F-W8-008
by: L1F
kind: DEFECT
field: observed_substrate_signals
objection:
  - W8-006 observed_substrate_signals: 'change of person at 18:9'. Same fact as finding L1F-W8-007, at its second locus in the row.
  - W8_word_study.v1.jsonl rp word rows (parse_code tier REPORTED, src A:REV.csv): the last second-person verb before 18:9 is δότε (rp:Rev.18.7; row rp:Rev.18.7:6, V-2AAM-2P); 18:8 has ἥξουσιν (rp:Rev.18.8; row rp:Rev.18.8:5, V-FAI-3P) and κατακαυθήσεται (rp:Rev.18.8; row rp:Rev.18.8:17, V-FPI-3S); 18:9 has κλαύσουσιν (rp:Rev.18.9; row rp:Rev.18.9:1, V-FAI-3P) and κόψονται (rp:Rev.18.9; row rp:Rev.18.9:3, V-FDI-3P).
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006's signal 'change of person at 18:9' repeats in the signal list the claim that correction 8 removes from the rationale. Correction 9 replaces it with 'new subject at 18:9'. This lens's 'new group as subject at 18:9' says the same; the shorter label was installed. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-007, L2-W8-008 and L2O-W8-007 share this ground.

finding: L2-W8-007
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.18.8: the verse's finite verbs are ἥξουσιν and κατακαυθήσεται; word-study extract rows rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), tier REPORTED, src A:REV.csv: third-person futures. No rp word row of Rev.18.8 carries a second-person parse code (s7_build.py scan of all 26 rows of the verse).
  - Rev_rp.txt Rev.18.9: Καὶ κλαύσουσιν καὶ κόψονται ἐπ’ αὐτὴν οἱ βασιλεῖς τῆς γῆς; extract rows rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P): third-person futures again. Person and tense run on across 18:8/18:9; what is new at 18:9 is the subject.
  - The last second-person form before the seam is δότε at 18:7 (extract row rp:Rev.18.7:6, V-2AAM-2P).
  - The row's onset warrant says the clause of 18:8 is 'addressed in the second person' and that 18:9 brings 'a change of person'. Neither is in the Greek at this seam, so the one grammatical signal the row offers for its onset is not there; the seam rests on the new subject alone (no speech formula at 18:9, as the row says).
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. So the one grammatical signal W8-006 offered for its onset is not in the Greek. Correction 8 removes it. This lens's replacement states the same facts; L1F-W8-007's was installed because it changes the fewest words and keeps the row's sentence frame. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-006, L1F-W8-007 and L2O-W8-006 share this ground.

finding: L2-W8-008
by: L2
kind: DEFECT
field: observed_substrate_signals
objection:
  - Rev_rp.txt Rev.18.8: the verse's finite verbs are ἥξουσιν and κατακαυθήσεται; word-study extract rows rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), tier REPORTED, src A:REV.csv: third-person futures. No rp word row of Rev.18.8 carries a second-person parse code (s7_build.py scan of all 26 rows of the verse).
  - Rev_rp.txt Rev.18.9: Καὶ κλαύσουσιν καὶ κόψονται ἐπ’ αὐτὴν οἱ βασιλεῖς τῆς γῆς; extract rows rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P): third-person futures again. Person and tense run on across 18:8/18:9; what is new at 18:9 is the subject.
  - The signal 'change of person at 18:9' repeats the claim of finding L2-W8-007.
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006's signal 'change of person at 18:9' repeats in the signal list the claim that correction 8 removes from the rationale. Correction 9 replaces it with 'new subject at 18:9'. The text installed is this lens's and L2O-W8-007's. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-007, L1F-W8-008 and L2O-W8-007 share this ground.

finding: L2-W8-009
by: L2
kind: CONCERN
field: device_notes
objection:
  - t3_ruling_t3b.json writer_brief_bindings: 'write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent''. The row writes 'pmarks_Rev.json records no SBLGNT sign anywhere in this row'. The fact is right (no sbl_variant_sites key in 18:9-18:10, s4_measure.py) and check_marks.py is GREEN; only the form differs.
disposition: for_fable_end_review
reason: t3_ruling_t3b.json writer_brief_bindings[1] allows a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'. W8-006 device_notes writes 'no SBLGNT sign'. The fact is right: pmarks_Rev.json records no sign verse at 18:9 or 18:10 (re-read). Only the spelling of the bound form differs, and replacing it changes no fact, so OW-40 routes it to the end review and not to a correction. No edge rests on it. L1-W8-008 shares this ground. What would settle it: A class ruling on whether 'no SBLGNT sign' is an accepted spelling of the bound form 'no SBL sign'; if it is not, one mechanical replacement across the book.

finding: L2O-W8-006
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.18.8: Διὰ τοῦτο ἐν μιᾷ ἡμέρᾳ ἥξουσιν αἱ πληγαὶ αὐτῆς, θάνατος καὶ πένθος καὶ λιμός, καὶ ἐν πυρὶ κατακαυθήσεται, ὅτι ἰσχυρὸς κύριος ὁ θεὸς ὁ κρίνας αὐτήν.
  - Rev_rp.txt Rev.18.9: Καὶ κλαύσουσιν καὶ κόψονται ἐπ’ αὐτὴν οἱ βασιλεῖς τῆς γῆς οἱ μετ’ αὐτῆς πορνεύσαντες καὶ στρηνιάσαντες, ὅταν βλέπωσιν τὸν καπνὸν τῆς πυρώσεως αὐτῆς,
  - word study extract: rp:Rev.18.8:5 V-FAI-3P, rp:Rev.18.8:17 V-FPI-3S, rp:Rev.18.9:1 V-FAI-3P, rp:Rev.18.9:3 V-FDI-3P (REPORTED, A:REV.csv); no second-person verb in RP 18:8 (build.py assertion); second-person plural verbs in RP 18:7: rp:Rev.18.7:6
  - the row offers 'a change of person' at 18:8/18:9 as the seam signal (§8 rule 6); both verses carry third-person finite verbs, so that signal is absent and only the new subject remains
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006 offered 'a change of person' as its seam signal, and that signal is absent; only the new subject remains. Correction 8 says so. This lens's replacement cites the word-study extract inside the row; §8 rule 3 says no morphology layer is staged for writers and a grammatical label in a row is INFERRED, so the row text does not cite the layer and the layer check stays in this ruling. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-006, L1F-W8-007 and L2-W8-007 share this ground.

finding: L2O-W8-007
by: L2O
kind: DEFECT
field: observed_substrate_signals
objection:
  - word study extract rp:Rev.18.8:5 V-FAI-3P, rp:Rev.18.8:17 V-FPI-3S, rp:Rev.18.9:1 V-FAI-3P (REPORTED, A:REV.csv)
  - the signal 'change of person at 18:9' names a change the Greek does not make
disposition: correction
reason: In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth. W8-006's signal 'change of person at 18:9' repeats in the signal list the claim that correction 8 removes from the rationale. Correction 9 replaces it with 'new subject at 18:9'. The text installed is this lens's and L2-W8-008's. The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9. L1-W8-007, L1F-W8-008 and L2-W8-008 share this ground.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W8-007
  - L2O-W8-006
verses: Rev.18.9-Rev.18.10
finding: boundary_rationale: addressed in the second person (INFERRED)
what: DISAGREEMENT
ruling: upheld
reason: Both lenses mark the claim CONFLICTS and differ only in the replacement text. No word row of 18:8 carries a second-person code; rp:Rev.18.7:6 (V-2AAM-2P) is the last second-person verb. L1F-W8-007's text is installed (correction 8): it adds no token and does not cite the layer inside the row, as L2O's would.
