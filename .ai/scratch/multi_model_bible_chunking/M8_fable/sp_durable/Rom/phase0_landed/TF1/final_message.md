# TF1 confirm lane - rom_tool_fix_confirm_tf1_a1#e1 (claude-opus-5-5)

Brief and contract digests match; all 14 pinned inputs match disk (0 CR bytes in each).

VERDICT: fix_1_sweep CONFIRMED; fix_2_line_endings CONFIRMED. No defects.

- Diffs: sweep.py changes only lines 47 and 52 (norm_english applied to the WEB text); the three report tools each
  change one line (check_atomic_isolation 150, run_validator_suite 153, _test_marks_tools_rom 784) adding newline="\n".
  Receipt before/after digests match the pre-images and fixed files.
- Sweep: 14 queries (10 with apostrophe/quote/dash, 4 plain); my own parser+fold equals the fixed tool in verses,
  tokens and refs on all 14. Pre-image gave 0 on every apostrophe/curly-quote query; plain queries equal before/after.
- _test_sweep_web.py: PASS on fixed (exit 0), FAIL on pre-image (exit 1), as the receipt says.
- CR bytes, fixed vs pre: review_scope 0 vs 70; validator_report 0 vs 1570; test manifest 0 vs 11248.
  Reports equal after CR removal except validator_report /rows_file (path). Test: 853/853 pass both versions.
- Sibling sites: only _test_marks_tools_rom.py:497 (temp cm_vectors.jsonl) can still emit CR; throwaway, not digested.

For Fable end review (not defects): the fold conflates em/en dash with ASCII hyphen - query "—" returns 6 verses,
4 of them only hyphenated compounds (pre-image: 4, all false); ' conflates apostrophe and single quotes. The test
shares sweep.py's loader and copies norm_english's mapping. Receipt's 4th file (_test_review_tooling_rom.py) not pinned
here, not checked.

E-19: no listing, no glob, no recursive search, no existence check. No git, no receipts, no writes under SP.
Output: confirm_tf1.json beside this file.
