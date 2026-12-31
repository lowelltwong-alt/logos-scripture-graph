# W6-005, 13:1-13:4: what the first judge decided on this row

finding: L1-W6-011
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - s4_check.py token sweep of Rev_rp.txt 12:13-13:18 for word forms of the dragon: 12:13, 12:16, 12:17, 13:2, 13:4, 13:11; none in 13:5-13:10
  - Rev_rp.txt Rev.13.5 reads: Καὶ ἐδόθη αὐτῷ στόμα λαλοῦν μεγάλα καὶ βλασφημίαν· καὶ ἐδόθη αὐτῷ ἐξουσία πόλεμον ποιῆσαι μῆνας τεσσαράκοντα δύο.
  - the row gives 'the dragon and the beast of 13:2-13:4 stay the participants after it' as the reason the seam 13:4/13:5 is weak and for the low confidence; the bytes name only the beast's side after 13:4
  - book_strategy_Rev.md §5 P22 against cell places the dragon's continuing in 13:2 and 13:4 against the seam 12:17/13:1, not against 13:4/13:5
disposition: correction
reason: The row gives as its reason for calling the seam 13:4/13:5 weak that 'the dragon and the beast of 13:2-13:4 stay the participants after it'. In both witnesses the dragon's noun stands at 13:2, 13:4 and 13:11 and in no verse of 13:5-13:10 (my stem sweep; the layer's lemma row G1404 gives the same three verses of chapter 13 under book_occurrences, MEASURED). The beast continues, by pronoun; the dragon is not named. Half of the reason is false, and it is the stated ground of the row's confidence, so it is corrected. The seam itself is ruled in seam_decision_13_4_13_5. L1's longer text is not the one installed: it puts a review lane's script into the row as a MEASURED source, and once the false half is gone the row needs no new denial. L2O's phrase is installed (correction 20).

finding: L1-W6-012
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a person label is INFERRED unless taken from a file that states it
  - the sentence sources 'in the first person' and 'in the third person' to Rev_rp.txt and Rev_sbl.txt under (EXTRACTED); pmarks_Rev.json sbl_only_note states both (RP and WEB print the clause 'in the first person'; SBLGNT glossed 'and he stood on the sand of the sea')
disposition: correction
reason: One sentence gives 'in the first person' (RP, head of 13:1) and 'in the third person' (sbl:Rev.12.18) and closes 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'. The files print the two verbs and no person. The layer reports them as first singular (rp:Rev.13.1:1, V-API-1S) and third singular (sbl:Rev.12.18:1, V- 3API-S--), each REPORTED, neither with a twin: the editions differ here in text, not in parsing. The labels are right and stamped too high; under section 8 rule 3 they are INFERRED. Rule 11 still needs the third person disclosed, and the corrected text keeps it. The onset of the row does not rest on this verb: it rests on the vision formula and the new participant. L1's text would source the persons to the sbl_only_note of pmarks_Rev.json; that note states RP's first person and glosses SBLGNT in English. L2O's text is installed (correction 18) because it states both persons directly at the tier rule 3 gives a reading.

finding: L1-W6-013
by: L1
kind: CONCERN
field: boundary_evidence_refs
objection:
  - FXB ruling writer_brief_bindings[2]: 'F03/F05: the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17).'
  - W6-005 (the row opening 13:1) carries 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1', the pair and side the binding assigns to the row ending 12:17; W6-004 carries the same token
  - role_tokens GREEN and citation_sweep GREEN (zone_ref_warns lists the entry): neither tool tests this binding's row assignment
disposition: for_fable_end_review
reason: FXB writer_brief_bindings item 3 (F03/F05) reads that the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry, 'near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17'. W6-005 opens 13:1 and its entry 4 is written [WARRANT-rival:far] 12.18/13.1, the shape the parenthesis gives to the other row (W6-004 carries that shape too). All four lenses saw this and none could say whether the parenthesis assigns one shape to each row or lists the two permitted shapes. From the one key I may read, neither can I, and I do not correct it, for three reasons. First, the entry's own sentence is true of the pair it names: on SBLGNT's order the rival is a row that opens after the clause, and that seam is 12.18/13.1. Second, the token agrees with the grammar the part's other rival tokens use: in 7 of them the side is 'near' and the ref is the second verse of its pair, and in the two sbl:Rev.12.18 entries the side is 'far' and the ref is the first verse (counted by work/s06_build.py; 0 rival pair tokens fit neither pattern); the tool's role_tokens member passes the entry. Third, the pair the parenthesis names for this row,
12.17/12.18, is the row's actual onset on the SBLGNT face, so re-tokening would need new prose about a different seam, and that prose would rest on a ruling and not on bytes. No fact in the row is wrong. What would settle it: the FXB ruling's own text for F03/F05 beyond the bindings key, or a role_tokens arm that tests which row carries which pair. L1 gave no correction for the same reason.

finding: L1F-W6-005
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md section 3, line 113 (read by exact line): 'The row holding 13:1 quotes RP for the clause, discloses SBLGNT's wording, person and number (sbl:Rev.12.18), and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative.'
  - work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): no sentence of W6-005 contains the word 'subject', and no field states who stands under SBLGNT's reading (MEASURED). The row gives the wording and the person ('in the third person') and leaves the close-or-open question to Fable, but omits the stated subject and the number. Section 8 rule 11 (the copy the writer held) asks only for the third-person verb, so the gap is between section 3 and section 8; the BOSS should weigh which binds the row.
disposition: correction
reason: Line 113 of book_strategy_Rev.md (section 3) says the row holding 13:1 discloses SBLGNT's wording, person and number and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative. W6-005 gives the wording and the person; no field of it gives the number, and the word 'subject' stands nowhere in its four prose fields (asserted by work/s06_build.py). Section 8 rule 11, the short form copied to the writers, asks less; but the whole strategy is binding and section 3 is the fuller statement of the same duty. The layer reports both verbs singular (rp:Rev.13.1:1 V-API-1S; sbl:Rev.12.18:1 V- 3API-S--). Installing the strategy's sentence decides nothing about the clause: it is conditional on SBLGNT's reading, it is tiered EXTRACTED as what the strategy says, and the row's next sentence still leaves the question open. L1F's text carries the subject statement only; L2's (correction 19) carries the number too and is the one installed.

finding: L1F-W6-006
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row sentence 'Before it RP prints the standing clause in the first person, <quotation> (rp:Rev.13.1), and SBLGNT prints the same clause as sbl:Rev.12.18 in the third person, <quotation> (sbl:Rev.12.18), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)': two person labels under EXTRACTED from the witness files. Section 8 rule 3: person is INFERRED. work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): both quotations collate to Rev_rp.txt Rev.13.1 (at the head of the verse) and Rev_sbl.txt Rev.12.18 (MEASURED).
disposition: correction
reason: One sentence gives 'in the first person' (RP, head of 13:1) and 'in the third person' (sbl:Rev.12.18) and closes 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'. The files print the two verbs and no person. The layer reports them as first singular (rp:Rev.13.1:1, V-API-1S) and third singular (sbl:Rev.12.18:1, V- 3API-S--), each REPORTED, neither with a twin: the editions differ here in text, not in parsing. The labels are right and stamped too high; under section 8 rule 3 they are INFERRED. Rule 11 still needs the third person disclosed, and the corrected text keeps it. The onset of the row does not rest on this verb: it rests on the vision formula and the new participant. L1F asked for a split and gave no text; correction 18 (L2O's text) splits the sentence. L1F ran before the word-study extract was installed, so I checked the two parse rows myself.

finding: L1F-W6-007
by: L1F
kind: CONCERN
field: boundary_evidence_refs
objection:
  - fx_ruling_fxb.json writer_brief_bindings, F03: 'the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17)'. W6-005 opens 13:1 and its entry index 4 reads 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 ...': the pair and side F03 gives to the row ending 12:17 (W6-004 entry index 4 carries the same token), not the near side of 12.17/12.18 that F03 gives to the row opening 13:1.
  - run_validator_suite.py on the private copy: role_tokens GREEN, so the token passes the form check; whether F03's parenthesis prescribes the pair for each row or only permits it is the BOSS's reading.
disposition: for_fable_end_review
reason: FXB writer_brief_bindings item 3 (F03/F05) reads that the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry, 'near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17'. W6-005 opens 13:1 and its entry 4 is written [WARRANT-rival:far] 12.18/13.1, the shape the parenthesis gives to the other row (W6-004 carries that shape too). All four lenses saw this and none could say whether the parenthesis assigns one shape to each row or lists the two permitted shapes. From the one key I may read, neither can I, and I do not correct it, for three reasons. First, the entry's own sentence is true of the pair it names: on SBLGNT's order the rival is a row that opens after the clause, and that seam is 12.18/13.1. Second, the token agrees with the grammar the part's other rival tokens use: in 7 of them the side is 'near' and the ref is the second verse of its pair, and in the two sbl:Rev.12.18 entries the side is 'far' and the ref is the first verse (counted by work/s06_build.py; 0 rival pair tokens fit neither pattern); the tool's role_tokens member passes the entry. Third, the pair the parenthesis names for this row,
12.17/12.18, is the row's actual onset on the SBLGNT face, so re-tokening would need new prose about a different seam, and that prose would rest on a ruling and not on bytes. No fact in the row is wrong. What would settle it: the FXB ruling's own text for F03/F05 beyond the bindings key, or a role_tokens arm that tests which row carries which pair. L1F asked whether F03 prescribes or permits; that is the open point.

finding: L2-W6-005
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - Section 8 rule 3: a person label is INFERRED. The row writes 'in the first person' (RP 13:1) and 'in the third person' (sbl:Rev.12.18) inside one sentence closed 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'; boundary_evidence_refs[2] and [3] repeat both labels under EXTRACTED.
  - The labels hold at the layer's tier: rp:Rev.13.1:1 parse V-API-1S (REPORTED, A:REV.csv; decode C:TEGMC) and sbl:Rev.12.18:1 parse V- 3API-S-- (REPORTED, B:87-Re-morphgnt.txt); the two tokens have no W1 twin.
disposition: correction
reason: One sentence gives 'in the first person' (RP, head of 13:1) and 'in the third person' (sbl:Rev.12.18) and closes 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'. The files print the two verbs and no person. The layer reports them as first singular (rp:Rev.13.1:1, V-API-1S) and third singular (sbl:Rev.12.18:1, V- 3API-S--), each REPORTED, neither with a twin: the editions differ here in text, not in parsing. The labels are right and stamped too high; under section 8 rule 3 they are INFERRED. Rule 11 still needs the third person disclosed, and the corrected text keeps it. The onset of the row does not rest on this verb: it rests on the vision formula and the new participant. L2's appended sentence would leave both labels inside the EXTRACTED sentence; L2O's text (correction 18) takes them out, and correction 21 does the same for refs entries 2 and 3, which L2 also named.

finding: L2-W6-006
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md section 3, line 113: 'The row holding 13:1 quotes RP for the clause, discloses SBLGNT's wording, person and number (sbl:Rev.12.18), and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative.'
  - W6-005 (the row holding 13:1) gives the wording and the person; no field of the row names the number of either verb form, and none states the subject under SBLGNT's reading (it says only that whether the clause closes the dragon narrative or opens the vision is left to Fable). Section 8 rule 11, the rule copied to the writers, asks for the third-person verb only and is met; the fuller sentence of section 3 is not.
  - Layer rows for the number: rp:Rev.13.1:1 decode number Singular and sbl:Rev.12.18:1 decode number singular (each REPORTED).
disposition: correction
reason: Line 113 of book_strategy_Rev.md (section 3) says the row holding 13:1 discloses SBLGNT's wording, person and number and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative. W6-005 gives the wording and the person; no field of it gives the number, and the word 'subject' stands nowhere in its four prose fields (asserted by work/s06_build.py). Section 8 rule 11, the short form copied to the writers, asks less; but the whole strategy is binding and section 3 is the fuller statement of the same duty. The layer reports both verbs singular (rp:Rev.13.1:1 V-API-1S; sbl:Rev.12.18:1 V- 3API-S--). Installing the strategy's sentence decides nothing about the clause: it is conditional on SBLGNT's reading, it is tiered EXTRACTED as what the strategy says, and the row's next sentence still leaves the question open. Installed as written (correction 19). L2O raised nothing on this; it is a point of the strategy's text.

finding: L2-W6-007
by: L2
kind: CONCERN
field: boundary_evidence_refs
objection:
  - fx_ruling_fxb.json writer_brief_bindings, F03/F05: 'the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17).'
  - W6-005 opens 13:1 and its entry [4] reads 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 ...', the shape the binding gives to the row ending 12:17 (W6-004 entry [4] carries that same shape, as the binding asks). The shape the binding names for the row opening 13:1, the near side of 12.17/12.18, stands nowhere in W6-005.
  - run_validator_suite.py on the private copy: role_tokens GREEN, so the tool accepts the entry as written; the mismatch is with the wording of the binding only.
disposition: for_fable_end_review
reason: FXB writer_brief_bindings item 3 (F03/F05) reads that the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry, 'near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17'. W6-005 opens 13:1 and its entry 4 is written [WARRANT-rival:far] 12.18/13.1, the shape the parenthesis gives to the other row (W6-004 carries that shape too). All four lenses saw this and none could say whether the parenthesis assigns one shape to each row or lists the two permitted shapes. From the one key I may read, neither can I, and I do not correct it, for three reasons. First, the entry's own sentence is true of the pair it names: on SBLGNT's order the rival is a row that opens after the clause, and that seam is 12.18/13.1. Second, the token agrees with the grammar the part's other rival tokens use: in 7 of them the side is 'near' and the ref is the second verse of its pair, and in the two sbl:Rev.12.18 entries the side is 'far' and the ref is the first verse (counted by work/s06_build.py; 0 rival pair tokens fit neither pattern); the tool's role_tokens member passes the entry. Third, the pair the parenthesis names for this row,
12.17/12.18, is the row's actual onset on the SBLGNT face, so re-tokening would need new prose about a different seam, and that prose would rest on a ruling and not on bytes. No fact in the row is wrong. What would settle it: the FXB ruling's own text for F03/F05 beyond the bindings key, or a role_tokens arm that tests which row carries which pair. L2 noted the tool accepts the entry; I confirm role_tokens GREEN on the corrected rows.

finding: L2O-W6-015
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - s09_build.py, the dragon's stem over RP 13:1-13:18: 13:2, 13:4, 13:11; no hit in 13:5-13:10, and SBLGNT agrees
  - the dragon's last two places before the seam: ἔδωκεν αὐτῷ ὁ δράκων (rp:Rev.13.2) and προσεκύνησαν τῷ δράκοντι (rp:Rev.13.4); after it the giver is not named, Καὶ ἐδόθη αὐτῷ (rp:Rev.13.5)
  - lemma row G1404 book_occurrences.rp.refs (tier MEASURED) gives Rev.13.2, Rev.13.4 and Rev.13.11 in this chapter
disposition: correction
reason: The row gives as its reason for calling the seam 13:4/13:5 weak that 'the dragon and the beast of 13:2-13:4 stay the participants after it'. In both witnesses the dragon's noun stands at 13:2, 13:4 and 13:11 and in no verse of 13:5-13:10 (my stem sweep; the layer's lemma row G1404 gives the same three verses of chapter 13 under book_occurrences, MEASURED). The beast continues, by pronoun; the dragon is not named. Half of the reason is false, and it is the stated ground of the row's confidence, so it is corrected. The seam itself is ruled in seam_decision_13_4_13_5. Installed as written (correction 20). This is one of L2O's CONFLICTS records; L2 did not test the sentence.

finding: L2O-W6-016
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.13.1:1: parse V-API-1S (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.12.18:1: parse V- 3API-S-- (tier REPORTED, src B:87-Re-morphgnt.txt)
  - the sentence stamps both persons EXTRACTED and names the two witness files, which print the words and no person. The persons themselves are right and rule 11 asks for the third
disposition: correction
reason: One sentence gives 'in the first person' (RP, head of 13:1) and 'in the third person' (sbl:Rev.12.18) and closes 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'. The files print the two verbs and no person. The layer reports them as first singular (rp:Rev.13.1:1, V-API-1S) and third singular (sbl:Rev.12.18:1, V- 3API-S--), each REPORTED, neither with a twin: the editions differ here in text, not in parsing. The labels are right and stamped too high; under section 8 rule 3 they are INFERRED. Rule 11 still needs the third person disclosed, and the corrected text keeps it. The onset of the row does not rest on this verb: it rests on the vision formula and the new participant. Installed as written (correction 18).

finding: L2O-W6-017
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.13.1:1: parse V-API-1S (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.12.18:1: parse V- 3API-S-- (tier REPORTED, src B:87-Re-morphgnt.txt)
  - entries 2 and 3 stamp 'in the first person' and 'in the third person' EXTRACTED; the correction keeps the bytes at EXTRACTED and leaves the persons to the rationale, where the correction above sets them at INFERRED
disposition: correction
reason: Refs entries 2 and 3 repeat 'in the first person' and 'in the third person' under EXTRACTED. They are the same two labels on the same two tokens (rp:Rev.13.1:1 and sbl:Rev.12.18:1, REPORTED in the layer). With correction 18 the rationale states both at INFERRED, so the two entries keep their quotations at EXTRACTED and drop the labels. The list is replaced whole; the other seven entries, the sbl:Rev.12.18 rival token among them, are unchanged. Convention C5 still holds: the RP slice of the clause and the sbl:Rev.12.18 token both remain.

finding: L2O-W6-018
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.13.5 ἐξουσία πόλεμον ποιῆσαι (rp:Rev.13.5); Rev_sbl.txt Rev.13.5 ⸀ἐξουσία ποιῆσαι (sbl:Rev.13.5); the question of 13:4 ends πολεμῆσαι μετ’ αὐτοῦ (rp:Rev.13.4)
  - s09_build.py, the stem of war and making war in chapter 13: RP 13:4, 13:5, 13:7; SBLGNT 13:4, 13:7
  - word row rp:Rev.13.5:12: parse N-ASM (tier REPORTED, src A:REV.csv); twin none: the word is RP's alone among the two staged witnesses, at a sign site
  - the rival names only 13:7 as the answer to the question of 13:4; in the primary witness the answer stands one verse after the seam. This is the strongest Greek evidence against 13:4/13:5 and a witness difference the seam touches (§8 rule 10); the row names neither
disposition: correction
reason: The rival names 13:7 as the place where the war answers the worshippers' question of 13:4. In RP the noun for war already stands in 13:5, the verse after the seam (rp:Rev.13.5:12, N-ASM, G4171, REPORTED, no twin); SBLGNT does not print it there and has a sign at the place. My stem sweep finds the stem at 13:4, 13:5 and 13:7 in RP and at 13:4 and 13:7 in SBLGNT; the lemma rows agree (G4170 at 13:4; G4171 at 13:5 and 13:7 in RP). L2 marked the 13:7 claim as holding, and it does; L2O's point is that the primary witness has a nearer tie the row leaves out, at a place where the editions differ and the rival is argued (section 8 rule 10; strategy line 91). Upheld. Correction 22 installs the two facts with my own wording of the inference, because L2O's sentence calls the 13:5 word 'the verb of the question' and it is a noun of the same stem. The seam does not rest on this word. The rival is stronger for it in RP only, and under section 8 rule 2 nothing may be decided against a rival on a word SBLGNT lacks.

finding: L2O-W6-019
by: L2O
kind: CONCERN
field: boundary_evidence_refs
objection:
  - fx_ruling_fxb.json writer_brief_bindings F03/F05 gives the near side of 12.17/12.18 to the row opening 13:1 and the far side of 12.18/13.1 to the row ending 12:17; entry 4 of this row, which opens at 13:1, is written [WARRANT-rival:far] 12.18/13.1
  - the entry's own sentence (on SBLGNT's order the row would open after the clause) does fit the pair 12.18/13.1, and run_validator_suite.py reports role_tokens GREEN on it
disposition: for_fable_end_review
reason: FXB writer_brief_bindings item 3 (F03/F05) reads that the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry, 'near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17'. W6-005 opens 13:1 and its entry 4 is written [WARRANT-rival:far] 12.18/13.1, the shape the parenthesis gives to the other row (W6-004 carries that shape too). All four lenses saw this and none could say whether the parenthesis assigns one shape to each row or lists the two permitted shapes. From the one key I may read, neither can I, and I do not correct it, for three reasons. First, the entry's own sentence is true of the pair it names: on SBLGNT's order the rival is a row that opens after the clause, and that seam is 12.18/13.1. Second, the token agrees with the grammar the part's other rival tokens use: in 7 of them the side is 'near' and the ref is the second verse of its pair, and in the two sbl:Rev.12.18 entries the side is 'far' and the ref is the first verse (counted by work/s06_build.py; 0 rival pair tokens fit neither pattern); the tool's role_tokens member passes the entry. Third, the pair the parenthesis names for this row,
12.17/12.18, is the row's actual onset on the SBLGNT face, so re-tokening would need new prose about a different seam, and that prose would rest on a ruling and not on bytes. No fact in the row is wrong. What would settle it: the FXB ruling's own text for F03/F05 beyond the bindings key, or a role_tokens arm that tests which row carries which pair. L2O noted that the entry's sentence fits the pair it names; that is my first reason.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-018
  - L2O-W6-026
verses: Rev.13.1-Rev.13.4
finding: strongest_rejected_alternative: the war of 13:7 answers the worshippers' question of 13:4 (and the same claim in W6-006)
what: DISAGREEMENT
ruling: upheld
reason: L2 did not raise it; L2O HOLDS with a row finding. Rows rp:Rev.13.4:22 V-AAN G4170, rp:Rev.13.5:12 N-ASM G4171 with twin null, rp:Rev.13.7:4 N-ASM G4171 with twin sbl:Rev.13.7:4 (REPORTED); lemma row G4171 rp refs in chapter 13 are 13:5 and 13:7. RP's 13:5 word has no SBLGNT counterpart: a difference of text at a sign. The seam does not rest on that word; the rival is strengthened by it in RP only.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W6-006
verses: Rev.13.1-Rev.13.4
finding: boundary_rationale: the standing clause, its number and the subject under SBLGNT's reading
what: DISAGREEMENT
ruling: upheld
reason: L2 raises it; L2O does not. Rows rp:Rev.13.1:1 V-API-1S and sbl:Rev.12.18:1 V- 3API-S-- (REPORTED; no twin). Both singular. The duty comes from strategy line 113, not from the layer; L2O's silence is not a contrary reading.
