# Book strategy: Philemon (lane A, lean process v1)

Task T746. Lane A, book 12 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: Titus (`sp_durable/Titus/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/Phlm/stage_phlm.py`, read-only on the sources)

- Face: WEB, 25 verse keys (one chapter, refs `Phlm.1.N`). RP 25, SBLGNT 25 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in PHM (MEASURED): `wj_or_red_letter_considered` false in every row.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

- P01 Opening 1-3.
- P02 Thanksgiving and prayer 4-7.
- P03 The appeal for Onesimus 8-20 (Διό 8; παρακαλῶ 9-10; εἰ οὖν 17; autograph pledge 19; ναί, ἀδελφέ 20).
- P04 Confidence, the guest room, greetings and grace 21-25.

Known hard seams to argue on both faces: 3/4; 7/8; 16/17; 20/21; 22/23; 24/25. The letter is short (about 335 WEB words): a few rows only; do not split the appeal for size (method §4), but a sentence-safe unit break inside 8-20 is a legitimate seam if the Greek supports it.

## Conventions fixed before the writer runs (method §5)

Same as Titus: checks in `check_phlm_rows.py`; every lesson in `book_strategy/Titus.md` applies (counts, place lists with per-verse counts, stem labels match keys, only/none/absent only when checked, every SBLGNT difference in a quoted span disclosed, size never warrants a seam, honest confidence with no more than half high).

## Writer parts

One writer part: W1 1-25.
