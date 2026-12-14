# Obadiah book strategy (lean v1, lane B)

Task T853. Process: `LEAN_BOOK_PROCESS.v1.md` (fourth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.

## Inputs (MEASURED, `sp_durable/Obad/_build_inputs_obad.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `32-OBAeng-web.usfm` (read-only). One chapter, **21 verses**.
- MT: OSHB/WLC 4.20, `Obad.xml`. 21 verses, same numbering.
- Received layers are nearly silent: the OSHB file carries **no** petuha or setuma in Obadiah, and WEB sets the
  book as prose with paragraph openings only at 1:1, 1:8 and 1:19 (MEASURED).
  Boundaries must therefore be argued from the text itself (formulas, addressee, tense, theme).
- One ketiv/qere site (EXTRACTED from the OSHB markup).

## Units (orientation, not a tiling)

1. Superscription and messenger report, 1:1 (title, "Thus says the Lord Yahweh about Edom", the envoy report).
2. Edom brought down from its heights, 1:2-4 ("says Yahweh" closes 1:4).
3. Edom plundered and betrayed by allies, 1:5-7; the destruction of the wise and the mighty, 1:8-10 ("in that day", "says Yahweh").
4. Indictment for the day of Jerusalem's disaster, 1:11-14 (the series of prohibitions "Don't ...").
5. The Day of Yahweh on all nations and reversal, 1:15-16; Zion's deliverance and possession of the land, 1:17-21.

## Known hard seams

- 1:1 (where the title ends and the oracle begins; 1:1-4 parallels Jer 49:14-16) and 1:4/1:5.
- 1:7/1:8, 1:9/1:10 (does 1:10 close the threat or open the indictment?), 1:14/1:15 (1:15a and 1:15b may belong to different units).
- 1:16/1:17 and 1:18/1:19 ("for Yahweh has spoken").

## Rules carried

- No chunk may end inside an English sentence or Hebrew colon unless flagged as a continuation.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no" claim.
