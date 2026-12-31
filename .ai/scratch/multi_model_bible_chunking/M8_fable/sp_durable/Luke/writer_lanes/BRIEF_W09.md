# WRITER BRIEF: candidate chunk rows for Luke, part W09 (M8_fable)

You are one of the 11 part-writers in the M8_fable Luke cycle. The work is candidate-only, NON-AUTHORIZING
research that will be reviewed adversarially. This brief is binding. Attempt `luke_writer_W09_a1`, execution `luke_writer_W09_a1#e1`.
You run on claude-opus-5-5 (OW-25).

LANE-MODEL: claude-opus-5-5

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09` already exists. Write your deliverable directly to
`C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\W09_rows.jsonl`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. State in your final message that you ran no listing and no
glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own,
even if your context names one. If your context is compacted, read this whole brief again first, then rebuild from your
OUT working files only.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\work\`. Nothing anywhere else. Keep every script that a row's evidence rests on:
  it is filed in the project with your rows, so that a later reader can run it.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN LANES:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`, every other book's directory under SP, the SBLGNT apparatus and the Swete reference directories under
  `greek_substrate\`, and every other writer's OUT. Never read another model's output; never seek convergence.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the
  environment and run `python -B`. The environment variable is required because the validator suite and the part
  validator start child processes; without it a child process could write bytecode into `SP\Luke\tools\`, which is a
  write under SP.
- **The tools you may RUN** are exactly the five named here. Four run only on a PRIVATE COPY of your rows under
  `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\work\`:
  `SP\Luke\tools\check_tiling.py`, `SP\Luke\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\Luke\writer_lanes\_validate_writer_part_luke.py` (it writes nothing; it runs `check_tiling.py` itself), and
  `SP\Luke\writer_lanes\check_landed_wording.py` (it only prints; it runs `ngram7.py` itself). The
  fifth runs in place, because it only prints: `SP\Luke\lexical\lexical_layer.py`, its `verse` and `lemma`
  commands and no other (see THE ORIGINAL-LANGUAGE LAYER). You may
  import `SP\Luke\tools\luke_lib.py` from your own scripts; it binds `greek_lib.py` by its exact path, which you never
  run directly. Every other pinned tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write`
  and other tools under `SP\Luke\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Luke\tools\TOOLKIT.md` | `5cb11166365cc1c9ce6a8d1173a7e06b71814a1ad6ed258af7e594e1091c226f` |
| `SP\Luke\book_strategy_Luke.md` | `e7f90d0c3d1445fa2ddec530b15cf38baec8f3f012b40f1a710d6af7dc9205e9` |
| `SP\Luke\strategy_plan_Luke.json` | `d3848a3d606087e93eb60254612ab605e1a5d014d47c17f11e6a54a123004fab` |
| `SP\Luke\Luke_rp.txt` | `a3c100e6fd5b5943dec6747e034e5a4be1897294909c3b5f979d235d90b79e11` |
| `SP\Luke\Luke_sbl.txt` | `0ed7034cb5ad446b4c96c22f3207300b9a72b2a2112212109a292f0f6f26511c` |
| `SP\Luke\Luke_web_clean.txt` | `e1360db7d07b703ec9882c42b5ccbb267a351dbafac490fc288f338df1b11791` |
| `SP\Luke\verse_inventory.json` | `0b253251c48caa48dc1787e44ef0449ba6d99f69f674c91d63ed187ea51cef00` |
| `SP\Luke\web_greek_verse_check.json` | `96036fdbbc76e9e8469706b010b4c7afff4e57533c94309659ba043c9d370e50` |
| `SP\Luke\web_greek_offset_map.json` | `029e68d43073314dee4cfaf820f6b2b83fc508f2dc8a1dbc3424b062437c10e5` |
| `SP\Luke\pmarks_Luke.json` | `5f08897e8f956d7255f063fb88e39323cd626ca1f4dc630a72f5ace62861f70c` |
| `SP\Luke\luke_device_inventory.json` | `cdd12ede7e65047a69a6ce1cf51969748eb4131548b9709e8238cb641fdaf1c6` |
| `SP\Luke\lexical\lexical_layer.py` | `fcc6ca35972321bdb76b0bc90a7821826cb058e72ff3c9e694355aa23e4d0407` |
| `SP\Luke\lexical\MANIFEST.v1.json` | `ec90792712328440eeb582caa1d0f4d7264f5be6ab91d54069799f22c9b0aee4` |
| `SP\Luke\lexical\luke_words.v1.jsonl` | `ab57b19195ad30925f40d80a3ae50fbd331bdfa5353fbdb8fd951d50a83036f5` |
| `SP\Luke\lexical\luke_lemmas.v1.jsonl` | `945d84c5aa8d0110537add49d00fcf93a54fac646245d651b09860ebd9e02d58` |
| `SP\Luke\tools\luke_lib.py` | `900f63ddf0482886d948de2cb4ce5e9e29258c4ef8198a2d854d9c6e7a2a0fc7` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\Luke\tools\check_tiling.py` | `06901461e52b9a3d689b98fbfbfb41f2114791fbd75b1cd3e7535938cb4d257f` |
| `SP\Luke\tools\run_validator_suite.py` | `34d4382f00dbb606e1ff022d1108c970246d45dd194aa277d1e720c0dd3c2763` |
| `SP\Luke\tools\citation_sweep.py` | `129c051ce2d93920640a1113e4cd1eef467621b3322958a926fa473ac5ef3abd` |
| `SP\Luke\tools\normalize_greek_in_json.py` | `51de1b8600f674cb9cb659bd3908021bc0ce19eadfe43ad69eb4c585a5492969` |
| `SP\Luke\tools\check_web_quotes.py` | `77578e8cb591c3ed8c14b20015e34808520f54e099cf2625b393bad5265d4d23` |
| `SP\Luke\tools\check_refs_mirror.py` | `76fd2b9e04b04cde71afee2921bb76fdc43e54f5055d1a3d48b14dccfd887634` |
| `SP\Luke\tools\check_marks.py` | `e7b9ea4c578f348ece142d1ab40069230b7295e476d32af50ba3c76244f5d36b` |
| `SP\Luke\tools\check_universals.py` | `611b1e65fa7daa7ffa76d559ea7f06ef257bc1e1ff6de06e3b39ac1d93f8a1ff` |
| `SP\Luke\tools\ngram7.py` | `36fc358d04c0f87979045dd1d59a1750442aec2e091fd298ec9d0ae98c0cbefc` |
| `SP\Luke\tools\cap_sweep.py` | `d3a953bd20360e8d1b6f5a1b9569cbfac3b431dd7ffb7f4aa5b5cd7cf947e7de` |
| `SP\Luke\tools\check_register.py` | `ac4d981428426ae792738cb1d7942a09c05539559c30c778db19500b6012ccfd` |
| `SP\Luke\tools\check_role_tokens.py` | `cb7628a545ab6f5aa7762e3852906031f33b33f535bf0dcd79551fa2d41d3607` |
| `SP\Luke\tools\check_placeholders.py` | `a47cab632f95f6b086b5530a5cf32c4896feba421b6898a04cdce7caef5edb28` |
| `SP\Luke\writer_lanes\_validate_writer_part_luke.py` | `b7eda50fa53ab79d7ca41df855830196a5046af29988a4f5218a14aebab5e1eb` |
| `SP\Luke\writer_lanes\check_landed_wording.py` | `94ce478722085af8bf80612e8c699aef7e7647b69d6ed583d218bac41b706a87` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |

How you may use each input:

- `SP\Luke\tools\TOOLKIT.md`: READ whole, first. The book facts, the hazards and the tools' contracts.
- `SP\Luke\book_strategy_Luke.md`: READ whole. The BINDING book strategy.
- `SP\Luke\strategy_plan_Luke.json`: READ. The strategy's machine plan: parents, parts, scrutiny targets, device review items, zone dispositions, the device-onset (cal_no_onset) list.
- `SP\Luke\Luke_rp.txt`: READ; splice every Greek string from it. The primary witness: Robinson-Pierpont Byzantine Textform (Unlicense), one verse per line; it prints 23:17.
- `SP\Luke\Luke_sbl.txt`: READ; splice a disclosed SBLGNT reading from it, signs kept. The secondary witness: SBLGNT (CC BY 4.0) with its critical signs, one verse per line; it has no 23:17.
- `SP\Luke\Luke_web_clean.txt`: READ. The WEB text, cleaned; its marker at 17:36 carries only a footnote and is not a verse.
- `SP\Luke\verse_inventory.json`: READ. The verse counts per chapter, WEB face.
- `SP\Luke\web_greek_verse_check.json`: READ. The WEB/RP/SBLGNT verse-count check per chapter.
- `SP\Luke\web_greek_offset_map.json`: READ. The WEB/Greek crosswalk (offset zero, not identity; zones 17:36 an empty WEB marker and 23:17 absent in SBLGNT).
- `SP\Luke\pmarks_Luke.json`: READ. The RP pilcrows, the WEB paragraph marks, the SBLGNT variant sites, the RP/SBLGNT difference list and the WEB footnote verses.
- `SP\Luke\luke_device_inventory.json`: READ. The EXTRACTED devices: families, formulae, signs, totals, attribution.
- `SP\Luke\lexical\lexical_layer.py`: RUN in place, its `verse` and `lemma` commands only (both only print); never `build` or `--selftest`. The original-language layer (OW-45): parsing, lemmas, glosses and every occurrence.
- `SP\Luke\lexical\MANIFEST.v1.json`: READ only through the layer's two commands. The digests the layer checks its products against.
- `SP\Luke\lexical\luke_words.v1.jsonl`: READ only through the layer's two commands. The layer's words, per witness.
- `SP\Luke\lexical\luke_lemmas.v1.jsonl`: READ only through the layer's two commands. The layer's lemmas and occurrences.
- `SP\Luke\tools\luke_lib.py`: READ; you may import it (python -B with PYTHONDONTWRITEBYTECODE=1); never run its selftest. The Luke library: verse order, witnesses, marks, the Greek-run pattern, norm_english.
- `SP\..\greek_substrate\tools\greek_lib.py`: READ ONLY - NEVER RUN; luke_lib imports it at load time. The Greek substrate library: nfc, skeleton, strip_accents, the Greek-run pattern.
- `SP\Luke\tools\check_tiling.py`: RUN on a private copy in OUT\work only. The tiling check.
- `SP\Luke\tools\run_validator_suite.py`: RUN on a private copy in OUT\work only (it writes its report beside it). The validator suite.
- `SP\Luke\tools\citation_sweep.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\normalize_greek_in_json.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_web_quotes.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_refs_mirror.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_marks.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_universals.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\ngram7.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\cap_sweep.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_register.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_role_tokens.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\tools\check_placeholders.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\Luke\writer_lanes\_validate_writer_part_luke.py`: RUN on a private copy in OUT\work only (it writes nothing); read its docstring. The writer-part validator: schema, unit types, tiling, seams, the §10 conventions K1-K11, spliced Greek and attribution.
- `SP\Luke\writer_lanes\check_landed_wording.py`: RUN on a private copy in OUT\work only (it only prints). The repeated-wording check: reused reason sentences, and seven-word runs shared by rows.
- `SP\campaign\grader_models.v1.json`: READ. The grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 (the grant) and lines 2766-2815 (entry E-65) only. The M8 ledger: OW-48, the owner's grant for this book.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: READ lines 746-832 only (section 18). The cross-generation method record: section 18, provenance tiers, which strategy §8 items 2 and 8 name.

**Read first:** `SP\Luke\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts) and
`SP\Luke\book_strategy_Luke.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract. Read the part validator's docstring too: it states, for each §10 convention, the predicate it tests.

## YOUR PART

- **Part W09**: WEB 18:31-21:4, 112 verses. Your deliverable file name is `W09_rows.jsonl`.
- **Parents** (id, span on the WEB face, title; `parent_collection` is the id then the title in parentheses):
  - P49: 18:31-18:34, 4 verses. Title: Third passion prediction
  - P50: 18:35-18:43, 9 verses. Title: Blind man near Jericho
  - P51: 19:1-19:27, 27 verses. Title: Zacchaeus; the pounds
  - P52: 19:28-19:48, 21 verses. Title: Approach, entry, temple
  - P53: 20:1-20:19, 19 verses. Title: Authority; tenants
  - P54: 20:20-20:26, 7 verses. Title: Tribute
  - P55: 20:27-20:47, 21 verses. Title: Resurrection question; David's son; scribes
  - P56: 21:1-21:4, 4 verses. Title: The widow's offering
- **Internal parent seams** (a row never straddles one): 18:34/18:35; 18:43/19:1; 19:27/19:28; 19:48/20:1; 20:19/20:20; 20:26/20:27; 20:47/21:1.
- **Read-only context** (read it to weigh your outer edges; never tile it): 18:30 and 21:5.
- From strategy §9, verbatim:

| id | span | verses | parents | internal parent seams (count) |
|---|---|---|---|---|
| W09 | 18:31-21:4 | 112 | P49-P56 | 7 |

- W09: internal parent seam 18:34/18:35; internal parent seam 18:43/19:1; internal parent seam 19:27/19:28; internal parent seam 19:48/20:1; internal parent seam 20:19/20:20; internal parent seam 20:26/20:27; internal parent seam 20:47/21:1

## CRITICAL BOOK FACTS (all from Luke's own files; the counts below were measured by the builder from them)

1. **Numbering is offset zero, not identity.** WEB prints 1150 verses, RP 1150 and SBLGNT 1149, each at
   the same ref. The offset map has two zones: 17:36 (an empty WEB marker) and 23:17 (absent in SBLGNT). There is no
   dual span and no `oshb:` or `mt:` token is ever written. Spans are WEB `Luke.C.V-Luke.C.V`; inline tokens are
   `web:`, `rp:` or `sbl:` followed by a real verse, for example `rp:Luke.1.5`. **Never write an `sbl:` token on
   23:17, nor an `sbl:` range that spans it.**
2. **17:36 is not a verse.** The WEB extract carries a verse marker at 17:36 holding only a footnote; chapter 17 runs
   to 17:37. **No span, token or citation may name 17:36** (§10 K7). A span or a prose range may run across it: a
   row ending at 17:37 is written to 17:37.
3. **The 23:17 zone.** RP prints 23:17 and SBLGNT prints no such verse. The row holding 23:17 quotes RP there (a short
   script-sliced run with its siglum and the Greek attribution line) and says that SBLGNT prints no such verse
   (§3 zone dispositions, §10 K7).
4. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `Luke_rp.txt`. SBLGNT (`Luke_sbl.txt`) is quoted to disclose a differing reading on which a row's argument
   rests. WEB (`Luke_web_clean.txt`) is the English face. RP and SBLGNT differ, after the skeleton, in 733
   verses (`pmarks_Luke.json` `rp_sbl_differences`).
5. **The SBLGNT signs and brackets.** SBLGNT keeps its inline critical signs (code points U+2E00 to U+2E05) in its
   bytes, at 723 verses (`pmarks_Luke.json` `sbl_variant_sites`), and prints square brackets at
   22:19, 22:20, 24:40, 24:51, 24:52. A sign marks a variant site only: it never drives a seam, and a sign site is not a difference. A
   quotation that crosses one keeps the sign or names both readings. List every sign verse of your span in the row as
   a bare location (C:V).
6. **Marks inform, never decide.** The RP pilcrows (144 at a verse start, plus 5 mid-verse) and the WEB
   paragraph marks (394 at a verse start, plus 34 mid-verse) are recorded in `pmarks_Luke.json`. None of
   them alone opens a row (strategy §2, §4, §8). §10 K11 asks every row to name the marks of both layers at its seams
   and inside its span; cite a mark by its kind, never as "a mark", and tier every mark claim.
7. **Fabrication classes.** The staged witnesses carry 0 Hebrew characters; any Hebrew in a row is a fabrication.
   Neither the SBLGNT apparatus nor any version or reception source is staged: which manuscripts stand behind a sign
   is UNAVAILABLE. Cross-book and cross-tradition material (parallels in other Gospels, the sequel volume, other
   editions, reception) is prose metadata only: tiered ASSUMED or UNAVAILABLE, never a `boundary_evidence_refs` entry,
   never a reason for a seam (strategy §4, §8, §10 K8).
8. **No other book's figures.** Nothing measured in another book passes as Luke's (E-65); do not name another closed
   book of this campaign or its counts at all.
9. **Never quote Greek from TOOLKIT.md or the strategy**, which carry slices for their own use. Row bytes come from
   `Luke_rp.txt` or `Luke_sbl.txt`, always.

## THE LUKE STRATEGY, VERBATIM (sliced from the pinned strategy by the builder; §8 item 8)

## §2 Device matrix

Counts and verse lists are EXTRACTED from `luke_device_inventory.json` (`citation_sweep_constants`, RP verse lists). The role labels are the inventory's own, carried to Fable unchanged. The "parent onsets" column is MEASURED by `gen_strategy.py` against §5.

| family | role | RP count | RP verses | parent onsets among them | use |
|---|---|---|---|---|---|
| NARRATIVE_TRANSITION | onset_candidate | 46 | 1:8 1:23 1:41 1:59 1:65 2:1 2:6 2:15 2:46 3:21 4:36 5:1 5:12 5:17 5:27 6:1 6:6 6:12 7:11 8:1 8:22 8:40 9:18 9:28 9:29 9:33 9:37 9:51 9:57 10:1 10:38 11:1 11:27 14:1 16:22 17:11 17:14 18:35 19:15 19:29 20:1 22:24 24:4 24:15 24:30 24:51 | 2:1, 3:21, 5:1, 5:12, 5:17, 5:27, 6:1, 6:12, 7:11, 8:1, 8:22, 8:40, 9:18, 9:28, 9:37, 9:51, 10:1, 10:38, 11:1, 14:1, 17:11, 18:35, 20:1 | tier-1 with S1-S3 at a verse head; alone opens nothing (rule 1) |
| PARABLE_INTRODUCTION | onset_candidate | 11 (+1 SBLGNT-only: 20:19) | 4:23 5:36 6:39 12:16 13:6 14:7 15:3 18:1 19:11 20:9 21:29 | - | row onset at most, never a parent (rule 5) |
| JOURNEY | onset_candidate | 7 | 2:42 9:51 9:53 13:22 17:11 18:31 19:28 | 9:51, 13:22, 17:11, 18:31, 19:28 | with S1 and closure in narration; 18:31 is in speech (rule 3) |
| CITATION | onset_candidate | 9 | 2:23 3:4 4:4 4:8 4:10 7:27 19:46 20:42 24:46 | - | quotation extent (§6); opens nothing |
| KAI_IDOU | device_constant | 27 | 1:20 1:31 1:36 2:9 2:25 5:12 5:18 7:12 7:37 8:41 9:30 9:38 9:39 10:25 11:31 11:32 11:41 13:11 13:30 14:2 19:2 23:14 23:15 23:50 24:4 24:13 24:49 | 5:12, 10:25, 23:50, 24:13 | never alone; coincides with a new party's arrival (rule 2) |
| AMEN_LEGO | device_constant | 6 | 4:24 12:37 18:17 18:29 21:32 23:43 | - | texture; often a closing saying |
| LEGO_DE_HYMIN | device_constant | 5 | 9:27 12:4 12:8 12:27 13:35 | - | texture |
| GROWTH_NOTICE | device_constant | 3 | 1:80 2:40 2:52 | - | closes the unit it ends (rule 4) |
| GLORIFYING_GOD | device_constant | 8 | 2:20 5:25 5:26 7:16 13:13 17:15 18:43 23:47 | - | closure signal (narrated reaction) |
| FEAR_NOT | device_constant | 7 | 1:13 1:30 2:10 5:10 8:50 12:7 12:32 | - | texture (inside announcements and miracles) |
| MAKARIOI | device_constant | 7 | 6:20 6:21 6:22 10:23 11:28 12:37 12:38 | - | texture; 6:20, 6:21 follow mid-verse pilcrows |
| OUAI_HYMIN | device_constant | 7 | 6:24 6:25 11:42 11:43 11:44 11:47 11:52 | - | texture; 6:25 follows a mid-verse pilcrow |

**Tier-1 seam skeleton (INFERRED).** A parent opens only where the narrator, at a verse head, does one of three things:
- **S1:** changes the place or the time;
- **S2:** narrates a new party's arrival or action (approaches, stands up, brings, sends, is seen);
- **S3:** frames an extended discourse with a party's question or remark that the discourse answers (17:20; 21:5).

The near side must also be closed, by one of these:
- a narrated close (a departure, a reaction, the end of an action);
- a summary or GROWTH_NOTICE;
- a closing saying that ends a speech.

A NARRATIVE_TRANSITION or JOURNEY hit strengthens an S1 onset. It never opens a parent alone.

**Device-onset decision (the plan's `cal_no_onset`; a WORKING RULE, INFERRED, for Fable, OW-28).**
1. A NARRATIVE_TRANSITION hit at a verse head opens a parent only together with S1, S2 or S3 at that verse. Elsewhere it opens nothing on its own and may open a row only beside an independent signal. The hits that open no parent are 1:8, 1:23, 1:41, 1:59, 1:65, 2:6, 2:15, 2:46, 4:36, 6:6, 9:29, 9:33, 9:57, 11:27, 16:22, 17:14, 19:15, 19:29, 22:24, 24:4, 24:15, 24:30, 24:51 (MEASURED against §5).
2. καὶ ἰδού never opens a unit on its own. It coincides with a parent onset only where a new party arrives (5:12, 10:25, 23:50, 24:13; MEASURED against §5); the new party decides, not the particle.
3. A JOURNEY notice in narration may open a row, or a parent with S1 and closure. A JOURNEY hit inside speech (18:31) opens nothing.
4. A GROWTH_NOTICE closes the unit it ends (1:80, 2:40, 2:52) and opens nothing.
5. A PARABLE_INTRODUCTION opens at most a row, never a parent (§6).
6. A mid-verse RP pilcrow opens nothing: units are verse-granular (spans are `C:V-C:V`). The verse goes whole to one row, and the pilcrow is disclosed in that row.

The device verses that open no parent under this rule are listed (WEB face) in the plan's `cal_no_onset.verses_web`: 66 verses (MEASURED).

**Witness disagreement at parent onsets (MEASURED, `s05_detail.py`).** At 8:40 and 10:38, RP's transition formula is not in SBLGNT. RP 8:40 opens Ἐγένετο δὲ ἐν τῷ ὑποστρέψαι and SBLGNT ⸂Ἐν δὲ⸃ τῷ ⸀ὑποστρέφειν. RP 10:38 opens Ἐγένετο δὲ ἐν τῷ πορεύεσθαι and SBLGNT ⸂Ἐν δὲ⸃ τῷ πορεύεσθαι. Both seams therefore rest on what both witnesses print: the temporal infinitive clause, the new setting and the closure on the near side. The RP-only ἐγένετο corroborates and is disclosed; it never decides. At 6:1 (a parent onset), RP's δευτεροπρώτῳ is not in SBLGNT (Ἐγένετο δὲ ἐν ⸀σαββάτῳ διαπορεύεσθαι); the seam rests on the shared Ἐγένετο δὲ ἐν σαββάτῳ. 9:57 (SBLGNT ⸀Καὶ πορευομένων) is not a parent onset. 2:42 (JOURNEY) and 20:19 (a PARABLE_INTRODUCTION hit only in SBLGNT, and a retrospective reference in both witnesses) are row-internal.

**Texture signals (never open a parent):** AMEN_LEGO, LEGO_DE_HYMIN, GLORIFYING_GOD (a closure signal at 2:20, 5:25-26, 7:16, 13:13, 17:15, 18:43 and 23:47), FEAR_NOT, MAKARIOI and OUAI_HYMIN. **Disclosure objects:** 23:17; SBLGNT's square brackets at 22:19-20, 24:40 and 24:51-52; the sign pairs that cross verses at 22:19-20 and 22:43-44; the sign pair at 23:34a; the WEB empty marker 17:36; the book end toward Acts 1.

**Device-inventory review items, each disposed here (copied by script from the inventory; dispositions INFERRED, carried to Fable):**

- Luke: do the five mid-verse RP pilcrows (6:20, 6:21, 6:25, 9:43, 19:38) license a unit onset inside a verse?: No. Units are verse-granular (spans C:V-C:V), so a mid-verse pilcrow opens nothing; each of the five verses goes whole to one row and the pilcrow is disclosed there (rule 6). 6:20, 6:21 and 6:25 fall inside P18's sermon; 9:43 inside P30 (a row-level rival, §7); 19:38 inside P52 (the pilcrow stands before the acclamation, after the participle that introduces it). Positions confirmed as pre-removal code-point indices (MEASURED).
- Luke: is καὶ ἰδού a unit-onset device or a scene-internal deictic?: A scene-internal deictic by default; it never opens a unit alone (rule 2). It coincides with a parent onset only where a new party arrives (see rule 2's list), and the new party decides.
- Luke: does a bare γέγραπται outside the closed citation formulae count as a citation formula?: No. 10:26 asks what is written in the law; no quotation follows the word, so it is not a citation formula and fixes no quotation extent (INFERRED from the verse's own question).
- Luke: are the parable introductions outside the six-word window (wide window, or verb after παραβολήν) introductions?: 12:41 and 20:19 are references to a parable already told (a question; a retrospective closure clause), not introductions; 18:9 is an introduction (a narrator's speech-introduction naming its addressees and ending in τὴν παραβολὴν ταύτην) and is a candidate row onset inside P47 (rule 5).
- Luke: which καὶ ἐγένετο / ἐγένετο δέ verses are narrative transitions rather than 'became' or 'there was'?: Those verse-initial forms that set a new time or place for a new scene (the onsets of P06, P09, P13-P15, P17, P18, P20, P23, P25, P26, P28-P31, P34, P35, P43, P46, P50, P53 among them, with P16 and P32 by μετὰ ταῦτα) are transitions; the forms inside running scenes (rule 1's list) are temporal clauses of the scene and open nothing alone. Per-verse confirmation is Fable's.
- Luke: RP/SBLGNT disagreements inside the onset-candidate families: 8:40 and 10:38 are parent onsets whose ἐγένετο is RP-only: the seams rest on the shared temporal infinitive clause, setting and closure (§2). 9:57 (RP-only ἐγένετο) is row-internal. 2:42 (JOURNEY) differs in a participle only and is row-internal. 20:19 is an SBLGNT-only parable reference and is row-internal. No citation disagreement. Each is disclosed in its row.

## §5 Parent architecture, byte-anchored

**Parent rule (INFERRED; a working rule for Fable).** A parent is one narrative occasion, or the time-marked stages that tie (g) binds into one. A parent seam needs an S1, S2 or S3 onset at a verse head (§2) and closure on the near side. An onset stays inside the running parent, as a row seam, when one of these ties binds it. Each tie binds exactly the onsets listed under it: its wording describes them and is not a test that reaches further (a3, CF-05 to CF-09). Onsets that the wording might seem to cover, such as 21:5, 23:1, 23:26 and 24:13, open parents. Whether a closed definition of the ties exists is F1, for Fable:
- **(a) participant tie.** The onset clause needs a participant named only in the preceding unit. 6:17 Καὶ καταβὰς μετ’ αὐτῶν,: "with them" is the Twelve of 6:13-16. A clause with no expressed subject is not by itself a participant tie: 20:20, 22:54 and 23:26 open parents. 24:1 is not claimed under this tie, because its women are named already at 23:49 (a2, C2-D3). Binds 6:17 only (24:13 opens P65).
- **(b) frame.** The parent opens a frame and closes it: the sending and return at 9:1-10 and 10:1-17; the crossing at 8:22-37; Herod and the return to Pilate at 23:7-11; the approach to Jerusalem at 19:28-45. Binds the onsets inside these frames only.
- **(c) explicit pairing.** 6:6 Ἐγένετο δὲ καὶ ἐν ἑτέρῳ σαββάτῳ: "on another sabbath" pairs with 6:1.
- **(d) a sequel in the same sequence with the same company.** Binds 4:38, 4:40, 4:42, 9:57, 22:14 and 22:66 only (23:1 and 23:26 open parents): 4:38 and 4:40 at Capernaum; 4:42 at daybreak, outside the town, where the Capernaum crowds seek him out and try to keep him from leaving them (the sequence closes at 4:44); 9:57, the same company on the same road after 9:51-56; 22:14, the meal of the day whose preparation 22:7-13 tells; 22:66 at daybreak, in the same custody, as he is led into their council.
- **(e) an opening summary stays with the scene it introduces.** 4:14-15, 8:1-3.
- **(f) simultaneity with the principal already present.** A genitive absolute or ἔτι-clause that holds the speech in progress keeps the onset inside when Jesus is already present in the scene: 19:11 Ἀκουόντων δὲ αὐτῶν ταῦτα, προσθεὶς εἶπεν παραβολήν; 22:47 Ἔτι δὲ αὐτοῦ λαλοῦντος, where the crowd comes to him. It does not bind at 24:36 Ταῦτα δὲ αὐτῶν λαλούντων, whose main clause is his own arrival, αὐτὸς ὁ Ἰησοῦς ἔστη ἐν μέσῳ αὐτῶν: that opens an appearance (P66). Binds 19:11 and 22:47 only (21:5 opens P57).
- **(g) a formula or a demand the text repeats across the stages it links.** Binds 2:21, 2:22 and 11:29 only. Luke's own repeated wording binds the stages it links. The formula ἐπλήσθησαν αἱ ἡμέραι (2:6, 2:22) and ἐπλήσθησαν ἡμέραι (2:21) chains birth, naming and presentation in P06, which the growth summary Τὸ δὲ παιδίον ηὔξανεν closes at 2:40 as it closes John's birth narrative at 1:80. The sign sought at 11:16, σημεῖον παρ’ αὐτοῦ ἐζήτουν, is answered at 11:29, σημεῖον ἐπιζητεῖ, inside P36. Neither is the diptych, which §1 keeps from ever being a seam source.

Speech-introductions never open a parent: εἶπεν or ἔλεγεν with an addressee, including a questioner from the present audience, as at 12:13 and 18:18. Nor do parable introductions, καὶ ἰδού without a new party, or the mid-verse pilcrows.

Columns:
- *opening words*: the first eight words of the parent's first verse, sliced from `Luke_web_clean.txt` by `gen_strategy.py` with the footnote markers removed (WEB);
- *onset side*: the evidence at the parent's first verse;
- *close side*: the evidence at the last verse of the preceding parent.
Device names are EXTRACTED families; "RP¶" means an RP pilcrow at the onset verse (EXTRACTED; single-witness, informs only); classes and closure types are INFERRED.

| id | span | verses | opening words (WEB) | onset side | close side (previous parent's end) | title |
|---|---|---|---|---|---|---|
| P01 | 1:1-1:4 | 4 | Since many have undertaken to set in order | book start; first-person periodic preface to Theophilus; chapter opening: RP layer silent (EXTRACTED) | - | Preface |
| P02 | 1:5-1:25 | 21 | There was in the days of Herod, the | S1 time setting (days of Herod) + new cast; genre change from preface; RP¶ (EXTRACTED) | 1:4 the preface's period ends | Announcement to Zechariah |
| P03 | 1:26-1:38 | 13 | Now in the sixth month, the angel Gabriel | S1 'sixth month' + place (Nazareth) + cast; RP¶ (EXTRACTED) | 1:24-25 Elizabeth's seclusion closes with her words | Announcement to Mary |
| P04 | 1:39-1:56 | 18 | Mary arose in those days and went into | S1 Mary's journey to the hill country; RP¶ (EXTRACTED) | 1:38 the angel departed (narrated departure) | Visitation; Magnificat |
| P05 | 1:57-1:80 | 24 | Now the time that Elizabeth should give birth | S1 time (Elizabeth's time fulfilled); RP¶ (EXTRACTED) | 1:56 Mary returned to her house (narrated return) | Birth and naming of John; Benedictus |
| P06 | 2:1-2:40 | 40 | Now in those days, a decree went out | S1 + NARRATIVE_TRANSITION (the decree); chapter opening: RP layer silent (EXTRACTED); 2:21 and 2:22 stay inside by tie (g) | 1:80 GROWTH_NOTICE; John in the wilderness | Birth of Jesus; shepherds; naming; presentation |
| P07 | 2:41-2:52 | 12 | His parents went every year to Jerusalem at | S1 the annual pilgrimage (habitual imperfect); RP¶ (EXTRACTED) | 2:40 GROWTH_NOTICE | The boy in the temple |
| P08 | 3:1-3:20 | 20 | Now in the fifteenth year of the reign | S1 synchronism; chapter opening: RP layer silent (EXTRACTED) | 2:52 GROWTH_NOTICE (προέκοπτεν) | John's ministry and imprisonment |
| P09 | 3:21-3:38 | 18 | Now when all the people were baptized, Jesus | S1 + NARRATIVE_TRANSITION; RP¶ (EXTRACTED) | 3:20 John shut up in prison (narrated close of his career) | Baptism; genealogy |
| P10 | 4:1-4:13 | 13 | Jesus, full of the Holy Spirit, returned from | S1 return from the Jordan into the wilderness; chapter opening: RP layer silent (EXTRACTED) | 3:38 the genealogy ends (list end) | Testing in the wilderness |
| P11 | 4:14-4:30 | 17 | Jesus returned in the power of the Spirit | S1 return to Galilee; opening summary 4:14-15 stays (tie e); RP¶ (EXTRACTED) | 4:13 the devil departed 'until another time' (WEB) (narrated departure) | Galilee summary; Nazareth |
| P12 | 4:31-4:44 | 14 | He came down to Capernaum, a city of | S1 came down to Capernaum; sequels in the Capernaum sequence 4:38, 4:40, 4:42 (tie d); RP¶ (EXTRACTED) | 4:30 he went his way (departure) | Capernaum |
| P13 | 5:1-5:11 | 11 | Now while the multitude pressed on him and | S1 + NARRATIVE_TRANSITION (lake); chapter opening: RP layer silent (EXTRACTED) | 4:44 summary (preaching in the synagogues) | Call of Simon |
| P14 | 5:12-5:16 | 5 | While he was in one of the cities, | S1 + NARRATIVE_TRANSITION + KAI_IDOU (one of the cities); RP¶ (EXTRACTED) | 5:11 they left everything and followed (narrated close) | Leper; withdrawal |
| P15 | 5:17-5:26 | 10 | On one of those days, he was teaching; | S1 + NARRATIVE_TRANSITION (one of those days) + new party; RP¶ (EXTRACTED) | 5:16 withdrawal to pray (summary) | Paralytic |
| P16 | 5:27-5:39 | 13 | After these things he went out and saw | S1/S2 he went out + new party (Levi); NARRATIVE_TRANSITION (μετὰ ταῦτα); RP¶ (EXTRACTED) | 5:26 amazement; GLORIFYING_GOD 5:25-26 | Levi; fasting question |
| P17 | 6:1-6:11 | 11 | Now on the second Sabbath after the first, | S1 + NARRATIVE_TRANSITION (a sabbath; shared wording only); 6:6 paired (tie c); chapter opening: RP layer silent (EXTRACTED) | 5:39 closing saying | Two sabbath controversies |
| P18 | 6:12-6:49 | 38 | In these days, he went out to the | S1 + NARRATIVE_TRANSITION (mountain, night); 6:17 μετ' αὐτῶν (tie a); RP¶ (EXTRACTED) | 6:11 the opponents' fury (narrated close) | The Twelve; sermon on the plain |
| P19 | 7:1-7:10 | 10 | After he had finished speaking in the hearing | S1 entered Capernaum; hinge verse (F5); chapter opening: RP layer silent (EXTRACTED) | 6:49 the sermon's last parable (closing saying) | Centurion's servant |
| P20 | 7:11-7:17 | 7 | Soon afterwards, he went to a city called | S1 + NARRATIVE_TRANSITION (next day; Nain); RP¶ (EXTRACTED) | 7:10 the servant found well (narrated close) | Widow's son at Nain |
| P21 | 7:18-7:35 | 18 | The disciples of John told him about all | S2 John's disciples report; new party; RP¶ (EXTRACTED) | 7:17 the report went out (summary); GLORIFYING_GOD 7:16 | John's question |
| P22 | 7:36-7:50 | 15 | One of the Pharisees invited him to eat | S2 a Pharisee invites + S1 he enters the house; RP¶ (EXTRACTED) | 7:35 closing saying | The woman forgiven |
| P23 | 8:1-8:18 | 18 | Soon afterwards, he went about through cities and | S1 + NARRATIVE_TRANSITION (cities and villages); opening summary 8:1-3 (tie e); chapter opening: RP layer silent (EXTRACTED) | 7:50 closing saying ('Go in peace' (WEB)) | Tour; sower; lamp |
| P24 | 8:19-8:21 | 3 | His mother and brothers came to him, and | S2 mother and brothers arrive; RP¶ (EXTRACTED) | 8:18 closing saying | True kin |
| P25 | 8:22-8:39 | 18 | Now on one of those days, he entered | S1 + NARRATIVE_TRANSITION (boat); frame 8:26 arrival, 8:37 return (tie b); RP¶ (EXTRACTED) | 8:21 closing saying | Crossing: storm; Gerasene |
| P26 | 8:40-8:56 | 17 | When Jesus returned, the multitude welcomed him, for | S1 + new party; NARRATIVE_TRANSITION RP-only (shared ἐν τῷ + infinitive); RP¶ (EXTRACTED) | 8:39 the man proclaims in the city (narrated close) | Jairus' daughter; the woman |
| P27 | 9:1-9:17 | 17 | He called the twelve together and gave them | S2 calling the Twelve; frame sending 9:1-6 / return 9:10 (tie b); chapter opening: RP layer silent (EXTRACTED) | 8:56 charge to tell no one (narrated close) | Mission; Herod; feeding |
| P28 | 9:18-9:27 | 10 | As he was praying alone, the disciples were | S1 + NARRATIVE_TRANSITION (praying alone); RP¶ (EXTRACTED) | 9:17 the leftovers gathered (narrated close) | Confession; first prediction |
| P29 | 9:28-9:36 | 9 | About eight days after these sayings, he took | S1 + NARRATIVE_TRANSITION (about eight days; the mountain); RP¶ (EXTRACTED) | 9:27 closing saying | Transfiguration |
| P30 | 9:37-9:50 | 14 | On the next day, when they had come | S1 + NARRATIVE_TRANSITION (next day; descent) + new party; RP¶ (EXTRACTED) | 9:36 the three kept silent (narrated close) | Healing; second prediction; greatness |
| P31 | 9:51-9:62 | 12 | It came to pass, when the days were | S1 + NARRATIVE_TRANSITION + JOURNEY (9:51, 9:53); 9:57 same company on the same road (tie d); RP¶ (EXTRACTED) | 9:50 closing saying | Departure for Jerusalem; would-be followers |
| P32 | 10:1-10:24 | 24 | Now after these things, the Lord also appointed | S2 the Lord appointed; NARRATIVE_TRANSITION (μετὰ δὲ ταῦτα); return 10:17 (tie b); chapter opening: RP layer silent (EXTRACTED) | 9:62 closing saying | The seventy sent and returned |
| P33 | 10:25-10:37 | 13 | Behold, a certain lawyer stood up and tested | S2 + KAI_IDOU (a lawyer stood up); RP¶ (EXTRACTED) | 10:24 closing saying | Lawyer; the Samaritan |
| P34 | 10:38-10:42 | 5 | As they went on their way, he entered | S1 + village; NARRATIVE_TRANSITION RP-only (shared ἐν τῷ πορεύεσθαι); RP¶ (EXTRACTED) | 10:37 'Go and do likewise' (WEB) | Martha and Mary |
| P35 | 11:1-11:13 | 13 | When he finished praying in a certain place, | S1 + NARRATIVE_TRANSITION (a certain place); chapter opening: RP layer silent (EXTRACTED) | 10:42 closing saying | Prayer |
| P36 | 11:14-11:36 | 23 | He was casting out a demon, and it | S2 a new event (casting out a demon); RP¶ (EXTRACTED); 11:29 stays inside by tie (g): the sign sought at 11:16 is answered there | 11:13 closing saying | Beelzebul; sign; lamp |
| P37 | 11:37-11:54 | 18 | Now as he spoke, a certain Pharisee asked | S2 a Pharisee asks + S1 he enters; RP¶ (EXTRACTED) | 11:36 closing saying | Meal and woes |
| P38 | 12:1-12:59 | 59 | Meanwhile, when a multitude of many thousands had | S2 myriads gathered; chapter opening: RP layer silent (EXTRACTED) | 11:53-54 departure; opponents lie in wait (narrated close) | Teaching before the myriads |
| P39 | 13:1-13:9 | 9 | Now there were some present at the same | S2 some present report (anchor 'at the same time' (WEB)); chapter opening: RP layer silent (EXTRACTED) | 12:59 closing saying | Galileans; fig tree |
| P40 | 13:10-13:21 | 12 | He was teaching in one of the synagogues | S1 a synagogue on the sabbath; RP¶ (EXTRACTED) | 13:9 the parable ends | Bent woman; mustard; leaven |
| P41 | 13:22-13:30 | 9 | He went on his way through cities and | S1 + JOURNEY (cities and villages toward Jerusalem); no RP¶ (EXTRACTED) | 13:21 the parable ends | Narrow door |
| P42 | 13:31-13:35 | 5 | On that same day, some Pharisees came, saying | S2 Pharisees approached (anchor 'that same day'); RP¶ (EXTRACTED) | 13:30 closing saying (last and first) | Herod; lament over Jerusalem |
| P43 | 14:1-14:24 | 24 | When he went into the house of one | S1 + NARRATIVE_TRANSITION (house, sabbath); one meal (tie d); chapter opening: RP layer silent (EXTRACTED) | 13:35 closing quotation | Sabbath meal at a ruler's house |
| P44 | 14:25-14:35 | 11 | Now great multitudes were going with him. He | S2 great crowds travelling with him; RP¶ (EXTRACTED) | 14:24 the parable ends | Cost of discipleship |
| P45 | 15:1-17:10 | 73 | Now all the tax collectors and sinners were | S2 tax collectors and sinners draw near; chapter opening: RP layer silent (EXTRACTED) | 14:35 closing formula ('who has ears') | Lost sheep, coin, son; steward; rich man and Lazarus; sayings |
| P46 | 17:11-17:19 | 9 | As he was on his way to Jerusalem, | S1 + NARRATIVE_TRANSITION + JOURNEY; RP¶ (EXTRACTED) | 17:10 closing saying | Ten lepers |
| P47 | 17:20-18:14 | 31 | Being asked by the Pharisees when God’s Kingdom | S3 asked by the Pharisees when the kingdom comes; RP¶ (EXTRACTED) | 17:19 closing saying ('Your faith has healed you' (WEB)) | Kingdom; day of the Son of Man; two prayer parables |
| P48 | 18:15-18:30 | 16 | They were also bringing their babies to him, | S2 people bringing infants; RP¶ (EXTRACTED) | 18:14 closing saying | Infants; the ruler |
| P49 | 18:31-18:34 | 4 | He took the twelve aside and said to | S2 taking the Twelve aside (JOURNEY hit is in speech); RP¶ (EXTRACTED) | 18:29-30 closing saying (amen) | Third passion prediction |
| P50 | 18:35-18:43 | 9 | As he came near Jericho, a certain blind | S1 + NARRATIVE_TRANSITION (drawing near Jericho); RP¶ (EXTRACTED) | 18:34 they understood none of this (narrated close) | Blind man near Jericho |
| P51 | 19:1-19:27 | 27 | He entered and was passing through Jericho. | S1 entering Jericho; 19:11 parable intro with simultaneity (tie f; row); chapter opening: RP layer silent (EXTRACTED) | 18:43 GLORIFYING_GOD (narrated close) | Zacchaeus; the pounds |
| P52 | 19:28-19:48 | 21 | Having said these things, he went on ahead, | S1 + JOURNEY (going up); approach frame 19:29, 19:37, 19:41, 19:45 (tie b); RP¶ (EXTRACTED) | 19:27 the parable ends | Approach, entry, temple |
| P53 | 20:1-20:19 | 19 | On one of those days, as he was | S1 + NARRATIVE_TRANSITION (one of the days, in the temple); chapter opening: RP layer silent (EXTRACTED) | 19:47-48 summary (teaching daily) | Authority; tenants |
| P54 | 20:20-20:26 | 7 | They watched him and sent out spies, who | S2 they sent spies; no RP¶ (EXTRACTED) | 20:19 they sought to seize him, feared the people (narrated close) | Tribute |
| P55 | 20:27-20:47 | 21 | Some of the Sadducees came to him, those | S2 Sadducees approached; RP¶ (EXTRACTED) | 20:26 they marvelled and were silent (narrated close) | Resurrection question; David's son; scribes |
| P56 | 21:1-21:4 | 4 | He looked up and saw the rich people | S2 looking up he saw (new figures); chapter opening: RP layer silent (EXTRACTED) | 20:47 closing saying | The widow's offering |
| P57 | 21:5-21:38 | 34 | As some were talking about the temple and | S3 some spoke of the temple; RP¶ (EXTRACTED) | 21:4 closing saying | Discourse in the temple; summary |
| P58 | 22:1-22:6 | 6 | Now the feast of unleavened bread, which is | S1 the feast drew near; chapter opening: RP layer silent (EXTRACTED) | 21:37-38 summary (temple by day, the mount by night) | Plot and Judas |
| P59 | 22:7-22:38 | 32 | The day of unleavened bread came, on which | S1 the day of unleavened bread; 22:14 (tie d); RP¶ (EXTRACTED) | 22:6 Judas sought opportunity (narrated close) | Passover meal and table talk |
| P60 | 22:39-22:53 | 15 | He came out and went, as his custom | S1 went out to the Mount of Olives; 22:47 simultaneity (tie f); RP¶ (EXTRACTED) | 22:38 'That is enough' (WEB) | Mount of Olives; arrest |
| P61 | 22:54-22:71 | 18 | They seized him and led him away, and | S1 seized and led to the high priest's house; 22:66 (tie d); RP¶ (EXTRACTED) | 22:53 closing saying ('your hour') | High priest's house; council |
| P62 | 23:1-23:25 | 25 | The whole company of them rose up and | S1 the company led him to Pilate; Herod frame 23:7-11 (tie b); chapter opening: RP layer silent (EXTRACTED) | 22:71 the council's closing statement | Pilate; Herod; Pilate |
| P63 | 23:26-23:49 | 24 | When they led him away, they grabbed one | S1 as they led him away; RP¶ (EXTRACTED) | 23:25 delivered to their will (narrated close) | Way of the cross; crucifixion; death |
| P64 | 23:50-24:12 | 19 | Behold, there was a man named Joseph, who | S2 + KAI_IDOU (Joseph); 23:56/24:1 μέν/δέ construction; RP¶ (EXTRACTED) | 23:49 they stood at a distance watching (narrated close) | Burial; the women; empty tomb |
| P65 | 24:13-24:35 | 23 | Behold, two of them were going that very | S1 + KAI_IDOU (two going to Emmaus that day); RP¶ (EXTRACTED) | 24:12 Peter departs wondering (narrated close) | Emmaus |
| P66 | 24:36-24:49 | 14 | As they said these things, Jesus himself stood | S2 Jesus stood among them (a simultaneity clause whose main clause is his own arrival: not tie f); RP¶ (EXTRACTED) | 24:35 they recounted (narrated close) | Appearance; commission |
| P67 | 24:50-24:53 | 4 | He led them out as far as Bethany, | S1 led them out to Bethany; RP¶ (EXTRACTED) | 24:49 closing saying ('wait in the city' (WEB)) | Departure |

Seam strength (INFERRED). The weakest parent seams are the S2 onsets after a closing saying with no narrated close: 8:19, 10:25, 13:1, 13:31, 18:15, 21:1. Each has a rival in §7. Seams with evidence against them, where a construction or participant tie spans the verse boundary, were not made parent seams: 6:16/6:17, 9:56/9:57, 19:44/19:45 and 23:56/24:1.

## §7 Expected low-confidence regions

**FLAGGED REGIONS: the nine prepared scrutiny targets (copied by script from the readiness record).** Each names the region and what the final checker must read in it:

1. FLAGGED REGION `1:1-4 preface`: Inside P01. The final checker reads 1:1-4 against 1:5 in RP and confirms the genre change and the period's end; no device stands at 1:5 (EXTRACTED: no family hit).
2. FLAGGED REGION `1:5-2:52 (canticles 1:46-55, 1:68-79, 2:14 variant, 2:29-32; 1:46 'Mary/Elizabeth')`: P02-P07, split between W01 and W02 at 1:80/2:1; read whole for the diptych. The checker reads each canticle frame (1:46; 1:67; 2:13; 2:28) with its canticle (K4), the GROWTH_NOTICE closures (1:80, 2:40, 2:52), the 2:14 difference (RP εὐδοκία, SBLGNT εὐδοκίας) and the 2:20/2:21 rival; the 1:46 'Elizabeth' reading is in no staged witness (MEASURED) and stays REPORTED metadata.
3. FLAGGED REGION `3:1-38 (3:19-20 order; 3:36 Cainan)`: P08-P09. The checker reads 3:19-20, the imprisonment narrated before the baptism, as the narrated close of P08 (no reordering), the genealogy 3:23-38 as one row, and the differences at 3:33 (signs) and 3:36 (Καϊνάν/Καϊνὰμ: both witnesses print the name, MEASURED).
4. FLAGGED REGION `4:16-30; 6:1 variant; 6:20-49 against Matt 5-7`: P11 (4:16-30), P17 (6:1, δευτεροπρώτῳ RP-only; the seam rests on shared wording) and P18 (6:20-49). The checker reads the sermon's frame (6:17 tie, 6:20 mid-verse pilcrow), its end at 6:49 and the 7:1 hinge (F5); Matthew 5-7 is CROSS_BOOK metadata only.
5. FLAGGED REGION `9:51-19:27 travel narrative (journey notices; 11:2-4; 15:1-32; 16:1-31; 17:20-37 with 17:21, 17:36; 18:9-14; 19:11-27)`: P31-P51 across W05-W09. The checker reads every narrated JOURNEY notice (9:51, 9:53, 13:22, 17:11, 19:28) and confirms 18:31 is speech; the RP plus-words at 11:2-4; the clusters 15:1-32, 16:1-31 and 18:9-14 against the K6 seam list, and the cluster 11:1-13 (P35; a hardness boundary risk) against the §6 speech-cluster rule; 17:20-37 across the 17:36 marker (no token names it; verse counts from luke_lib); 17:21 is a difference verse with one sign (RP 16 words, SBLGNT 15; ἐντὸς ὑμῶν in both; MEASURED s04); 19:11-27 inside P51.
6. FLAGGED REGION `21:5-38`: P57. The checker reads the frame 21:5-7, the discourse to 21:36 and the summary 21:37-38, and that no row seam inside 21:5-36 rests on WEB layout; prophecy breaks inside are interpretive and carry rivals.
7. FLAGGED REGION `22:7-46 (22:17-20 cup-bread-cup; 22:19b-20; 22:43-44)`: P59-P60. The checker reads 22:17-20 in both witnesses, SBLGNT's square brackets and cross-verse sign pair at 22:19-20, the sign pair across 22:43-44, and that no seam rests on the bracketed or signed words alone.
8. FLAGGED REGION `23:26-56 (23:34a; 23:43 comma; 23:17 verse)`: P63-P64. The checker reads 23:34a in both witnesses (SBLGNT sign), the 23:43 punctuation (each edition's own; never decided), 23:17 in P62 (RP quoted; the SBLGNT absence stated), and the 23:56/24:1 construction inside P64.
9. FLAGGED REGION `24:1-53 (Western non-interpolations; 24:50-53 into Acts 1)`: P64-P67. The region name is copied from the readiness record. 'Western non-interpolations' is Westcott and Hort's label for these passages and carries their text-critical judgement; it is REPORTED here as a label only, no row adopts it, and no row takes a position on whether a passage SBLGNT brackets or signs belongs to the original text. The checker reads 24:3, 24:12, 24:36, 24:40 and 24:51-52 in both witnesses (MEASURED in §4), the book end 24:50-53 with Acts 1:1-14 as CROSS_BOOK metadata only, and RP's closing Ἀμήν, absent in SBLGNT.

**Hard seams and rival readings (INFERRED; the writer weighs the evidence named, and this record pre-decides no row):**
- **2:20/2:21 against 2:21/2:22, inside P06.** For a row seam at 2:20/2:21: a narrated close at 2:20 (GLORIFYING_GOD), and 2:21's Καὶ ὅτε ἐπλήσθησαν ἡμέραι ὀκτὼ repeats the onset of 2:22, Καὶ ὅτε ἐπλήσθησαν αἱ ἡμέραι. For a row seam at 2:21/2:22: the naming fulfils the angel's word of 1:31 and parallels John's naming at 1:59-63 inside P05. Expect medium_low.
- **4:15/4:16 (inside P11, rule e) and 4:30/4:31.** Nazareth's placement is a synoptic difference (metadata: Mark 6:1-6). The seam rests on S1 alone.
- **6:16/6:17 and 6:19/6:20, inside P18.** The participant tie μετ’ αὐτῶν against the place change to the plain. The rival is a parent seam at 6:16/6:17 (synoptic metadata: Matthew's mountain).
- **6:49/7:1 (§7 F5).** 7:1 is a hinge. Its subordinate clause closes the sermon; its main clause, εἰσῆλθεν εἰς Καπερναούμ., opens the centurion scene. The verse goes to P19 (INFERRED: the main clause carries the scene). The rival is 7:1 as the sermon's closing frame. Matthew's similar closing formula (Matt 7:28-8:5) is metadata only. Expect medium_low.
- **8:39/8:40.** RP-only ἐγένετο (§2). The rival is 8:22-56 as one occasion (the return as frame tie b).
- **9:43a/9:43b**, the mid-verse pilcrow before Πάντων δὲ θαυμαζόντων. The second passion prediction begins mid-verse, and the verse goes whole to one row inside P30. Both readings are row-level.
- **9:56/9:57.** RP-only ἐγένετο; the continuing road ties it (inside P31).
- **10:24/10:25** (S2 after a closing saying; rival: 10:1-37 as one parent). **13:30/13:31** (S2 with the anchor Ἐν αὐτῇ τῇ ἡμέρᾳ; SBLGNT reads ὥρᾳ; rival: 13:22-35 as one parent). **12:59/13:1** (S2 with the anchor ἐν αὐτῷ τῷ καιρῷ; rival: 12:1-13:9 as one parent). **8:18/8:19** (S2 after the closing saying 8:18; rival: 8:4-21 as one occasion, since the crowd of 8:4 is still present at 8:19 and the hearing-and-doing saying of 8:21 answers 8:15 and 8:18; INFERRED). **18:14/18:15** (S2; rival: 18:9-17 as one occasion, the humbling saying of 18:14 answered by the child saying of 18:17, INFERRED; synoptic metadata, ASSUMED: Mark 10:13 parallels the episode; no source theory is stated, and it is never a reason). **20:47/21:1** (S2; the catchword "widows" links 20:47 to 21:2; rival: 20:27-21:4). Expect medium_low on the near-side rows.
- **16:13/16:14 and 16:31/17:1, inside P45.** Speech-introductions with an anaphor (Ἤκουον δὲ ταῦτα πάντα). The rivals are 15:1-32 / 16:1-31 / 17:1-10 as separate parents.
- **17:21/17:22 and 18:8/18:9, inside P47.** The rivals are 17:20-37 / 18:1-14 as separate parents.
- **19:27/19:28, 19:44/19:45 and 19:48/20:1 (§7 F2).**
- **23:56/24:1, inside P64.** The μέν/δέ construction (§5; the participant tie is not claimed here, because the women are named already at 23:49). The rival keeps a parent seam there, as the traditional chapter shape does. Synoptic metadata: Mark 16:1 dates the purchase of the spices after the sabbath. Expect low to medium_low wherever a row seam is drawn at 23:55/23:56 or at 23:56/24:1.
- **24:49/24:50 and the book end, P67, toward Acts 1:1-14 (CROSS_BOOK metadata).** 24:50 is S1 (Ἐξήγαγεν δὲ αὐτοὺς ἔξω) after the closing saying of 24:49. No time phrase stands at 24:50 (MEASURED absence in the sliced opening). Whether the departure falls on the day of 24:1 is interpretive. Acts 1:3's forty days is metadata and never a reason for a Luke seam. SBLGNT's brackets at 24:51-52 are disclosed in the row. Expect medium_low.

**Where a synoptic parallel or the Acts overlap makes a Luke seam consequential** (metadata only; the Luke seam is decided on Luke's bytes):
- 4:30/4:31 and 4:15/4:16 (Mark 6:1-6);
- 6:16/6:17 and 6:49/7:1 (Matthew 5-7 and 7:28-8:5);
- 9:50/9:51 (the travel section has no Markan parallel at its onset);
- 18:14/18:15 (Mark 10:13);
- 19:44/19:45 (Mark 11:11-15 places the cleansing on the next day);
- 21:5 (Mark 13:1-3 sets the discourse on the Mount of Olives; Luke's frame is in the temple);
- 22:24-30 (Mark 10:42-45);
- 23:56/24:1 (Mark 16:1);
- 24:12 and 24:36-43 (John 20:3-10 and 20:19-20);
- 5:1-11 (John 21:1-11);
- 24:49/24:50 and 24:50-53 (Acts 1:4-12).
The same list is in `report.json` `synoptic_consequential_seams`.

**Open owner question (Lowell's; not decided here; recorded in `report.json` `owner_questions`).** How is a row graded when its seam or rival argument rests on words that SBLGNT encloses in square brackets (22:19b-20, 24:40, 24:51-52), encloses in a sign pair (22:43-44, 23:34a) or does not print (23:17; 24:36b's greeting; 24:3's τοῦ κυρίου Ἰησοῦ)? Options: (a) disclosure only, no cap; (b) cap such rows at medium_low; (c) the seam rests on wording both witnesses print, and RP-only wording is supplementary evidence only. Working answer until Lowell rules (INFERRED): (c), the practice §2 already follows at 6:1, 8:40 and 10:38. Rows in P59-P60, P62-P64 and P66-P67 record the question as open.

**For Fable at the campaign's end (OW-28; each with its working answer in the plan's `for_fable_end_review`).** F1 the parent rule; F2 the journey's end; F3 the 23:49/23:50 macro seam; F4 the device-onset working rule; F5 the 7:1 hinge; F6 the mid-verse onsets; F7 2:21; F8 the book end; F9 the third lens's rung; F10-F12 the long speech parents (P38, P45, P47); and the six device-inventory items.

## §8 Register and hygiene

(This section is copied verbatim into every writer brief.)

1. **Register.** A planning-and-evidence record for scholars and later agents: plain, exact, neutral. No devotional, polemical or adjudicating language. A doctrinal or confessional reading is named with the tradition that holds it, and never weighed.
2. **Tier words (OW-18; method record section 18).**
   - Every sentence in a row's evidence, warrant, rationale, rival or uncertainty field that states one of the following carries exactly one tier word, in upper case and in parentheses, directly after the claim: a count; the presence or absence of a mark; a witness reading; a device hit; a verse's wording; a cross-book or reception fact. The form is `(MEASURED)`, `(EXTRACTED)`, `(TRANSCRIBED)`, `(REPORTED)`, `(INFERRED)`, `(ASSUMED)` or `(UNAVAILABLE)`.
   - A negative claim is MEASURED only when the writer names the sweep that measured it; otherwise it is INFERRED.
   - A mark-layer claim read from `pmarks_Luke.json` is EXTRACTED; one the writer's own script counted is MEASURED.
   - A synoptic or Luke-Acts statement is ASSUMED or UNAVAILABLE (Matthew, Mark, John and Acts are not staged); a reception statement is REPORTED or INFERRED. None is ever boundary evidence.
   - A missing tier word in a required field is a defect, not a note. The form check proves that a tier word stands; it does not prove the word is true.
3. **Quotation.**
   - Greek is quoted from RP, sliced by script, never typed.
   - Where a row's argument rests on RP wording at a difference verse, and the quotation falls on or across an SBLGNT sign or is not contiguous in SBLGNT, the SBLGNT wording at that verse is quoted beside it as a disclosure.
   - Every sign verse inside the row's span is listed as a bare location.
   - English is quoted from the WEB.
   - Each quotation is short and carries its siglum: (RP), (SBLGNT) or (WEB).
   - A row re-checks every quotation against the witness bytes before return and reports the count checked.
4. **Unquoted runs.** Five or more consecutive witness words (ASSUMED threshold) standing unquoted in any prose field of a row, tag and gloss text included, are a defect. Words are compared as skeleton tokens: case-folded, accents and sigla stripped, punctuation removed. They are checked against the row's own span and every verse the field cites.
5. **Witness disclosures.**
   - A row holding 23:17 quotes RP and states that SBLGNT prints no such verse.
   - A row holding 22:19-20, 24:40 or 24:51-52 discloses SBLGNT's square brackets.
   - A row holding 22:43-44 discloses SBLGNT's sign pair across the verses.
   - A row holding 23:34 discloses the SBLGNT sign pair that encloses 34a: ⸂ before ὁ δὲ Ἰησοῦς and ⸃ after ποιοῦσιν.
   - No row cites 17:36, which no staged witness prints.
   - An SBLGNT sign or bracket is never boundary evidence, and its content is UNAVAILABLE.
6. **Numbering.**
   - Spans are written `C:V-C:V`, with an ASCII hyphen, on the WEB face.
   - No dual and no MT-face token is ever written.
   - No token of any witness names 17:36, and an `sbl:` token never names 23:17.
   - A verse count comes from `luke_lib`, never from a numeric extent: chapter 17 has 36 verses and ends at 37.
7. **Marks.**
   - The three mark types are never conflated.
   - Both paragraph layers mark a paragraph's first verse. The disclosure set is the front-seam mark, every interior mark and the end-seam mark, read in that direction.
   - At a chapter's first verse, write "RP layer silent at chapter openings".
   - WEB paragraphing, footnotes, capitals, punctuation, quotation marks and the poetry-layout line after 6:23 never drive or corroborate a boundary.
   - An RP pilcrow informs and never decides.
   - A mid-verse pilcrow (6:20, 6:21, 6:25, 9:43, 19:38) is disclosed in the row holding its verse.
8. **Seams.**
   - A row never straddles a parent seam.
   - A seam is argued from both faces.
   - The device-onset working rule (§2, rules 1-6) and the parent rule (§5, with its ties (a)-(g)) apply as written, and a row that departs from either says so and why. Every writer brief carries both verbatim beside this section, and names method record section 18 (item 2) and ledger entry E-65 (item 10) by exact path and line range, pinned by digest.
9. **Cross-book and reception.** A synoptic parallel, the Luke-Acts overlap, an unstaged witness, a version or a reading tradition is metadata, in prose only. It is never a reason for a seam, never a refs entry, and never counterevidence.
10. **No predecessor figure.** No count, span, device or ruling from another book is a Luke fact (E-65). A figure from another book is labelled as lineage.

Strategy §8 item 8 names two sources, both pinned by digest in the table below: method record section 18, `SP\..\BIBLE_CHUNKING_METHOD.v9.md` lines 746-832; and ledger entry E-65, `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 2766-2815.

## TASK

Tile your part's WEB range **exactly** (no gap, no overlap, no verse outside it) with chunk rows per the strategy:

- **§5 parents.** A row never straddles a parent seam. Your part's internal parent seams are listed above.
  `parent_collection` opens with the parent id, then its title in parentheses, as listed under YOUR PART.
- **§6 unit_type**, the closed vocabulary of 23: `preface`, `announcement`, `birth_scene`, `canticle_with_frame`, `genealogy`, `miracle_healing`, `miracle_exorcism`, `miracle_nature`, `miracle_raising`, `call_or_commissioning`, `controversy_dialogue`, `parable_with_frame`, `sayings_cluster`, `discourse_section`, `meal_scene`, `journey_notice`, `summary_or_growth_notice`, `passion_prediction_with_sequel`, `passion_scene`, `burial_scene`, `empty_tomb_narrative`, `appearance_narrative`, `departure`. A row takes exactly one. The type names
  never adjudicate a reading. The genealogy 3:23-38 is one row.
- **§6 granularity.** Read §6 in the strategy itself. The validator warns on a row of 1 to 3 verses, on a row above
  15 verses, and on a row above 20 verses other than 3:23-38 and 15:11-32 (review prompts, not rules): answer each
  warning in the row.
- **Seams from both sides.** Every edge is weighed on both sides, from the bytes. Read the verse on either side of your
  part as read-only context.
- **§10 conventions K1-K11** are binding. Read them in the strategy itself. The validator's predicates are the
  orchestrator's ASSUMED readings of them and test form only; its docstring states each. In short: K1 device onset,
  K2 notice closure, K3 discourse frame, K4 canticle frame, K5 quotation extent, K6 speech clusters, K7 witness
  disclosure (the sign verses as bare C:V, "square bracket", "sign pair", the 23:17 RP quotation and "prints no such
  verse", never 17:36), K8 the book end at 24:50-53, K9 tier form (every claim clause carries exactly one tier word in
  capitals in parentheses after it, for example "(EXTRACTED)"; every `boundary_evidence_refs` entry carries one), K10
  unquoted runs (five consecutive witness words, Greek on the skeleton and English after normalization, stand in no
  prose field unquoted), K11 mark disclosure (the RP marks in a clause that says "pilcrow", the WEB marks in a clause
  that names WEB and "paragraph", in `device_notes`; a row opening a chapter says "RP layer silent at chapter
  openings"). §8 item 7: `boundary_rationale` and `boundary_evidence_refs` never mention quotation marks nor WEB
  paragraphing.
- **Open sentence ends.** If the WEB text of a row's last verse does not end a sentence (no period, question mark or
  exclamation mark, once closing quotation marks, brackets and `[fn]` markers are set aside), the row cuts an English
  sentence. WEB punctuation never decides an edge (§8 item 7), so take this as a prompt to weigh the edge again from the
  Greek. If the Greek evidence still holds the cut, use the word "continuation" in `boundary_rationale`, name what
  carries over into the next row, and give the reason from the Greek. The closing check reports every such row that does
  not say so. The book's last row is exempt.
- **Span form.** A span is written `C:V-C:V` in prose. The `span` field takes the schema form `Luke.C.V-Luke.C.V`,
  which the tiling tools parse; both name the same WEB verses.

## THE ORIGINAL-LANGUAGE LAYER (owner directive OW-45, binding on this book)

The owner ordered that the campaign read the Greek words themselves: their grammar, the range of their meaning, how
they were used, and how the Bible itself uses them, so that Scripture interprets Scripture. `SP\Luke\lexical` holds
that layer for Luke, built on both Greek witnesses. You run two commands, in place; both only print:

- `python -I -X utf8 -B SP\Luke\lexical\lexical_layer.py verse --book Luke 1.1`: every word of the verse in RP and in
  SBLGNT, with its lemma, Strong's number, parsing and gloss;
- `python -I -X utf8 -B SP\Luke\lexical\lexical_layer.py lemma --book Luke G2112`: one word's lexicon entry and every
  place it occurs, in Luke first and then in the New Testament.

Never run `build` or `--selftest`. The output is long: have a script of yours save it under `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\work\` and print
the lines you need.

What you owe each row:
- Run `verse` on the row's first verse and on the verse after its last. Read the words that carry the edge: the main
  verb and its form, the connective, a change of subject, person or place.
- Run `lemma` before a warrant, a rival or a `device_notes` sentence leans on what a Greek word means or on its
  recurrence. Read how Scripture uses the word before you lean on a one-word gloss.
- List the Strong's numbers you looked up for the row in `strong_or_hebrew_tags_used`.

Tiers (OW-18, OW-45). The layer prints a tier beside each fact, and it never raises a reading's tier. In a row the tier
word stands alone in its parentheses (§8 item 2), one to a clause, so name the source in the sentence, in plain words and
never by a script's file name: "the parsed text" for a lemma, a parsing or a count, and "LSJ", "Abbott-Smith" or "TBESG"
for a gloss or an entry:
- an occurrence count in Luke: "by the parsed text, G2112 occurs 8 times in Luke's RP text (MEASURED)";
- a lemma or a parsing that it prints as REPORTED: "by the parsed text, the verb of 1:1, G2021, is aorist active
  indicative, third person plural (REPORTED)"; a gloss or an entry the same way, with the lexicon named;
- a link it prints as INFERRED, and every reading YOU draw from usage or grammar, is (INFERRED). A grammatical label of
  your own, not copied from the layer, is (INFERRED) too;
- what it prints as ASSUMED, UNRESOLVED or contested is written as that, or left out.
The examples show the form only. Each figure in your rows comes from your own run of the command.

What the layer cannot carry (from Fable's ruling on it, binding here; the figures are Luke's, MEASURED):
- **Counts in Luke.** Cite `rp occurrences`. Cite `sbl occurrences` only for a word with no `sbl contested` words:
  47 lemmas have them, and G0680 prints an SBLGNT count of 0 while 10 contested words stand beside it. Never
  conclude from counts that the two texts differ; compare the texts.
- **New Testament totals** belong to one edition and are never "the word's New Testament count". Ignore the `NT set B`
  line, its total and its zero alike: it leaves out every word the tool could link only through RP. No New Testament
  total goes into a row (§8 items 9 and 10).
- **Case, gender, number, person or mood.** Before a claim rests on one, read the word in BOTH witnesses. Where the two
  editions parse an identical form differently (30 word pairs in Luke), cite both parsings, say they disagree, choose
  neither, and name the verse in `unresolved_uncertainty`. A different tense or voice label is only the two schemes'
  naming.
- **A lemma that differs** between the witnesses is an editor's convention, never a textual difference.
- **An INFERRED link** may point you to an entry. Alone it carries no boundary and no claim about meaning. A contested
  number or an UNRESOLVED field is never the word's meaning, and what the layer left undecoded you do not decode.
- **An Abbott-Smith entry whose header reads `key K_AS_LEMMA_UNNUMBERED`** was joined to the word by spelling alone. The
  layer prints REPORTED, which covers the entry's text only: that it belongs to this word is (INFERRED). Say so, or leave
  the entry out.
- **A gloss is the named lexicon's claim.** For how a word was used in its own time, LSJ is the only staged source.
  Papyri and Old Testament usage counts are UNAVAILABLE.
- **No Hebrew link printed** does not mean "no Hebrew background".

Limits.
- The witnesses are still the text: splice every Greek string from them, never from the layer. Name a word by its
  Strong's number, not by the dictionary form the layer prints.
- What the layer shows in other books helps you read the word. Keep it out of your rows: no reference and no count from
  another book is written there (§8 items 9 and 10), and a word's use elsewhere is never a reason for a seam.
  That evidence is not lost: both readers of your rows get an extract of every Greek word in your verses with its uses
  in the New Testament, whether or not you list its number. In `strong_or_hebrew_tags_used` list the numbers you looked
  up for the row, all of them and no others. A long list is fine: a bare number there never counts as repeated wording.
- One known slip in a source: under νόμος (G3551) the Abbott-Smith entry gives the Hebrew word for law (torah) the number
  H8452 in one place where H8451 is meant, as the same entry has it further down.
- A fact you know from general background, such as geography, custom or history, with no source named in the sentence, is
  (ASSUMED).

## THE REASONS MUST BE REAL (the owner's order, 2026-12-14)

In the owner's words: "make sure those reason are real and easy to find. not thin check the box answers". Someone who was
not here must see from the row alone why the boundary stands, what nearly won, and how to tell if you were wrong. A reason
is real when it could only be about this passage.

- **Quote the seam.** `boundary_rationale` quotes the words that close the unit before and the words that open this one,
  each with its verse, and says what changes between them. Greek is spliced (next sections); English stands in double
  quotes and is sliced by your script from `Luke_web_clean.txt`. Do the same at the unit's end. Describing the verse
  before is not quoting it: the part validator refuses a row whose `boundary_rationale` quotes fewer than two words of the
  verse before the unit (K14).
- **Name the rival.** `strongest_rejected_alternative` names the best boundary you did not take by its verse, gives the
  strongest argument for it, and then says what defeats it. There is always a nearest rival: the next change of scene or
  speaker, the next paragraph mark, or joining the unit to its neighbour. The part validator refuses one with no verse
  (K12).
- **Say the doubt.** If `confidence` is not `high`, the row says what the doubt is and, where you know it, what would
  change your mind.
- **Never reuse a sentence.** The validator refuses a reason sentence that stands in two rows (K13) and warns when only the
  verse numbers differ. If a reason would fit another passage, it is not yet a reason. "No shared word with 17:7" alone is
  thin: say what the missing word shows.
- **Do not pad.** If the evidence is thin, say so in plain words and lower the confidence.
- **Never change a row only to quiet a check.** Do not shorten a word list, drop a number or a signal, or reword a true
  statement into a vaguer one to get past a tool. **If a check looks wrong, stop and report it, and never
  trim a true entry to make a row pass.** That includes a Strong's number you looked up: in an earlier book two writers
  shortened such lists in 19 rows to get past a false failure, and one did not report it. Leave the row right and the
  check red, finish the rest, and name the check in your final message.

**Paragraph marks and other required disclosures are where stock wording grows.** 11 writers work on this book without
seeing each other, and the same seven words in ten rows of the whole book is a failure (`ngram7.py`). In an earlier book
"an RP pilcrow and a WEB paragraph" stood in 19 rows. So tie each mark to its passage, as in "RP pilcrow 5:12, where the
leprous man appears", and keep plain lists short. A list of marks or sign verses has no fixed opening: the first part
written began 6 of its 8 notes with the same words, "SBLGNT sign verses in the span", and that alone uses most of the
book's allowance. Digits and commas do not break a run, so two lists side by side read as one long stock phrase. Put a
word that belongs only to this passage into every six words of a disclosure, as in "SBLGNT marks variants at 1:41, 1:42, 1:43
and 1:44, inside Elizabeth's greeting" (every sign verse is named, never a range: K7), and do not set one list straight
after another. This holds in `observed_substrate_signals` as much as in `device_notes`. Change the wording only, never the facts disclosed. The phrase K11 requires, "RP layer silent at chapter openings", must have
the passage's own words directly before it and directly after it, never the tier word or the same connecting word each time.
**Never write "the" directly before that phrase:** eight landed rows already do, and ten would fail the whole book. Put a word
of this passage there.

## OUTPUT: one JSONL row per chunk, 23 fields, in span order, to `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\W09_rows.jsonl`

```
decision_id            "W09-001", "W09-002", ... in span order
book                   "Luke"
model_id               "M8_fable"
chunk_index_in_book    1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                   "Luke.C.V-Luke.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale     prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited, each
                       claim tagged with its evidence tier (§8)
boundary_evidence_refs list of strings, each a ref with its disclosure in parentheses and its tier, for example
                       "rp:Luke.1.5 (onset signal) (EXTRACTED)"; the suite checks the grammar
strongest_rejected_alternative  the best boundary you did NOT take, and why
literature_type_guess  free label
confidence             high | medium | medium_low | low
strong_or_hebrew_tags_used      list of the Strong's numbers you looked up for this row, as the layer prints them
                       (for example "G2112"); empty only when you looked up none
wj_or_red_letter_considered     boolean: whether you considered a words-of-Jesus / red-letter layer. None is staged for Luke, so write false
frontier_flag_considered        true when the row carries a question for Fable's end review
non_authorizing        true
review_status          "pending"
parent_collection      "P01".."P67" then the title in parentheses
unit_type              one of the 23
writer_part            "W09"
writer_decision_id     "W09-<n>"
writer_attempt_id      "luke_writer_W09_a1"
observed_substrate_signals  list of strings: the device families from luke_device_inventory.json and the marks you weighed
device_notes           disclosures: SBLGNT readings, the sign verses of the span (bare C:V), the marks of both layers,
                       the 23:17 absence, contested extents, rival readings, cross-book metadata
language               "G"
```

## GREEK: SPLICE IT, NEVER TYPE IT

Build every Greek string by reading it programmatically out of `Luke_rp.txt` (or, for a disclosed SBLGNT reading,
`Luke_sbl.txt`, signs kept) and splicing it in. Never hand-type it and never write it as unicode escapes: hand-typed
Greek is the E-01 failure class, and it is avoidable because the source is in front of you. Quotations are short and
carry their siglum, (RP) or (SBLGNT). **Every row that carries Greek carries the Greek attribution line exactly once**;
the two attribution lines of strategy §3, verbatim:

- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB), public domain; its attribution terms travel with any quotation

In a row, write the English line in the device inventory's form, once, after the Greek line at the end of `device_notes`:
`World English Bible (WEB); its attribution terms travel with any quotation`. Both forms are true, but `ngram7.py` recognises only the inventory's, and the
strategy's form in ten rows turns it RED. Every row carries both lines.

## SELF-CHECK BEFORE YOU RETURN (on a private copy in `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\work\`)

1. `check_tiling.py <copy> --range Luke.18.31-Luke.21.4` (it prints its verdict).
2. `_validate_writer_part_luke.py <copy> --part W09`: it must say GREEN. Read its warnings and either cure each
   or answer it in the row.
3. `run_validator_suite.py <copy>`: read `summary` in the report it writes beside the copy. Cure every HARD failure.
   Report the FLAGS you left and why.
   Then `check_landed_wording.py <copy> --watch 2 --top 80`: it must say GREEN, and it lists every seven-word run that stands in two
   of your rows. Reword each run that is only label wording until no label run is left. Where the same words are true of
   two passages and no label, leave them and say so in your final message.
4. Your own programmatic check, on the finished file, that every Greek run is a byte substring of `Luke_rp.txt` or
   `Luke_sbl.txt`.
5. Copy the cured copy to the deliverable path, then re-run steps 1 and 2 on a fresh copy of the deliverable.

Report exactly what you ran and what it returned. A claimed tool run that did not happen is the worst thing you can
put in a record. The orchestrator re-runs these tools on your deliverable independently. They are deterministic
and prove form, not judgment: your seams are judged by blind readers of the whole book, who check each reason against the
text.

## YOUR FINAL MESSAGE (evidence-and-decision record)

First save the full record below as `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_w\lane_W09\final_message.json` (valid JSON, UTF-8, LF). In `sources` name only what you
read beyond the pinned inputs, and any pinned input you did not read. Then return that same JSON as your message, and
nothing else:

```
{"attempt_id":"luke_writer_W09_a1","execution_id":"<the execution id named at the top of this brief>",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<rows written>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "rows_written":0,"span_covered":"...","tiling_check":"PASS|FAIL","validator_verdict":"GREEN|RED",
 "suite_hard_status":"GREEN|RED","suite_flags_left":["..."],
 "deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

`unresolved_uncertainty` is the field most worth having and the easiest to leave empty. **Held low confidence is a
result, not a failure**: this campaign would far rather have an honest `low` with a bespoke rationale than a forced
`high`.
