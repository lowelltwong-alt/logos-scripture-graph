# W6-004, 12:13-12:17: what the first judge decided on this row

finding: L1-W6-007
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a person label is INFERRED unless taken from a file that states it
  - the sentence sources 'in the third person' to Rev_sbl.txt under (EXTRACTED); pmarks_Rev.json sbl_only_note states it, glossing SBLGNT 12:18 as 'and he stood on the sand of the sea'
disposition: correction
reason: The row writes 'in the third person' of the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt prints the word and no person. The layer reports the token as third singular (sbl:Rev.12.18:1, V- 3API-S--, REPORTED; it has no twin), so the label is right and its tier is too high: under section 8 rule 3 a person label is INFERRED. The verb differs between the editions in text (first person in RP at the head of 13:1, third in SBLGNT), and the seam 12:17/13:1 does not rest on it: section 8 rule 11 forbids that and both rows say so. L1's text would source the person to the English gloss in the sbl_only_note of pmarks_Rev.json. That note does carry the gloss (I read it), but an English gloss is a weaker ground for a Greek verb's person than the reading rule 3 already provides for, so L2O's text is installed (correction 14).

finding: L1-W6-008
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - the rival rests on 'SBLGNT's order: SBLGNT sets sbl:Rev.12.18 directly after 12:17'; the clause stands between 12:17's words and the vision formula on both faces, so only the verse division and the verb differ (TOOLKIT.md Numbering: 'the rest of RP's 13:1 equals SBLGNT's 13:1')
  - book_strategy_Rev.md §8 rule 9: chapter and verse numbers are never evidence; §8 rule 2: SBLGNT is quoted to disclose and for nothing else
  - book_strategy_Rev.md §5 P22 against cell: 'the standing clause (§3): sbl:Rev.12.18 reads it in the third person; the dragon continues in 13:2 and 13:4; no pilcrow'
  - s4_check.py over Rev_rp.txt: the dragon is named at 12:13, 12:16, 12:17, 13:2, 13:4 and 13:11 in 12:13-13:18, so the participant of this row returns inside the vision that 13:1 opens; neither W6-004 nor W6-005 weighs that against the C-graded seam
  - the same ground stands in boundary_evidence_refs ('SBLGNT prints the clause as a verse of its own after 12:17'); that token is the one FXB F03/F05 places on the row ending 12:17, so only its wording is in question
disposition: for_fable_end_review
reason: L1 asks that W6-004's rival be grounded on the third-person verb and on the dragon's return at 13:2 and 13:4, and not on SBLGNT printing the clause as a verse of its own. I do not correct it. The row does not argue a seam from a verse number: FXB binding F03/F05 orders an sbl:Rev.12.18 rival token on the row ending 12:17, and the row leaves the question open. What L1 wants is a new ground for a rival, which is a rewrite for a writer, on the one question the strategy reserves (line 113: whether the clause closes or opens is not decided here). L1's replacement text also names a review lane's script as a row's MEASURED source, which a row cannot carry. Part of the gap is closed by correction 19, which puts into W6-005 the strategy's own sentence about the subject under SBLGNT's reading.

finding: L1-W6-009
by: L1
kind: CONCERN
field: device_notes
objection:
  - rev_device_inventory.json citation_sweep_constants: no *_PAIRS set has a verse in 12:13-12:17 (s4_check.py)
  - rev_device_inventory.json formulae enoixen_any (family septet_seal_control) verses_rp include Rev.12.16, position internal (s6_more.py); a control key, but one of the file's 20 families
disposition: correction
reason: The row denies that rev_device_inventory.json lists any of its families in 12:13-12:17. No *_PAIRS list holds a verse there, but the formula enoixen_any, whose family value is septet_seal_control, lists Rev.12.16 in verses_rp, and my scan of every formula's verses_rp finds it the only one with a hit in those five verses (work/s03_measure.py). The denial is true of the device pairs and false as worded. L1's text also names the hit at 12:16 inside the row. I tried it: the suite's refs_mirror member then lists 12:16 as an in-span citation with no entry in boundary_evidence_refs, and a control key is not a device family that earns one. L2O's narrower sentence is installed instead (correction 16); the hit at 12:16 is recorded here and in verification.

finding: L1-W6-010
by: L1
kind: DEFECT
field: device_notes
objection:
  - T3B ruling writer_brief_bindings[1]: "write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'."
  - W6-004 device_notes writes 'no SBLGNT sign at 12:13', a form outside that list; the fact holds (pmarks_Rev.json: 12:13 is in rp_sbl_differences and not in sbl_variant_sites, s4_check.py)
disposition: correction
reason: T3B writer_brief_bindings item 2 allows a mark denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; the row writes 'no SBLGNT sign'. The fact holds: Rev.12.13 is in pmarks_Rev.json rp_sbl_differences and not in sbl_variant_sites. Both lenses class this as wording. I correct it and do not defer it, because the binding is a closed list of forms laid on every row: the form is the rule, and a denial outside the list is one a form-based check cannot recognise. One word changes and no fact does. Installed as written (correction 17).

finding: L1F-W6-004
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row sentence 'SBLGNT prints one more verse before 13:1, sbl:Rev.12.18, in the third person, <quotation> (sbl:Rev.12.18), as Rev_sbl.txt shows (EXTRACTED)': the person label is tiered EXTRACTED from the witness file. Section 8 rule 3 names person among the labels that are INFERRED; the strategy's own line on 5:9-5:10 (section 7, voice extent) writes 'the person labels are INFERRED'. work/s3.py (inputs: Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt, pmarks_Rev.json, rev_device_inventory.json, rev_web_departures.v1.json, private rows copy): the quotation itself collates to Rev_sbl.txt Rev.12.18 (MEASURED).
disposition: correction
reason: The row writes 'in the third person' of the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt prints the word and no person. The layer reports the token as third singular (sbl:Rev.12.18:1, V- 3API-S--, REPORTED; it has no twin), so the label is right and its tier is too high: under section 8 rule 3 a person label is INFERRED. The verb differs between the editions in text (first person in RP at the head of 13:1, third in SBLGNT), and the seam 12:17/13:1 does not rest on it: section 8 rule 11 forbids that and both rows say so. L1F asked for the sentence to be split and gave no text; correction 14 (L2O's text) splits it.

finding: L2-W6-004
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - Section 8 rule 3: a person label is INFERRED. The row writes 'in the third person' for the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt Rev.12.18 carries the bytes 'καὶ ⸀ἐστάθη' and no label.
  - The label holds at the layer's tier: sbl:Rev.12.18:1 parse_code V- 3API-S-- and its decode (person 3rd, number singular) are REPORTED (B:87-Re-morphgnt.txt, F:morphgnt_sblgnt_README), below EXTRACTED.
disposition: correction
reason: The row writes 'in the third person' of the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt prints the word and no person. The layer reports the token as third singular (sbl:Rev.12.18:1, V- 3API-S--, REPORTED; it has no twin), so the label is right and its tier is too high: under section 8 rule 3 a person label is INFERRED. The verb differs between the editions in text (first person in RP at the head of 13:1, third in SBLGNT), and the seam 12:17/13:1 does not rest on it: section 8 rule 11 forbids that and both rows say so. L2's appended sentence would leave the label inside the EXTRACTED sentence; L2O's text (correction 14) removes it from there and states it once at INFERRED.

finding: L2O-W6-010
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.12.13:2: parse V-2AAI-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.13:4: parse N-NSM (tier REPORTED, src A:REV.csv)
  - the onset warrant stamps 'a narrative verb and the dragon as subject' EXTRACTED; only the quoted words are
disposition: correction
reason: The onset sentence stamps 'a narrative verb and the dragon as subject' EXTRACTED with two quotations of 12:13. Rev_rp.txt prints words and no syntax, and section 8 rule 3 makes a grammatical label the writer's reading of the bytes, INFERRED. The layer supports the label and gives it no higher than REPORTED. So the content holds and the tier EXTRACTED does not. Layer rows: rp:Rev.12.13:2 V-2AAI-3S and rp:Rev.12.13:4 N-NSM, REPORTED, twins agreeing. The correction keeps both quotations EXTRACTED and states the reading as INFERRED. The onset itself is untouched: it also has an RP pilcrow at 12:13.

finding: L2O-W6-011
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row sbl:Rev.12.18:1: parse V- 3API-S-- (tier REPORTED, src B:87-Re-morphgnt.txt)
  - the sentence stamps 'in the third person' EXTRACTED and names Rev_sbl.txt, which prints the word and no person
disposition: correction
reason: The row writes 'in the third person' of the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt prints the word and no person. The layer reports the token as third singular (sbl:Rev.12.18:1, V- 3API-S--, REPORTED; it has no twin), so the label is right and its tier is too high: under section 8 rule 3 a person label is INFERRED. The verb differs between the editions in text (first person in RP at the head of 13:1, third in SBLGNT), and the seam 12:17/13:1 does not rest on it: section 8 rule 11 forbids that and both rows say so. Installed as written (correction 14).

finding: L2O-W6-012
by: L2O
kind: CONCERN
field: boundary_evidence_refs
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.12.13:2: parse V-2AAI-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.12.13:4: parse N-NSM (tier REPORTED, src A:REV.csv)
  - entry 0 stamps 'a narrative verb with the dragon as subject' EXTRACTED
disposition: correction
reason: Refs entry 0 stamps 'a narrative verb with the dragon as subject after the speech' EXTRACTED. It is the same label on the same bytes as in the rationale (rp:Rev.12.13:2 V-2AAI-3S, rp:Rev.12.13:4 N-NSM, REPORTED). With correction 13 the rationale carries the reading at INFERRED, so the entry keeps its quotation at EXTRACTED and says only that the words open the verse after the speech. The list is replaced whole; the other six entries are unchanged.

finding: L2O-W6-013
by: L2O
kind: CONCERN
field: device_notes
objection:
  - s08_more.py over rev_device_inventory.json formulae: enoixen_any, whose family value is septet_seal_control, lists Rev.12.16 in verses_rp
  - s04_rulings.py: none of the inventory's _PAIRS lists holds a verse of 12:13-12:17, so the denial is true of the device pairs and false of 'none of its families'
disposition: correction
reason: The row denies that rev_device_inventory.json lists any of its families in 12:13-12:17. No *_PAIRS list holds a verse there, but the formula enoixen_any, whose family value is septet_seal_control, lists Rev.12.16 in verses_rp, and my scan of every formula's verses_rp finds it the only one with a hit in those five verses (work/s03_measure.py). The denial is true of the device pairs and false as worded. Installed as written (correction 16). L2 raised nothing here.

finding: L2O-W6-014
by: L2O
kind: CONCERN
field: device_notes
objection:
  - t3_ruling_t3b.json writer_brief_bindings item 1: a denial is written only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; the row writes 'no SBLGNT sign'
  - pmarks_Rev.json sbl_variant_sites has no key Rev.12.13, so the fact itself holds; check_marks.py passes the sentence (rc 0, 0 flags)
disposition: correction
reason: T3B writer_brief_bindings item 2 allows a mark denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'; the row writes 'no SBLGNT sign'. The fact holds: Rev.12.13 is in pmarks_Rev.json rp_sbl_differences and not in sbl_variant_sites. Both lenses class this as wording. I correct it and do not defer it, because the binding is a closed list of forms laid on every row: the form is the rule, and a denial outside the list is one a form-based check cannot recognise. One word changes and no fact does. Same text as L1's (correction 17).

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-013
  - L2O-W6-014
verses: Rev.12.13-Rev.12.17
finding: device_notes: none of its families in 12:13-12:17; no SBLGNT sign at 12:13
what: DISAGREEMENT
ruling: upheld
reason: L2O raises both; L2 raises neither. No layer row bears on them: the inventory's formula enoixen_any at 12:16 and T3B's list of denial forms decide them. L1 raised the same two points independently.
