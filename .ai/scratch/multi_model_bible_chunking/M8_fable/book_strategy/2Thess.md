# Book strategy: 2 Thessalonians (lane A, lean process v1)

Task T742. Lane A, book 8. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 1 Thessalonians (`sp_durable/1Thess/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/2Thess/stage_2thess.py`, read-only on the sources)

- Face: WEB, 47 verse keys. RP 47, SBLGNT 47 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 2TH (MEASURED): `wj_or_red_letter_considered` false in every row.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Thanksgiving and the just judgment 1:3-10 (one long Greek period from 1:3), with the prayer report 1:11-12.
- P03 The day of the Lord and the man of lawlessness 2:1-12 (Ἐρωτῶμεν δέ 2:1).
- P04 Second thanksgiving, exhortation and prayer-wish 2:13-17.
- P05 Request for prayer and confidence 3:1-5 (Τὸ λοιπόν 3:1).
- P06 The disorderly 3:6-15 (Παραγγέλλομεν δέ 3:6).
- P07 Closing 3:16-18 (prayer-wish, autograph, benediction).

Known hard seams to argue on both faces: 1:2/3; 1:10/11; 1:12/2:1; 2:12/13; 2:15/16; 2:17/3:1; 3:5/6; 3:15/16.

## Conventions fixed before the writer runs (method §5)

Same as 1 Thessalonians: checks in `check_2thess_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to 1 Thessalonians): every count states exactly which forms were counted over which verses, and the label of a stem must match the search key actually used (1 Thessalonians: a periss- search was labelled perisseu-); never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides. A Greek raised point that closes a completed clause, followed by a word that heads its own main clause, can be a sentence-safe seam when WEB has a full stop there (Colossians 1:14/15 ruling). Calibrate confidence honestly (a C seam or a live conventional rival is medium_low; a row whose onset points back, e.g. διὰ τοῦτο, is not high; no more than half high). Short book: rows may sit below the 100-170 WEB-word band when the units are short, but do not split a unit to fill a count.

## Writer parts

One writer part (the book is 47 verses): W1 1:1-3:18.
