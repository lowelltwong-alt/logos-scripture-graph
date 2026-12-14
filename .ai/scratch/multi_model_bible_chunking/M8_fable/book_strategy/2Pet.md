# Book strategy: 2 Peter (lane A, lean process v1)

Task T749. Lane A, book 15 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 1 Peter (`sp_durable/1Pet/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/2Pet/stage_2pet.py`, read-only on the sources)

- Face: WEB, 61 verse keys. RP 61, SBLGNT 61 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 2PE (MEASURED): `wj_or_red_letter_considered` false in every row.
- Direct speech: the voice at the transfiguration 1:17; the scoffers' words 3:4; proverb citations 2:22. Never separate speech or a citation from its introduction.
- Long Greek periods: 1:3-7 (participle and virtue chain), 2:4-10a (one long conditional period: εἰ γάρ 2:4 ... οἶδεν κύριος 2:9). Never cut inside 2:4-10.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

- P01 Opening 1:1-2.
- P02 Growth in virtue 1:3-11.
- P03 Peter's reminder, the transfiguration and the prophetic word 1:12-21.
- P04 False teachers: their coming and judgment 2:1-10a; their character 2:10b-22 (2:10 is a mid-verse turn: never end a row inside 2:10 without a continuation flag).
- P05 The day of the Lord and the scoffers 3:1-13.
- P06 Closing exhortation and doxology 3:14-18.

Known hard seams to argue on both faces: 1:2/3; 1:11/12; 1:15/16; 1:21/2:1; 2:3/4; 2:10 (mid-verse); 2:16/17; 2:22/3:1; 3:7/8; 3:10/11; 3:13/14.

## Conventions fixed before the writer runs (method §5)

Same as 1 Peter: checks in `check_2pet_rows.py`; all review lessons in `book_strategy/Titus.md` and `book_strategy/1Pet.md` apply. Plus 1 Peter: a multi-word sequence search is a phrase and must be labelled "phrase", never as word-start keys. Watch the size band (100-170 median WEB words).

## Writer parts

One writer part (61 verses): W1 1:1-3:18.
