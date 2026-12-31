# W8-012, 19:9-19:10: what the first judge decided on this row

finding: L1-W8-015
by: L1
kind: CONCERN
field: device_notes
objection:
  - m_l1w8.py: the command to write stands at 1:11 1:19 2:1 2:8 2:12 2:18 3:1 3:7 3:14 14:13 19:9 21:5 (MEASURED, reproducing the row); book_strategy_Rev.md §8 rule 7 names 'the one seated on the throne (the text's words at 21:5)', so the command is given by more than one speaker and does not single out Jesus (INFERRED)
  - m_l1w8.py: the refusal with the fellow-servant clause stands at 19:10 and 22:9 only, and the angel stem stands at 22:8 (MEASURED). The row's contested label meets rule 7 in form; its second candidate rests on a signal its own sweep shows is shared
disposition: for_fable_end_review
reason: W8-012 names its speaker 'contested (the angel or Jesus)' and quotes its signal, so §8 rule 7's form is met (contested, two candidates, the signal quoted). The lens asks whether the second candidate rests on a sound signal. The command to write, which the row says points to the speaker of chapters 1 to 3, stands in twelve verses, and at two of them the text gives another speaker: a voice from heaven at 14:13 and the one seated on the throne at 21:5 (both read from Rev_rp.txt by s03_verify.py). The refusal with the fellow-servant clause stands at 19:10 and 22:9 (the row's own count). Choosing between candidate speakers is adjudicating a divided reading (rule 7 itself lists 19:9-19:10 among its contested places), and a BOSS ruling may not do that or identify a figure. The row's label is honest as it stands and no edge rests on the speaker's name: the row opens on the speech formula at the head of 19:9 and ends at the parent seam before 19:11. L1F-W8-013 shares this ground. What would settle it: An end-review ruling on which two candidates rule 7's 'contested' should carry at 19:9-19:10, given the speaker's own words at 19:10; or a writer's restatement of the candidates with
a Greek signal for each.

finding: L1-W8-016
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - rev_device_inventory.json formulae.houtoi_hoi_logoi: family closure_control, verses_rp 19:9 (m_l1w8.py, EXTRACTED); the phrase is Οὗτοι οἱ λόγοι ἀληθινοὶ τοῦ θεοῦ εἰσιν (rp:Rev.19.9)
  - TOOLKIT.md device spine (verbatim from the inventory): a closing_candidate family, the true-words formula among them, is tested as the last verse of a unit; book_strategy_Rev.md device table (line 70) lists TRUE_WORDS at 21:5 and 22:6 only, and TRUE_WORDS_PAIRS has no hit in 17:1-19:11 (m2_l1w8.py, EXTRACTED). W8-012 quotes the phrase but does not test 19:9 as a possible last verse of the row before
disposition: dismissed
reason: The lens asks whether the true-words phrase in 19:9 should have been tested as a unit's last verse, since TOOLKIT.md says a closing_candidate family, 'the true-words formula' among them, 'is tested as the last verse of a unit, never as an opening'. Three facts answer it. In rev_device_inventory.json the closing-candidate pairs TRUE_WORDS_PAIRS are 21:5 and 22:6 only; 19:9 is listed under the control key houtoi_hoi_logoi (family closure_control), not as a pair of the closing family (re-read). The strategy's device-onset rule (§2, item d) names 19:9 as a verse where a beatitude opens a row because a speech formula stands at the head of its verse. And if 19:9 closed the hymn row, 19:10 would be left as a row of one verse whose opening words (he fell before 'his' feet) depend on the speaker of 19:9, with the parent seam directly after it. So the test, made here, comes out for the row as landed: 19:9 opens W8-012 on its formula and the phrase stands inside the row. The row is medium_low. Nothing remains open on this point.

finding: L1F-W8-013
by: L1F
kind: DEFECT
field: device_notes
objection:
  - W8-012 device_notes: 'Speaker: contested (the angel or Jesus) (INFERRED).' §8 rule 7 asks for contested 'with the two candidates' and for the signal of the Greek the row rests on.
  - Rev_rp.txt Rev.19.10: the self-naming the row quotes in part runs σύνδουλός σου εἰμὶ καὶ τῶν ἀδελφῶν σου τῶν ἐχόντων τὴν μαρτυρίαν Ἰησοῦ (rp:Rev.19.10) and goes on τῷ θεῷ προσκύνησον (rp:Rev.19.10): the speaker names Jesus in the third person and sends the worship to God (first-person verb at row rp:Rev.19.10:15, V-PAI-1S; parse_code tier REPORTED, src A:REV.csv; the reading is INFERRED).
  - The seer falls ἔμπροσθεν τῶν ποδῶν αὐτοῦ (rp:Rev.19.10), a pronoun that looks back to the speaker of 19:9, and the three uses of Καὶ λέγει μοι (rp:Rev.19.9) in 19:9 and 19:10 (s02_measure.py item c: twice in 19:9, once in 19:10) carry no stated subject and no signal of a new speaker between them (INFERRED). On the row's own one-speaker statement, the candidate Jesus is excluded by the signal the row quotes.
  - The write command the row gives for that candidate also stands outside chapters 1 to 3, at 14:13 and 21:5 (s02_measure.py item k, twelve verses, as the row lists them); who gives it there was not re-read by this lane. The refusal clause stands in two verses, 19:10 and 22:9 (item k), and the row itself notes the angel named at 22:8.
  - W8-012 strongest_rejected_alternative names a third candidate: 'reads the unnamed speaker of 19:9 as the voice from the throne'. That candidate is neither of the two in device_notes nor a member of rule 7's closed list, so the speaker statement and the rival do not agree on who the candidates are.
disposition: for_fable_end_review
reason: W8-012 names its speaker 'contested (the angel or Jesus)' and quotes its signal, so §8 rule 7's form is met (contested, two candidates, the signal quoted). The lens shows two weaknesses. First, in Rev_rp.txt 19:10 the speaker calls himself a fellow servant of the seer and of those who hold the testimony of Jesus and says to worship God (first-person verb rp:Rev.19.10:15, V-PAI-1S); he names Jesus in the third person, which tells against Jesus as the speaker of 19:10. Second, the rival paragraph names a third candidate, 'the voice from the throne', that is neither of the two in device_notes nor on rule 7's list as worded ('the one seated on the throne'). The lens calls this a defect, and the row's candidates are not consistent with each other. But the cure is to choose which candidates stand, and that is adjudicating a divided reading, which a BOSS ruling may not do; I cannot write an exact correction without choosing. No edge rests on the speaker's name. L1-W8-015 shares this ground. What would settle it: An end-review ruling on which two candidates rule 7's 'contested' should carry at 19:9-19:10, given the speaker's own words at 19:10; or a writer's restatement of the
candidates with a Greek signal for each.

finding: L2-W8-019
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - pmarks_Rev.json rp_paragraph_starts holds Rev.19.11 (s4_measure.py MARKS section), and the row discloses it: 'RP pilcrow at 19:11 per pmarks_Rev.json, the verse after this row (EXTRACTED).'. Section 8 rule 9: 'say what you conclude from each separately'; the row states the mark and draws no conclusion from it in any field.
disposition: for_fable_end_review
reason: §8 rule 9 asks a row to disclose the RP pilcrow on its first verse, each interior one and the one on the verse after its last, and to 'say what you conclude from each separately'. pmarks_Rev.json has RP paragraph starts at 18:4, 18:21 and 19:11 in this part's range (re-read). W8-012 discloses the pilcrow at 19:11, the verse after its last, truthfully, and adds no sentence saying what it concludes from it. Adding the missing sentence changes no fact, and it would be the writer's own judgement, which I cannot supply as an exact correction; OW-40 sends wording that changes no fact to the end review. The close 19:10/19:11 does not rest on the mark: it is a parent seam, and a first-person seeing verb stands at 19:11. L2-W8-006, L2-W8-012 and L2-W8-016 share this ground. What would settle it: One class ruling for the book on whether a bare, true disclosure meets rule 9 when the row draws nothing from the mark; or a writer's one-line conclusion for each mark.
