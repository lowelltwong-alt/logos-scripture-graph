# CONFIRM BRIEF: the rows changed by Luke's second and last fix round (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-5

Luke's rows were divided by claude-opus-5-5, read by two readers, corrected, and checked by three confirm readers. After that, one kind of
sentence was corrected in 67 rows: the sentence in `device_notes` that says where the printed edition SBLGNT puts its variant signs. You check those
corrections. You did not write these rows, and you are not one of the earlier readers. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The rows are
candidate-only, NON-AUTHORIZING research. This brief is binding.

**Your share.** The packet has {{N_ALL}} parts, read in 2 sittings, each by a fresh reader. Yours is sitting {{K}}, parts {{FIRST}} to {{LAST}}. Do not open any other part.

**What is wanted.** For {{N_CHANGED}} changed rows: is every new sentence true of the Greek printed beside it, and does the rest of the row still agree with it? For {{N_NEAR}}
rows that stand beside a changed row and did not change: does the row say anything that the Greek beside it shows to be false? Nobody reads these rows again before
they are published, so a pass you give without checking is an error that stays.

{{EFFICIENCY}}
{{E19}}
## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any other file of Luke's folder, any other book's folder, or any other model's chunking of Luke. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or `python -`.
- **The one tool you may RUN** is `SP\Luke\review\check_sign_answers.py`, as named below.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## HOW SBLGNT'S SIGNS WORK

- `⸀` stands before one word, and the sign covers that word only. `⸁` is the same sign, used for a second place in the verse.
- `⸂` opens and `⸃` closes a sign that covers every word between them. `⸄` and `⸅` are the same pair, used for a second place in the verse.
- Square brackets enclose words the editors print with doubt. They are not one of these signs.
- A sign says that editions differ there. It does not say which reading is right, and it does not by itself say that another text differs.

## THE CHECK

Work through your parts in order. For each part, open the file itself and read it whole: `SP\Luke\review\r1\confirm_signs\S{{FIRST}}.md`, and so on. What your tools
showed you is measured, and a part-read is sent back. If a tool cuts a file short, read the rest of it by line range before you judge anything in it.

For every row marked CHANGED, take the new sentence verse by verse:

1. Find that verse in the Greek of the row. Write down every word or group of words that stands under a sign there, copied from the Greek.
2. Compare it with what the new sentence says of that verse. The sentence may do one of two things. It may name the signed word itself ("on the verb for seeing"): then that word must
   stand under a sign in that verse. Or it may name only the matter of the verse ("in the verses about bread"): then the verse must have a sign and must be about that matter.
   If the sentence names signed words, does it name all of that verse's signs, or can a reader take it to name all when it does not? Write `new_sentence_true: true` or `false`.
3. Compare the new sentence with the old one. Is the fault gone, and was anything true lost?
4. Read the whole row. Does any other part of it say something about the signs, or about the Greek printed beside it, that is false or that contradicts the new sentence?

For every row marked "neighbour, not changed", read the row and its Greek whole, and ask point 4 only.

**Verdicts.** `pass`: nothing the row says is false so far as the Greek beside it can show. `fail`, kind `fact`: a statement is false. `fail`, kind `boundary`: the text shows that the row
begins or ends in the wrong place. A fail needs a note a fixer can act on: the verse, the words, and what should stand. If a statement is true but could be better worded, the row
passes and the note says so. Style is never a fail. The packet does not print the other Greek edition (RP) or the English, so statements about those are outside your check: do not pass
judgement on them, and say so in a note only where the SBLGNT text itself speaks against them. No edition here prints words at 17:36, and SBLGNT does not print 23:17.

## THE FILES YOU WRITE

One for each part, `{{OUT}}\A{{FIRST}}.json` to `{{OUT}}\A{{LAST}}.json`, each written before you open the next part, with that part's rows and no others:

```
{"part": 1, "reviewer_model": "claude-sonnet-5-5",
 "rows": [{"decision_id": "M8-Luke-900", "verdict": "pass", "note": "",
           "signs": [{"at": "30:1", "signed": ["λόγος", "ἐν ἀρχῇ"], "new_sentence_true": true},
                     {"at": "30:2", "signed": [], "new_sentence_true": true}]},
          {"decision_id": "M8-Luke-901", "verdict": "fail", "kind": "fact", "note": "...", "signs": []}]}
```

The verses, ids, words and verdicts above show the form only. `signs` has one entry for each verse the new sentence names, with `signed` empty if the verse has no sign.
For a neighbour, `signs` is an empty list. After each part run, with SP written out in full,
`python -B SP\Luke\review\check_sign_answers.py --todo SP\Luke\review\r1\confirm_signs\todo_S{{K}}.json --dir {{OUT}} --part N`. It says which answers are missing or badly formed, and never
whether an answer is right. Correct the file until it says READY.

## FINISH

When every part is READY, run the same tool without `--part` and with `--out {{OUT}}\confirm.json`. Do not edit `confirm.json` by hand. The work should take about {{CALLS}} tool calls;
that is a guide, never a reason to skip a row.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rows_judged": 0, "verdict": "pass | fail", "fact_failures": [{"decision_id": "...", "why": "..."}],
 "boundary_failures": [{"decision_id": "...", "why": "..."}], "remarks_on_passed_rows": [{"decision_id": "...", "remark": "..."}],
 "confirm_sha256": "<sha256 of confirm.json>", "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
