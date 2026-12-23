# Hebrews record confirm: lane KC1 (execution 1)

LANE-MODEL: {{MODEL}}

You check three parts of the saved record of how the letter to the Hebrews was divided into passages. In each part, check every statement against the records and say whether it is true. Each part is given whole, with what stands next to it.

## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It exists. Write only there.
- Open only the paths written in this brief, each by its exact path. Never run a listing, glob, existence check or recursive search, anywhere. Never open a transcript or an `.output` file. Never run git.
- To search the records, use only `python -B {{IN}}\search.py REGEX [NAME ...]`. Its first lines name the records it searches.
- If your context is compacted, re-read this whole brief first, then go on with the first packet that has no saved `dec_P0N.json`.
- Run Python with `python -B`. Of the inputs you may run only `search.py`. Never write a receipt.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: {{CONTRACT}} sha256 {{CONTRACT_SHA}}
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: {{OUT}}

## Who is who in the records

- Fable (claude-fable-5-2) and Sonnet (claude-sonnet-5-5) were the two full readers, blind to each other: `review_RF.json` and `review_RS.json` (search names RF and RS).
- C1, C2 and C3 were three Sonnet confirm readers of passages changed after the full readers: `confirm_C1.json`, `confirm_C2.json`, `confirm_C3.json`.
- B1 was a later Sonnet reader given only the bare text, with the verses numbered 1 to 303: `division_B1.json`. `verse_numbers_B1.v1.json` (B1map) turns its numbers into references; B1 never saw that file.
- "The writer" and "the orchestrating session" are Claude Opus 5.5.
- `request_origin.v3.json` (requests): every change made after the full readers, with who asked for it: RF is Fable, RS is Sonnet, ORCH the orchestrating session, RC a confirm reader.
- `label_corrections.v2.json` (labels): the labels held for the review at the end of the campaign.
- `words_layer_extract.jsonl` (wordlayer): the word layer's lines for the verses of packet P01, every word of each edition with its Strong's number, as the parsed files give it.
- `Heb_rows.v3.jsonl` (rows): the final passages. `disputes.json`, `DISPUTES_Heb.md` and `NOTES.md`: the record and its notes as they now stand. `Heb_rp.txt`, `Heb_sbl.txt`, `Heb_web_clean.txt`: the two Greek editions and the English.

## What you check

Take `P01.md`, `P02.md` and `P03.md` in that order. For each packet:

1. Read it whole.
2. Check every statement in the part marked TO CHECK against the records. Search a verse in both its forms (as 13:17 and as 13.17), and a Greek word both by its form and by its Strong's number.
3. Write `OUT\dec_P01.json` (and so on), and only then open the next packet.

A statement is `true` if a record shows it, `false` if a record shows otherwise, and `unsupported` if no record you were given shows it either way. A count is true only if you counted it yourself by search. For every false or unsupported statement, name the record and the field, and give its words.

Each `dec_P0N.json`: `{"packet": "P0N.md", "statements": [{"text": "<the statement, in short>", "verdict": "true|false|unsupported", "record": "<file and field>", "why": "<one or two sentences>"}], "unclear": ["<wording that is true but easy to misread, and why>"]}`

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

`IN` is `{{IN}}`.

| file | sha256 |
|---|---|
{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\record_confirm_KC1.json`

```
{"schema": "m8_record_confirm.v1", "book": "Heb", "lane": "KC1", "reviewer_model": "{{MODEL}}",
 "disputes_sha256": "{{DISPUTES_SHA}}", "rows_sha256": "{{ROWS_SHA}}",
 "verdict": "pass|fail", "packets": [<the three packet judgments>],
 "false": [{"packet": "...", "text": "...", "record": "...", "why": "..."}], "unsupported": [...],
 "not_checked": ["<what you could not check, and why>"], "e19_selfreport": "<what you opened and ran>"}
```

The verdict is `pass` only if no statement is false.

## YOUR FINAL MESSAGE

One JSON object: `{"lane": "KC1", "deliverable_sha256": "<sha256 of the deliverable>", "verdict": "...", "false": <number>, "unsupported": <number>, "e19_selfreport": "..."}`. Say in it that you ran no listing and no glob.
