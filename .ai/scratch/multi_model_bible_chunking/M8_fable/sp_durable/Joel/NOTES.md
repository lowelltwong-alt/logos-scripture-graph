# Joel (M8, lane B, lean v1) — notes

Task T851, 2026-12-09. Closed 14 chunks / 73 WEB verses.

| step | who | output |
|---|---|---|
| 1 raw-source check | claude-opus-5-5 | scan + coverage validator OK (same day as Hosea); `book_strategy/Joel.md`; `Joel_work.txt` from `_build_inputs_joel.py` |
| 2 writer | claude-fable-5-2 | 14-row draft, frozen as `rows.reviewed.jsonl` (sha256 fbdd6a35…); generator in `writer_tools/` |
| 3 checks | `_check_draft.py` | exact coverage, 0 unflagged open ends |
| 4 independent full read | claude-opus-5-5 | `review.json`: 12 keep, 2 change (text only: rows 005, 014); no boundary change |
| 5 fix + confirm | fix claude-fable-5-2; confirm claude-opus-5-5 | 3 fields changed; `confirm.json` pass |
| 6 close | `lean_close_book.py --lane B --next-book Amos --close` | 17/17 gates |

For the five-book batch audit:
- Most debatable seams: 2:20/2:21 (reviewer weighed merging 2:18-27; kept), 2:14/2:15 (split of 2:12-17 on the petuha), 1:14/1:15, 3:3/3:4.
- Chunk size: 5.2 verses per chunk (Hosea 4.8).
