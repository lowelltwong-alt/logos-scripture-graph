# Book strategy: Titus (lane A, lean process v1)

Task T745. Lane A, book 11 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 2 Timothy (`sp_durable/2Tim/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/Titus/stage_titus.py`, read-only on the sources)

- Face: WEB, 46 verse keys. RP 46, SBLGNT 46 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in TIT (MEASURED): `wj_or_red_letter_considered` false in every row.
- 1:12 quotes a Cretan prophet; 3:8 has the faithful-saying formula, which must stay with the saying it confirms (3:4-7).

## Units (orientation, not a ruling; the writer decides seams from the Greek)

- P01 Opening 1:1-4 (a long prescript: one period).
- P02 Appointing elders 1:5-9.
- P03 The Cretan opponents 1:10-16.
- P04 Household instruction 2:1-10 (Σὺ δέ 2:1).
- P05 The grace that trains 2:11-15 (ἐπεφάνη γάρ 2:11; 2:15 summary command).
- P06 Conduct toward rulers and all people 3:1-2, ground 3:3-7, faithful saying and charge 3:8-11.
- P07 Closing 3:12-15.

Known hard seams to argue on both faces: 1:4/5; 1:9/10; 1:16/2:1; 2:10/11; 2:14/15/3:1 (where 2:15 goes); 3:2/3; 3:7/8; 3:8/9; 3:11/12; 3:14/15.

## Conventions fixed before the writer runs (method §5)

Same as 2 Timothy: checks in `check_titus_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to 2 Timothy): every count states exactly which forms were counted over which verses; a place list shows a verse's count when it has more than one hit; the label of a stem must match the search key used; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; disclose every SBLGNT difference inside a quoted span. **Size never warrants a seam (method §4; 2 Timothy review moved a size-only seam).** A Greek raised point closing a completed clause, followed by a word heading its own main clause, can be a sentence-safe seam when WEB has a full stop there (Colossians 1:14/15). Calibrate confidence honestly: a C seam, a live conventional rival, a sentence-safe inner break with a WEB paragraph start, or an onset pointing back means medium_low; no more than half high. Short book: rows may sit below the 100-170 WEB-word band when the units are short.

## Writer parts

One writer part (46 verses): W1 1:1-3:15.
