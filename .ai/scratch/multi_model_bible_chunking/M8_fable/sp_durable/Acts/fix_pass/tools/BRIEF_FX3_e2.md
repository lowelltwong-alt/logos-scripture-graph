# FIX BRIEF: lane FX3 of the one fix pass of Acts, 253 items in 129 rows (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are a fix writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `acts_fix_FX3_a1`, execution `acts_fix_FX3_a1#e2`. You run on claude-opus-5-5, a recorded grader_fallback (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2\work\`. Write your
deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2\answers.jsonl`. **Never run any existence check, listing, glob or recursive search against
it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no
glob, no recursive search, no looking around. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2`: the deliverable at the exact path above, everything else in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2\work\`.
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

Read the pack whole: `SP\Acts\fix_pass\packs\pack_FX3.jsonl`, 253 items. Each has `n`, `kind`, `row`, `field`
(a key of the row, or `key[i]` for an item of a list field) and `sentence` (the exact text the item is about; `null` where the
item is about a span, a value or several sentences). The rows are `SP\Acts\fix_pass\trial\rows_after_sign_rewrite.jsonl`.
For a verse, read it in the three texts; for a word, use the word layer (`lexical_layer.py verse C:V`, `lexical_layer.py lemma G…`).

Every item is a paragraph mark or signal given with a description of its verse, such as "RP pilcrow at 20:36, with the
prayer on the shore". Each item gives `description`, `verse`, and that verse's `web`, `rp` and `sblgnt`.

- If the description is true of that verse in every part, LEAVE, saying in a few words what in the verse bears it out.
- If any part is untrue (20:36 has the prayer but names no shore), then by the coordinating session's ruling the verse's own
  words replace the description: the verse's opening words in the text that carries the mark, in «» with the tag
  `(rp:Acts.C.V)` or `(sbl:Acts.C.V)` for RP or SBLGNT, or in quotation marks for WEB. Keep the mark and the verse number,
  and keep the rest of the sentence.
- A description true of a neighbouring verse but not of this one is untrue here.

## READING THE PACK (execution e2)

Execution e1 of this lane was refused: it read the pack through a view it built itself (grouped by verse, with repeats removed), and its reading measured on `pack_FX3.jsonl` itself was 22.49%. Save every view whole and read it whole. No filtering, cutting, piping or wrapper scripts over the given files. Read `SP\Acts\fix_pass\packs\pack_FX3.jsonl` itself with the Read tool, page after page from its first line to its last, before you answer any item. Build no view, digest or summary of it to read in its place. Your reading will be measured on that file from your own tool results, in pieces of 80 characters, and anything under 99% is refused.

Where a description is untrue and the new scene begins in the middle of its verse, the replacement is still the verse's opening words, as defined above. You may quote the words that mark the transition in your reason.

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
- Keep it about as long as the old one, and plain. These are 129 different rows: don't give many of them the same words.

## DELIVERABLE

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_FX3_e2\answers.jsonl`, UTF-8, LF. Build it with a script of yours that takes `old` from the pack; type only your new
text and reasons. Save after every ten or so answers.

## SELF-CHECK BEFORE YOU RETURN

1. `apply_fix_acts.py --sp C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable --rows C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/fix_pass/trial/rows_after_sign_rewrite.jsonl --pack C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/fix_pass/packs/pack_FX3.jsonl --answers <your file> --out <OUT>/work/rows_after_<n>.jsonl`
   (a new `--out` name on each run; it writes create-only): it must print APPLIED. It refuses an uncovered item, a lost verse,
   a changed tier, Greek not in the verse, a Strong's number not at the verse, and a change to anything else.
2. `run_validator_suite.py <a copy of rows_after in work>`: the suite must stay hard GREEN. `ngram7` tests repeated wording.
3. Read each new sentence once more against its verse.

Budget: about 70 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator re-runs the tools and reads every answer.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"acts_fix_FX3_a1","execution_id":"...","read_whole":["..."],"items":253,"answers":0,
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
| `SP\Acts\fix_pass\packs\pack_FX3.jsonl` | `4a8037a8844567e497db0c51e968318b3fdb4e12945e038e8d48f09b396e925b` |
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

- `SP\Acts\fix_pass\packs\pack_FX3.jsonl`: READ whole, FIRST; the items and their evidence.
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

