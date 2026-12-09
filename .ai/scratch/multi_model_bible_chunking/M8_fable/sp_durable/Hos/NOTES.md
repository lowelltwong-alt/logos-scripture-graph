# Hosea (M8, lane B, lean v1) — notes

Task T850, 2026-12-09. Closed 41 chunks / 197 WEB verses.

| step | who | output |
|---|---|---|
| 1 raw-source check | claude-opus-5-5 | scan + `validate_raw_coverage.py` OK (46 markers, all classified); `book_strategy/Hos.md`; `Hos_work.txt` built by `_build_inputs_hos.py` |
| 2 writer | claude-fable-5-2 | 42-row draft, frozen as `rows.reviewed.jsonl` (sha256 c387d599…); generator scripts in `writer_tools/` |
| 3 checks | `_check_draft.py` (lean_quality_check.check_rows) | exact coverage, 0 unflagged open ends |
| 4 independent full read | claude-opus-5-5 | `review.json`: 38 keep, 4 change (1 boundary: merge 13:4-8 + 13:9-11; 2 wording errors in rows 020, 021; row 035 tag already present) |
| 5 fix + confirm | fix claude-fable-5-2; confirm claude-opus-5-5 | `rows.jsonl` (41 rows), `confirm.json` pass |
| 6 close | `lean_close_book.py --lane B --next-book Joel --close` | 17/17 gates; `book_chunks/Hos/chunks.jsonl`, `receipts/Hos_lean_close.json` |

For the five-book batch audit:
- Lowest-confidence rows (medium_low): 6:7-7:2, 8:1-6, 8:7-10, 11:12-12:1, 12:7-10, 12:11-14.
- Judgement calls kept against a received mark: 6:7-7:2 crosses the MT petuha after 6:11 and the chapter break; 9:15-17 keeps 9:17 despite setumas on both sides; 14:4-8 keeps 14:8 despite the setuma after 14:7.
- 14 cuts fall where WEB's long divine-speech quotation mark is still open (translation layout, disclosed in `observed_substrate_signals`); no English sentence is split.
- Method used: `BIBLE_CHUNKING_METHOD.v8.md`, as LEAN_BOOK_PROCESS.v1 says (v9 also exists on main; reconcile at the batch audit).
