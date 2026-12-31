# Romans (lane A, book 1) — lean process notes

Task T735. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-09, 66 chunks over 434 WEB keys, chunks sha256 `cb772361dd3b7241a1a54155021595eae57eb491844bdb18aedd751a78317418`.

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/Rom.md`; staging `stage_rom.py` |
| 2 Writer | claude-fable-5-2, 4 parts in parallel (W1 1-4, W2 5-8, W3 9-11, W4 12-16) | 17+14+16+19 = 66 rows; builders in `writer/` |
| 3 Checks | `check_rom_rows.py` (form, tier words, Greek quote fidelity with must-fail selftest), `lean_quality_check` | coverage exact; 0 open sentence ends; 935 Greek quotes collate |
| 4 Independent full read | claude-opus-5-5 | 61 keep, 5 change (all false statements in rationale; no seam moved) -> `review.json` bound to `rows_reviewed.jsonl` |
| 5 Fix + confirm | Fable fix; Opus confirm | round 1 confirm failed on two first-singular overclaims (023, 024) -> `confirm_round1.json`; second Fable fix; round 2 confirm pass -> `confirm.json` (946 quotes collate) |
| 6 Close | `lean_close_book.py --lane A --next-book 2Cor --close` | 17/17 gates MET; `receipts/Rom_lean_close.json` |

Known limits, stated plainly:
- The rows' `review_status` field still reads `draft` (set at merge time, before review). The review and confirm records and the close receipt are the review evidence; the field was not changed after review so that the confirm hash stays bound to the final bytes. Fix at the next batch audit if wanted.
- The Greek suite's `normalize_greek_in_json.py` cannot run here (Swete reference files and SBLGNT apparatus are not committed); NFC was checked directly and holds.
- The staged SBLGNT lacks 14:24-26 and 16:25-27; the doxology row discloses its SBLGNT wording as UNAVAILABLE.
- Batch-audit candidates (seams the writers and reviewer called defensible but contestable): 1:12/13, 4:17/18 (not cut), 6:11/12, 7:12/13, 7:20/21, 9:24/25, 10:4/5, 11:15/16, 13:10/11, 14:12/13, 16:23/24.
- The doxology at 14:24-26 is placed as WEB and RP print it, not where SBLGNT/NA print it (16:25-27).
