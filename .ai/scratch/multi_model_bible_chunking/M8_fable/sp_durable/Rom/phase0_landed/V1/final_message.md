# Lane V1 (rom_review_tooling_v1_a1#e1, claude-opus-5-5, grader_fallback OW-25): validator and ngram7 under TB's class rulings

Result: implemented TB's validator_change for C1, S6, T, R and A. N is not implemented (TB made it conditional, and no pinned file defines the [WARRANT-*:near/far] tags).
Files in OUT: _validate_writer_part_rom.py, ngram7.py, _test_validate_writer_part_rom.py, _test_review_tooling_rom.py (only lines 134 and 148 changed), diff_summary.json, measure.json, report.json.
Validator test: 95/95 PASS (69 old cases plus 26 new V1 cases). 5 old cases changed, each with a stated reason. The adversarial negated-closure fixture (11:7) is RED (C1) under V1; the pinned validator raised no C1 there.
Measured on today's rows (pinned -> V1), every part goes from GREEN to RED:
  problems: A-1 65 (W1,W3,W4,W5,W6,W8 carry the template's short line); C1 17 (16 rows at cal parent starts lack the C1-R1 declared form; W3-012 opens at 5:18, no parent start, with no closure); R-5 2 (W1-006, W1-010); S6-C 1 (W9-005); S6-E 1 (W9-006); C1-R5 0
  warnings: C1-PLAN-SEAM 1 (W4-001); S6-F 4; C8-READING-TIER 138; the C8 no-tier-word warnings fall from 80 to 56
ngram7 on draft_rows_combined: 24 -> 16 grams. All 8 kind-1 grams are gone; the 16 left are disclosure boilerplate (kind 2, not ruled). A salted line is still caught (fixture).
FINDING (blocks install as-is): the review harness with the two new pins stops at line 1028. Its arm "applier: ACCEPT_WITH_CORRECTIONS on the real W1 rows, validator GREEN" is now REFUSED because the V1 validator finds W1 RED (A-1); accepted/W1_rows.jsonl is never written. Control: the pinned harness with the pinned tools passes 126/126.
FINDING (N): all 42 onset:near tags cite the row's own first verse, and 41 onset:far tags cite the verse before. That is the opposite of N-1. The close tags agree with N-1. This is the orchestrator's swap sweep under TB's N.
Digest references: only the harness (lines 134 and 148) holds either old digest among the pinned files (the ledger was not searched).
No row was changed. No write outside OUT. No git, receipt or registry. I ran no listing and no glob.
