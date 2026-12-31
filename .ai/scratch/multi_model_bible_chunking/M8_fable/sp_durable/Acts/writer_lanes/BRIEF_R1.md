# REPAIR BRIEF: reword 42 listed sentences in the joined rows of Acts (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are the repair writer of the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `acts_writer_R1_a1`, execution `acts_writer_R1_a1#e1`. You run on claude-opus-5-5, a recorded grader_fallback (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1\work\`. Write your
deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1\repairs.jsonl`. **Never run any existence check, listing, glob or recursive search against
it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no
glob, no recursive search, no looking around. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1`: the deliverable at the exact path above, everything else in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1\work\`.
- Never run git, never write a receipt, never touch any registry. Start no agent of your own.
- **Running Python:** run every script in this one way, with forward slashes in the paths:
  `bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh FILE.py [arguments]`.
  **Never type `python` in a command yourself.** An inline program is `python -c`, `python -` with a heredoc, or a pipe into
  python. If you type one and it held no program or never ran, name it under `slips` and go on. If it ran any code, that is
  a hard stop: stop and report it. End each command at its last useful step; put no filler behind it.
- Don't state what a church, tradition or school teaches. A boundary rests on the text itself.

## WHAT IS WRONG

The twelve parts of Acts are written and joined. Two checks then found 77 faulty statements in 42 sentences:

1. **SBLGNT signs.** A row says that a critical sign stands "on" a word where the sign stands on another word, or it names
   some of a verse's signs without saying that there are more. A single sign belongs to the one word after it; paired signs
   belong to the words between them. At 4:34 the sign is on the verb "was", so "4:34 on need" is false.
2. **Places and counts.** A row names some places of a word as if they were all, or counts one form of a phrase as if it
   were every form, or rests on an assumption that can be tested.

The writers were not careless: their brief told them to tie each sign verse to its passage with a word found only there.

## WHAT TO DO

Read the pack whole: `SP\Acts\writer\repair_pack.v2.jsonl`, 42 entries. Each has `n`, `row`, `span`, `field`, `index`,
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
- Keep it about as long as the old one, and plain. Write in the words of that passage: these are 40 different rows,
  and the same seven words in ten rows of the book is a failure. Don't open many sentences the same way.
- Drop a sentence only if nothing true is left of it: `"new": ""` with `drop_why`.

No boundary, span or confidence is yours to change. If you think one rests on a faulty sentence, say so in `unresolved`.

## DELIVERABLE

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_R1\repairs.jsonl`: one JSON object on each line, 42 lines, UTF-8, LF, in the order of `n`:
`{"n": 1, "row": "...", "field": "...", "old": "<the pack's sentence, byte for byte>", "new": "...", "why": "<one short sentence>"}`,
with `tier_why` or `drop_why` where needed. Build it by a script of yours that takes `old` from the pack; type only the new
sentences. Save after every ten or so.

## SELF-CHECK BEFORE YOU RETURN

1. `apply_repairs_acts.py --sp C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable --rows C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer/draft_rows_combined.jsonl --pack C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer/repair_pack.v2.jsonl --repairs <your file> --out <OUT>/work/rows_after.jsonl`:
   it must print APPLIED. It refuses a lost verse, a changed tier, typed Greek and a change to anything else.
2. `check_signs_and_forms_acts.py C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable <OUT>/work/rows_after.jsonl`: read every line it prints for your rows. ON: the
   sign is not on that word. SOME: the verse has more signs than you name. The tool compares English glosses, so some hits
   are false alarms; look at the verse, correct what is wrong, and list each hit you leave with the reason.
3. `check_place_claims_acts.py --words C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/lexical/acts_words.v1.jsonl <OUT>/work/rows_after.jsonl`: read the lines
   for the entries that name a Strong's number.
4. `run_validator_suite.py <a copy in work>`: the suite must stay hard GREEN. `ngram7` tests the repeated wording.

Budget: about 45 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record. The
orchestrator re-runs all four tools and reads every new sentence against its old one.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"acts_writer_R1_a1","execution_id":"...","read_whole":["..."],"entries":42,"dropped":[],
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

| File | sha256 |
|---|---|
| `SP\Acts\writer\repair_pack.v2.jsonl` | `a0bfd1154decb72c5b877b8b8ca87718b1e370f4190ab1afafa1e40f07a79ff4` |
| `SP\Acts\writer\draft_rows_combined.jsonl` | `3690ba8652480187fb4cb3a5161908ee1361001c138947907eb15fb05a5a44aa` |
| `SP\Acts\Acts_rp.txt` | `ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82` |
| `SP\Acts\Acts_sbl.txt` | `8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528` |
| `SP\Acts\Acts_web_clean.txt` | `d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d` |
| `SP\Acts\p0_scripts\apply_repairs_acts.py` | `6588ad9f1ffe4b88d4d759edc36630ee10186bc27b33c7aab5a1622b0af1bb3b` |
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
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `549c56fb64207a5574c98aa422db8888b8765169a898cd65a9aa8135b3d1aa58` |

How each pinned file is used:

- `SP\Acts\writer\repair_pack.v2.jsonl`: READ whole, FIRST; the sentences, their faults and the evidence.
- `SP\Acts\writer\draft_rows_combined.jsonl`: READ by script, only the rows the pack names; the joined rows.
- `SP\Acts\Acts_rp.txt`: READ by verse; RP.
- `SP\Acts\Acts_sbl.txt`: READ by verse; SBLGNT, with its signs in the bytes.
- `SP\Acts\Acts_web_clean.txt`: READ by verse; WEB.
- `SP\Acts\p0_scripts\apply_repairs_acts.py`: RUN in place; it writes only the --out file; the applier.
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
- `SP\Acts\lexical\acts_words.v1.jsonl`: READ only through the layer and the checkers; the layer's words.
- `SP\Acts\lexical\acts_lemmas.v1.jsonl`: READ only through the layer and the checkers; the layer's lemmas.
- `SP\Acts\writer_lanes\run_py.sh`: RUN; the one way to run a script file; it refuses everything else.
- `SP\Acts\p0_scripts\check_signs_and_forms_acts.py`: RUN in place; tests what you say about SBLGNT signs and counts; writes nothing.
- `SP\Acts\p0_scripts\check_place_claims_acts.py`: READ; imported by the tool above.
- `SP\campaign\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.
