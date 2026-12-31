# CONFIRM BRIEF, FURTHER SITTING: share {{SHARE}} of the confirm pass of Acts' fix round, {{ITEMS}} item(s) in {{NROWS}} row(s) (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-sonnet-5-5

You are a confirm reader of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-sonnet-5-5, the confirm lane (role confirm,
OW-49). You check; you never edit a row.

{{EFFICIENCY}}EFFICIENCY-OUT: {{OUT}}

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does `{{OUT}}\work\`. Write your
deliverable directly to `{{OUT}}\verdicts.jsonl`. **Never run any existence check, listing, glob or recursive search against
it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no
glob, no recursive search, no looking around. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, anything else in `{{OUT}}\work\`.
- Never run git, never write a receipt, never touch any registry. Start no agent of your own.
- You need no Python and no script. Write the deliverable with your file-writing tool. If you run a command, never type `python` in it.
- Don't state what a church, tradition or school teaches. Judge by the texts in front of you.

## WHAT THIS SITTING IS

The fix round changed {{CHANGED}} rows of Acts, and the confirm lane checked those changes. Since that check, a sentence
or two of rows in your share were changed again. Your view shows each such sentence twice: as it stood when the confirm
lane read it (OLD) and as it stands now (NEW), followed by the edition lines of every verse the sentences tag. Judge each
NEW sentence afresh, as you would any changed sentence.

## READING: the read-whole rule

Read your view file itself, `SP\Acts\fix_pass\confirm\f1\view_{{SHARE}}.md`, whole, with your file-reading tool, from its
first line to its last (it has {{LINES}} lines). Read this brief whole too. Save every view whole and read it whole: no
filtering, cutting, piping or wrapper scripts over the given files, so no grep, head, tail, sed, awk, cut, and no script
that prints part of a file. Your reading is measured from your own tool calls against the files as given; under 99% the
sitting is refused. Read the whole view before you write any verdict.

## THE ITEMS

Each row block opens `======== ROW <id> | span ...`. Under it, `ITEM Innn | row | field` shows `SENTENCE AS YOU READ IT (OLD)`
and `SENTENCE NOW (NEW)`. `WITNESS LINES` give RP (Robinson-Pierpont, the primary Greek text), SBLGNT (secondary, with its
critical signs ⸀ ⸂ ⸃ in the bytes) and WEB for each verse the sentences tag.

For each ITEM, judge the NEW sentence against the witness lines:
1. Every quotation in it stands in the edition its tag names, at that verse, byte for byte, signs included.
2. What it says about a verse is true of that verse, and every count it gives (how many signs, which words) is right.
3. The bracketed tier fits: [MEASURED] or [EXTRACTED] for what can be read off the texts, [INFERRED] for a judgment.
4. Nothing true that the OLD sentence said was lost, and nothing false was added.

**ACCEPT** when all hold. **FLAG** when any fails: quote the exact NEW sentence and say what is wrong and what the witness
line shows. When you are unsure, FLAG it and say why in `reason`.

## DELIVERABLE

`{{OUT}}\verdicts.jsonl`, UTF-8, LF, one JSON object per item, in item order, {{ITEMS}} line(s):

```
{"item":"I171","row":"M8-Acts-008","field":"device_notes","verdict":"ACCEPT","sentence":"","reason":"one short sentence"}
```

`verdict` is ACCEPT or FLAG. `sentence` is the exact sentence you flag, else empty. Every item needs a short `reason`.
The items of this sitting are {{ITEM_RANGE}}.

Budget: about 8 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator measures your reading and reads every verdict.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"...","read_whole":["..."],"items":{{ITEMS}},"verdicts":{"ACCEPT":0,"FLAG":0},
 "flags":[{"item":"...","row":"...","what":"..."}],
 "unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

{{PINS}}
