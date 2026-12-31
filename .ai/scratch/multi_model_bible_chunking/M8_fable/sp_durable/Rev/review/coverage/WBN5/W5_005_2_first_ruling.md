# W5-005, 8:13-8:13: what the first judge decided on this row

finding: L1-W5-004
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md (granularity paragraph): 'A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates)' and 'A one-verse row is allowed only where both faces carry a stated warrant; the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21, each to be argued and none prescribed.' 8:13 is in neither list (s05_verify.py STRAT scan of every 'one-verse' occurrence).
  - _validate_writer_part_rev.py W5_rows.jsonl --part W5 (rc 0, GREEN) warns: 'W5-005: one-verse row at 8:13, outside §6's candidates; both faces need a stated warrant'.
  - W5-005 states both warrants (8:12/8:13 C-graded onset; TRUMPET with ordinal at 9:1 for the close) but, unlike W5-001, W5-004, W5-006 and W5-013, which cite the candidate lists, does not disclose that 8:13 is outside them; the rival 8:13-9:12 (RP's paragraph: no RP pilcrow at 9:1, next at 9:13, pmarks_Rev.json) remains live.
disposition: dismissed
reason: Section 6 allows a one-verse row where both faces carry a stated warrant and calls its lists candidates it expects, none prescribed; W5-005 states both warrants, and the strategy's TRUMPET line makes 9:1 a row onset inside P17, which leaves 8:13 alone. No rule of section 8 asks a row to disclose that its verse is outside the expected list; the validator's line is a warning and its verdict is GREEN (run on the private copy, rc 0).

finding: L1F-W5-003
by: L1F
kind: DEFECT
field: device_notes
objection:
  - book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'. pmarks_Rev.json rp_paragraph_starts: 0 of its 65 entries is a chapter's first verse (s02_checks.py); TOOLKIT.md line 84 says the same ('none of them on a chapter's first verse').
  - W5-005 device_notes: "RP's paragraph thus runs on from the eagle's cry through the fifth sounding, which informs the rival above and decides nothing (INFERRED)." The run-on from 8:13 into 9:1-9:12 rests on the lack of a mark at 9:1, which heads chapter 9. The same inference stands in the question sentence of this field ('as RP's paragraph does') and in the rival's first sentence (L1F-W5-004).
  - Rows W5-007, W5-008, W5-009 and W5-010 each write the rule's disclaimer for 10:1 or 11:1 (s02_checks.py: 'heads chapter' present=True); W5-005 and W5-006 write none for 9:1 (present=False).
  - What the bytes do bear: the boundary_evidence_refs entry at rp:Rev.9.13 is true of the staged list (the entry after Rev.8.13 in rp_paragraph_starts is Rev.9.13); it says nothing of RP's paragraph across the head of chapter 9.
disposition: fixup_order
reason: Upheld. Section 8 rule 9 bars a conclusion from the absence of a pilcrow at a chapter's first verse; the strategy's own overlay paragraph says such an absence is a disclosure and counts neither way.

finding: L1F-W5-004
by: L1F
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'. pmarks_Rev.json rp_paragraph_starts: 0 of its 65 entries is a chapter's first verse (s02_checks.py); TOOLKIT.md line 84 says the same ('none of them on a chapter's first verse').
  - W5-005 strongest_rejected_alternative opens "8:13-9:12 as one row, following RP's paragraphing (INFERRED)." and goes on "In pmarks_Rev.json there is no RP pilcrow at 9:1 (EXTRACTED)." The rival is thus grounded on the lack of a mark at a chapter's first verse. Its other ground, the woes of 8:13 answered by the notice of 9:12, stands in the next sentence and is untouched by this correction.
disposition: fixup_order
reason: Upheld on the same rule; the rival keeps its other ground.

finding: L2-W5-002
by: L2
kind: DEFECT
field: device_notes
objection:
  - pmarks_Rev.json rp_paragraph_starts (s04_build.py): Rev.8.13 present True, Rev.9.1 present False, Rev.9.13 present True; 9:1 is a chapter's first verse
  - book_strategy_Rev.md section 8 rule 9 (copied in the brief): 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'
  - W5_rows.jsonl line 5, device_notes: the sentence beginning "RP's paragraph thus runs on" and the end-review question's "as RP's paragraph does" both conclude that RP's paragraph runs from 8:13 through 9:1-9:12; the only basis is that no pilcrow stands at 9:1
  - rows W5-007, W5-008, W5-009 and W5-010 of the same file apply the rule at 10:1 and 11:1 ('concludes nothing from that, the cause being UNAVAILABLE'); W5-005 does not apply it at 9:1
disposition: fixup_order
reason: Upheld; see L1F-W5-003.

finding: L2-W5-003
by: L2
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - pmarks_Rev.json rp_paragraph_starts (s04_build.py): Rev.8.13 present True, Rev.9.1 present False, Rev.9.13 present True; 9:1 is a chapter's first verse
  - book_strategy_Rev.md section 8 rule 9 (copied in the brief): 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'
  - W5_rows.jsonl line 5, strongest_rejected_alternative: "8:13-9:12 as one row, following RP's paragraphing (INFERRED)." names RP's paragraphing as what the rival follows; that paragraph extent rests on the absence at 9:1 (finding L2-W5-002). The rival itself stands on the answer of 9:12 to 8:13, which the row's next sentences give
disposition: fixup_order
reason: Upheld as a rule 9 defect and not as wording only: the phrase grounds the rival on the absence at 9:1.

finding: L2O-W5-003
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - pmarks_Rev.json rp_paragraph_starts, read by work/b1_findings.py: none of the 22 chapter-first verses is in the list, so no mark at 9:1 is the staging's uniform silence at chapter heads and tells nothing about where RP's paragraph runs
  - book_strategy_Rev.md section 8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse; section 4 says the absence is disclosed and counts neither for nor against a seam
  - The rival is built on 'following RP's paragraphing', which for 8:13-9:12 needs the absence at 9:1 to mean that the paragraph runs on. W5-007, W5-008, W5-009 and W5-010 disclose the same silence at 10:1 and 11:1 and conclude nothing; this row does not
disposition: fixup_order
reason: Upheld; see L1F-W5-004. This lens's added disclaimer after the 9:1 denial is installed.

finding: L2O-W5-004
by: L2O
kind: DEFECT
field: device_notes
objection:
  - pmarks_Rev.json rp_paragraph_starts, read by work/b1_findings.py: none of the 22 chapter-first verses is in the list, so no mark at 9:1 is the staging's uniform silence at chapter heads and tells nothing about where RP's paragraph runs
  - book_strategy_Rev.md section 8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse; section 4 says the absence is disclosed and counts neither for nor against a seam
  - pmarks_Rev.json rp_paragraph_starts does hold Rev.8.13 and Rev.9.13; what the row adds, that the paragraph 'runs on' between them, rests only on the missing mark at 9:1, a chapter's first verse
disposition: fixup_order
reason: Upheld; see L1F-W5-003.

finding: L2O-W5-005
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Row text: 'a narrative verb with a new subject' stands in a sentence whose one tier word is EXTRACTED
  - book_strategy_Rev.md section 8 rule 3: a grammatical label is your reading of the bytes and is INFERRED; rev_device_inventory.json lists the families at 9:1 and no verb or subject label
  - Extract rows rp:Rev.9.1:4 (V-AAI-3S) and rp:Rev.9.1:3 (N-NSM) bear the label out at REPORTED, so the tier is wrong and the reading is not
disposition: fixup_order
reason: Upheld. A grammatical label stands under EXTRACTED in the close warrant (section 8 rule 3); the label is right and the tier is wrong.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W5-005
verses: Rev.8.13-Rev.8.13
finding: boundary_rationale: a narrative verb with a new subject, listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED)
what: DISAGREEMENT
ruling: upheld
reason: L2 gave HOLDS and no finding; L2O filed the tier. rp:Rev.9.1:4 V-AAI-3S and rp:Rev.9.1:3 N-NSM (REPORTED) bear the label; both lenses read the layer rows alike. The label is a reading and its tier is INFERRED under section 8 rule 3, so L2O's finding stands. Order FX-W5-05.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W5-003
  - L2O-W5-003
verses: Rev.8.13-Rev.8.13
finding: strongest_rejected_alternative: 8:13-9:12 as one row, following RP's paragraphing (INFERRED).
what: DISAGREEMENT
ruling: upheld
reason: L2 files it as wording and L2O as a row defect. Measured on pmarks_Rev.json, not the layer: Rev.9.1 is absent from rp_paragraph_starts and 0 of 65 entries is a chapter's first verse. It is a rule 9 defect. Order FX-W5-04.
