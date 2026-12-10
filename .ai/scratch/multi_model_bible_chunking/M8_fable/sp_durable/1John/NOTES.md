# 1 John (lane A, book 16) — lean process notes

Task T750. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-09, 15 chunks over 105 WEB keys, chunks sha256 `d4c9a811f0c052b310e4f39f57fd3e8f3f5057dcf0d7f2ef8af77845040a78c4`.

Opus-written (Fable at its usage limit until 2026-12-14; owner chose Opus writer, Sonnet reviewer). Hebrews and Revelation are left to the desktop chats (owner decision 2026-12-09).

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/1John.md`; staging `stage_1john.py`; no numbering zone; no `\wj` |
| 2 Writer | claude-opus-5-5, two parts (W1 1:1-3:10, W2 3:11-5:21) | 15 rows; builders in `writer/` |
| 3 Checks | `check_1john_rows.py`, `lean_quality_check` | coverage exact; 0 open sentence ends; 373 Greek quotes collate |
| 4 Independent full read | claude-sonnet-5-5 | 13 keep, 2 change (010, 011), no boundary moved. 010 and 011 quoted RP 4:12 cut short before ἡμῖν; 010 had to name the 4:11/12 rival (ἀγαπητοί heads 4:7 and 4:11; men-, telei-, tethea- at 4:12); 011 medium to medium_low. Rulings: keep 2:14/15, 2:27/28 (2:29 has no subject of its own), 4:12/13 and 5:12/13 (live 5:6-13 rival noted). Long rows tested at 1:10/2:1, 2:6/7, 3:3/4 and 3:18/19: no sentence-safe cut with unit evidence. |
| 5 Fix + confirm | claude-opus-5-5 fix in `W2_build.py` (quote end index asserted); Sonnet confirm | pass in one round |
| 6 Close | `lean_close_book.py --lane A --next-book 2John --close` | 17/17 gates MET |

Watch list: median 157 WEB words; three long rows (265 for 2:18-27, 284 for 2:28-3:10, 292 for 3:11-24), each a cyclic unit the reviewer tested for inner seams; confidence 2 high, 1 medium, 12 medium_low (1 John's cyclic structure leaves many live rivals); field set identical to 2Pet; Opus wrote, Sonnet reviewed and confirmed.
