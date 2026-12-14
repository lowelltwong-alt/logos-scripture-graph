# Micah book strategy (lean v1, lane B)

Task T855. Process: `LEAN_BOOK_PROCESS.v1.md` (sixth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.

## Inputs (MEASURED, `sp_durable/Mic/_build_inputs_mic.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `34-MICeng-web.usfm` (read-only). 7 chapters, **105 verses**.
- MT: OSHB/WLC 4.20, `Mic.xml`. 105 verses.
- WEB layout: almost all poetry (`\q1`/`\q2`), 4 `\p` lines, 10 `\b` stanza breaks (before WEB 1:5, 1:8, 2:1, 4:1, 4:9, 4:11, 5:1, 6:6, 6:9, 7:1).
- MT paragraph marks after 16 verses (WEB numbering): 1:16, 2:2, 2:13, 3:4, 3:8, 3:12, 4:5, 4:7, 5:1 (MT 4:14), 5:6 (MT 5:5),
  5:9 (MT 5:8), 5:15 (MT 5:14), 6:8, 6:16, 7:8, 7:13. Weighed, not obeyed (method §6).

## Versification zones

| WEB | MT |
|---|---|
| 1:1-4:13 | same |
| 5:1 | 4:14 |
| 5:2-15 | 5:1-14 |
| 6:1-7:20 | same |

The 5:1 shift sits on a candidate seam: does WEB 5:1 (MT 4:14, "marshal yourselves in troops") close the 4:9-14 sequence or open the Bethlehem oracle?

## Units (orientation, not a tiling)

1. Superscription 1:1; theophany and judgment on Samaria and Jerusalem 1:2-7; lament over the towns 1:8-16 (wordplays on place names).
2. Woe on land-grabbers 2:1-5; dispute with false prophets 2:6-11; remnant promise 2:12-13.
3. Indictment of rulers 3:1-4, of prophets 3:5-8, of all leaders and Zion's ruin 3:9-12.
4. Zion's future: the mountain of Yahweh 4:1-5 (parallel Isa 2:2-4); gathering the lame 4:6-8; "now" sayings 4:9-10, 4:11-13, 5:1;
   ruler from Bethlehem 5:2-6; remnant among the nations 5:7-9; purge "in that day" 5:10-15.
5. Covenant lawsuit 6:1-8; judgment on the city 6:9-16; lament and confession 7:1-7; confidence and liturgy 7:8-20.

## Known hard seams

- 1:1/1:2, 1:7/1:8, 2:11/2:12 (abrupt salvation word), 3:12/4:1 (judgment on Zion answered by Zion exalted).
- 4:8/4:9, the three "now" sayings (4:9, 4:11, 5:1) and the WEB/MT 5:1 shift, 5:6/5:7, 5:9/5:10.
- 6:8/6:9, 7:7/7:8, 7:13/7:14, 7:17/7:18 (the closing doxology "Who is a God like you?").

## Rules carried

- No chunk may end inside an English sentence or Hebrew colon unless flagged as a continuation.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no" claim.
- Row fields follow lane A's format as aligned at Obadiah (`continuation`, `writer_model` present).
- Calibrate confidence conservatively (batch audit 1): "high" only with strong signals and no serious rival.
