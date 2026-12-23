# Zephaniah book strategy (lean v1, lane B)

Task T858. Process: `LEAN_BOOK_PROCESS.v1.md` (ninth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.

## Inputs (MEASURED, `sp_durable/Zeph/_build_inputs_zeph.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `37-ZEPeng-web.usfm` (read-only). 3 chapters, **53 verses**.
- MT: OSHB/WLC 4.20, `Zeph.xml`. 53 verses. **WEB and MT numbering are identical.**
- WEB layout: no poetry markers; 14 `\p` paragraphs, before WEB 1:1, 1:2, 1:7, 1:10, 1:14, 2:1, 2:12, 2:13, 3:1, 3:3, 3:6, 3:8, 3:9, 3:14.
  The Hebrew is poetry throughout: judge cola from the MT accents.
- MT paragraph marks (all setuma) after 5 verses: 1:9, 1:18, 2:4, 2:15, 3:13. Weighed, not obeyed (method §6).

## Direct quotations (MEASURED from WEB quotation marks, verify)

- Quotation marks appear at 1:1, 1:7, 1:12, 2:7, 2:15, 3:7, 3:16 and 3:19, but some are inside WEB footnotes (1:1 is a footnote only): the writer checks which are text.
- A double quotation opens at 3:8 and closes at 3:13: any seam inside 3:8-13 needs a `continuation` flag with reason, or 3:8-13 stays whole.

## Units (orientation, not a tiling)

1. Title 1:1; universal judgment 1:2-6; the day of Yahweh: sacrifice 1:7-9, Jerusalem's quarters 1:10-13, the great day 1:14-18.
2. Call to seek Yahweh 2:1-3; oracles against nations: Philistia 2:4-7, Moab and Ammon 2:8-11, Cush 2:12, Assyria and Nineveh 2:13-15.
3. Woe on Jerusalem 3:1-5 (or 3:1-7); judgment and purified peoples 3:8-13; song of joy 3:14-17; gathering 3:18-20.

## Known hard seams

- 1:1/1:2, 1:6/1:7, 1:9/1:10 (setuma), 1:13/1:14, 1:18/2:1 (setuma), 2:3/2:4 (2:4 opens with "For": does it ground 2:1-3?), 2:4/2:5 (setuma after 2:4).
- 2:11/2:12, 2:12/2:13 (one-verse Cush oracle), 2:15/3:1 (setuma; "woe" at 3:1 echoes the exultant city of 2:15).
- 3:5/3:6, 3:7/3:8 ("Therefore wait for me"), 3:8/3:9 inside the quotation, 3:13/3:14 (setuma), 3:17/3:18.

## Rules carried

- No chunk may end inside an English sentence, Hebrew colon or direct quotation unless flagged as a continuation with reason.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no/first" claim by lemma across the book, without hiding related forms; pair Hebrew excerpts with exactly the WEB words that render them, in every field (the Micah, Nahum and Habakkuk reviews caught both kinds).
- Row fields follow lane A's format as aligned at Obadiah (`continuation`, `writer_model` present).
- Calibrate confidence conservatively: "high" only with strong signals and no serious rival.
- Watch the opening word of each next row: a row that opens with a dependent clause ("that", "because", "for", "therefore") needs a look.
