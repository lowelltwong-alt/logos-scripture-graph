# Jonah (M8, lane B, lean v1) — notes

Task T854, 2026-12-09. 7 chunks / 48 WEB verses (6.9 verses per chunk; narrative).

Writer claude-opus-5-5 (Fable at its usage limit until 2026-12-14; owner choice "Opus writes, Sonnet reviews").
Opus did not review or confirm this book.

| step | who | output |
|---|---|---|
| 1 raw-source check | claude-opus-5-5 (orchestrator) | scan + coverage validator OK; `book_strategy/Jonah.md`; `Jonah_work.txt` (WEB 1:17 = MT 2:1; WEB 2:1-10 = MT 2:2-11) |
| 2 writer | claude-opus-5-5 | 7-row draft, frozen as `rows.reviewed.jsonl` (sha256 f8de22e0…); 82-claim checker in `writer_tools/` |
| 3 checks | `_check_draft.py` | exact coverage, 0 unflagged open ends |
| 4 independent full read | claude-sonnet-5-5 | `review.json`: 5 keep, 2 change (text only, rows 001 and 004: a token-position overstatement and an off-by-one token range); no boundary change; no confidence change |
| 5 fix + confirm | fix claude-opus-5-5 (writer model); confirm claude-sonnet-5-5 | `confirm.json` pass |
| extra | claude-sonnet-5-5, blind (did not see review or confirm) | Batch-audit watch item 8 (second Opus book in a row with no boundary change): independent division of Obadiah and Jonah first, then a verdict on all 11 interior seams. Result: 11 agree, 0 errors, no seam added. Defensible alternatives noted: Jonah 1:6/1:7 or 1:10/1:11 scene split; 4:3/4:4 (setuma); Obad 1:16/1:17. |
| 6 close | `lean_close_book.py --lane B --next-book Mic --close` | 17/17 gates |

Confidence: 1 high, 4 medium, 2 medium_low (4:1-4 and 4:5-11, where the setuma after 4:3 supports a rival).
