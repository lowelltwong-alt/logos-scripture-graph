# Jonah book strategy (lean v1, lane B)

Task T854. Process: `LEAN_BOOK_PROCESS.v1.md` (fifth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.
Writer Opus (Fable at its usage limit until 2026-12-14; owner choice), reviewer and confirm Sonnet.

## Inputs (MEASURED, `sp_durable/Jonah/_build_inputs_jonah.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `33-JONeng-web.usfm` (read-only). 4 chapters, **48 verses**.
- MT: OSHB/WLC 4.20, `Jonah.xml`. 48 verses.
- WEB layout: prose narrative with `\p` paragraphs; the psalm is set as poetry from 2:2 (WEB) with one `\b` stanza break.
- MT paragraph marks: only three, after MT 2:10 (= WEB 2:9, setuma), MT 2:11 (= WEB 2:10, petuha) and 4:3 (setuma).

## Versification zones

| WEB | MT |
|---|---|
| 1:1-16 | same |
| 1:17 | 2:1 |
| 2:1-10 | 2:2-11 |
| 3:1-4:11 | same |

The 1:17/2:1 zone sits on the seam between the sea narrative and the psalm frame. Argue from the text, not the chapter.

## Units (orientation, not a tiling)

1. Commission and flight 1:1-3; the storm and the sailors 1:4-16; the fish 1:17 (MT 2:1).
2. Jonah's prayer: narrative frame 2:1, psalm 2:2-9, release 2:10.
3. Second commission and Nineveh's repentance 3:1-10 (the king's decree 3:6-9; God relents 3:10).
4. Jonah's anger and the plant, 4:1-11 (dialogue 4:1-4; the plant episode 4:5-11).

## Known hard seams

- 1:3/1:4, 1:16/1:17 (does the fish close the sea episode or open the prayer?), 2:1/2:2 (prose frame vs psalm), 2:9/2:10.
- 3:4/3:5, 3:9/3:10, 3:10/4:1 (God's relenting provokes Jonah's anger), 4:4/4:5, and whether the book's open question (4:10-11) stands alone.
- Narrative units must not be split between a question and its answer, or a speech introduction and the speech.

## Rules carried

- No chunk may end inside an English sentence or Hebrew colon unless flagged as a continuation.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no" claim.
- Row fields follow lane A's format as aligned at Obadiah (`continuation`, `writer_model` present).
