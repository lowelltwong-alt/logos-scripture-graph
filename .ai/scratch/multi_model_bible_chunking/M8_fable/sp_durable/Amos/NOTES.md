# Amos (M8, lane B, lean v1) — notes

Task T852, 2026-12-09. Closed 40 chunks / 146 WEB verses (3.7 verses per chunk).

| step | who | output |
|---|---|---|
| 1 raw-source check | claude-opus-5-5 | scan + coverage validator OK (same day); `book_strategy/Amos.md`; `Amos_work.txt` from `_build_inputs_amos.py` (WEB = MT numbering) |
| 2 writer | claude-fable-5-2 | 40-row draft, frozen as `rows.reviewed.jsonl` (sha256 6c073afc…); generator and a 102-claim checker in `writer_tools/` |
| 3 checks | `_check_draft.py` | exact coverage, 0 unflagged open ends |
| 4 independent full read | claude-opus-5-5 | `review.json`: 37 keep, 3 change (text only: 020, 027, 039); no boundary change; 9 open-quotation ends accepted |
| 5 fix + confirm | fix claude-fable-5-2; confirm claude-opus-5-5 | 5 rows' prose fields changed; `confirm.json` pass |
| 6 close | `lean_close_book.py --lane B --next-book Obad --close` | 17/17 gates |

For the five-book batch audit:
- Series treated consistently: eight nation strophes and five visions each a unit; refrain 4:6-11 one unit; doxologies 4:13, 5:8-9, 9:5-6 all attached, none standalone.
- Debatable: 5:6/5:7 (shape of 5:7-13 with the hymn embedded), 9:4/9:5 (hymn as its own row), 6:11/6:12, 7:3/7:4 (pair visions 1-2), 4:5/4:6.
