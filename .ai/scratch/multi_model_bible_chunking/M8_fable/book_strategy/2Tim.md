# Book strategy: 2 Timothy (lane A, lean process v1)

Task T744. Lane A, book 10 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 1 Timothy (`sp_durable/1Tim/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/2Tim/stage_2tim.py`, read-only on the sources)

- Face: WEB, 83 verse keys. RP 83, SBLGNT 83 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 2TI (MEASURED): `wj_or_red_letter_considered` false in every row.
- WEB sets 2:11b-13 as poetry lines (the faithful saying) and starts a paragraph inside 1:12 (MEASURED in `2Tim_web_paras.txt`); rows end only at verse ends, so neither mid-verse mark can be a seam.
- Quotations: 2:19 cites Scripture; 2:11-13 is a faithful saying that must stay whole with its formula.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Thanksgiving and appeal not to be ashamed 1:3-14 (thanksgiving 1:3-5, long period; appeal from Δι' ἣν αἰτίαν 1:6).
- P03 Deserters and Onesiphorus 1:15-18.
- P04 Strength, suffering and the faithful saying 2:1-13 (Σὺ οὖν 2:1; images 2:3-7; gospel and endurance 2:8-13).
- P05 The approved worker and false teachers 2:14-26 (Ταῦτα ὑπομίμνῃσκε 2:14; the great house 2:20-21; the Lord's servant 2:22-26).
- P06 The last days 3:1-9 (Τοῦτο δὲ γίνωσκε 3:1).
- P07 Timothy's example and Scripture 3:10-17 (Σὺ δέ 3:10).
- P08 The charge and Paul's departure 4:1-8 (Διαμαρτύρομαι 4:1).
- P09 Personal notes, first defence, greetings and grace 4:9-22.

Known hard seams to argue on both faces: 1:2/3; 1:5/6; 1:14/15; 1:18/2:1; 2:7/8; 2:13/14; 2:19/20; 2:21/22; 2:26/3:1; 3:9/10; 3:13/14; 3:17/4:1; 4:5/6; 4:8/9; 4:15/16; 4:18/19.

## Conventions fixed before the writer runs (method §5)

Same as 1 Timothy: checks in `check_2tim_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to 1 Timothy): every count states exactly which forms were counted over which verses; a place list shows a verse's count when it has more than one hit; the label of a stem must match the search key actually used; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides; disclose every SBLGNT difference inside a quoted span, not only the first. A Greek raised point that closes a completed clause, followed by a word that heads its own main clause, can be a sentence-safe seam when WEB has a full stop there (Colossians 1:14/15). Calibrate confidence honestly: a C seam, a live conventional rival, a sentence-safe inner break with a WEB paragraph start, or a row whose onset points back means medium_low; no more than half high. Watch the size band (100-170 median WEB words).

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-2:13, W2 2:14-4:22.
