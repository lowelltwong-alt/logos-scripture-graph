# Hebrews record confirm: lane KC1 (execution 1)

LANE-MODEL: claude-sonnet-5-5

You check three parts of the saved record of how the letter to the Hebrews was divided into passages. In each part, check every statement against the records and say whether it is true. Each part is given whole, with what stands next to it.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_kc1\KC1\out`. It exists. Write only there.
- Open only the paths written in this brief, each by its exact path. Never run a listing, glob, existence check or recursive search, anywhere. Never open a transcript or an `.output` file. Never run git.
- To search the records, use only `python -B C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_kc1\KC1\in\search.py REGEX [NAME ...]`. Its first lines name the records it searches.
- If your context is compacted, re-read this whole brief first, then go on with the first packet that has no saved `dec_P0N.json`.
- Run Python with `python -B`. Of the inputs you may run only `search.py`. Never write a receipt.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_kc1\KC1\out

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

`IN` is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_kc1\KC1\in`.

| file | sha256 |
|---|---|
| `IN\P01.md` | `2164449c3b45297d03b7c3f1c8e66a4f6512889bac57643f5ec97008a8152f28` |
| `IN\P02.md` | `65fd5b7878dc3c9e9b3339fa6c918053444fbdf6f45214fdc688a10ce1dc33a2` |
| `IN\P03.md` | `aab3b079b85c7bcdb08d2374c33a34f021b4e3a0b216da02de26c4bdd03b57cf` |
| `IN\search.py` | `cc27865b00add0e0eb57a771219e0fa1c714eef08538d6016201417ac9dd8455` |
| `IN\records\Heb_rows.v3.jsonl` | `0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8` |
| `IN\records\review_RF.json` | `dd9c8a855cf1d6282be14c100c3af663e57b584c31b1b5b3e95d3584e90081ba` |
| `IN\records\review_RS.json` | `72fc4e395cc8fe70c9c878ea7cfaa448316a92e1d4a9a6a44e588d877a66c90a` |
| `IN\records\confirm_C1.json` | `ad5e6704d10f73227e4cc899df049b58b222e290dda380eec959df0835f660fd` |
| `IN\records\confirm_C2.json` | `5e3f1c06a1de15029b61b212e36edf8ff9939dcbb2330496032c633f5097ea30` |
| `IN\records\confirm_C3.json` | `e5a384c5be5d36150ab1492452f7c4668d1e55b67472487fd38f7b5c47d277f5` |
| `IN\records\division_B1.json` | `6c1713600a3844a0a910193e6a02a6c07158c616c7dea5e2c2fc461b88f2f374` |
| `IN\records\verse_numbers_B1.v1.json` | `eaaa55a0068912293e0b517d44d9dac4fa0eb74a0051d37b4ec0fad91a6b5a36` |
| `IN\records\request_origin.v3.json` | `83173d2d6d9d693cdea0cfc2311526d395e408173b093ba6f70c40a559eb0161` |
| `IN\records\label_corrections.v2.json` | `4f419fe05eaf64059a9717f241d8e7bed4edd2370f7357e37623d238ee5f1808` |
| `IN\records\disputes.json` | `91b214e1f1660b9da9fbb419ae0a41a9b5ca2a8cd93d69636fbc8d33c44dec6e` |
| `IN\records\DISPUTES_Heb.md` | `7d5f847e642e95ea8764f8fd1efa02e6d1b743b4b1ee7e4e1ac84178ce546c18` |
| `IN\records\NOTES.md` | `704263553e938ae9a00565ad74c104b8a60c05a0b91c8d461f25ab0ffa18ef31` |
| `IN\records\Heb_rp.txt` | `cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de` |
| `IN\records\Heb_sbl.txt` | `ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549` |
| `IN\records\Heb_web_clean.txt` | `17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192` |
| `IN\records\words_layer_extract.jsonl` | `3525bb0c5dd60f5afaa66b4c3775a2cdafdc6ca674beb79ab3cc73dbe89ea8d9` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

`SP` stands for `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. The contract is the only file there that you may open.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_kc1\KC1\out\record_confirm_KC1.json`

```
{"schema": "m8_record_confirm.v1", "book": "Heb", "lane": "KC1", "reviewer_model": "claude-sonnet-5-5",
 "disputes_sha256": "91b214e1f1660b9da9fbb419ae0a41a9b5ca2a8cd93d69636fbc8d33c44dec6e", "rows_sha256": "0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
 "verdict": "pass|fail", "packets": [<the three packet judgments>],
 "false": [{"packet": "...", "text": "...", "record": "...", "why": "..."}], "unsupported": [...],
 "not_checked": ["<what you could not check, and why>"], "e19_selfreport": "<what you opened and ran>"}
```

The verdict is `pass` only if no statement is false.

## YOUR FINAL MESSAGE

One JSON object: `{"lane": "KC1", "deliverable_sha256": "<sha256 of the deliverable>", "verdict": "...", "false": <number>, "unsupported": <number>, "e19_selfreport": "..."}`. Say in it that you ran no listing and no glob.
