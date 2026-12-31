# The third correction to the Acts decision record (ruling R275)

The record before: `Acts/disputes.json.pre_26bc55159f2a` (also kept as `Acts/decision_trail/disputes.as_read.v5.json`).
The record after: digest starts 6f02bc4ee5d0. The answers: `Acts/decision_trail/record_answers.v3.json`.

Why: the first find test (FT1) did not pass, with 4 lookups where the limit is 3. Its finder showed that the page of M8-Acts-028 told the reader
two things that the fix pass had already made false: that Acts has no break at 7:1, and that it makes one at 7:2.

What was done:

1. All of Acts was compared, not this passage alone. `compare_reader_items.py` set each of the 47 end-review lines about the blind readers' breaks
   beside the breaks of the final rows (7072d9c1cd05). 44 lines still hold. Three lines (two items) no longer do: `Acts-READERS-NEITHER_DREW-05`
   (7:2) and `Acts-READERS-BOTH_DREW_WE_LACK-01` (7:1, listed under 028 and again under 027). The result is `compare.v2.json`.
2. Those three lines are marked as settled in the fix pass. The words of each item are unchanged; the mark and the reason stand beside them.
   The lists before are kept as `.pre_52df49d90010` and `.pre_14ae920dab23` beside the lists.
3. Six sentences in the entries of 027 and 028 now say the same, and say which edge each blind reader called wrong, in the reader's own words.
   The page shows `still_open` and not `positions`, so 028's `still_open` holds the short form.
4. The nine texts, old and new, are in `side_by_side.md`. One outside check (E2, `Acts/review/record_check/edit_v2/E2/`) read them beside the
   records they speak of and found no fault. It is no reader of the record and grades nothing.

Known and left as it is: the item `Acts-READERS-BOTH_DREW_WE_LACK-01` says in its own old note that 7:1 lies inside M8-Acts-028. Before the fix pass
it lay in M8-Acts-027. The ruling says that an item keeps its own words. One line of `routed_items.two_row_c.v1.jsonl` names the digest of the other
list as it was before; that digest leads to the kept copy.

No row, passage break, confidence, reason or story changed.

Files: `settle_r275.py` (makes the three changed files and the answers file), `compare_reader_items.py`, `staged_index.py` (the index as it would be),
`mk_edit2.py` (packet and brief of the outside check), `land_edit_check_E2.py`, `mkcfg4.py` and `mkcfg5.py` (the reader
test's settings; `mkcfg5.py` made the ones in force), `gen_reader_test_acts_v4.py` (makes `Acts/decision_trail/trail_reader_test.v1.json` from the
settings), `mk_ft_block_v2.py` (writes the find test's block), `port_verify_find_v3.py` (made the find test's checker, version 3).

Settings in force: `reader_test_settings.v3.json`. It is version 2 with one path changed: version 2 still named a working copy of
`Acts/fix_pass/row_statements_called_false.v3.json`; version 3 names the filed one. Both make the same reader test, byte for byte.

After this correction a second and last find test (FT2) was run on the corrected page. It did not pass: 4 lookups, limit 3
(`Acts/decision_trail/find_tests/FT2/`; rulings R275 point 7 and R281).
