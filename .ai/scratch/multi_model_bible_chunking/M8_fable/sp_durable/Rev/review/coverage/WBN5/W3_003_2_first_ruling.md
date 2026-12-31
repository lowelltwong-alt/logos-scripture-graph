# W3-003, 5:1-5:10: what the first judge decided on this row

finding: L1-W3-007
by: L1
kind: DEFECT
field: device_notes
objection:
  - rev_web_departures.v1.json departure_list entry Rev.5.10, disclosure_line, equals this sentence byte for byte (MEASURED by check_l1.py).
  - book_strategy_Rev.md §8 rule 3: "Every count, mark claim, device claim, witness reading and denial carries its tier word" and "A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED".
  - The copied sentence states two witness readings and person labels (3pl in RP; SBLGNT agreeing in person) and an instruction, with no tier word and no source, in the row's own voice; the register member flagged its words "signs at the noun and at the verb mark" (mark_as_agent, triage).
disposition: fixup_order
reason: Upheld on §8 rule 3: the disclosure_line of rev_web_departures.v1.json at Rev.5.10 stands verbatim once in W3-003 device_notes (s4_measure.py) with no tier word, no file and no verse. The line stays verbatim; a sentence beside it names its source.

finding: L1F-W3-008
by: L1F
kind: CONCERN
field: device_notes
objection:
  - W3-003 device_notes: 'Words-of-Jesus layer: considered, and no words in this row are assigned to Jesus, since the Lamb speaks no words in 5:6-5:10 (INFERRED).' The reason makes the Lamb's silence decide whether words of Jesus stand in the row, which carries, in the row's own voice and at the tier INFERRED, an identification of the figure the text names ἀρνίον (rp:Rev.5.6).
  - book_strategy_Rev.md line 280 (§8 rule 5): 'In your own voice, name figures by the text's words (the woman, the beast from the sea, the great city) and identify none with a person, institution, period or doctrine.'
  - Rev_rp.txt 4:1-5:14: skeleton tokens beginning with the stem of the name Jesus: 0; with the stem of the title Christ: 0 (MEASURED by s3_probe.py through rev_lib's skeleton).
  - The other three rows word the same sentence without the tie: W3-002 'since the speakers named are the creatures and the elders'; W3-001 rests on the words the text gives the voice of 4:1; W3-004 gives no reason.
disposition: for_fable_end_review
reason: The finding touches §8 rule 5 (identifying a figure): the sentence ties the words-of-Jesus denial to the silence of the Lamb. This ruling identifies no figure and orders no wording on that point; it is routed to the end review.

finding: L2-W3-007
by: L2
kind: DEFECT
field: boundary_evidence_refs
objection:
  - W3-003 boundary_evidence_refs[7]: rp:Rev.5.7 [QUOTE] Καὶ ἦλθεν, καὶ εἴληφεν narrates the taking of the scroll, per Rev_rp.txt (EXTRACTED).
  - No word of 5:7 names the scroll: of the 12 word rows of Rev.5.7 in each witness, none carries the lexeme key G0975, the key of rp:Rev.5.8:4 and rp:Rev.5.1:10 (s3_layer.py, measures). The verb rp:Rev.5.7:3 (V-2RAI-3S, lemma key G2983, TBESG gloss column 'to take', REPORTED) has no object in the verse in either witness; the object is read from 5:8. The entry states the object at EXTRACTED.
  - W3-003 boundary_evidence_refs[8] gives an interpretive reading ('takes up the act of 5:7') the tier EXTRACTED: rp:Rev.5.8 [QUOTE] Καὶ ὅτε ἔλαβεν τὸ βιβλίον takes up the act of 5:7, and the creatures and elders ἔπεσον, per Rev_rp.txt (EXTRACTED).
  - The same row's strongest_rejected_alternative gives that reading INFERRED: A third rival, a seam at 5:7/5:8 with the falling and the song as a row of their own, is rejected because Καὶ ὅτε ἔλαβεν τὸ βιβλίον (rp:Rev.5.8) takes up the act of Καὶ ἦλθεν, καὶ εἴληφεν (rp:Rev.5.7), and that seam would part the song from the question it answers (INFERRED)
  - W3-003 boundary_evidence_refs[11] carries two tier words in one sentence, INFERRED and EXTRACTED, against convention C9 (one tier word): rp:Rev.5.9 [QUOTE] καὶ ἠγόρασας τῷ θεῷ ἡμᾶς carries a first person plural object, a person label that is INFERRED (EXTRACTED) per Rev_rp.txt.
disposition: fixup_order
reason: Upheld: no word of Rev.5.7 carries key G0975 in either witness and neither verse line holds the noun's stem (s4_measure.py), so entry [7] states at EXTRACTED an object the verse does not print; entry [8] gives at EXTRACTED a reading the row's strongest_rejected_alternative gives INFERRED; entry [11] carries two tier words.

finding: L2-W3-008
by: L2
kind: CONCERN
field: device_notes
objection:
  - W3-003 device_notes holds, byte for byte, the disclosure_line of rev_web_departures.v1.json departure_list[1] (ref Rev.5.10): 'RP has a 3pl object pronoun and a 3pl verb where the WEB has 'us' and 'we'; SBLGNT agrees with RP in person (signs at the noun and at the verb mark other wording). Quote RP and argue from the third person.' (s2_analyze.py: verbatim membership True).
  - The first sentence states two witness readings and carries no tier word and no file name; the second is an instruction to a writer, left in the row. §8 rule 3 asks a tier word on every witness reading. The layer supports the verb's person at REPORTED (rp:Rev.5.10:10 V-FAI-3P; sbl:Rev.5.10:10 V- 3FAI-P--) and the pronoun's number at REPORTED (rp:Rev.5.10:2 P-APM, twin sbl:Rev.5.10:2 RP ----APM-); neither parse code has a person element for the pronoun.
disposition: fixup_order
reason: Upheld, as L1-W3-007.

finding: L2-W3-009
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W3-003 boundary_rationale: Onset, near side (5:1): the VISION formula Καὶ εἶδον (rp:Rev.5.1) stands at the head of the verse with a new object, βιβλίον γεγραμμένον (rp:Rev.5.1), κατεσφραγισμένον σφραγῖσιν ἑπτά (rp:Rev.5.1) (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt
  - W3-003 device_notes, in a sentence whose one tier word is EXTRACTED: At 5:9 RP has the first person plural object, καὶ ἠγόρασας τῷ θεῷ ἡμᾶς (rp:Rev.5.9)
  - The labels 'a new object' and 'first person plural object' stand under EXTRACTED. §8 rule 3 makes them INFERRED, and the same row says 'The person labels are INFERRED' two sentences earlier. The layer gives REPORTED: rp:Rev.5.1:10 N-ASN (twin N- ----ASN-); rp:Rev.5.9:21 P-1AP (C:TEGMC; no twin, SBLGNT prints no such word). s3_layer.py.
disposition: fixup_order
reason: Upheld in part. The person label of the 5:9 sentence of device_notes stands under EXTRACTED alone (rp:Rev.5.9:21 P-1AP is REPORTED in the layer and has no twin). Not upheld as to 'a new object' at 5:1: 'object' there is no label of mood, tense, person or case, and key G0975 first occurs in the part at Rev.5.1 (s4_measure.py).

finding: L2O-W3-013
by: L2O
kind: CONCERN
field: device_notes
objection:
  - Row bytes: the disclosure line of rev_web_departures.v1.json for Rev.5.10 is pasted after the attribution lines with no verse, no file and no tier word: 'RP has a 3pl object pronoun and a 3pl verb where the WEB has 'us' and 'we'; SBLGNT agrees with RP in person (signs at the noun and at the verb mark other wording). Quote RP and argue from the third person.'
  - In this row the line is not self-explaining: Rev_rp.txt Rev.5.9 has another object pronoun in the same song, καὶ ἠγόρασας τῷ θεῷ ἡμᾶς, which rp:Rev.5.9:21 parses as first person plural (REPORTED), and Rev.5.10 has καὶ ἐποίησας αὐτοὺς. Read without its verse, the line is false of 5:9.
  - _validate_writer_part_rev.py (rule WRB) requires the line verbatim, so the remedy only prefixes it; its last sentence is an instruction to a writer and stays because the pinned line holds it. book_strategy_Rev.md §8 rule 3 asks a tier word for a witness reading.
disposition: fixup_order
reason: Upheld, as L1-W3-007; ruled as a tier matter (an untiered witness reading), not as wording.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-007
verses: Rev.5.1-Rev.5.10
finding: boundary_evidence_refs[7]: 'narrates the taking of the scroll' at EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: Given by L2 alone. No word row of Rev.5.7 carries G0975 in either witness; rp:Rev.5.7:3 V-2RAI-3S, key G2983. FX-W3-06.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.5.1-Rev.5.10
finding: device_notes and boundary_evidence_refs: the object pronoun of 5:10 as third person
what: DISAGREEMENT
ruling: dismissed
reason: L2 counts the claim HOLDS, L2O UNAVAILABLE. Re-measured: rp:Rev.5.10:2 P-APM and its twin sbl:Rev.5.10:2 RP ----APM- carry case, number and gender and no person element; the lemma key is G0846. The layer is silent on person, as L2O says; the row tiers its person labels INFERRED, so no defect follows.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-009
verses: Rev.5.1-Rev.5.10
finding: device_notes: the 5:9 sentence, 'the first person plural object' under EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: L2 files it; L2O step 7 finds the person labels tiered in the sentence or beside it. The row's sentence 'The person labels are INFERRED' stands at the 5:10 argument; the 5:9 sentence carries EXTRACTED alone. rp:Rev.5.9:21 P-1AP (REPORTED). Upheld for that label only, FX-W3-08.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-008
  - L2O-W3-013
verses: Rev.5.1-Rev.5.10
finding: device_notes: the pasted departure disclosure line
what: DISAGREEMENT
ruling: upheld
reason: L2 rules it a tier matter, L2O wording; the corrections differ. An untiered witness reading is a tier matter (§8 rule 3). rp:Rev.5.10:10 V-FAI-3P is REPORTED third person plural. FX-W3-07.
