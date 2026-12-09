# Book strategy: 1 Timothy (lane A, lean process v1)

Task T743. Lane A, book 9 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 2 Thessalonians (`sp_durable/2Thess/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/1Tim/stage_1tim.py`, read-only on the sources)

- Face: WEB, 113 verse keys. RP 113, SBLGNT 113 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 1TI (MEASURED): `wj_or_red_letter_considered` false in every row.
- Quotations: 5:18 cites Scripture (Deut 25:4) and a saying; the "faithful saying" formula (πιστὸς ὁ λόγος) at 1:15, 3:1, 4:9 must stay with the saying it introduces or follows.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Charge about false teachers and the law 1:3-11 (an anacoluthon from καθώς 1:3).
- P03 Paul's thanksgiving and doxology 1:12-17.
- P04 Charge to Timothy 1:18-20.
- P05 Prayer and conduct in worship 2:1-15 (men 2:8, women 2:9-15).
- P06 Overseers and deacons 3:1-13 (3:1a faithful saying: whether it closes 2:15 or opens 3:1 is a hard seam).
- P07 Purpose and the confession 3:14-16 (hymn-like 3:16 stays whole).
- P08 Apostasy and Timothy's ministry 4:1-16.
- P09 Groups in the assembly 5:1-6:2 (older and younger 5:1-2; widows 5:3-16; elders 5:17-25; slaves 6:1-2).
- P10 False teachers and riches 6:3-10.
- P11 Charge to the man of God and doxology 6:11-16.
- P12 The rich 6:17-19; final charge and grace 6:20-21.

Known hard seams to argue on both faces: 1:2/3; 1:11/12; 1:17/18; 1:20/2:1; 2:7/8; 2:15/3:1; 3:13/14; 3:16/4:1; 4:5/6; 4:10/11; 4:16/5:1; 5:2/3; 5:16/17; 5:22/23/24 (the aside 5:23); 5:25/6:1; 6:2 (mid-verse: ταῦτα δίδασκε may close 6:1-2 or open 6:3: never end a row inside 6:2 without a continuation flag); 6:10/11; 6:16/17; 6:19/20.

## Conventions fixed before the writer runs (method §5)

Same as 2 Thessalonians: checks in `check_1tim_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to 2 Thessalonians): every count states exactly which forms were counted over which verses; a place list shows a verse's count when it has more than one hit (e.g. 3:16 (2)); the label of a stem must match the search key actually used; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides. A Greek raised point that closes a completed clause, followed by a word that heads its own main clause, can be a sentence-safe seam when WEB has a full stop there (Colossians 1:14/15). Calibrate confidence honestly (a C seam or a live conventional rival is medium_low; a row whose onset points back is not high; no more than half high). Watch the size band (100-170 median WEB words); short rows only when the unit is short.

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-3:16, W2 4:1-6:21.
