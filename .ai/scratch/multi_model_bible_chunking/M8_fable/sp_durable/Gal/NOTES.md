# Galatians (lane A, book 3) — lean process notes

Task T737. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-09, 22 chunks over 149 WEB keys, chunks sha256 `c424619b62dbbb9397801f22042e4c1292a04adc6269ed5b9f5ee6072607d8bc`.

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/Gal.md`; staging `stage_gal.py`; no numbering zone; no `\wj` |
| 2 Writer | claude-fable-5-2, 2 parts (W1 1:1-2:21, W2 3:1-6:18) | 8+14 = 22 rows; builders in `writer/` |
| 3 Checks | `check_gal_rows.py`, `lean_quality_check` | coverage exact; 0 open sentence ends; 817 Greek quotes collate |
| 4 Independent full read | claude-opus-5-5 | 19 keep, 3 change (overclaims about word groups and a first-person tie that ignored 5:5); no seam moved |
| 5 Fix + confirm | Fable fix (sweep also corrected 012 and a second clause in 010); Opus confirm | pass in one round (828 quotes collate) |
| 6 Close | `lean_close_book.py --lane A --next-book Eph --close` | 17/17 gates MET |

Batch-audit candidates: 2:11-21 kept whole (Paul's speech has no marked close before 3:1), 1:20/21 (cut on the ἔπειτα series), 3:22/23 (C), 4:21-5:1 (5:1 attached to the allegory), 5:26/6:1.
