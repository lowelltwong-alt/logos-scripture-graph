# The one blind confirm lane of the corrections made after the record readers (TF8)

- What it confirms: 101 corrections made from the 87 findings of the eight record readers KR1-KR8: two changes in row W5-009 (R1, R2; frozen in `../../byte_fix/KR_ROWS_2026-12-26_fix.json` once that file is installed) and 99 edits in 32 records of `Rom/disputes.json` (C001-C099). At launch none of these corrections was in the live files.
- Model: claude-sonnet-5-6, the coordinating session's choice. Authority: OW-40 rule 3, granted in the shared launch check 418c3ec19217.
- `packets/` (12 files and MANIFEST.v1.jsonl, 329,774 bytes) was made by `build_tf8b.py`: six parts, A to F, each with its own Greek witness lines, so that the reader can save after each part. The correction texts came from the coordinating session's scratch candidate; `changes_index.v1.json` lists R1, R2 and C001-C099 with the finding, record and field of each.
- The brief, message and lane table were made by `mk_tf8.py`.
- Reading gate: `../check_packet_read.py RECORD --packets packets --packet TF8 --stage A`, then B to F with `--saved` naming the part file saved before it.
- Receipts: `../../append_confirm_row_tf8.py` (lanes in `confirm_lanes.v1.json`).
