# Obadiah (M8, lane B, lean v1) — notes

Task T853, 2026-12-09. Closed 6 chunks / 21 WEB verses (3.5 verses per chunk).

**Writer model change.** Fable reached its usage limit (resets 2026-12-14). The owner chose on 2026-12-09
"Opus writes, Sonnet reviews" for lane B. This is the first lane B book written by claude-opus-5-5;
rows carry `writer_model: claude-opus-5-5`. Per the batch-audit watch list, Opus did not review or
confirm this book.

| step | who | output |
|---|---|---|
| 1 raw-source check | claude-opus-5-5 (orchestrator) | scan + coverage validator OK; `book_strategy/Obad.md`; `Obad_work.txt` |
| 2 writer | claude-opus-5-5 | 6-row draft; fields aligned with lane A (added `continuation`, `writer_model`; kept `observed_substrate_signals`, `strong_or_hebrew_tags_used`), frozen as `rows.reviewed.jsonl` (sha256 71563ddb…) |
| 3 checks | `_check_draft.py` | exact coverage, 0 unflagged open ends |
| 4 independent full read | claude-sonnet-5-5 | `review.json`: 4 keep, 2 change (row 005 factual: 2nd-person plural also at 1:13; row 006 confidence high -> medium); no boundary change |
| 5 fix + confirm | fix claude-opus-5-5 (writer model); confirm claude-sonnet-5-5 | `confirm.json` pass |
| 6 close | `lean_close_book.py --lane B --next-book Jonah --close` | 17/17 gates |

For the next batch audit (watch list items):
- No received Hebrew paragraph marks in Obadiah; seams rest on formulas and WEB's three paragraphs. All six rows are medium after review (no high, no medium_low).
- 1:1 is not a separate superscription row (title is two words of a verse that opens the poem; parallel Jer 49:14-16).
- Review changed no boundary (first Opus book). Watch-list item 8 applies if the next Opus book also has none.
- `review_status` now uses lane A's wording.
