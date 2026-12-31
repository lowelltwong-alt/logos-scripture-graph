LANE DB (rev_p0_d_ruling_db_a1#e1) - BOSS ruling on lane D - FINAL
ruling: ACCEPT_WITH_CORRECTIONS (no fix-up round; every count, list, pair and constant stands)
items: 17; UPHELD 6, DISMISSED 10, routed to the end review 1
Corrections: seven unique find-and-replace edits on the builder, exact text in d_ruling_db.json corrections_in_order and OUT\corrections.json:
E1 web_slice strips the stage file's continuation markers (|q1, |q2, |nb, |m, pilcrow) before slicing (fixes row 69, Rev.5.9).
E2 the WEB-quotation assertion tests each quotation in its own verse through rev_lib (it now fails on the landed defect: run A, exit 1).
E3 the count assertion gains DA2's independent bounded recount.
E4 STOPS and E5 GLUE are written as escapes, as logic_changes says.
E6 every self_assertions entry gains kind: 17 test, 6 construction_invariant.
E7 produced_by gains corrected_by (provenance of this ruling).
Expected after corrections (my copy, run B exit 0, 23 PASS; selftest 13/13): builder sha256 bd2d0af9ac53f1a72964604c5f99cbb6eb7356d644da48ad909afa379bceca5d
inventory sha256 639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f; it differs from the landed one in 25 places only: row 69's web_slice, corrected_by, 23 kind fields.
report.json stays as landed (lane D's run record, not installed).
Routed: the formula set, family roles, web_triggers and claim-arm families (lane D's choices).
Check lanes: both did what their briefs asked. Gap neither closed: the Romans crosswalk is verified by no lane (tier REPORTED; the port lane must confirm it).
Carry to the port lane: read split_zone_hits beside the pairs; 7:5-8 offsets are pre-removal; [fn] stays in WEB slices.
Not verified: OW-42 (outside my ledger range, REPORTED by the launch message); the pinned builder unpatched (both lanes reproduced it).
d_ruling_db.json sha256: d20f875634b7585ac5cf53407a7b1c750b110c00a32b8f01c4c448285b222519
I ran no listing and no glob, no recursive search and no existence check.
