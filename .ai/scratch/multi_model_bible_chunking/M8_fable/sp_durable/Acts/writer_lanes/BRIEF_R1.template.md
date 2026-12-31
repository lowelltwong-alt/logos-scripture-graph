# REPAIR BRIEF: reword {{COUNT}} listed sentences in the joined rows of Acts (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are the repair writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5, a recorded grader_fallback (OW-25).

{{EFFICIENCY}}EFFICIENCY-OUT: {{OUT}}

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does `{{OUT}}\work\`. Write your
deliverable directly to `{{OUT}}\repairs.jsonl`. **Never run any existence check, listing, glob or recursive search against
it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no
glob, no recursive search, no looking around. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, everything else in `{{OUT}}\work\`.
- Never run git, never write a receipt, never touch any registry. Start no agent of your own.
- **Running Python:** run every script in this one way, with forward slashes in the paths:
  `bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh FILE.py [arguments]`.
  **Never type `python` in a command yourself.** An inline program is `python -c`, `python -` with a heredoc, or a pipe into
  python. If you type one and it held no program or never ran, name it under `slips` and go on. If it ran any code, that is
  a hard stop: stop and report it. End each command at its last useful step; put no filler behind it.
- Don't state what a church, tradition or school teaches. A boundary rests on the text itself.

## WHAT IS WRONG

The twelve parts of Acts are written and joined. Two checks then found {{FAULTS}} faulty statements in {{COUNT}} sentences:

1. **SBLGNT signs.** A row says that a critical sign stands "on" a word where the sign stands on another word, or it names
   some of a verse's signs without saying that there are more. A single sign belongs to the one word after it; paired signs
   belong to the words between them. At 4:34 the sign is on the verb "was", so "4:34 on need" is false.
2. **Places and counts.** A row names some places of a word as if they were all, or counts one form of a phrase as if it
   were every form, or rests on an assumption that can be tested.

The writers were not careless: their brief told them to tie each sign verse to its passage with a word found only there.

## WHAT TO DO

Read the pack whole: `SP\Acts\writer\repair_pack.v2.jsonl`, {{COUNT}} entries. Each has `n`, `row`, `span`, `field`, `index`,
`sentence` (the exact text to replace), `faults`, `signs` (for every verse the sentence names: each signed word in brackets,
with its neighbours and an English gloss) and `evidence` (looked-up places, or the text that settles an assumption). For most
entries the pack is all you need. When a gloss is not enough, look at the verse in the three texts.

For each entry write one new sentence:

- **Correct every fault listed, and look at the whole sentence.** If it names other signs, test those against `signs` too.
- For a sign, choose one of two ways. Name the scene: "at 4:34, in the verse about need". Or name the signed word itself, if
  `signs` shows it: "at 4:34 on the verb 'was'". Use "on", "over", "around" and "before" only for the second. If a verse has
  more signs than you name, say so ("two of its three signs"), or name the scene only.
- For places, give them all, or say that you name only some ("three of its eleven places in RP's Acts"). For a count, say
  which edition and which form it holds for.
- **Keep** every verse the old sentence names, its tier mark, its quotations byte for byte, and its other facts. Change a
  tier only if the evidence is of another kind, and say why in `tier_why`. Add no new claim, no new argument, no Greek.
- Keep it about as long as the old one, and plain. Write in the words of that passage: these are {{ROWS}} different rows,
  and the same seven words in ten rows of the book is a failure. Don't open many sentences the same way.
- Drop a sentence only if nothing true is left of it: `"new": ""` with `drop_why`.

No boundary, span or confidence is yours to change. If you think one rests on a faulty sentence, say so in `unresolved`.

## DELIVERABLE

`{{OUT}}\repairs.jsonl`: one JSON object on each line, {{COUNT}} lines, UTF-8, LF, in the order of `n`:
`{"n": 1, "row": "...", "field": "...", "old": "<the pack's sentence, byte for byte>", "new": "...", "why": "<one short sentence>"}`,
with `tier_why` or `drop_why` where needed. Build it by a script of yours that takes `old` from the pack; type only the new
sentences. Save after every ten or so.

## SELF-CHECK BEFORE YOU RETURN

1. `apply_repairs_acts.py --sp {{SPF}} --rows {{SPF}}/Acts/writer/draft_rows_combined.jsonl --pack {{SPF}}/Acts/writer/repair_pack.v2.jsonl --repairs <your file> --out <OUT>/work/rows_after.jsonl`:
   it must print APPLIED. It refuses a lost verse, a changed tier, typed Greek and a change to anything else.
2. `check_signs_and_forms_acts.py {{SPF}} <OUT>/work/rows_after.jsonl`: read every line it prints for your rows. ON: the
   sign is not on that word. SOME: the verse has more signs than you name. The tool compares English glosses, so some hits
   are false alarms; look at the verse, correct what is wrong, and list each hit you leave with the reason.
3. `check_place_claims_acts.py --words {{SPF}}/Acts/lexical/acts_words.v1.jsonl <OUT>/work/rows_after.jsonl`: read the lines
   for the entries that name a Strong's number.
4. `run_validator_suite.py <a copy in work>`: the suite must stay hard GREEN. `ngram7` tests the repeated wording.

Budget: about 45 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator re-runs all four tools and reads every new sentence against its old one.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"...","read_whole":["..."],"entries":{{COUNT}},"dropped":[],
 "tiers_changed":[{"n":0,"from":"","to":"","why":""}],
 "verification":[{"claim":"...","how":"...","result":"..."}],
 "hits_left":[{"row":"...","verse":"...","why":"..."}],
 "unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

{{PINS}}
