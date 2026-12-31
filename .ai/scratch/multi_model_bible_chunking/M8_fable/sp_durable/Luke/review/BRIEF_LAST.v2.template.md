# CONFIRM BRIEF: one row of Luke, {{ABOUT}} (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-5

Luke was divided into passages by claude-opus-5-5, and each passage has a row that says why it begins and ends where it does. One row was corrected after the other checks were over. You read that row whole
and say whether it is true. You did not write it, and you have not seen any row of Luke before. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The row is candidate-only, NON-AUTHORIZING research. This brief is binding.

**What is wanted.** Is every statement of the row true of the text printed beside it, and do both edges hold? This brief does not say what was corrected, so that you give every sentence the same care. It is one file.
This is the last check of the row itself against the text, so a pass you give without checking is an error that stays.

{{EFFICIENCY}}
{{E19}}
## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any other file of Luke's folder, any other book's folder, or any other model's chunking of Luke. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or `python -`.
- **The one tool you may RUN** is `SP\Luke\review\check_last_answers.v2.py`, as named below.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## HOW SBLGNT'S SIGNS WORK

- `⸀` stands before one word, and the sign covers that word only. `⸁` is the same sign, used for a second place in the verse.
- `⸂` opens and `⸃` closes a sign that covers every word between them. `⸄` and `⸅` are the same pair, used for a second place in the verse.
- A sign says that editions differ there. It does not say which reading is right, and it does not by itself say that another text differs.

## THE CHECK

Open `SP\Luke\review\r1\{{PACKET}}\{{FILE}}` and read it whole: the row, its two neighbours, then the text of {{FROM}} to {{TO}} in three texts. What your tools showed you is measured, and a part-read is sent back. If a tool cuts the file short, read the
rest of it by line range before you judge anything.

1. **The signs.** For every verse from {{V1}} to {{V2}}, copy from the SBL line every word or group of words that stands under a sign. A verse without a sign gets an empty list.
2. **The statements.** The row's sentences are numbered R1, A1, D1, O1, E1 and so on. Take them one by one. Compare each with the lines of the text it speaks of, in the edition it names: which words does that edition
   print there, in which verse, in what order? Where a sentence names an edition, do not let another edition's word stand in for it. Answer `true`, `false`, or `cannot_tell` if neither the text nor the paragraph marks in the file can show
   it (for example a statement about another part of the book, or about what a script counted, if you did not count it yourself). `why` gives the words you compared, in a few words.
3. **The edges.** Does something begin at {{V1}}, and does it end with {{V2}}? Read the verses before and after. Do not fail an edge only because you would have cut elsewhere: say which division the text supports better, and why.
4. **The whole row.** Do two of its sentences contradict each other?
5. **The neighbours.** For each of the two neighbouring rows: does it say anything about this row's verses, or about the edge they share, that contradicts this row or the text? `agrees` true or false, and why.

**Verdicts.** `pass`: both edges hold and nothing the row says is false. `fail`, kind `fact`: a statement is false about the text, or claims to be better founded than it is. `fail`, kind `boundary`: the text supports another
edge. A fail needs a note a fixer can act on: the verse, the words, and what should stand. If a statement is true but could be better worded, answer `true`, say so in its `why`, and pass the row. Style is never a fail.
The tiers in capitals say how a thing is known: EXTRACTED is copied from a text, MEASURED was counted by a script, INFERRED is drawn from evidence, ASSUMED is taken for granted.

## THE FILE YOU WRITE

`{{OUT}}\A01.json`:

```
{"decision_id": "{{ID}}", "reviewer_model": "claude-sonnet-5-5", "verdict": "pass", "kind": null, "note": "",
 "signs": [{"at": "30:1", "signed": ["λόγος", "ἐν ἀρχῇ"]}, {"at": "30:2", "signed": []}],
 "statements": [{"n": "R1", "answer": "true", "why": "WEB 30:1 prints these words"}],
 "edges": {"begins_at_{{V1}}": {"holds": true, "why": "..."}, "ends_at_{{V2}}": {"holds": true, "why": "..."}},
 "neighbours": [{"decision_id": "...", "agrees": true, "why": "..."}]}
```

The verses, words and answers above show the form only. Then run, with SP written out in full,
`python -B SP\Luke\review\check_last_answers.v2.py --todo SP\Luke\review\r1\{{PACKET}}\{{TODO}} --dir {{OUT}}`. It says which answers are missing or badly formed, and never whether an answer is right. Correct the file until it says
READY, then run it once more with `--out {{OUT}}\confirm.json`. Do not edit `confirm.json` by hand. The work should take about 8 tool calls; that is a guide, never a reason to skip a sentence.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "verdict": "pass | fail", "false_statements": [{"n": "...", "why": "..."}], "edges_that_do_not_hold": [{"edge": "...", "why": "..."}],
 "cannot_tell": ["..."], "neighbours_that_disagree": [{"decision_id": "...", "why": "..."}], "remarks": [{"n": "...", "remark": "..."}], "confirm_sha256": "<sha256 of confirm.json>", "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named", "limit": "a summary of results, not independent proof"}
```
