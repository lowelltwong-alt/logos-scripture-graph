# Haggai book strategy (lean v1, lane B)

Task T859. Process: `LEAN_BOOK_PROCESS.v1.md` (tenth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.
Owner direction 2026-12-14: Opus writes the remaining lane B books, Sonnet reviews; lane B stops after Malachi.

## Inputs (MEASURED, `sp_durable/Hag/_build_inputs_hag.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `38-HAGeng-web.usfm` (read-only). 2 chapters, **38 verses**.
- MT: OSHB/WLC 4.20, `Hag.xml`. 38 verses. **WEB and MT numbering are identical.**
- WEB layout: prose, no poetry markers; 13 `\p` paragraphs, starting at WEB 1:1, 1:3, 1:7, 1:12, 1:13, 1:14, 2:1, 2:10, 2:13, 2:14, 2:20 (plus two inside verses: check).
- MT paragraph marks after 7 verses: 1:2 (P), 1:6 (P), 1:11 (S), 1:14 (P), 2:5 (S), 2:9 (P), 2:19 (S). Weighed, not obeyed (method §6).
- Five dated headings: 1:1, 1:15 (with 2:1 in WEB/MT verse order: 1:15 is a date that may belong with 1:14 or with 2:1), 2:1, 2:10, 2:20.

## Direct quotations (MEASURED from WEB text, footnotes removed; verify)

- 1:2 closed; Yahweh's speech 1:4-8 (opens 1:4, re-opened at the 1:7 paragraph, closes 1:8); 1:9-11 (closes 1:11); 1:13 closed;
  2:2-9 (opens 2:2, closes 2:9); 2:11-12 priestly question; 2:13 closed; 2:14-19 (opens 2:14, closes 2:19); 2:21-23 (opens 2:21, closes 2:23).
- Any seam inside one of these needs a `continuation` flag with reason.

## Units (orientation, not a tiling)

1. Oracle 1 (date 1:1): "this people says" 1:2; consider your ways 1:3-11; response of leaders and people 1:12-15 (1:13 messenger word, 1:14 stirring, 1:15 date).
2. Oracle 2 (2:1): "be strong" and the latter glory 2:1-9.
3. Oracle 3 (2:10): priestly ruling on holiness and impurity 2:10-14; "from this day" blessing 2:15-19.
4. Oracle 4 (2:20): Zerubbabel the signet 2:20-23.

## Known hard seams

- 1:1/1:2 (date heading with the first word), 1:2/1:3 (petuha), 1:6/1:7 (petuha inside 1:4-8 quotation), 1:11/1:12, 1:14/1:15/2:1 (date placement), 2:5/2:6 (setuma inside 2:2-9 quotation), 2:14/2:15 (inside quotation 2:14-19), 2:19/2:20.

## Rules carried

- No chunk may end inside an English sentence, Hebrew clause or direct quotation unless flagged as a continuation with reason.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no/first" claim by lemma across the book without hiding related forms; pair Hebrew excerpts with exactly the WEB words that render them in every field; do not claim a Hebrew person/mood that only WEB supplies.
- Calibrate confidence honestly in both directions: "high" only with converging signals and no serious rival; but do not mark medium_low merely because a rival exists (batch audit 2 found the Opus-written letters 58% medium_low, inflated caution).
- Check the first words of every next row for a dependent opening.
