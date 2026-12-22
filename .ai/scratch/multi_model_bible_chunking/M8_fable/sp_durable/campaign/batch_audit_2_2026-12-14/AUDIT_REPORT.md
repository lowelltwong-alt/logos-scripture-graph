# M8 batch audit 2 (lean books closed since audit 1), 2026-12-14

Task T862. Process: `LEAN_BOOK_PROCESS.v1.md`, section "Batched every five books". Run from lane B
at the coordinator's go-ahead (no batch audit 2 was running anywhere; audit 1 was PR 221).
This record holds accountable summaries of the judges' verdicts, not the models' raw reasoning.

## Why this audit is large

The process asks for an audit every five closed books across both lanes. After audit 1 (Rom, 2Cor, Gal,
Hos, Joel), 22 more lean books closed with no audit: lane A Eph through Jude (16 books, Opus writer,
Sonnet reviewer) and lane B Amos, Obad, Jonah, Mic, Nah, Hab. This audit covers all 22.

## Judges (independent of writer and reviewer, as audit 1's watch list item 7 asked)

| Judge | Books | Writer / reviewer of those books | Sample | Verdicts |
|---|---|---|---|---|
| claude-sonnet-5-5 | Amos, Mic, Nah, Hab | Fable / Opus | 27 rows | `verdicts_judge_sonnet.json` |
| claude-fable-5-2 (A) | Eph, Phil, Col, 1Thess, 2Thess, 1Tim, 2Tim, Titus, Phlm | Opus / Sonnet | 86 rows | `verdicts_judge_fable_a.json` |
| claude-fable-5-2 (B) | Jas, 1Pet, 2Pet, 1John, 2John, 3John, Jude, Obad, Jonah | Opus / Sonnet | 69 rows | `verdicts_judge_fable_b.json` |

Sample rule (MEASURED, files `sample_judge_*.json`, seed 20261214): every medium_low, low or continuation row;
a random 10% (at least one) of the rest of each book; and every row whose next row opens in WEB with a
possibly dependent word (that, who, which, because, for, therefore, and, but, ...), the error type audit 1 found.
Each judge judged both the start and end seam of every sampled row and spot-checked claims.

## Results

| Judge | Rows | ok | defensible alternative | boundary defect | text defect |
|---|---|---|---|---|---|
| Sonnet | 27 | 18 | 9 | 0 | 0 |
| Fable A | 86 | 66 | 20 | 0 | 0 |
| Fable B | 69 | 46 | 23 | 0 | 0 |
| **All** | **182** | **130** | **52** | **0** | **0** |

Boundary defect rate in the sample: 0 of 182 (threshold 2%). No book goes back through steps 4-6.
"Defensible alternative" means a judge saw a rival seam with a real case that the row already names or could
name; each is listed with its reason in the verdict files.

## One flag applied

- **Col 1:14/1:15 (M8-Col-003), outside the sample, found by judge Fable A:** the cut falls inside the Greek
  sentence of 1:9-20 (raised point at 1:14 in RP and SBLGNT; 1:15 opens with the relative ὅς) and had no
  continuation flag. The reviewer introduced this cut (the writer's draft had 1:9-20 as one row). Span kept;
  `continuation: true`, a `continuation_note` and an `audit_revisions` entry added in `book_chunks/Col/chunks.jsonl`.
  The book's close receipt is not rewritten; git keeps the old bytes.

## Notes recorded, not applied

- Eph 5:21/5:22 (Eph-015/016) and 1Pet 3:17/3:18 (1Pet-011): judges suggest an optional continuation note; spans are sound.
- Jonah 1:4-16 (391 WEB words) was not sampled; judge Fable B suggests a second look at its size.
- 1 John: the writer-part split pre-decided the 2:27/28 seam; part splits should fall only on undisputed seams.

## Lanes compared (MEASURED, `lane_stats.json`)

- **Size: no drift.** Median WEB words per chunk: Paul's letters 112-160 (Phlm 76), general letters 122-170
  (2-3 John and Jude 62-74, short units), lane B prophets 82-107 (Amos 82, Mic 107, Nah 105, Hab 92), Obad 102, Jonah 170.
- **Confidence: drift in both directions.**
  - Opus-written letters are 41% (Paul) and 58% (general letters) medium_low. Judge Fable B calls the general
    letters' level inflated caution: of 52 medium_low rows, 23 sit on genuinely contested seams; about half of the
    other 29 would be medium on the earlier scale. This weakens confidence as a signal for those books.
  - Amos (Fable writer) has 23 of 40 rows high and none medium_low. Audit 1's watch item 4 says a book with more
    than half high should be challenged; this audit's Amos sample (5 rows, no low row to draw) is too small to settle it.
  - Recommendation: a calibration-only pass (no boundary change) over the general letters and Amos before the
    campaign close; the later lane B books (Zeph-Mal) were briefed to calibrate in both directions.
- **Review change rate.** The single reviewer moved a boundary in 2 of 9 Pauline books (Col, 2Tim) and in none of the
  general letters, Obad or Jonah; in lane B, Fable/Opus books moved none (Amos, Mic, Nah, Hab). Later lane B books
  under Sonnet review moved one each in Zeph (3:7/3:8) and Zech (ch. 4). The audit's own read found no boundary to move,
  so the drafts are sound, but single review rarely tests boundaries.
- **Watch list (audit 1 §4):** fields consistent; `model_id` still reads `M8_fable` on Opus-written rows (could mislead;
  `writer_model` is authoritative); evidence tags kept; all Greek strings cited as `rp:`/`sbl:` in the nine Pauline books
  (3,062) and RP strings in the general letters (~1,800) are exact source substrings; Hebrew in Obad/Jonah exact apart
  from a labelled qere.

## Files

- `sample_judge_sonnet.json`, `sample_judge_fable_a.json`, `sample_judge_fable_b.json`: the samples and why each row was picked
- `verdicts_judge_*.json`: every verdict with its reason and the watch-list findings
- `lane_stats.json`: per-book chunk count, median words and verses per chunk, confidence mix, writer and reviewer
