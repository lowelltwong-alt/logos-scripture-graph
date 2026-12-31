# W6-003, 12:7-12:12: what the first judge decided on this row

finding: L1-W6-004
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.'
  - the sentence puts 'with one subject, the dragon' under '(EXTRACTED)' sourced to Rev_rp.txt and Rev_sbl.txt; the bytes show the words, not their number or referent
  - rev_web_departures.v1.json Rev.12.8 disclosure_line: 'RP has a 3sg verb and a 3sg pronoun (one subject)' (the EXTRACTED source for the number)
disposition: correction
reason: The 12:8 sentence puts 'with one subject, the dragon' under EXTRACTED and names the two witness files, which print the words only. The layer reports RP's verb as third singular (rp:Rev.12.8:2, V-AAI-3S) and RP's pronoun as dative singular (rp:Rev.12.8:6, P-DSM), and SBLGNT's pronoun as genitive plural (sbl:Rev.12.8:6, RP ----GPM-), all REPORTED. RP 12:7 ends with a second party beside the dragon, so taking the singulars of the dragon alone is a reading; under section 8 rule 3 it is INFERRED. The pronouns differ in text, not in parsing (neither has a twin). No boundary rests on the word: the row holds that the failure to prevail stays inside the battle scene on either number. L1's remedy would source the number to rev_web_departures.v1.json, a sound EXTRACTED source for what that file says, and the row already copies that line in device_notes. L2O's text is installed (correction 6) because it keeps the reading in the row's own voice at INFERRED, the tier rule 3 names, and needs no second source.

finding: L1-W6-005
by: L1
kind: CONCERN
field: device_notes
objection:
  - book_strategy_Rev.md §2 line 80: 'The hymn at 12:10-12:12 is hit by no hymn family (the other nine hymns the hardness entry lists are each hit by at least one; MEASURED). A speech-introducing participle stands at 12:10.'
  - strategy_plan_Rev.json for_fable_end_review: hymn extent conventions 'including the hymn at 12:10-12:12 that no hymn family hits' (s4_check.py)
  - rev_device_inventory.json formulae of family hymn hit only 11:15 and 11:17 in 11:14-14:1 (s6_more.py), so the absence is measured, but the strategy reports it as a known gap, not as evidence of type
disposition: correction
reason: device_notes reasons from 'no hymn family in 12:10-12:12' to 'therefore' a narrative row. Line 80 of book_strategy_Rev.md (section 2) records that the hymn at 12:10-12:12 is hit by no hymn family while the other nine listed hymns each are, and that a speech-introducing participle stands at 12:10: the strategy treats the missing hit as a gap in the families, not as evidence about the passage. My scan of rev_device_inventory.json finds hymn-family formulae in this part only at 11:15 and 11:17, so the absence is real, but nothing follows from it. The correction reports what the strategy says and rests the row's choice on the ground clause the rationale already argues from. It is L1's text with one change of mine: L1's last sentence joined two statements with a semicolon, and on trial the part validator read the first half as a sentence without a tier word (C9); I joined them with 'and' so that the one tier word covers both. The row's span and type are not changed; how far the voice of 12:10-12:12 runs is one of the strategy's own open questions (line 269).

finding: L1-W6-006
by: L1
kind: CONCERN
field: device_notes
objection:
  - book_strategy_Rev.md §5 series register (copied in the brief): 'Woes: announced at 8:13; notices of passing (WOE_DEPARTED) at 9:12 and 11:14.'
  - the row calls 8:13 a woe notice; the register calls it the announcement
disposition: correction
reason: The row reports the series register as listing 'woe notices at 8:13, 9:12 and 11:14'. Line 201 of book_strategy_Rev.md reads that the woes are announced at 8:13 and that the notices of passing (WOE_DEPARTED) stand at 9:12 and 11:14; in this part's range WOE_DEPARTED_PAIRS holds 11:14 alone. Calling 8:13 a notice misreports an EXTRACTED source, which is a fact, so it is corrected and not deferred as wording. L2's shorter replacement is installed (correction 11); it says what L1's whole-sentence text says.

finding: L1F-W6-003
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row sentence beginning 'At 12:8 RP prints' states 'with one subject, the dragon of <quotation> (rp:Rev.12.7)' and closes with '(EXTRACTED)'. Section 8 rule 3 of book_strategy_Rev.md: a grammatical label is the writer's reading of the bytes and is INFERRED. Naming the subject of the singular verb of Rev_rp.txt Rev.12.8 is such a reading; the bytes of 12:8 print no subject noun (the row's own 12:8 quotation holds none).
  - boundary_evidence_refs entry index 7 repeats the label ('RP's singular verb and pronoun') under EXTRACTED. work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): the quoted bytes collate to Rev_rp.txt Rev.12.8 and Rev_sbl.txt Rev.12.8 (MEASURED), so only the tier of the label is in question.
disposition: correction
reason: The 12:8 sentence puts 'with one subject, the dragon' under EXTRACTED and names the two witness files, which print the words only. The layer reports RP's verb as third singular (rp:Rev.12.8:2, V-AAI-3S) and RP's pronoun as dative singular (rp:Rev.12.8:6, P-DSM), and SBLGNT's pronoun as genitive plural (sbl:Rev.12.8:6, RP ----GPM-), all REPORTED. RP 12:7 ends with a second party beside the dragon, so taking the singulars of the dragon alone is a reading; under section 8 rule 3 it is INFERRED. The pronouns differ in text, not in parsing (neither has a twin). No boundary rests on the word: the row holds that the failure to prevail stays inside the battle scene on either number. L1F gave no exact text and asked for the sentence to be split; correction 6 (L2O's text) splits it, and correction 9 does the same for refs entry 7.

finding: L2-W6-002
by: L2
kind: CONCERN
field: device_notes
objection:
  - book_strategy_Rev.md section 5 series register (copied in the brief): 'Woes: announced at 8:13; notices of passing (WOE_DEPARTED) at 9:12 and 11:14.' The row reports the register as listing 'woe notices at 8:13, 9:12 and 11:14' under EXTRACTED; rev_device_inventory.json WOE_DEPARTED_PAIRS is [[9,12],[11,14]] (s3_check.py greek).
disposition: correction
reason: The row reports the series register as listing 'woe notices at 8:13, 9:12 and 11:14'. Line 201 of book_strategy_Rev.md reads that the woes are announced at 8:13 and that the notices of passing (WOE_DEPARTED) stand at 9:12 and 11:14; in this part's range WOE_DEPARTED_PAIRS holds 11:14 alone. Calling 8:13 a notice misreports an EXTRACTED source, which is a fact, so it is corrected and not deferred as wording. Installed as written (correction 11). L2O raised nothing on this sentence; the point is one of the strategy's text, not of Greek.

finding: L2-W6-003
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - Section 8 rule 3: a grammatical label (mood, tense, person, case) is the writer's reading of the bytes and is INFERRED. The sentence on Rev.12.8 states 'with one subject' and ends 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'; boundary_evidence_refs[7] says "RP's singular verb and pronoun" under EXTRACTED from Rev_rp.txt. The witness files carry bytes, not labels.
  - The labels themselves hold: layer rows rp:Rev.12.8:2 parse V-AAI-3S and rp:Rev.12.8:6 parse P-DSM, sbl:Rev.12.8:6 parse RP ----GPM- (each REPORTED, never higher); the departure line in device_notes carries the number labels as EXTRACTED from rev_web_departures.v1.json, which is sound.
disposition: correction
reason: The 12:8 sentence puts 'with one subject, the dragon' under EXTRACTED and names the two witness files, which print the words only. The layer reports RP's verb as third singular (rp:Rev.12.8:2, V-AAI-3S) and RP's pronoun as dative singular (rp:Rev.12.8:6, P-DSM), and SBLGNT's pronoun as genitive plural (sbl:Rev.12.8:6, RP ----GPM-), all REPORTED. RP 12:7 ends with a second party beside the dragon, so taking the singulars of the dragon alone is a reading; under section 8 rule 3 it is INFERRED. The pronouns differ in text, not in parsing (neither has a twin). No boundary rests on the word: the row holds that the failure to prevail stays inside the battle scene on either number. L2's appended sentence would have left the label inside the EXTRACTED sentence; L2O's text (correction 6) takes it out of that sentence. Refs entry 7 follows in correction 9.

finding: L2O-W6-005
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.12.8:2: parse V-AAI-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.8:6: parse P-DSM (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.12.8:6: parse RP ----GPM- (tier REPORTED, src B:87-Re-morphgnt.txt)
  - Rev_rp.txt Rev.12.7 ends with a second subject beside the dragon, καὶ οἱ ἄγγελοι αὐτοῦ (rp:Rev.12.7); that the singulars of 12:8 mean the dragon alone is a reading, and the sentence stamps it EXTRACTED
disposition: correction
reason: The 12:8 sentence puts 'with one subject, the dragon' under EXTRACTED and names the two witness files, which print the words only. The layer reports RP's verb as third singular (rp:Rev.12.8:2, V-AAI-3S) and RP's pronoun as dative singular (rp:Rev.12.8:6, P-DSM), and SBLGNT's pronoun as genitive plural (sbl:Rev.12.8:6, RP ----GPM-), all REPORTED. RP 12:7 ends with a second party beside the dragon, so taking the singulars of the dragon alone is a reading; under section 8 rule 3 it is INFERRED. The pronouns differ in text, not in parsing (neither has a twin). No boundary rests on the word: the row holds that the failure to prevail stays inside the battle scene on either number. Installed as written (correction 6).

finding: L2O-W6-006
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - the words that name the new addressees stand at an SBLGNT sign: Οὐαὶ τῇ γῇ καὶ τῇ θαλάσσῃ (rp:Rev.12.12) against οὐαὶ ⸂τὴν γῆν καὶ τὴν θάλασσαν⸃ (sbl:Rev.12.12)
  - the row claims a change of addressee 'to earth and sea' and quotes only Οὐαὶ (rp:Rev.12.12), so the words the claim rests on are neither quoted nor disclosed (§8 rule 10; rule 6 names 12:12)
  - word row rp:Rev.12.12:11: parse N-DSF (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.12.12:12: parse N- ----ASF- (tier REPORTED, src B:87-Re-morphgnt.txt)
disposition: correction
reason: The row says the addressees change 'to earth and sea' and quotes only the woe word. The words that name those addressees stand at an SBLGNT sign: RP prints the noun in the dative (rp:Rev.12.12:11, N-DSF) and SBLGNT in the accusative inside its signs (sbl:Rev.12.12:12, N- ----ASF-), both REPORTED; neither token has a twin, so this is a difference of text, not of parsing. L2 passed the sentence because the quotation as written is contiguous in SBLGNT, and that is true. But the strategy (line 91) makes every RP/SBLGNT difference a row's argument rests on a disclosure object, and the argument here rests on exactly those words. The correction quotes them and discloses SBLGNT's wording. No boundary rests on the difference: the addressees are the same in both editions, and the row holds that a change of addressee inside the speech ends nothing (section 8 rule 6 names 12:12).

finding: L2O-W6-007
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.12.13:2: parse V-2AAI-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.13:4: parse N-NSM (tier REPORTED, src A:REV.csv)
  - the sentence stamps 'a narrative verb and the dragon as subject' EXTRACTED; only the quoted words are
disposition: correction
reason: The close sentence stamps 'a narrative verb and the dragon as subject' EXTRACTED with its quotation of 12:13. Rev_rp.txt prints words and no syntax, and section 8 rule 3 makes a grammatical label the writer's reading of the bytes, INFERRED. The layer supports the label and gives it no higher than REPORTED. So the content holds and the tier EXTRACTED does not. Layer rows: rp:Rev.12.13:2 V-2AAI-3S and rp:Rev.12.13:4 N-NSM, both REPORTED, twins agreeing. The correction leaves the quotation EXTRACTED and states the reading as INFERRED; the reading is the row's speech-end signal, so it stays in the row.

finding: L2O-W6-008
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.12.8:2: parse V-AAI-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.8:6: parse P-DSM (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.13:2: parse V-2AAI-3S (tier REPORTED, src A:REV.csv)
  - entry 7 stamps 'RP's singular verb and pronoun' EXTRACTED and entry 3 stamps 'a narrative verb with the dragon as subject' EXTRACTED; the correction keeps the bytes at EXTRACTED and leaves the labels to the rationale, where the two corrections above set them at INFERRED
disposition: correction
reason: Refs entry 3 stamps 'a narrative verb with the dragon as subject' EXTRACTED and entry 7 stamps 'RP's singular verb and pronoun' EXTRACTED; both are grammatical labels on bytes that Rev_rp.txt prints without labels (layer rows rp:Rev.12.13:2, rp:Rev.12.8:2, rp:Rev.12.8:6, each REPORTED). With corrections 6 and 8 the rationale carries both readings at INFERRED, so the two entries can keep their bytes at EXTRACTED and say only where the words stand. The list is replaced whole; the other six entries are unchanged.

finding: L2O-W6-009
by: L2O
kind: CONCERN
field: device_notes
objection:
  - rev_web_departures.v1.json departure_list Rev.12.8 disclosure_line is three sentences, copied byte for byte into the field; none of the three carries a tier word, and they state grammatical labels and sign facts (§8 rule 3; C9)
  - word row rp:Rev.12.8:2: parse V-AAI-3S (tier REPORTED, src A:REV.csv)
  - word row sbl:Rev.12.8:6: parse RP ----GPM- (tier REPORTED, src B:87-Re-morphgnt.txt); the labels hold, so only the tier is missing
disposition: correction
reason: The three sentences that follow 'copied verbatim' are the disclosure_line of rev_web_departures.v1.json for Rev.12.8, byte for byte (work/s03_measure.py found the line whole inside the field). None carries a tier word, though they state the number of a verb and of two pronouns. Section 8 rule 3 makes a value taken from another lane's file EXTRACTED as to what the file says and REPORTED as to its truth. L2 called the copy sound, and as a copy it is; what was missing is the second half of that rule. The labels agree with the layer (rp:Rev.12.8:2 V-AAI-3S; sbl:Rev.12.8:6 RP ----GPM-; REPORTED). The correction adds the tier to the sentence that introduces the copy and changes no copied byte.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-006
verses: Rev.12.7-Rev.12.12
finding: boundary_rationale: its addressees change from heaven to earth and sea
what: DISAGREEMENT
ruling: upheld
reason: L2 HOLDS; L2O HOLDS with a disclosure finding. Rows rp:Rev.12.12:11 N-DSF and sbl:Rev.12.12:12 N- ----ASF- (REPORTED), neither with a twin: the editions print different words here, so this is no parse disagreement. The addressees are the same on either wording, so the claim holds; the words it rests on stand at a sign and are now quoted and disclosed.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-009
  - L2O-W6-027
verses: Rev.12.7-Rev.12.12
finding: device_notes: the departure line for Rev.12.8 copied verbatim; W6-006 device_notes: the line for Rev.13.8
what: DISAGREEMENT
ruling: upheld
reason: L2 calls the copied labels sound as EXTRACTED from rev_web_departures.v1.json; L2O finds the copied sentences without a tier. Rows rp:Rev.12.8:2 V-AAI-3S, sbl:Rev.12.8:6 RP ----GPM-, rp:Rev.13.8:9 R-GPM, sbl:Rev.13.8:9 RR ----GSM-, sbl:Rev.13.8:14 RP ----GSM- (REPORTED) agree with the copied labels. Both are right: the copy is EXTRACTED as a copy and its labels are REPORTED as to their truth (section 8 rule 3). The correction says both.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W6-002
  - L1-W6-006
verses: Rev.12.7-Rev.12.12
finding: device_notes: the series register lists woe notices at 8:13, 9:12 and 11:14
what: DISAGREEMENT
ruling: upheld
reason: L2 raises it; L2O does not. No layer row bears on it: strategy line 201 and WOE_DEPARTED_PAIRS decide it. Recorded here because the brief asks for every point where one Greek lens gives a finding and the other does not.
