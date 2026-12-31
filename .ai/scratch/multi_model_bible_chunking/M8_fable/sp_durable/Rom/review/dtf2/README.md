# DTF2: the repeat find test of Romans (after the close)

One find-test reader, claude-sonnet-5-5, granted by the owner as item 4 of OW-54 ("yes I approve all four", 2026-12-21T15:26:58.774Z; ledger lines 5125-5155), opened after TF7.
It runs on the decision index rebuilt on the final rows 664aea2cdd20 (decision_index_Rom.v1.jsonl 704faa1e03b1, receipt decision_trail/index/index_rebuild_receipt.2026-12-22.v1.json) with viewer v3 (show_decision.py 44ee2d119110).

- build_dtf2.py made ../BRIEF_DTF2.md and ../launch_message_DTF2.txt from the DTF ones (exact counted replacements; the authority paragraph from _launch_message_check.after_close_paragraph).
- mk_find_row.py made ../append_find_row.py from ../append_confirm_row.py (which stays as it is); find_lanes.v1.json is its lane table.
- The earlier find test, DTF, ran on the earlier index; its result stays in close/landed/DTF_e1/.
