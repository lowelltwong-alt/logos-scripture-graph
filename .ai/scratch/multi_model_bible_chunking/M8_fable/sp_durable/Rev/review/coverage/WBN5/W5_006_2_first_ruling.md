# W5-006, 9:1-9:12: what the first judge decided on this row

finding: L1-W5-011
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - rev_device_inventory.json formulae.kai_edothe (family vision) lists Rev.9.3 and Rev.9.5 inside 9:2-9:11, and formulae.enoixen_any (septet_seal_control) lists Rev.9.2 (s03_facts.py). The row's own earlier sentence names KAI_EDOTHE at 9:3 and 9:5 and 'no onset family from 9:2 to 9:11', so 'no new formula' overstates; 'no new onset formula' is what the inventory supports.
disposition: fixup_order
reason: Upheld. "No new formula" is contradicted by the row's own KAI_EDOTHE sentence and by KAI_EDOTHE_PAIRS at 9:3 and 9:5; one word restores the fact.

finding: L1F-W5-005
by: L1F
kind: DEFECT
field: device_notes
objection:
  - book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'. pmarks_Rev.json rp_paragraph_starts: 0 of its 65 entries is a chapter's first verse (s02_checks.py); TOOLKIT.md line 84 says the same ('none of them on a chapter's first verse').
  - W5-006 device_notes: "pmarks_Rev.json has no RP pilcrow at 9:1, 9:2, 9:3, 9:4, 9:5, 9:6, 9:7, 9:8, 9:9, 9:10, 9:11 or 9:12 (EXTRACTED). So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED)." That RP's paragraph was 'begun at the eagle' (8:13) and reaches this row rests on the first of those twelve, 9:1, which heads chapter 9. The other eleven do bear the reading that no RP paragraph starts inside 9:2-9:12; the row writes no chapter-head disclaimer (s02_checks.py: 'heads chapter' present=False).
disposition: fixup_order
reason: Upheld on the same rule; the eleven interior denials stand.

finding: L1F-W5-006
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W5-006 strongest_rejected_alternative: one sentence closed by (EXTRACTED) carries the row's own judgment '9:12 has no scene of its own' beside two facts of book_strategy_Rev.md (s03_flags_tiers.py, tier-scope scan). The judgment is INFERRED; under one tier word it reads as extracted from the strategy.
  - The two strategy facts hold: section 2 ruling 4 (line 88) and the WOE_DEPARTED line (line 57) make 9:12 the close of P17, and section 6 (line 229) expects one-verse rows at 8:1, 11:14, 11:19, 15:1 and 22:21, not at 9:12.
disposition: fixup_order
reason: Upheld. The row's judgment stands under EXTRACTED beside two strategy facts.

finding: L2-W5-004
by: L2
kind: DEFECT
field: device_notes
objection:
  - pmarks_Rev.json rp_paragraph_starts (s04_build.py): Rev.8.13 present True, Rev.9.1 present False, Rev.9.13 present True; 9:1 is a chapter's first verse
  - book_strategy_Rev.md section 8 rule 9 (copied in the brief): 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'
  - W5_rows.jsonl line 6, device_notes: "So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED)." The row's first verse is 9:1; the paragraph is said to run in from 8:13 only because 9:1 carries no pilcrow
  - pmarks_Rev.json rp_paragraph_starts holds none of 9:2 to 9:12 (s04_build.py: True), so the interior denials are true and may inform
disposition: fixup_order
reason: Upheld; the minimal disclaimer is installed and this lens's further sentence on 9:2-9:12 is not, since the row's denial sentence already carries those verses.

finding: L2O-W5-006
by: L2O
kind: DEFECT
field: device_notes
objection:
  - pmarks_Rev.json rp_paragraph_starts, read by work/b1_findings.py: none of the 22 chapter-first verses is in the list, so no mark at 9:1 is the staging's uniform silence at chapter heads and tells nothing about where RP's paragraph runs
  - book_strategy_Rev.md section 8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse; section 4 says the absence is disclosed and counts neither for nor against a seam
  - The sentence before it lists 9:1 among the twelve verses with no RP pilcrow and draws from the whole list that the paragraph begun at 8:13 runs through the row; the step from 8:13 to 9:2 passes only through 9:1
disposition: fixup_order
reason: Upheld; see L1F-W5-005.
