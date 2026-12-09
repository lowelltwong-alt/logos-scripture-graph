# 1 Peter (lane A, book 14) — lean process notes

Task T748. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-10, 17 chunks over 105 WEB keys, chunks sha256 `ea488340f7593f158913b98b6db71e634633e7c22c7f086e35d3a6d2b105e7eb`.

Opus-written (Fable at its usage limit until 2026-12-14; owner chose Opus writer, Sonnet reviewer). Hebrews and Revelation are left to the desktop chats (owner decision 2026-12-09).

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/1Pet.md`; staging `stage_1pet.py`; no numbering zone; no `\wj` |
| 2 Writer | claude-opus-5-5, 2 parts (W1 1:1-2:10, W2 2:11-5:14) | 5+12 = 17 rows; builders in `writer/`; confidence words in text generated from the field |
| 3 Checks | `check_1pet_rows.py`, `lean_quality_check` | coverage exact; 0 open sentence ends; 536 Greek quotes collate |
| 4 Independent full read | claude-sonnet-5-5 | 15 keep, 2 change, no boundary moved: rows 006 and 010 labelled a six-word clause as word-start "keys" (relabelled as a phrase; the phrase does stand at 2:12 and 3:16 only). Rulings: keep 1:3-12 whole (1:10 relative repeats "salvation"); keep 1:25/2:1 (a cut at 2:3 falls mid-sentence in RP); keep 3:17/18, 3:22/4:1 and 5:5/6. |
| 5 Fix + confirm | orchestrator (claude-opus-5-5) relabelled in the builder; Sonnet confirm | pass in one round |
| 6 Close | `lean_close_book.py --lane A --next-book 2Pet --close` | 17/17 gates MET |

Watch list: median 131 WEB words; long rows 1:3-12 (266), 2:1-10 (217), 4:12-19 (209) each tested by the reviewer; no Greek sentence cut; confidence 3 high, 2 medium, 12 medium_low; field set identical to Jas; Opus wrote, Sonnet reviewed and confirmed. Non-blocking note from the reviewer: row 007's alternative says a ground "cannot open a unit", yet 3:18 is cut at an ὅτι ground.
