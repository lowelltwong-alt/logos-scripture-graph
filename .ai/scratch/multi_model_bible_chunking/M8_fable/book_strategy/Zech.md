# Zechariah book strategy (lean v1, lane B)

Task T860. Process: `LEAN_BOOK_PROCESS.v1.md` (eleventh lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.
Owner direction 2026-12-14: Opus writes, Sonnet reviews; lane B stops after Malachi.

## Inputs (MEASURED, `sp_durable/Zech/_build_inputs_zech.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `39-ZECeng-web.usfm` (read-only). 14 chapters, **211 verses**.
- MT: OSHB/WLC 4.20, `Zech.xml`. 211 verses.
- WEB layout: chapters 1-8 and 11:4-14:21 mostly prose (`\p` 78 in all); poetry (`\q1` 52, `\q2` 84, `\b` 8) in 9:1-11:3 and 13:7-9.
- MT paragraph marks after 37 verses (WEB numbering; see `Zech_work.txt`): 1:6, 1:17, 1:19, 1:21, 2:5, 2:7, 2:9, 2:13, 4:7, 5:8, 5:11, 6:8, 6:15, 7:3, 7:7, 7:14, 8:3, 8:5, 8:6, 8:8, 8:13, 8:17, 8:19, 8:22, 8:23, 9:8, 10:2, 10:12, 11:3, 11:14, 11:16, 11:17, 12:1, 12:6, 12:14, 13:6, 13:9. Weighed, not obeyed.

## Versification zones

| WEB | MT |
|---|---|
| 1:1-17 | same |
| 1:18-21 | 2:1-4 |
| 2:1-13 | 2:5-17 |
| 3:1-14:21 | same |

## Units (orientation, not a tiling)

1. Call to return 1:1-6. Night visions (date 1:7): horsemen 1:8-17; horns and smiths 1:18-21; measuring line 2:1-5; oracle to exiles and Zion 2:6-13; Joshua the high priest 3:1-10; lampstand and olive trees 4:1-14 (with the Zerubbabel word 4:6b-10a interrupting); flying scroll 5:1-4; woman in the ephah 5:5-11; four chariots 6:1-8; crowning 6:9-15.
2. Fasting question and answer 7:1-8:23 (date 7:1; sayings introduced by "the word of Yahweh came" and by "Thus says Yahweh of Armies", ten times in ch. 8).
3. Oracle I (9:1 "burden"): 9:1-8, king 9:9-10, 9:11-17, 10:1-2, 10:3-12, 11:1-3; shepherd narratives 11:4-17 (prose with poetic 11:17).
4. Oracle II (12:1 "burden"): Jerusalem and the nations 12:1-9; mourning 12:10-14; fountain and end of prophecy 13:1-6; sword and shepherd 13:7-9 (poetry); the day of Yahweh 14:1-21.

## Known hard seams

- 1:6/1:7, 1:17/1:18 (and the WEB/MT chapter shift), 2:5/2:6, 2:13/3:1, 4:5-10 (the inserted word to Zerubbabel), 6:8/6:9, 6:15/7:1, 7:7/7:8, the ch. 8 sayings (group or split), 9:8/9:9, 10:2/10:3, 11:3/11:4, 11:17/12:1, 12:9/12:10, 13:6/13:7 (13:7-9 often read with 11:4-17), 14 internal (14:5/14:6, 14:11/14:12, 14:15/14:16).
- Direct speech: dialogues between the prophet, the angel and Yahweh run across verses throughout chapters 1-6; check every seam against WEB quotation marks (footnote quotation marks are not text) and flag any seam inside an open quotation.

## Rules carried

- No chunk may end inside an English sentence, Hebrew colon or direct quotation unless flagged as a continuation with reason.
- Every claim carries a provenance tier. Verify every quotation and every "only/every/no/first" claim by lemma across the book without hiding related forms; pair Hebrew excerpts with exactly the WEB words that render them in every field; count tokens from 1 and say so.
- Calibrate confidence honestly in both directions (batch audit 2: Opus-written letters 58% medium_low was inflated caution).
- Check the first words of every next row for a dependent opening.
