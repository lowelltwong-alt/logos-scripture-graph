# Amos book strategy (lean v1, lane B)

Task T852. Process: `LEAN_BOOK_PROCESS.v1.md` (third lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: it writes no rows and
fixes no boundary. The writer decides every boundary against the text.

## Inputs (MEASURED, `sp_durable/Amos/_build_inputs_amos.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `31-AMOeng-web.usfm` (read-only). 9 chapters, **146 verses**.
- MT: OSHB/WLC 4.20, `Amos.xml`. 146 verses, same numbering as WEB (no versification zone).
- Working view: `sp_durable/Amos/Amos_work.txt` (WEB layout marks, WEB text, MT ref, Hebrew, petuha/setuma).
- WEB layout: 42 `\p` paragraph lines, 1 `\b` stanza break; mixed prose and poetry.
- MT paragraph marks after 30 verses: 1:2, 1:5, 1:8, 1:10, 1:12, 1:15, 2:3, 2:5, 2:16, 3:10, 3:15, 4:9, 4:11, 4:13,
  5:3, 5:8, 5:15, 5:17, 5:27, 6:7, 6:14, 7:6, 7:9, 7:11, 7:13, 7:17, 8:3, 8:8, 8:14, 9:12. Weighed, not obeyed (method §6).

## Units (orientation, not a tiling)

1. Superscription 1:1 and motto 1:2.
2. Oracles against the nations, 1:3-2:16: eight strophes with the "For three transgressions ... and for four" formula
   (Damascus, Gaza, Tyre, Edom, Ammon, Moab, Judah, Israel); the Israel strophe is extended (2:6-16).
3. Words to Israel, 3:1-6:14: "Hear this word" openings (3:1, 4:1, 5:1); the rhetorical-question chain 3:3-8;
   "yet you haven't returned" refrain 4:6-11; doxologies 4:13, 5:8-9, (9:5-6); woes 5:18-20, 6:1-7.
4. Visions and narrative, 7:1-9:10: five visions (locusts 7:1-3, fire 7:4-6, plumb line 7:7-9, summer fruit 8:1-3,
   the Lord at the altar 9:1-4) interrupted by the Amaziah narrative 7:10-17 and oracles 8:4-14, 9:5-10.
5. Restoration epilogue 9:11-15 ("In that day").

## Known hard seams

- 1:1/1:2 (superscription vs. motto) and where 1:2 attaches.
- Each nation-oracle boundary, especially 1:9-12 (Tyre, Edom: shorter forms) and 2:4-5 (Judah) vs. 2:6.
- 3:8/3:9, 3:12/3:13, 4:3/4:4, 4:13/5:1, 5:7 (parted from 5:10 by the doxology 5:8-9?), 5:17/5:18, 6:7/6:8.
- 7:9/7:10 (the narrative is triggered by the plumb-line verdict on Jeroboam's house) and 8:3/8:4.
- 9:6/9:7, 9:10/9:11 (petuha after 9:12, not 9:10).

## Rules carried

- No chunk may end inside an English sentence or a Hebrew poetic colon unless the row flags it as a continuation.
- Every claim carries a provenance tier (method §18). Verify every quotation and "only/every" claim against the working view.
