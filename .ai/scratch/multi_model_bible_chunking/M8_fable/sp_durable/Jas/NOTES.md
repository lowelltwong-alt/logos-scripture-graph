# James (lane A, book 13) — lean process notes

Task T747. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-10, 18 chunks over 108 WEB keys, chunks sha256 `acc18e743d207db96220d2c59ae85b94ea5f2284b880af83522598e8cca195f4`.

Opus-written (Fable at its usage limit until 2026-12-14; owner chose Opus writer, Sonnet reviewer). Hebrews and Revelation are left to the desktop chats (owner decision 2026-12-09).

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/Jas.md` (with a form note on catchword-linked paraenesis); staging `stage_jas.py`; no numbering zone; no `\wj` |
| 2 Writer | claude-opus-5-5, 2 parts (W1 1:1-2:26, W2 3:1-5:20) | 8+10 = 18 rows; builders in `writer/` |
| 3 Checks | `check_jas_rows.py`, `lean_quality_check` | coverage exact; 0 open sentence ends; 586 Greek quotes collate |
| 4 Independent full read | claude-sonnet-5-5 | 16 keep, 2 change, no boundary moved: 005 medium to medium_low (shares the 2:7/8 rival with 006); 011 falsely said 4:11 holds "the first vocative after 3:12" (4:4 and 4:8 have vocatives; true for adelphoi only). Rulings: 1:12 closes the opening frame (dokim- only at 1:3 and 1:12); 2:7/8 and 2:17/18 stay split; 5:12 stands alone. |
| 5 Fix + confirm | orchestrator (claude-opus-5-5) edited the builders; Sonnet confirm | round 1 **fail** (row 005 text still said "keeps the row at medium"; `confirm_round1.json`); fixed; round 2 pass |
| 6 Close | `lean_close_book.py --lane A --next-book 1Pet --close` | 17/17 gates MET |

Watch list: median 122.5 WEB words; long rows 1:2-12, 3:1-12, 4:1-10 each tested by the reviewer (inner cuts open on dependent words); no Greek sentence cut; confidence 1 high, 6 medium, 11 medium_low (61%: James's loosely linked paraenesis gives many live rivals); field set identical to Phlm; Opus wrote, Sonnet reviewed and confirmed.

Lesson carried to 1 Peter: generate any confidence word in a row's text from the confidence field, so a confidence fix cannot leave stale text.
