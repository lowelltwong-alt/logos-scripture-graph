# W6-006, 13:5-13:10: what the first judge decided on this row

finding: L1-W6-014
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is INFERRED unless taken from a file that states it
  - the sentence puts 'with a plural relative after the dwellers' under (EXTRACTED) sourced to Rev_rp.txt and Rev_sbl.txt
  - rev_web_departures.v1.json Rev.13.8 disclosure_line: "RP's relative pronoun after the dwellers is plural" (the EXTRACTED source)
disposition: correction
reason: The 13:8 sentence puts 'with a plural relative after the dwellers' under EXTRACTED and names the witness files, which print the words only. The layer reports RP's relative as genitive plural (rp:Rev.13.8:9, R-GPM) and SBLGNT's as genitive singular (sbl:Rev.13.8:9, RR ----GSM-), each REPORTED, neither with a twin: a difference of text, not of parsing. The label is right and stamped too high (section 8 rule 3). The row's next sentence already gives both numbers at INFERRED, so the label can simply leave the EXTRACTED sentence. No seam rests on the word: 13:8 is inside the row and the row says the reading moves no seam. L1's text would source the number to rev_web_departures.v1.json, whose line the row already copies in device_notes; L2O's deletion is installed (correction 25) because the INFERRED statement is already in the field.

finding: L1-W6-015
by: L1
kind: CONCERN
field: frontier_flag_considered
objection:
  - W6-005 boundary_rationale calls the shared seam 13:4/13:5 weak and sets confidence low with frontier_flag_considered true; its forward-merge rival 13:1-13:10 is 'declined at low confidence'
  - W6-006 weighs the same merge (rp:Rev.13.1-Rev.13.4 [WARRANT-rival:merge] 13.4/13.5) and sets frontier_flag_considered false
  - pmarks_Rev.json: no RP pilcrow at 13:5 (rp_paragraph_starts in 11:14-14:1 are 11:14 11:15 11:19 12:7 12:13 13:11, s4_check.py); W6-006 does not state this for its own first verse
  - W6-001 shows the row grammar's use of the flag: 'The rival stays live, and the frontier flag is set for that reason'
disposition: correction
reason: W6-005 and W6-006 hold the two sides of one seam. W6-005 calls it weak, sets low and sets frontier_flag_considered true; W6-006 weighs the same merge as its strongest rejected alternative and sets the flag false. The evidence at the seam is the same from either side: no RP pilcrow at 13:5 (pmarks_Rev.json rp_paragraph_starts in 11:14-14:1 are 11:14, 11:15, 11:19, 12:7, 12:13 and 13:11), one inventory family at 13:5, KAI_EDOTHE, which the strategy types as row-internal evidence (line 51), and a recipient named in 13:5 only by a pronoun. The flag records that a rival was weighed and stays live; it cannot be true on one side of a seam and false on the other. Set to true (correction 31). The confidence value stays medium_low: it also covers the row's close at 13:10/13:11, which a vision formula and an RP pilcrow support. L1 also noted that the row does not state the mark at its own first verse; that is PB-W6-001, correction 24.

finding: L1F-W6-008
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row sentence 'At 13:8 RP prints <quotation> (rp:Rev.13.8) with a plural relative after the dwellers, where SBLGNT prints <quotation> (sbl:Rev.13.8), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)': a number label and an antecedent reading under EXTRACTED from the witness files. Section 8 rule 3: a grammatical label is INFERRED. boundary_evidence_refs entry index 8 repeats it ('RP's plural relative ... (EXTRACTED)'). work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): both quotations collate to their verses (MEASURED).
disposition: correction
reason: The 13:8 sentence puts 'with a plural relative after the dwellers' under EXTRACTED and names the witness files, which print the words only. The layer reports RP's relative as genitive plural (rp:Rev.13.8:9, R-GPM) and SBLGNT's as genitive singular (sbl:Rev.13.8:9, RR ----GSM-), each REPORTED, neither with a twin: a difference of text, not of parsing. The label is right and stamped too high (section 8 rule 3). The row's next sentence already gives both numbers at INFERRED, so the label can simply leave the EXTRACTED sentence. No seam rests on the word: 13:8 is inside the row and the row says the reading moves no seam. L1F gave no text; correction 25 removes the label from the sentence and correction 29 from refs entry 8, which L1F also named.

finding: L1F-W6-009
by: L1F
kind: CONCERN
field: frontier_flag_considered
objection:
  - The row's onset seam 13:4/13:5 is the seam its neighbour W6-005 calls weak: W6-005 boundary_rationale, 'The seam 13:4/13:5 is weak, since the dragon and the beast of 13:2-13:4 stay the participants after it', with confidence low and frontier_flag_considered true. W6-006 holds the other side of that seam at medium_low with frontier_flag_considered false, and names the merge across it (one row 13:1-13:10) as its strongest rejected alternative.
  - work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): pmarks_Rev.json rp_paragraph_starts in 11:14-14:1 are Rev.11.14, 11.15, 11.19, 12.7, 12.13 and 13.11, so no RP pilcrow stands at 13:5 (MEASURED); work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): W6-006 nowhere states that (MEASURED), though it is the row's first verse (section 8 rule 9) and W6-005 does state it.
  - work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): the only inventory family at 13:5 is KAI_EDOTHE, role 'evidence' (rev_device_inventory.json citation_sweep_constants family_role); book_strategy_Rev.md section 2 table calls it 'evidence: row-internal', and the row itself calls it texture. The onset therefore rests on one signal, the end of a two-question speech inside 13:4, with no formula, no mark and no change of participant; the stated evidence is the same on both sides of the seam, but the two rows grade and flag it differently.
disposition: correction
reason: W6-005 and W6-006 hold the two sides of one seam. W6-005 calls it weak, sets low and sets frontier_flag_considered true; W6-006 weighs the same merge as its strongest rejected alternative and sets the flag false. The evidence at the seam is the same from either side: no RP pilcrow at 13:5 (pmarks_Rev.json rp_paragraph_starts in 11:14-14:1 are 11:14, 11:15, 11:19, 12:7, 12:13 and 13:11), one inventory family at 13:5, KAI_EDOTHE, which the strategy types as row-internal evidence (line 51), and a recipient named in 13:5 only by a pronoun. The flag records that a rival was weighed and stays live; it cannot be true on one side of a seam and false on the other. Set to true (correction 31). The confidence value stays medium_low: it also covers the row's close at 13:10/13:11, which a vision formula and an RP pilcrow support. L1F's observation that the onset rests on one signal, the end of the speech in 13:4, is carried into seam_decision_13_4_13_5.

finding: L2-W6-008
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - Section 8 rule 3: a grammatical label is INFERRED. The row writes 'with a plural relative after the dwellers' inside a sentence closed 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)', 'a passive' in the onset sentence closed (EXTRACTED), and "RP's plural relative" in boundary_evidence_refs[8] under EXTRACTED from Rev_rp.txt.
  - The labels hold at the layer's tier: rp:Rev.13.8:9 parse R-GPM, sbl:Rev.13.8:9 parse RR ----GSM-, rp:Rev.13.5:1 parse V-API-3S (each REPORTED); the departure line in device_notes carries the number label as EXTRACTED from rev_web_departures.v1.json, which is sound.
disposition: correction
reason: The 13:8 sentence puts 'with a plural relative after the dwellers' under EXTRACTED and names the witness files, which print the words only. The layer reports RP's relative as genitive plural (rp:Rev.13.8:9, R-GPM) and SBLGNT's as genitive singular (sbl:Rev.13.8:9, RR ----GSM-), each REPORTED, neither with a twin: a difference of text, not of parsing. The label is right and stamped too high (section 8 rule 3). The row's next sentence already gives both numbers at INFERRED, so the label can simply leave the EXTRACTED sentence. No seam rests on the word: 13:8 is inside the row and the row says the reading moves no seam. L2 named three places: this label (correction 25), 'a passive' in the onset sentence (correction 23) and refs entry 8 (correction 29). L2's one appended sentence would have left all three labels where they stand.

finding: L2O-W6-020
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.13.5:1: parse V-API-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.13.5:2: parse P-DSN (tier REPORTED, src A:REV.csv)
  - the onset sentence stamps 'a passive and the beast as recipient' EXTRACTED
disposition: correction
reason: The onset sentence stamps 'a passive and the beast as recipient' EXTRACTED with its quotation of 13:5. Rev_rp.txt prints words and no syntax, and section 8 rule 3 makes a grammatical label the writer's reading of the bytes, INFERRED. The layer supports the label and gives it no higher than REPORTED. So the content holds and the tier EXTRACTED does not. Layer rows: rp:Rev.13.5:1 V-API-3S and rp:Rev.13.5:2 P-DSN, REPORTED, and the SBLGNT twins agree in voice, case, number and gender. The correction keeps the quotation at EXTRACTED and states the reading at INFERRED (correction 23). That the pronoun is the beast is itself part of the reading: its noun stands in 13:4, across the seam, which correction 28 now says in the rival.

finding: L2O-W6-021
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.13.8:9: parse R-GPM (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.13.8:9: parse RR ----GSM- (tier REPORTED, src B:87-Re-morphgnt.txt)
  - the sentence stamps 'with a plural relative' EXTRACTED; the next sentence of the field already states both numbers at INFERRED, so the label can simply leave this one
disposition: correction
reason: The 13:8 sentence puts 'with a plural relative after the dwellers' under EXTRACTED and names the witness files, which print the words only. The layer reports RP's relative as genitive plural (rp:Rev.13.8:9, R-GPM) and SBLGNT's as genitive singular (sbl:Rev.13.8:9, RR ----GSM-), each REPORTED, neither with a twin: a difference of text, not of parsing. The label is right and stamped too high (section 8 rule 3). The row's next sentence already gives both numbers at INFERRED, so the label can simply leave the EXTRACTED sentence. No seam rests on the word: 13:8 is inside the row and the row says the reading moves no seam. Installed as written (correction 25).

finding: L2O-W6-022
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - s05_collate.py: the form of ἐδόθη (rp:Rev.13.5) stands twice in 13:5 and twice in 13:7, and not in 13:6 or 13:8, in both witnesses; the sentence before this one counts 4 in 13:5-13:7
  - 13:8 opens Καὶ προσκυνήσουσιν (rp:Rev.13.8), which the same sentence calls the worship that answers the grants; it is no grant
disposition: correction
reason: The row counts the grant verb 4 times in 13:5-13:7 and then says '13:5-13:8 thus runs as one string of grants'. In both witnesses the form stands twice in 13:5 and twice in 13:7 and not in 13:6 or 13:8 (my stem sweep; lemma row G1325 lists 13:5 and 13:7 twice each), and 13:8 opens with the worship, as the same sentence goes on to say. The span in the sentence is one verse too long. It is a small fact, but it is a fact about where the grants stand at a seam under dispute, so it is corrected: 13:5-13:7.

finding: L2O-W6-023
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.13.5 holds two grants, Καὶ ἐδόθη αὐτῷ στόμα (rp:Rev.13.5) and καὶ ἐδόθη αὐτῷ ἐξουσία (rp:Rev.13.5); the grant at the head of 13:7, Καὶ ἐδόθη αὐτῷ ποιῆσαι πόλεμον (rp:Rev.13.7), is therefore the third of the four
  - s05_collate.py: RP and SBLGNT both 13:5 x2, 13:7 x2; the row's own rationale counts 4 in 13:5-13:7
  - the miscount passes over the second grant of 13:5, the one that in RP already gives authority for war
disposition: correction
reason: RP 13:5 holds two grants, one at the head of the verse and one after the mid-verse stop, and 13:7 holds two more; the grant at the head of 13:7 is therefore the third of four, as the row's own count of 4 implies (my stem sweep: 13:5 twice and 13:7 twice in each witness; lemma row G1325, MEASURED). The row calls it 'a second grant'. L2 marked the claim as holding on the parse of rp:Rev.13.7:1, which is right about the form and does not test the ordinal; L2O's CONFLICTS record is upheld. The miscount passes over the second grant of 13:5, the one that in RP already gives authority for war. Corrected in strongest_rejected_alternative (correction 27).

finding: L2O-W6-024
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - Rev_rp.txt Rev.13.5 holds two grants, Καὶ ἐδόθη αὐτῷ στόμα (rp:Rev.13.5) and καὶ ἐδόθη αὐτῷ ἐξουσία (rp:Rev.13.5); the grant at the head of 13:7, Καὶ ἐδόθη αὐτῷ ποιῆσαι πόλεμον (rp:Rev.13.7), is therefore the third of the four
  - s05_collate.py: RP and SBLGNT both 13:5 x2, 13:7 x2; the row's own rationale counts 4 in 13:5-13:7
  - entries 6 and 7 call the grant of 13:7 'a second grant' and 'the second grant'
disposition: correction
reason: RP 13:5 holds two grants, one at the head of the verse and one after the mid-verse stop, and 13:7 holds two more; the grant at the head of 13:7 is therefore the third of four, as the row's own count of 4 implies (my stem sweep: 13:5 twice and 13:7 twice in each witness; lemma row G1325, MEASURED). The row calls it 'a second grant'. L2 marked the claim as holding on the parse of rp:Rev.13.7:1, which is right about the form and does not test the ordinal; L2O's CONFLICTS record is upheld. The miscount passes over the second grant of 13:5, the one that in RP already gives authority for war. Corrected in refs entries 6 and 7 (correction 29, which also carries L2O-W6-025).

finding: L2O-W6-025
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.13.5:1: parse V-API-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.13.8:9: parse R-GPM (tier REPORTED, src A:REV.csv)
  - entry 0 stamps 'a narrative passive with the beast as recipient after the speech' EXTRACTED; entry 0 could read: rp:Rev.13.5 [WARRANT-onset:near] Καὶ ἐδόθη αὐτῷ στόμα λαλοῦν μεγάλα opens the verse after the speech, in Rev_rp.txt (EXTRACTED)
  - entry 8 stamps 'RP's plural relative' EXTRACTED; entry 8 could read: rp:Rev.13.8 [DISCLOSURE-note] RP's wording, ὧν οὐ γέγραπται τὸ ὄνομα, in Rev_rp.txt (EXTRACTED)
disposition: correction
reason: Refs entry 0 stamps 'a narrative passive with the beast as recipient after the speech' EXTRACTED and entry 8 stamps 'RP's plural relative' EXTRACTED: grammatical labels on bytes the witness file prints without labels (rp:Rev.13.5:1 V-API-3S; rp:Rev.13.8:9 R-GPM; REPORTED). L2O gave the two replacement entries in its evidence and no correction, because a list field takes one whole-value replacement. Correction 29 is that one replacement: L2O-W6-024's list with entries 0 and 8 set to the texts L2O-W6-025 gives, copied by script.

finding: L2O-W6-026
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.13.5 ἐξουσία πόλεμον ποιῆσαι (rp:Rev.13.5); Rev_sbl.txt Rev.13.5 ⸀ἐξουσία ποιῆσαι (sbl:Rev.13.5); the question of 13:4 ends πολεμῆσαι μετ’ αὐτοῦ (rp:Rev.13.4)
  - s09_build.py, the stem of war and making war in chapter 13: RP 13:4, 13:5, 13:7; SBLGNT 13:4, 13:7
  - word row rp:Rev.13.5:12: parse N-ASM (tier REPORTED, src A:REV.csv); twin none: the word is RP's alone among the two staged witnesses, at a sign site
  - s09_build.py, the stem of the noun for the beast: RP 13:1, 13:2, 13:3, 13:4, 13:11, 13:12 and SBLGNT 13:1, 13:2, 13:3, 13:4, 13:11, 13:12 in 13:1-13:12, with no hit in 13:5-13:10; so the onset verse names its recipient only by a pronoun, Καὶ ἐδόθη αὐτῷ (rp:Rev.13.5), whose noun stands across the seam, τῷ θηρίῳ (rp:Rev.13.4)
  - the row weighs the merge on 13:7 alone and states neither fact, though both are the Greek that tells against its onset
disposition: correction
reason: The row weighs the merge 13:1-13:10 on 13:7 alone. Two facts of RP's Greek tell against its own onset and it names neither. First, the noun for war stands in 13:5, the row's first verse (rp:Rev.13.5:12, N-ASM, no twin; SBLGNT lacks the word there, at a sign). Second, no form of the noun for the beast stands in 13:5-13:10 in either witness (my stem sweep: 13:1 to 13:4, then 13:11 on), so the recipient of 13:5 is a pronoun (rp:Rev.13.5:2, P-DSN) whose noun stands in 13:4 (rp:Rev.13.4:13, N-DSN; twins agree). L2 raised nothing here. Upheld: a row must weigh the strongest evidence for its rival. Correction 28 installs both with my own wording: the war sentence as in W6-005, and the pronoun stated as a quotation of the two words, without L2O's 'never by noun', which would be a denial needing its own sweep sentence. The war tie rests on a word only RP prints; the pronoun tie stands in both editions. Neither decides the seam; see seam_decision_13_4_13_5.

finding: L2O-W6-027
by: L2O
kind: CONCERN
field: device_notes
objection:
  - rev_web_departures.v1.json departure_list Rev.13.8 disclosure_line is two sentences, copied byte for byte into the field; neither carries a tier word, the first states grammatical labels (§8 rule 3; C9), and the second is a note on how a lane found the place, which tells a reader of the row nothing about the text
  - word row rp:Rev.13.8:9: parse R-GPM (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.13.8:14: parse RP ----GSM- (tier REPORTED, src B:87-Re-morphgnt.txt); the labels hold, so only the tier is missing
disposition: correction
reason: The two sentences after 'copied verbatim' are the disclosure_line of rev_web_departures.v1.json for Rev.13.8, byte for byte (work/s03_measure.py). Neither carries a tier word, and the first states the number of two pronouns. As with 12:8, section 8 rule 3 makes such a line EXTRACTED as a copy and REPORTED as to its truth; the labels agree with the layer (rp:Rev.13.8:9 R-GPM; sbl:Rev.13.8:9 RR ----GSM-; sbl:Rev.13.8:14 RP ----GSM-). Correction 30 adds the tier to the introducing sentence and changes no copied byte. L2O's second point, that the line's last sentence is a note on how a lane found the place, is true and is wording that changes no fact; I leave the copied line whole and record the point under unresolved_uncertainty.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-022
verses: Rev.13.5-Rev.13.10
finding: boundary_rationale: 13:5-13:8 thus runs as one string of grants
what: DISAGREEMENT
ruling: upheld
reason: L2O raises it; L2 does not. Lemma row G1325 book_occurrences.rp.refs: Rev.13.5 twice, Rev.13.7 twice, none at 13:6 or 13:8 (MEASURED). The span is corrected to 13:5-13:7.
