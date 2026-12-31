# W9-006, 20:11-20:15: what the first judge decided on this row

finding: L1-W9-003
by: L1
kind: DEFECT
field: device_notes
objection:
  - check_w9.py H2 (sentence split of device_notes against the seven tier words): four sentences of W9-006 device_notes carry no tier word: 'RP and SBLGNT have a 3pl possessive ...', 'The referent is unchanged.', 'Found by reading (WRA1), not by rule.' and 'A [fn] marker stands in the WEB verse; its text is not staged.'; they state witness readings, grammatical labels and a mark, which §8 rule 3 requires to carry a tier word (a grammatical label is INFERRED).
  - rev_web_departures.v1.json departure_list entry Rev.20.13: its disclosure_line equals those four sentences byte for byte as check_w9.py printed it; the file's provenance_tier reads EXTRACTED.
  - run_validator_suite.py web_quotes flag on [5].device_notes, a6_web_wording_without_the_convention, quote 'each one according to his'; the words stand verbatim in Rev_web_clean.txt at 20:13 (check_w9.py B), and pmarks_Rev.json web_footnote_verses holds 20:13 (check_w9.py D).
disposition: correction
reason: Upheld. Four sentences of W9-006 device_notes state witness readings, person and number labels and a WEB mark with no tier word, against §8 rule 3. They are the 20:13 disclosure line of rev_web_departures.v1.json byte for byte (re-measured), and the labels hold on the layer (rp:Rev.20.13:22 V-API-3P and rp:Rev.20.13:27 P-GPM, with agreeing SBLGNT twins, each REPORTED). Strongest point the other way: the line is a pinned file's own text, and that file gives one provenance tier to its whole list, so the fault may lie in the source line and not in the row. That is why the copied line is left untouched and its tiers are stated after it. L1 put the same facts in one sentence with four tier words; convention C9 asks one tier word to a sentence, so they are installed as three sentences.

finding: L1F-W9-008
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Row W9-006 device_notes holds four sentences with no tier word (s3_check.py lex NOTIER): 'RP and SBLGNT have a 3pl possessive ... the WEB has 'each one according to his works'.', 'The referent is unchanged.', 'Found by reading (WRA1), not by rule.', 'A [fn] marker stands in the WEB verse; its text is not staged.' Strategy §8 rule 3 asks a tier word on every witness reading and mark claim.
  - The four sentences are the disclosure_line of rev_web_departures.v1.json at Rev.20.13, byte for byte (s6_build.py: True). 'WRA1' is a lane id of that file's read_by list, not a script, a file or a witness.
  - The WEB words are verbatim (Rev_web_clean.txt, 20:13 line: found True) but stand in straight single quotes with no web: ref; run_validator_suite.py web_quotes flags them a6_web_wording_without_the_convention, and universals flags the word 'each'.
disposition: for_fable_end_review
reason: The tier part of this finding is cured by correction 12 (see L1-W9-003). What remains is a convention question that the bytes do not settle, so it goes to the end review. The copied line equals the disclosure_line of rev_web_departures.v1.json byte for byte (re-measured), and no binding of the three pinned phase-0 rulings that I searched (T1B writer_brief_rules, T3B and FXB writer_brief_bindings) speaks of that line, so whether a writer was ordered to copy it whole is unknown to this lane. Three things stay in the copied line of W9-006: a lane id, WRA1, which is no script, file or witness; five WEB words in straight single quotes without a web: ref (the suite's a6 triage flag, and a universals flag on 'each'); and the claim 'Found by reading, not by rule', which tells how a lane worked and not what the text has. Strongest reason to have edited the line now: L2O offers an exact edit that clears the a6 flag. Reason against, which prevails: the edit would make the row differ from the pinned source it copies, in all the rows of the book that carry such a line, and that is one campaign-wide decision and not a W9 correction.

finding: L2-W9-005
by: L2
kind: CONCERN
field: device_notes
objection:
  - device_notes carries, byte for byte, the disclosure_line of rev_web_departures.v1.json for Rev.20.13 (s03_analyze.py G: verbatim True): four sentences that state a witness reading (a third-plural possessive and verb in RP and SBLGNT), a WEB wording and a mark claim (a [fn] marker in the WEB verse) with no tier word. Rule 3 of section 8 asks a tier word on every witness reading and mark claim; the same reading carries INFERRED in the row's boundary_rationale.
  - The layer supports the labels: rp:Rev.20.13:22 (V-API-3P) and rp:Rev.20.13:27 (P-GPM) with twins sbl:Rev.20.13:22 (V- 3API-P--) and sbl:Rev.20.13:27 (RP ----GPM-) (tier REPORTED on both sides); Rev_rp.txt Rev.20.13 reads καὶ ἐκρίθησαν ἕκαστος κατὰ τὰ ἔργα αὐτῶν. The copied line is the pinned file's own text, so the row may stand; the correction adds one sentence that names the source and its tier and leaves the copied line untouched.
  - run_validator_suite.py, member web_quotes, flags the WEB words 'each one according to his' in this field as a6_web_wording_without_the_convention (five or more WEB words owe curly double quotes and an in-field web: ref). The words stand inside the copied line. The flag is a question for the BOSS; the correction does not touch the copied line, and the same question arises wherever a row carries a disclosure line whole.
disposition: correction
reason: Upheld, and its form of remedy is the one installed: leave the copied 20:13 line whole and state its source and tier after it. I add two short sentences to L2's one, because the labels in the line are a reading of the bytes (INFERRED under §8 rule 3, though the layer supports them at REPORTED: rp:Rev.20.13:22 and 20.13:27 with their twins) and the [fn] site is a mark claim that pmarks_Rev.json web_footnote_verses records (EXTRACTED). Strongest point the other way is L2O's: put the WEB words into the campaign's quotation form inside the line. That would clear the a6 triage flag but would make the row differ from the pinned line it copies; that question goes to the end review under L1F-W9-008.

finding: L2O-W9-002
by: L2O
kind: CONCERN
field: device_notes
objection:
  - W9-006 device_notes: the departure sentence states the RP, SBLGNT and WEB readings at 20:13 and carries no tier word (§8 rule 3; C9); its text is the disclosure_line of rev_web_departures.v1.json Rev.20.13 (EXTRACTED, that file).
  - run_validator_suite.py on work/W9_rows.jsonl: web_quotes flag a6_web_wording_without_the_convention at [5].device_notes on the WEB words of Rev_web_clean.txt Rev.20.13, written in single quotes with no in-field web: ref.
  - The grammar in the sentence holds on the layer: ἐκρίθησαν (rp:Rev.20.13) V-API-3P, ἕκαστος (rp:Rev.20.13) A-NSM, αὐτῶν (rp:Rev.20.13) P-GPM, each with an agreeing SBLGNT twin (REPORTED, A:REV.csv and B:87-Re-morphgnt.txt); see layer_recheck.
disposition: correction
reason: Upheld as to the missing tier word; a different remedy is installed. L2O would rewrite the WEB words inside the copied 20:13 line into curly double quotes with a web: ref and a tier word. Strongest point for it: one edit cures the tier defect and clears the suite's a6 triage flag. I leave the line whole and add tier sentences after it (correction 12), because the line equals a pinned file's text byte for byte and I cannot tell whether a writer was ordered to copy it so; the delimiter question goes to the end review under L1F-W9-008. The grammar L2O re-checked holds on my own reading of the layer (rp:Rev.20.13:22, 20.13:27 and twins).

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W9-005
  - L2O-W9-002
verses: Rev.20.11-Rev.20.15
finding: device_notes: the untiered 20:13 departure line (L2: append a source sentence; L2O: rewrite the WEB words inside the line)
what: DISAGREEMENT
ruling: upheld
reason: Both read the layer alike (rp:Rev.20.13:22 V-API-3P, 20.13:27 P-GPM; sbl:Rev.20.13:22 V- 3API-P--, 20.13:27 RP ----GPM-; rp:Rev.20.13:23 A-NSM per L2O, not re-read by me). Both findings are upheld; L2's form of remedy is installed (correction 12) and L2O's edit of the copied line goes to the end review.
