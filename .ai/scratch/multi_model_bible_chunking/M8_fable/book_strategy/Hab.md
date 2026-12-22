# Habakkuk book strategy (lean v1, lane B)

Task T857. Process: `LEAN_BOOK_PROCESS.v1.md` (eighth lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.

## Inputs (MEASURED, `sp_durable/Hab/_build_inputs_hab.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `36-HABeng-web.usfm` (read-only). 3 chapters, **56 verses**.
- MT: OSHB/WLC 4.20, `Hab.xml`. 56 verses. **WEB and MT numbering are identical** throughout.
- WEB layout: chapters 1-2 in prose paragraphs (`\p` before WEB 1:1, 1:5, 1:12, 2:1, 2:2, 2:6, 2:9, 2:12, 2:15, 2:18, 3:1);
  chapter 3 is poetry (`\q1` 23, `\q2` 38, `\b` before 3:4 and 3:14), with 6 `\qs` marker tokens (open and close) for 3 Selah, at 3:3, 3:9, 3:13 and a closing `\p` inside 3:19 ("For the music director, on my stringed instruments.").
- MT paragraph marks after 9 verses: 1:17 (S), 2:8 (P), 2:11 (P), 2:14 (S), 2:17 (S), 2:18 (S), 2:20 (P), 3:7 (S), 3:13 (P). Weighed, not obeyed (method §6).
- Superscriptions: 1:1 (oracle title) and 3:1 (prayer title with עַל שִׁגְיֹנוֹת); subscription inside 3:19 (למנצח בנגינותי). Method: a psalm superscription is not split from its psalm; decide how the 3:19 subscription is treated and say so.

## Direct quotations (MEASURED from WEB quotation marks, verify)

- Yahweh's reply 1:5-11 is one quotation (opens 1:5, closes 1:11). Habakkuk's complaints 1:2-4 and 1:12-17 contain short quoted cries.
- Chapter 2: a double quotation opens at 2:2 ("Yahweh answered me, “Write the vision…") and the double close falls only at 2:20; inner single quotes carry the taunt "woe" sayings (2:6 onward). WEB's nesting in chapter 2 is irregular (double opens again at 2:15 and 2:18 without matching closes). Any seam inside 2:2-20 is therefore inside the WEB quotation: it needs a `continuation` flag and a stated justification (method chunking principle), or the writer keeps 2:2-20 together. Decide on evidence and record it.

## Units (orientation, not a tiling)

1. Title 1:1; first complaint 1:2-4; Yahweh's answer (the Chaldeans) 1:5-11; second complaint 1:12-17.
2. The watchpost 2:1; the vision answer 2:2-5; five woe sayings 2:6-8, 2:9-11, 2:12-14, 2:15-17, 2:18-20 (MT marks fall after 2:8, 2:11, 2:14, 2:17, 2:18, 2:20).
3. Prayer: title 3:1; petition 3:2; theophany 3:3-15 (Selah at 3:3, 3:9, 3:13); response of trust 3:16-19 with subscription.

## Known hard seams

- 1:1/1:2, 1:4/1:5, 1:11/1:12, 1:17/2:1 (setuma; 2:1 closes the complaint or opens the answer?), 2:1/2:2, 2:5/2:6 (2:5 runs into 2:6 "Won't all these…").
- Woe seams in chapter 2 and the quotation constraint above; 2:18/2:19 (the 2:18 setuma sits before the woe of 2:19: woe-saying order inverted).
- 3:1/3:2, 3:2/3:3, 3:7/3:8 (setuma; turn to second-person address), 3:15/3:16, 3:19 subscription.

## Rules carried

- No chunk may end inside an English sentence, Hebrew colon or direct quotation unless flagged as a continuation with reason.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no/first" claim by lemma across the book; pair Hebrew excerpts with the WEB words that render them (Micah and Nahum reviews caught both kinds).
- Row fields follow lane A's format as aligned at Obadiah (`continuation`, `writer_model` present).
- Calibrate confidence conservatively: "high" only with strong signals and no serious rival.
