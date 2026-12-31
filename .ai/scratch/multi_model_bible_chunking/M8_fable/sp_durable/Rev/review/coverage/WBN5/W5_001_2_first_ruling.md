# W5-001, 8:6-8:7: what the first judge decided on this row

finding: L1-W5-001
by: L1
kind: DEFECT
field: device_notes
objection:
  - W5-001 device_notes carries two sentences with no tier word: the disclosure line of rev_web_departures.v1.json departure_list ref Rev.8.7, copied whole (s07_build.py asserts the identical string in both), which states a grammatical reading of RP and SBLGNT at 8:7 ('3sg passive').
  - book_strategy_Rev.md section 8 rule 3: every witness reading carries its tier word; a value taken from another file is EXTRACTED as to what the file says and REPORTED as to its truth; a grammatical label is a reading. s05_verify.py's tier scan lists this as the only untiered sentence in the 13 rows (NOTIER W5-001 device_notes).
disposition: fixup_order
reason: Upheld. The two sentences of the departure line are the row's only sentences with no tier word (section 8 rule 3). The order keeps the line verbatim and adds one EXTRACTED sentence after it; this lens's two-tier sentence is not installed because convention C9 gives a sentence one tier word.

finding: L1F-W5-001
by: L1F
kind: DEFECT
field: span
objection:
  - book_strategy_Rev.md section 2 ruling 2 (line 86): 'A septet formula opens a septet-member ROW.' Its TRUMPET line (line 54): 'opens septet-member rows'. Section 6 (line 229): 'A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates) has its own formula and ordinal as its stated warrant', and the grouping rival it names is 'the first four trumpets in 8:7-8:12'. All three start a row at 8:7; W5-001 starts at 8:6 and holds 8:7 as its second verse.
  - rev_device_inventory.json: TRUMPET_PAIRS holds 8:7 and no family holds 8:6; strategy_plan_Rev.json cal_no_onset verses_web holds 8:7 and not 8:6 (s02_checks.py: 'first verse 8:6 in cal_no_onset=False', 'TRUMPET verses in span=[8:7]', 'first-is-TRUMPET=False').
  - pmarks_Rev.json rp_paragraph_starts holds Rev.8.6 and Rev.8.7 (s02_checks.py: 'RP pilcrows span+next: 8:6, 8:7, 8:8'): the edition sets 8:6 apart from 8:7. The row discloses both marks.
  - Rev_rp.txt Rev.8.6: the subject is οἱ ἑπτὰ ἄγγελοι (rp:Rev.8.6) and the predicate ἡτοίμασαν ἑαυτοὺς ἵνα σαλπίσωσιν (rp:Rev.8.6): the verse tells the readiness of the seven (INFERRED reading of the bytes), while the rationale calls 8:7 'the sounding it prepares' and so binds the seven's readiness to the first member by grouping.
  - Typing: unit_type is vision_report, so 8:7, the first verse of the section 5 trumpet register, is the only one of this part's six TRUMPET verses (8:7 8:8 8:10 8:12 9:1 9:13) that opens no septet_member row. C4 tests rows typed septet_member only, so no check sees it (_validate_writer_part_rev.py --part W5: problems []). No first-person seeing or hearing form stands in rp 8:6-8:7 (s02_checks.py).
  - For the row: at 8:7 the ordinal has no noun after it, Καὶ ὁ πρῶτος ἐσάλπισεν (rp:Rev.8.7), in both witnesses, where the other six TRUMPET verses have the noun (re-measured by s02_checks.py on Rev_rp.txt and Rev_sbl.txt: holds). The row names the split 8:6 | 8:7 as its first rival and puts the question to Fable's end review.
disposition: fixup_order
reason: Upheld on the binding strategy and the bytes; the lenses split on this row and the split is not counted. Section 2 ruling 2 and the TRUMPET line give a septet formula a member row of its own, section 6 names 8:7 as a one-verse member candidate and writes the grouping rival from 8:7, and 8:7 is in TRUMPET_PAIRS and cal_no_onset while 8:6 is in neither. The row leaves the first member of the trumpet register without a septet_member row and types it vision_report where no vision formula stands. The row's own evidence for the join, the ordinal with no noun at 8:7 (re-measured: 6 of 7 in both witnesses), is real and is kept as the new member row's strongest rejected alternative. The part itself parts 8:13 from 9:1 so as not to hide a member's head. The remedy moves a seam and needs a writer.

finding: L1F-W5-002
by: L1F
kind: DEFECT
field: device_notes
objection:
  - W5-001 device_notes holds two sentences with no tier word: "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'." and "The referent is unchanged." (s03_flags_tiers.py: the only two sentences of the part's three prose fields without a tier word). Section 8 rule 3: every witness reading carries its tier word.
  - The two sentences equal the disclosure_line of Rev.8.7 in rev_web_departures.v1.json byte for byte (s04_build.py asserts the substring), so their tier is EXTRACTED as to what that file says. The WEB words stand in Rev_web_clean.txt Rev.8.7 (sweep.py --web "they were thrown": count 1, Rev.8.7).
disposition: fixup_order
reason: Upheld; this lens's form of the added sentence is the one installed.

finding: L2-W5-001
by: L2
kind: DEFECT
field: device_notes
objection:
  - W5_rows.jsonl line 1, device_notes: two sentences state a witness reading (person, number and voice of the verb at Rev.8.7 in RP and SBLGNT) and a WEB wording with no tier word: "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'. The referent is unchanged."
  - book_strategy_Rev.md section 8 rule 3 (copied in the brief): every witness reading carries its tier word; section 10 C9
  - rev_web_departures.v1.json departure_list ref Rev.8.7 disclosure_line equals the two sentences byte for byte (s02_dossier.py printed the entry); the wording is the file's, so EXTRACTED is the tier the evidence supports
  - layer: rp:Rev.8.7:13 parse_code V-API-3S and sbl:Rev.8.7:13 parse_code 'V- 3API-S--' (both REPORTED) support the label itself; Rev_web_clean.txt Rev.8.7 holds 'they were thrown': True (s04_build.py)
disposition: fixup_order
reason: Upheld as to the defect. This lens's correction writes inside the copied line, which the part validator's WRB check wants verbatim, so the installed remedy is the sentence after the line.

finding: L2O-W5-001
by: L2O
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.8.7 has ἐβλήθη and Rev_sbl.txt Rev.8.7 has the same word; the row quotes neither
  - rev_web_departures.v1.json departure_list entry Rev.8.7, disclosure_line: the two sentences are that line word for word, with no tier word and no source named in this field (work/s08_checks.py finds no other tier-less sentence in the part outside the attribution lines)
  - Rev_web_clean.txt Rev.8.7: “they were thrown to the earth”; the line gives the WEB words in straight single quotes with no web: token
  - book_strategy_Rev.md section 8 rule 3: every witness reading carries its tier word. Mitigation: the refs entry for web:Rev.8.7 names the file with EXTRACTED, and _validate_writer_part_rev.py demands the line verbatim, so the remedy keeps the line and adds its source, tier and bytes
disposition: fixup_order
reason: Upheld. The line is kept verbatim; the added sentence is the short form, without a second quotation of the verb.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W5-001
  - L2O-W5-001
verses: Rev.8.6-Rev.8.7
finding: device_notes: RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'. The referent is unchanged.
what: DISAGREEMENT
ruling: upheld
reason: Both find the line tier-less; L2 calls it a DEFECT and rewrites inside the line, L2O a CONCERN and adds after it. rp:Rev.8.7:13 V-API-3S and sbl:Rev.8.7:13 V- 3API-S-- (REPORTED) bear the label. The defect stands (section 8 rule 3) and the remedy is L2O's shape, because the line must stay verbatim. Order FX-W5-02.
