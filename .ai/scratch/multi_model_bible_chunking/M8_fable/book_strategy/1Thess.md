# Book strategy: 1 Thessalonians (lane A, lean process v1)

Task T741. Lane A, book 7. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: Colossians (`sp_durable/Col/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/1Thess/stage_1thess.py`, read-only on the sources)

- Face: WEB, 89 verse keys. RP 89, SBLGNT 89 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 1TH (MEASURED): `wj_or_red_letter_considered` false in every row.
- 1:1 holds both the address and the greeting in one verse.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1.
- P02 Thanksgiving 1:2-10 (one long period from εὐχαριστοῦμεν 1:2).
- P03 Paul's conduct among them 2:1-12 (αὐτοὶ γὰρ οἴδατε 2:1).
- P04 Second thanksgiving and the persecutors 2:13-16.
- P05 Absence, Timothy's mission and report 2:17-3:10.
- P06 Prayer-wish 3:11-13.
- P07 Holiness and love 4:1-12 (Λοιπὸν οὖν 4:1; περὶ δὲ τῆς φιλαδελφίας 4:9).
- P08 Those who have fallen asleep 4:13-18 (οὐ θέλομεν δὲ ὑμᾶς ἀγνοεῖν).
- P09 Times and seasons 5:1-11 (περὶ δὲ τῶν χρόνων).
- P10 Community exhortations 5:12-22.
- P11 Closing 5:23-28 (prayer-wish, requests, benediction).

Known hard seams to argue on both faces: 1:1/2; 1:10/2:1; 2:12/13; 2:16/17; 3:5/6; 3:10/11; 3:13/4:1; 4:8/9; 4:12/13; 4:18/5:1; 5:11/12; 5:15/16 (the short commands 5:16-22 may sit with 5:12-15 or stand alone); 5:22/23; 5:24/25.

## Conventions fixed before the writer runs (method §5)

Same as Colossians: checks in `check_1thess_rows.py` (form, tier words F2, Greek quote fidelity Q1 with must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to Colossians): every count states exactly which forms were counted over which verses; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides. A Greek raised point that closes a completed clause, followed by a relative or demonstrative heading its own main clause, can be a sentence-safe seam when WEB has a full stop there (Colossians 1:14/15 ruling); do not merge two literary units only because the Greek period runs on. Calibrate confidence honestly (a C seam or a live conventional rival is medium_low; no more than half high). Watch the size band (100-170 median WEB words).

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-3:13, W2 4:1-5:28.
