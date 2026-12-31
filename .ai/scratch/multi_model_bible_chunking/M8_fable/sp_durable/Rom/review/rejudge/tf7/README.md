# The one blind confirm lane of the 2026-12-22 correction batch (TF7)

- What it confirms: the nineteen row corrections of `../../byte_fix/CORR_BATCH_2026-12-22_fix.json`, split by the whole-book judge's sorting test and approved by the coordinating session (only checkable false or short statements; the rest goes to the end review).
- Model: claude-sonnet-5-5, the coordinating session's choice; the four OW-53 Fable runs were used up. Authority: OW-40 rule 3, granted in the shared launch check e10c4e97ff14.
- `packets/` (12 files, MANIFEST.v1.jsonl) was made by `build_tf7.py packets`: the changes (BEFORE and AFTER, no reasons), the 16 changed passages with their neighbours (37 shown), and RP and SBLGNT witness lines for 188 verses. About 142 thousand tokens (0.535 per byte, measured on the whole-book judge's run).
- Reading gate: `../issue4/check_packet_read.py RECORD --packets packets --packet TF7 --stage A`.
- Receipts: `../../append_confirm_row.py` (lanes in `confirm_lanes.v1.json`).
