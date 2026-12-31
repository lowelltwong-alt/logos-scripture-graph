# FIX BRIEF: lane {{LANE}} of the one fix pass of Acts, {{COUNT}} items in {{ROWS}} rows (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are a fix writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5, a recorded grader_fallback (OW-25).

{{EFFICIENCY}}EFFICIENCY-OUT: {{OUT}}

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does `{{OUT}}\work\`. Write your
deliverable directly to `{{OUT}}\answers.jsonl`. **Never run any existence check, listing, glob or recursive search against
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

## WHAT THIS PASS IS

The 154 rows of Acts are written, joined and read by two blind readers and a judge. Checks by script then found statements
that may be untrue. Your pack lists them; each item says what was found and gives the evidence. Every item gets an answer:
**FIX** it, or **LEAVE** it with the reason it is right as written. A LEAVE with a true reason is as good as a FIX. The
orchestrator applies your answers by script and a confirm reader then reads every changed row and its neighbours.

## YOUR ITEMS

Read the pack whole: `SP\Acts\fix_pass\packs\pack_{{LANE}}.jsonl`, {{COUNT}} items. Each has `n`, `kind`, `row`, `field`
(a key of the row, or `key[i]` for an item of a list field) and `sentence` (the exact text the item is about; `null` where the
item is about a span, a value or several sentences). The rows are `SP\Acts\fix_pass\trial\rows_after_sign_rewrite.jsonl`.
For a verse, read it in the three texts; for a word, use the word layer (`lexical_layer.py verse C:V`, `lexical_layer.py lemma G…`).

{{TASK}}

## HOW TO ANSWER

One JSON object per line, in the order of the first `n` it covers. Every item is covered by exactly one answer, through `ns`:

- `{"ns": [..], "way": "LEAVE", "why": "<the reason, one or two sentences>"}`
- `{"ns": [..], "way": "FIX", "row": "...", "field": "...", "old": "...", "new": "...", "why": "..."}`. When several items
  name the same sentence, give one answer that lists all of them in `ns`. For a sentence item `old` is the pack's sentence
  byte for byte. For an item without a sentence, `old` is an exact substring that stands once in that field.

## RULES FOR NEW TEXT

- **Keep** every verse the old text names, its tier marks, its quotations byte for byte, and its other true facts. Change a
  tier only if the evidence is of another kind, and say why in `tier_why`. Add no claim the item does not call for.
- Greek only inside «» and only words that stand in RP or SBLGNT at a verse the sentence names, each quotation tagged
  `(rp:Acts.C.V)` or `(sbl:Acts.C.V)`. A quotation of a paired sign holds both signs.
- A Strong's number you write must stand in the word layer at a verse the sentence names.
- Keep it about as long as the old one, and plain. These are {{ROWS}} different rows: don't give many of them the same words.

## DELIVERABLE

`{{OUT}}\answers.jsonl`, UTF-8, LF. Build it with a script of yours that takes `old` from the pack; type only your new
text and reasons. Save after every ten or so answers.

## SELF-CHECK BEFORE YOU RETURN

1. `apply_fix_acts.py --sp {{SPF}} --rows {{SPF}}/Acts/fix_pass/trial/rows_after_sign_rewrite.jsonl --pack {{SPF}}/Acts/fix_pass/packs/pack_{{LANE}}.jsonl --answers <your file> --out <OUT>/work/rows_after_<n>.jsonl`
   (a new `--out` name on each run; it writes create-only): it must print APPLIED. It refuses an uncovered item, a lost verse,
   a changed tier, Greek not in the verse, a Strong's number not at the verse, and a change to anything else.
2. `run_validator_suite.py <a copy of rows_after in work>`: the suite must stay hard GREEN. `ngram7` tests repeated wording.
3. Read each new sentence once more against its verse.

Budget: about {{BUDGET}} tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator re-runs the tools and reads every answer.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"...","read_whole":["..."],"items":{{COUNT}},"answers":0,
 "ways":{"FIX":0,"LEAVE":0,"SPAN":0},"kind_found":{"ON_SIGNED_WORD":0,"EDITION_WORD_NOT_SIGNED":0,"OTHER":0},
 "tiers_changed":[{"n":0,"from":"","to":"","why":""}],
 "verification":[{"claim":"...","how":"...","result":"..."}],
 "unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

{{PINS}}

<!-- TASK FX1 -->
Your pack holds several kinds of item.

- **SPAN** (rows 027 and 028). Both blind readers, each on its own and neither shown 7:1 before dividing, drew a break at
  6:15/7:1 and none at 7:1/7:2. The coordinating session's ruling: make the change, so 027 is `Acts.6.8-Acts.6.15` and 028 is
  `Acts.7.1-Acts.7.8`. Leave it only if the writer's own reason holds against both readers' reasons (both are in the items);
  then answer LEAVE for both items with that reason, quoting the Greek of 7:1 and 7:2 from RP with its tags. If you make it,
  answer `{"ns": [both], "way": "SPAN", "spans": {"M8-Acts-027": "Acts.6.8-Acts.6.15", "M8-Acts-028": "Acts.7.1-Acts.7.8"}, "why": "..."}`,
  then make every field of both rows true of the new spans with further FIX answers that carry `"ns": []` and
  `"follows": <a SPAN n>`. For `confidence`, give the whole old and new value, and the reason in `why`.
- **POINT** (rows 119-121). The judge on 21:39/21:40 found four faults in these rows' wording; each item gives the fault and the
  correction. Make each one: a FIX of the exact words, or for the omission one added sentence in the field named. The cut at
  21:39/21:40 stands; don't argue it. Further changes these need in the same row carry `"ns": []` and `"follows": <its n>`.
- **FACT** (rows 112 and 113). 112: 20:36 names no shore; the shore is at 21:5. 113: the kiss of 20:37 is G2705, the verb
  «κατεφίλουν» (rp:Acts.20.37); G2805 is the weeping of the same verse. Check any count you keep in the layer.
- **SAVED**: do what each item's `note` says. For row 129's unit type, give the whole old and new value, or LEAVE.
- **SIGN_LEFT**: sign notes whose description is not on the signed words. By the coordinating session's ruling of 2026-12-21,
  the description goes and the verse's signed words come in, taken straight from SBLGNT with their signs, in «» after the
  verse, tagged `(sbl:Acts.C.V)`; `sblgnt_signed_words` gives them. A scene name may stay before the quotation only where it is
  right for that verse. Items with `field_texts` and no sentence: give `old` as an exact substring of one of them.
- **SIGN_NEAR**: the description fits only a word where RP and SBLGNT differ. Read each by eye and say which it is, in
  `kind_found` on its answer: `ON_SIGNED_WORD` (it names the word the sign is on: LEAVE), `EDITION_WORD_NOT_SIGNED` (it names a
  differing word the sign is not on: FIX as for SIGN_LEFT) or `OTHER` (say what, in `why`). This kind is easy to get wrong.
- **GNUM** and **MARK** items that share a sentence with the above: answer them as the FX2 and FX3 rules below say, in the
  same answer as the rest of that sentence.
  - GNUM: find the word the sentence means at the verse it names. Correct a wrong number, description, count or place list
    from the layer, or LEAVE with the reason the flag was a false alarm.
  - MARK: if the description of the verse is untrue in any part, the verse's own words replace it: its opening words in the
    text that carries the mark, in «» with the tag for RP or SBLGNT, or in quotation marks for WEB. Keep the mark and the verse.
<!-- /TASK FX1 -->
<!-- TASK FX2 -->
Every item is a Strong's number cited in a sentence, with `flag` (why the check flagged it), and `lemma` (the number's
headword, glosses and RP places in Acts). A script compared each with the word layer and could not decide these. For each:
find the word the sentence means, at the verse it names (`lexical_layer.py verse C:V`, `lexical_layer.py lemma G…`).

- If the number is wrong, write the right one; it must stand at that verse.
- If the description of the word, its count or its places are wrong, correct them from the layer, and say which edition a
  count holds for.
- If all is right, LEAVE, with the reason the flag was a false alarm (for example a synonym of the gloss, or a verse of another
  book that the check read as Acts).

Many flags are false alarms, and some are real errors. One real error found before this pass: a row gave G2805, the weeping
of 20:37, for the kiss of that verse, which is G2705.
<!-- /TASK FX2 -->
<!-- TASK FX3 -->
Every item is a paragraph mark or signal given with a description of its verse, such as "RP pilcrow at 20:36, with the
prayer on the shore". Each item gives `description`, `verse`, and that verse's `web`, `rp` and `sblgnt`.

- If the description is true of that verse in every part, LEAVE, saying in a few words what in the verse bears it out.
- If any part is untrue (20:36 has the prayer but names no shore), then by the coordinating session's ruling the verse's own
  words replace the description: the verse's opening words in the text that carries the mark, in «» with the tag
  `(rp:Acts.C.V)` or `(sbl:Acts.C.V)` for RP or SBLGNT, or in quotation marks for WEB. Keep the mark and the verse number,
  and keep the rest of the sentence.
- A description true of a neighbouring verse but not of this one is untrue here.
<!-- /TASK FX3 -->
