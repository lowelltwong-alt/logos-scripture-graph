# FIX BRIEF: lane FX1 of the one fix pass of Acts, 123 items in 71 rows (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are a fix writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `acts_fix_FX1_a1`, execution `acts_fix_FX1_a1#e1`. You run on claude-opus-5-5, a recorded grader_fallback (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1\work\`. Write your
deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1\answers.jsonl`. **Never run any existence check, listing, glob or recursive search against
it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no
glob, no recursive search, no looking around. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1`: the deliverable at the exact path above, everything else in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1\work\`.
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

Read the pack whole: `SP\Acts\fix_pass\packs\pack_FX1.jsonl`, 123 items. Each has `n`, `kind`, `row`, `field`
(a key of the row, or `key[i]` for an item of a list field) and `sentence` (the exact text the item is about; `null` where the
item is about a span, a value or several sentences). The rows are `SP\Acts\fix_pass\trial\rows_after_sign_rewrite.jsonl`.
For a verse, read it in the three texts; for a word, use the word layer (`lexical_layer.py verse C:V`, `lexical_layer.py lemma G…`).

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
- Keep it about as long as the old one, and plain. These are 71 different rows: don't give many of them the same words.

## DELIVERABLE

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX1\answers.jsonl`, UTF-8, LF. Build it with a script of yours that takes `old` from the pack; type only your new
text and reasons. Save after every ten or so answers.

## SELF-CHECK BEFORE YOU RETURN

1. `apply_fix_acts.py --sp C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable --rows C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/fix_pass/trial/rows_after_sign_rewrite.jsonl --pack C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/fix_pass/packs/pack_FX1.jsonl --answers <your file> --out <OUT>/work/rows_after_<n>.jsonl`
   (a new `--out` name on each run; it writes create-only): it must print APPLIED. It refuses an uncovered item, a lost verse,
   a changed tier, Greek not in the verse, a Strong's number not at the verse, and a change to anything else.
2. `run_validator_suite.py <a copy of rows_after in work>`: the suite must stay hard GREEN. `ngram7` tests repeated wording.
3. Read each new sentence once more against its verse.

Budget: about 70 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator re-runs the tools and reads every answer.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"acts_fix_FX1_a1","execution_id":"...","read_whole":["..."],"items":123,"answers":0,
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

| File | sha256 |
|---|---|
| `SP\Acts\fix_pass\packs\pack_FX1.jsonl` | `f981d3a5d7890915bb7c93d886396641924c3290b7c7f059080b329bdb87b092` |
| `SP\Acts\fix_pass\trial\rows_after_sign_rewrite.jsonl` | `8039d3ac5d871f899b1134e0adf9ae1d03ddb1153eceaa905718e45c4ab9079a` |
| `SP\Acts\Acts_rp.txt` | `ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82` |
| `SP\Acts\Acts_sbl.txt` | `8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528` |
| `SP\Acts\Acts_web_clean.txt` | `d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d` |
| `SP\Acts\fix_pass\tools\apply_fix_acts.py` | `4ce6397a2d99285eb1859783bd6db0f5401cfbce7ab78ff3cb8da56a2a75bd58` |
| `SP\Acts\tools\acts_lib.py` | `d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\Acts\tools\run_validator_suite.py` | `c1d7f93e0aaf77f9e7e6ed0eea384bd5949192858ae185986ca5a86679b3c1aa` |
| `SP\Acts\tools\check_web_quotes.py` | `7809cdfa3268c2a44803fb3519cc1c1162a1f36198eaf9db3a4de6cbaf575a4b` |
| `SP\Acts\tools\check_refs_mirror.py` | `61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40` |
| `SP\Acts\tools\check_marks.py` | `d70fa7f9640c8bcc306fdf00a5b48962fb46250e8e1b4dca84a13dc0627a0f47` |
| `SP\Acts\tools\check_universals.py` | `feb04ff88766b6168f295d8ecd1ac19b7001ffd2527e5a63c03f89a7965f414d` |
| `SP\Acts\tools\check_register.py` | `1a4cd784544b8062a6cf49c143de984326cb56bd09d9d65bc7c287a6329c6001` |
| `SP\Acts\tools\check_role_tokens.py` | `e5699aadee8d21741b1012232e070ad85f8184c8dabf8fdb05eee4ad82cf36ef` |
| `SP\Acts\tools\check_placeholders.py` | `eee7997f8218bae7bbbda2a001718e0e7ad2c5775d96588e9dd22bfbcb5ec867` |
| `SP\Acts\tools\cap_sweep.py` | `b765dcc93a70a164e7345ab60245c60cc89308f7701386bd2672bd2db8fbdb94` |
| `SP\Acts\tools\citation_sweep.py` | `da5855650f4bf48aa746327cb3116ea95673258665c09c1bdb96150924c6eb19` |
| `SP\Acts\tools\ngram7.py` | `11caa4b21f3298f9428580112bc636fa3a7c150b9588e27167ebff39ba311e3b` |
| `SP\Acts\lexical\lexical_layer.py` | `7b03327665ad2c062fbc43ea9a1b19e0c9a55e6ee00d95385001d89a9bc5a2dd` |
| `SP\Acts\lexical\MANIFEST.v1.json` | `d7fda1299a14ed57cf3b8ce0ac6730bcefd62367cd25114a8cba08cc64a26c26` |
| `SP\Acts\lexical\acts_words.v1.jsonl` | `40be90a84cf8ff070e51dd849dd5789f860c5f968ffe87bef5a8efa9f4cf1e43` |
| `SP\Acts\lexical\acts_lemmas.v1.jsonl` | `1470fd5145bcdc1636a74e6a40387e82d3b98d23f6798be10d60823cd5b4ff64` |
| `SP\Acts\writer_lanes\run_py.sh` | `83181ea144f902a1f11794602be77b8e9a8df217f8bbc968c8f72565b839a598` |
| `SP\Acts\p0_scripts\check_signs_and_forms_acts.py` | `5304a56fd203c5cc4c99f2bd6d86e9f2cdf93841b0c359354ac60c230caab5eb` |
| `SP\Acts\p0_scripts\check_place_claims_acts.py` | `49013b873a72641aae037be00ad9e5b77923c7985c983a62dcec42c62b1ecabe` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `effb9fef887221d3537b273151e62a9f21ce73861658a25c3d980c8b3be14419` |

How each pinned file is used:

- `SP\Acts\fix_pass\packs\pack_FX1.jsonl`: READ whole, FIRST; the items and their evidence.
- `SP\Acts\fix_pass\trial\rows_after_sign_rewrite.jsonl`: READ by script, only the rows the pack names; the rows after the scripted sign rewrite.
- `SP\Acts\Acts_rp.txt`: READ by verse; RP.
- `SP\Acts\Acts_sbl.txt`: READ by verse; SBLGNT, with its signs in the bytes.
- `SP\Acts\Acts_web_clean.txt`: READ by verse; WEB.
- `SP\Acts\fix_pass\tools\apply_fix_acts.py`: RUN in place; it writes only the --out file; the applier.
- `SP\Acts\tools\acts_lib.py`: IMPORTED by the tools; the Acts witness loader.
- `SP\..\greek_substrate\tools\greek_lib.py`: IMPORTED by acts_lib; never run; Greek helpers.
- `SP\Acts\tools\run_validator_suite.py`: RUN on a private copy (writes <copy>.validator_report.json); the suite.
- `SP\Acts\tools\check_web_quotes.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_refs_mirror.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_marks.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_universals.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_register.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_role_tokens.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\check_placeholders.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\cap_sweep.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\citation_sweep.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\tools\ngram7.py`: run only by run_validator_suite.py; suite member.
- `SP\Acts\lexical\lexical_layer.py`: RUN in place, its `verse` and `lemma` commands only; the original-language layer (OW-45).
- `SP\Acts\lexical\MANIFEST.v1.json`: READ only through the layer; the layer's digests.
- `SP\Acts\lexical\acts_words.v1.jsonl`: READ only through the layer and the applier; the layer's words.
- `SP\Acts\lexical\acts_lemmas.v1.jsonl`: READ only through the layer; the layer's lemmas.
- `SP\Acts\writer_lanes\run_py.sh`: RUN; the one way to run a script file; it refuses everything else.
- `SP\Acts\p0_scripts\check_signs_and_forms_acts.py`: RUN in place; tests what you say about SBLGNT signs and counts; writes nothing.
- `SP\Acts\p0_scripts\check_place_claims_acts.py`: READ; imported by the tool above.
- `SP\campaign\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.

