# STORY WRITER BRIEF: share 3 of 5 of Acts' dispute entries, 30 entries (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are a story writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Lane `SW3`, attempt `acts_story_SW3_a1`, execution `acts_story_SW3_a1#e1`. You run on claude-opus-5-5. You write plain-language entries for
the book's decision record from facts already gathered; you never change a row, a boundary or a record.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3\work\`. Write your deliverable
directly to `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3\s3.json`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no glob, no
recursive search. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript,
`.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3`.
- Never run git, never write a receipt, never touch any registry. Start no agent of your own.
- Python only through `bash SP\Acts\writer_lanes\run_py.sh FILE.py args`: script files only, never `python -c`, never inline or heredoc Python.
- Don't state what a church, tradition or school teaches. Add no fact that is not in your share's facts. Copy every Greek or English quotation from the facts byte for byte; never type one from memory.

## READING: the read-whole rule

Read `SP\Acts\decision_trail\story_packets\SHARE_3_facts.md` whole, with your file-reading tool, page by page from its first line
to its last, before you write any entry. Read this brief whole too. No filtering, cutting, piping or wrapper scripts over the given
files: no grep, head, tail, sed, awk, cut, and no script that prints part of a file. Your reading is measured from your own tool calls
against the files as given; under 99% the lane is refused. You may read `SP\campaign\decision_index\STANDARD_DRAFT.v1.md` lines 1-60 for the form.

## THE TASK

Each entry of your share opens `## <decision id> | <passage> | 4 to 8 sentences | write: <fields>`, followed by its record fields as
JSON: listed_because (why the record must hold an entry), positions (the writer's view and its best rival, each reader's own division
marks and verdict, the confirm reader's verdicts where it checked, the judge for 21:37-39 and 21:40-22:5), escalation, ruling (who decided
and what), before_after (what the fix round changed, sentence by sentence) and outcome. For each entry, write:

1. **reason**: why the decision stands, in plain words, from the positions. At least 12 words, naming at least one verse as C:V, and
   different from every other entry's reason. (Not for M8-Acts-120 and M8-Acts-121: the judge's own words are used.)
2. **still_open**: what the records leave open, in the deciders' own terms (a reader's note, a question sent to the end review, a doubt
   a reader named); if nothing is left open, say that nothing is. (Not for 120 and 121.)
3. **would_change_it**: what evidence would change the decision, as the deciders said it (the writer's rival, a reader's note); if no
   decider said, write exactly `UNAVAILABLE`. Never invent one. (Not for 120 and 121.)
4. **story**: 4 to 8 sentences in plain words: what the passage is, where its edges fall and why, what the readers did with it, whether
   anyone asked for a change and what became of it, and what changed in the fix round if anything did. No unit ids (M8-Acts-...), no lane
   names (FX1, CR2, RF, RS and the like), no tier words (EXTRACTED, MEASURED, INFERRED and the like). Name the readers as "the Fable
   reader" and "the Sonnet reader", the writer as "the writer", the judge as "the judge". Words quoted inside a sentence do not end it.
5. **by**: exactly `claude-opus-5-5`, your model as recorded; never shortened. **date**: `2026-12-22`.

## DELIVERABLE AND SELF-CHECK

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3\s3.json`, UTF-8, one JSON object mapping each decision id of your share (the list is
`SP\Acts\decision_trail\story_packets\SHARE_3_ids.json`) to its fields:

```
{"M8-Acts-001": {"reason": "...", "still_open": "...", "would_change_it": "...", "story": "...", "by": "claude-opus-5-5", "date": "2026-12-22"}}
```

Before you finish, run `bash SP\Acts\writer_lanes\run_py.sh SP\Acts\decision_trail\story_packets\check_stories_acts.py C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_SW3\s3.json SP\Acts\decision_trail\story_packets\SHARE_3_ids.json`
and fix every FAULT it names until it prints faults 0. Report its last line in your final message.

Budget: about 40 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"acts_story_SW3_a1","execution_id":"acts_story_SW3_a1#e1","read_whole":["..."],"entries":30,"check_last_line":"...",
 "unavailable_would_change_it":0,"unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

| File | sha256 |
|---|---|
| `SP\Acts\decision_trail\story_packets\SHARE_3_facts.md` | `85ef5a105884cff07375270644be488d7da8d6bb04ac0da326d25220a43b5b15` |
| `SP\Acts\decision_trail\story_packets\SHARE_3_ids.json` | `50af27b59b5d0598dc5f5562a9d78a8867afa1a1a10397babf8dc48ebe824bbd` |
| `SP\Acts\decision_trail\story_packets\check_stories_acts.py` | `9cafdc10c37734caac7f12c43bd166b704fc78da7498eceeef1e4460169db9fb` |
| `SP\campaign\decision_index\STANDARD_DRAFT.v1.md` | `50c6dc62d88eb048502416f07052596d59112d811387cc849c4db53058fd73fb` |
| `SP\Acts\writer_lanes\run_py.sh` | `83181ea144f902a1f11794602be77b8e9a8df217f8bbc968c8f72565b839a598` |
| `SP\Acts\p0_scripts\check_signs_and_forms_acts.py` | `5304a56fd203c5cc4c99f2bd6d86e9f2cdf93841b0c359354ac60c230caab5eb` |
| `SP\Acts\p0_scripts\check_place_claims_acts.py` | `49013b873a72641aae037be00ad9e5b77923c7985c983a62dcec42c62b1ecabe` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `effb9fef887221d3537b273151e62a9f21ce73861658a25c3d980c8b3be14419` |

How each pinned file is used:

- `SP\Acts\decision_trail\story_packets\SHARE_3_facts.md`: READ whole, FIRST; the record fields of this share's entries.
- `SP\Acts\decision_trail\story_packets\SHARE_3_ids.json`: READ by the checker; this share's decision ids.
- `SP\Acts\decision_trail\story_packets\check_stories_acts.py`: RUN on your deliverable before you finish; the self-check.
- `SP\campaign\decision_index\STANDARD_DRAFT.v1.md`: READ lines 1-60 only, if needed; the entry form.
- `SP\Acts\writer_lanes\run_py.sh`: RUN; the one way to run a script file; it refuses everything else.
- `SP\Acts\p0_scripts\check_signs_and_forms_acts.py`: RUN in place; tests what you say about SBLGNT signs and counts; writes nothing.
- `SP\Acts\p0_scripts\check_place_claims_acts.py`: READ; imported by the tool above.
- `SP\campaign\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.
