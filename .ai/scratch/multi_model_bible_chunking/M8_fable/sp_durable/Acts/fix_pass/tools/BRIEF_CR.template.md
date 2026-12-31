# CONFIRM BRIEF: share {{SHARE}} of the confirm pass of Acts' fix round, {{ITEMS}} items in {{NROWS}} rows (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-sonnet-5-5

You are a confirm reader of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-sonnet-5-5, a fresh Sonnet lane in the confirm
role (OW-49). You check; you never edit a row.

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
- You need no Python. Write the deliverable with your file-writing tool. If you run a command, never type `python` in it.
- Don't state what a church, tradition or school teaches. Judge by the texts in front of you.

## WHAT THIS PASS IS

The 154 rows of Acts divide the book into units; each row gives its span and its reasons. After two blind readers and a judge,
one fix round changed {{CHANGED}} rows: fix writers corrected statements that checks had found untrue, a scripted pass rewrote
sentences about SBLGNT's critical signs so that they name the signed words, verse tags were added after quotations, and the
orchestrator made two small fixes, which the view's NOTES describe. You are the fresh pair of eyes on those changes. Your view
holds {{ITEMS}} items in {{NROWS}} rows of book order.

## READING: the read-whole rule

Read your view file itself, `SP\Acts\fix_pass\confirm\v2\view_{{SHARE}}.md`, whole, with your file-reading tool, page by
page in order from its first line to its last (use offset and limit, about 400 lines a page; it has {{LINES}} lines). Read
this brief whole too. Save every view whole and read it whole: no filtering, cutting, piping or wrapper scripts over the given
files, so no grep, head, tail, sed, awk, cut, and no script that prints part of a file. Your reading is measured on landing
from your own tool calls against the files as given; under 99% the share is refused and goes to a new reader. Read the whole
view before you write any verdict.

## THE ITEMS

The view is in book order. Each row block opens `======== ROW <id> | span ... `. Under it:

- `ITEM Innn | row | field`: one changed field. A text field shows `NEW (whole)` and then each changed sentence, `OLD` and
  `NEW`. A sentence that changed only by an added verse tag, such as `(rp:Acts.1.8)`, is counted, not shown; a script checks
  those. A list field shows its OLD and NEW elements whole. `[SIGN]` marks a sentence about SBLGNT's critical signs.
- `DESCRIPTION ITEM Innn`: a sentence of a row that describes a verse. Say whether that description is true of the verse.
- `NOTE`: what the orchestrator changed by hand, and why. Its item is judged like any other.
- `NEIGHBOUR ... (CONTEXT ...)`: the rows on either side, so you can see each seam. Context is not judged.
- `WITNESS LINES`: each verse the changes name, and each changed row's edge verses and the verse either side, in RP
  (Robinson-Pierpont, the primary Greek text), SBLGNT (secondary, with its critical signs ⸀ ⸂ ⸃ in the bytes) and WEB.

For each ITEM, judge the NEW text against the witness lines:
1. Every quotation in a NEW sentence stands in the edition its tag names, at that verse, byte for byte, signs included.
2. What the NEW sentence says about a verse is true of that verse: who acts, what happens, which words it holds.
3. A verse number given is the verse meant; a span change leaves no gap or overlap with the neighbours' spans.
4. The bracketed tier fits: [MEASURED] or [EXTRACTED] for what can be read off the texts, [INFERRED] for a judgment.
5. Nothing true that the row needs was lost between OLD and NEW.

**ACCEPT** when all hold. **FLAG** when any fails: quote the exact NEW sentence and say what is wrong and what the witness
line shows. A FLAG on a real fault is worth more than a careful ACCEPT; a FLAG on a fault that isn't there costs a repair.
When you are unsure, FLAG it and say why in `reason`.

## DELIVERABLE

`{{OUT}}\verdicts.jsonl`, UTF-8, LF, one JSON object per item, in item order, {{ITEMS}} lines:

```
{"item":"I001","row":"M8-Acts-002","field":"device_notes","verdict":"ACCEPT","sentence":"","reason":"one short sentence"}
```

`verdict` is ACCEPT or FLAG for an ITEM, TRUE or UNTRUE for a DESCRIPTION ITEM. `sentence` is the exact sentence you flag
or judge UNTRUE, else empty. Every item needs a short `reason`. The items of this share are {{ITEM_RANGE}}.

Budget: about 20 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator measures your reading and reads every verdict.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"...","read_whole":["..."],"items":{{ITEMS}},"verdicts":{"ACCEPT":0,"FLAG":0,"TRUE":0,"UNTRUE":0},
 "flags":[{"item":"...","row":"...","what":"..."}],
 "unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

{{PINS}}
