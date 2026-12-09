# Joel book strategy (lean v1, lane B)

Task T851. Process: `LEAN_BOOK_PROCESS.v1.md` (second lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: it writes no rows and
fixes no boundary. The writer decides every boundary against the text.

## Inputs (MEASURED, `sp_durable/Joel/_build_inputs_joel.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `30-JOLeng-web.usfm` (read-only). 3 chapters, **73 verses**.
- MT: OSHB/WLC 4.20, `Joel.xml`. 4 chapters, 73 verses.
- Working view: `sp_durable/Joel/Joel_work.txt` (same layout as Hosea's: WEB layout marks, WEB text, MT ref, Hebrew, petuha/setuma).
- WEB layout: 1 `\p` line (the superscription), 6 `\b` stanza breaks; everything after 1:1 is set as poetry.
- MT paragraph marks after 1:12, 1:20, 2:14, 2:27, 3:8 (MT 4:8) and 3:17 (MT 4:17). Weighed, not obeyed (method §6).

## Versification zones (WEB spans are the row keys; MT refs go in evidence as `oshb:Joel.c.v`)

| WEB | MT |
|---|---|
| 1:1-2:27 | same |
| 2:28-32 | 3:1-5 |
| 3:1-21 | 4:1-21 |

## Units (orientation, not a tiling)

1. Superscription 1:1.
2. Locust disaster and call to lament, 1:2-20 (summons to elders, drunkards, farmers, priests; the prophet's cry 1:19-20).
3. The Day of Yahweh: alarm and army 2:1-11; call to return 2:12-17; Yahweh's answer and restoration 2:18-27.
4. Outpouring of the Spirit and signs, 2:28-32 (MT ch. 3).
5. Judgment of the nations in the valley of Jehoshaphat and Judah's restoration, 3:1-21 (MT ch. 4).

## Known hard seams

- 1:12/1:13 (MT mark after 1:12; new addressees, the priests) and 1:14/1:15 (the "Alas for the day" cry).
- 2:11/2:12 ("Yet even now", oracle formula) and 2:17/2:18 (narrative turn: "Then Yahweh was jealous").
- 2:27/2:28 (MT chapter break; "afterward").
- 3:3/3:4 (address to Tyre and Sidon, often read as a prose insertion), 3:8/3:9 (MT mark), 3:17/3:18 ("in that day").

## Rules carried

- No chunk may end inside an English sentence or a Hebrew poetic colon unless the row flags it as a continuation.
- Every claim carries a provenance tier (method §18).
