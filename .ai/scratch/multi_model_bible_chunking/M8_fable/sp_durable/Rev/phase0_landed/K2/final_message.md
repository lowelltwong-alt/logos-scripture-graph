# Lane K2 (rev_toolkit_review_k2_a1#e1), claude-fable-5-2, blind Fable CHECKER under OW-42
Verdict: not_fit. 6 DEFECTs stand, each with an exact correction (17 find-and-replace edits, OUT/k2_corrections.json).
Tool table: 45 contracts confirmed, 7 in defect. Named targets: code does what the ruling says 8 of 8; toolkit states it truly 4 of 8.
D1 selfcheck: the 'no CR byte' check cannot fail (text read turns CR LF into LF); MEASURED on a CRLF copy.
D2 toolkit: 'Every other scanned file has no write site' against its own row (the two tests: 4 and 10).
D3 toolkit: T1B's TAIL REF and PROSE REF arms, T3B's C5, TB's I13 and I09 are not described (omissions).
D4 selfcheck: TOOLKIT.md is RED on two source line numbers (155, 174) and E65_EXEMPT cannot reach that pin.
D5 toolkit: 'subprocess sites: 12' counts calls by name; one is a spawn statement.
D6 toolkit: the prose dual-pair arm reads as RED; a wrong pair leaves status GREEN, exit 0 (MEASURED).
E-65 floor, all seven failures are FALSE HITS, no breach: citation_sweep.py and spec_t1.py (papyrus and uncial
numbers in the CROSS regex, and a P115 control fixture), _test_tools_rev.py (that fixture), _test_marks_tools_rev.py
(a lineage line range), _adapt_tools_rev.py and spec_t3.py (predecessor totals and a line pointer named as lineage),
TOOLKIT.md (write-site line numbers). 25 E65_EXEMPT entries given; the seven existing ones are sound.
Tested: with all corrections in a second mirror the generator writes and the selfcheck is GREEN 137/137.
The pinned generator rewrites the candidate TOOLKIT.md byte for byte. T4's three findings confirmed.
Open for the BOSS: C5's door (a verse number in another row field still discloses, MEASURED); tool facts unguarded after generation.
toolkit_review_k2.json sha256 dd16564f26bf9661dda43f3b91ae3d2c73af6144282103b0db96f0113861d18e
E-19: I ran no listing and no glob, no recursive search and no existence check; every path was opened by exact name.
No git, no receipt, no registry, nothing written outside OUT. Pins 93/93 match. Runs: generator 2, selfcheck 2.
