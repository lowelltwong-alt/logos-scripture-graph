# PRIMARY REVIEWER BRIEF: ORIGINAL LANGUAGE AND VERSIONAL (OL) lens, John, cluster c16 (M8_fable, hard-book track)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel according to John, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries. The task is textual and literary review.

You are the ORIGINAL LANGUAGE AND VERSIONAL (OL) primary reviewer for cluster c16. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `john_primary_ol_c16_a1`, execution `john_primary_ol_c16_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16` already exists, and so does its `work\` subdirectory. Write your deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\final_OL_c16_e1.json`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry. You do not run the workspace validator (it runs git).
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\work\` and with every output path under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\work\`: `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\run_validator_suite.py` (`ROWS.jsonl`; it writes `<copy>.validator_report.json` beside its input, so it must only ever see a copy in your `work\`), `SP\John\tools\citation_sweep.py` (`ROWS.jsonl`; prints JSON) and `SP\John\writer_lanes\_validate_writer_part_john.py` (it writes nothing; run it as `ROWS_PART.jsonl --part <your part> --book-index ROWS.jsonl`, where ROWS_PART holds your part's rows and ROWS is your full private copy: without `--book-index` it reports the rows' book-wide chunk indices as RED). From your own scripts you may IMPORT `SP\John\tools\john_lib.py` (`load_witnesses()` returns `{"web","rp","sbl"}` dicts keyed by `(chapter, verse)`; `skeleton(text)` gives the accent- and punctuation-free form; `load_pmarks()`). Every other tool is READ ONLY.

## BLINDNESS: this is the point of the whole round

You see the rows at their digest, your cluster's scoped extract, the cluster plan, the witness files, the mark layer, the strategy, its machine plan, TOOLKIT.md and the tools. **You never see** any other primary lane's output, any earlier review of these rows, the fix-up briefs or their orders, any controlling execution's rulings, or any transcript. Two other lanes are reviewing the same rows under other lenses, and the value of the round is that none saw another.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); the Greek apparatus and the Swete reference directories under `greek_substrate\`; `SP\John\review\` and `SP\John\fixup\` beyond the files named in the PINNED INPUTS table; `SP\John\fable_end_review\`; every `*_attempt_receipts.jsonl`; `SP\John\freeze\`; the writers', reviewers', fix-up authors' and other primaries' OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

| input | sha256 |
|---|---|
| `SP\John\review\primaries\extracts\extract_c16.json` | `208fbbd7738bdde7514f663efd7c52f20c67f327c9f4b44030a90dfd71992a5b` |
| `SP\John\fixup\draft_rows_fixup4_applied.jsonl` | `06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4` |
| `SP\John\review_clusters.json` | `59385e2ee0b8e9d205f7dae54c4514a6370f36f9630904b8191887426e5313aa` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\strategy_plan_John.json` | `84be6f41d6169b9b8658c7defa020dfbd1a574afe6102d7b5ad46db5ccd3667d` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\tools\john_lib.py` | `56fe64e65cd6e612aac3eb6252b5587dfe0d2137a20628ee6f2fe05800c58e96` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `f47a3d5a02492172d0286d6d87c726b6eb35ea154e2aaddba0fdf149ee211cd3` |
| `SP\John\web_greek_offset_map.json` | `d30732d2cb9c124b29d5cfe16efc7bde5f1f7b6080b67f199ff1133853d8552f` |
| `SP\John\web_greek_verse_check.json` | `5222ded2cf72654fb1c90ca85ca32294ef218a7ffa16a2a7903303657460881e` |
| `SP\John\tools\citation_sweep.py` | `dec3ab33e8efeab154794dcd33ec9c2da8f59b0410a488b871969ff62b9eb81b` |

How you may use each input:

- `SP\John\review\primaries\extracts\extract_c16.json`: READ whole, FIRST. Your cluster's scoped extract: a byte copy of your rows, their neighbours, the window's witness lines, marks and device hits.
- `SP\John\fixup\draft_rows_fixup4_applied.jsonl`: COPY to OUT\work and run tools only on the copy; read single lines by script, never the whole file into context. THE ROWS UNDER REVIEW: the applied rows of record, 153 rows.
- `SP\John\review_clusters.json`: READ. The primary-round cluster plan; your cluster is c16.
- `SP\John\tools\TOOLKIT.md`: READ whole, first. The book facts, the hazards and the tools' contracts.
- `SP\John\book_strategy_John.md`: READ whole. The BINDING book strategy.
- `SP\John\strategy_plan_John.json`: READ. The strategy's machine plan: parents, parts, scrutiny targets, the calendar no-onset list.
- `SP\John\John_rp.txt`: READ by script only (your extract holds the lines you need); byte tests run against this file. The primary witness: Robinson-Pierpont Byzantine Textform (Unlicense), one verse per line.
- `SP\John\John_sbl.txt`: READ by script only (your extract holds the lines you need); byte tests run against this file. The secondary witness: SBLGNT (CC BY 4.0) with its critical signs, one verse per line; it has no 5:4.
- `SP\John\John_web_clean.txt`: READ by script only (your extract holds the lines you need); byte tests run against this file. The WEB text, cleaned, one verse per line.
- `SP\John\pmarks_John.json`: READ by script only (your extract holds the lines you need); byte tests run against this file. The RP pilcrows, the WEB paragraph starts, the SBLGNT variant sites, the RP/SBLGNT difference list and the RP PA.csv note.
- `SP\John\tools\john_lib.py`: READ; you may import it (python -B with PYTHONDONTWRITEBYTECODE=1); never run its --selftest. The John library: verse order, witnesses, marks, the Greek-run pattern.
- `SP\..\greek_substrate\tools\greek_lib.py`: READ ONLY - NEVER RUN; john_lib imports it at load time. The Greek substrate library: nfc, skeleton, strip_accents, the Greek-run pattern.
- `SP\John\tools\check_tiling.py`: RUN on a private copy in OUT\work only. The tiling check.
- `SP\John\tools\run_validator_suite.py`: RUN on a private copy in OUT\work only (it writes its report beside it). The validator suite.
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a private copy in OUT\work only (it writes nothing). The writer-part validator: schema, tiling, seams, the §10 conventions, spliced Greek and attribution.
- `SP\campaign\grader_models.v1.json`: READ. The grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only. The M8 ledger: OW-36, the owner's grant for this book.
- `SP\John\web_greek_offset_map.json`: READ. The WEB/Greek crosswalk (offset zero; SBLGNT lacks 5:4).
- `SP\John\web_greek_verse_check.json`: READ. The WEB/RP/SBLGNT verse-count check per chapter.
- `SP\John\tools\citation_sweep.py`: RUN on a private copy in OUT\work only (it prints JSON). The Greek citation sweep: every Greek quote needs an rp: or sbl: ref in its field.

## The corpus, your cluster and your extract

The rows file is `SP\John\fixup\draft_rows_fixup4_applied.jsonl` at `06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4`: 153 rows tiling the 879 WEB verses of John. Your cluster is **c16** (writer part W9, John.20.1-John.21.25): 12 rows, `W9-001`, `W9-002`, `W9-003`, `W9-004`, `W9-005`, `W9-006`, `W9-007`, `W9-008`, `W9-009`, `W9-010`, `W9-011`, `W9-012`. The cluster plan `SP\John\review_clusters.json` holds 16 clusters by the rule "contiguous book-order clusters of at most 12 rows that never span a writer part; within a part the sizes are ceil(n/12) clusters, each cut placed on the parent seam nearest the even-split point that keeps every cluster at or under the cap (the even-split point itself only when no parent seam qualifies)". **Review every row in your cluster. There is no sampling.** The neighbouring rows (W8-018 (John.19.38-John.19.42) before; none after John.21.25) are context for the seams at your cluster's edges; give items only for your own rows.

**Read your scoped extract first and whole:** `SP\John\review\primaries\extracts\extract_c16.json`. It is a byte copy, made by script from the pinned files, of your rows (each with its 0-based line index and the sha256 of its line), the two neighbour rows' rationale, and for every verse of the window John.19.41-John.21.25 the WEB, RP and SBLGNT lines and the mark-layer facts (RP pilcrow start and mid-verse offset, WEB paragraph starts and mid-verse markers, SBLGNT signs, RP/SBLGNT difference, SBLGNT absence, the RP PA-alternate zone, WEB footnotes), plus the device-inventory formula hits in the window. It adds no judgment. **Trust nothing for being in the extract:** confirm by script at least that each of your rows' lines in the rows file has the `line_sha256` the extract gives, and do every byte test of a quotation against the witness FILE, not the extract. You need not open the rows file or the witness files in your context; read them with your scripts.

## Questions you are given, and must answer

These are the strategy's prepared scrutiny targets (strategy section 7) that overlap your cluster, each with the strategy's own disposition, copied from `strategy_plan_John.json` by script. Give one `target_answers` entry for each: does each row of your cluster that the target touches follow the disposition, and on what evidence? These are asked, not ruled: no reading or tradition is selected by a question.

**20-21 (20:22-23; 20:30-31 verb; 21:15-17; 21:24-25)** (strategy section 7, disposition copied whole): Parent seams 20:18/20:19 (A), 20:31/21:1 (A), 21:14/21:15 (A). 20:30-31 is a closing_statement row ending P39; the verb at 20:31 is an RP/SBLGNT difference and sign site (MEASURED: the two witnesses print different forms of the verb; reading that as a difference in the tense of the subjunctive is the strategy's reading, since no morphology layer is staged), so quote RP and disclose SBLGNT; the strategy does not rule on the purpose that tense is read to imply. 21:24-25 is a closing_statement row; 21:25 has an RP-only amen (EXTRACTED), disclosed.

**A suite flag over your rows is a question, never a verdict, and a row with no flag has not been found clean.** Run the suite on a private copy to see its flags.

## Checklists (from the binding strategy; the strategy wins where this summary and it differ, and the difference is a finding against this brief)

1. **NUMBERING (strategy section 3).** WEB = RP in all 879 verses. SBLGNT is at offset zero in each of the 878 verses it prints and prints no 5:4. Spans are C:V-C:V on the WEB face with an ASCII hyphen; a dual span, an `oshb:` token or an `mt:` token is a finding, and so is any `sbl:` token on 5:4 (convention C5). Inline tokens are `web:`, `rp:` or `sbl:` with a real verse.
2. **WITNESSES (sections 3 and 8 item 5; C4).** Greek is quoted from RP, sliced by script. SBLGNT is quoted only to disclose a differing reading on which the row's argument rests. A row resting on wording at a verse in `rp_sbl_differences` names the SBLGNT reading. The PA (7:53-8:11) and 5:4 are disclosed in every row that contains them (section 8 item 6, C5, C6). Both attribution lines travel with any Greek quotation.
3. **MARKS (section 4; three types, never conflated).** An RP pilcrow is edition paragraphing: it informs and never decides. WEB paragraph markers, footnotes and quotation marks are translation formatting and never drive or corroborate. An SBLGNT sign marks a variant site only. Test every claimed mark in BOTH directions against `pmarks_John.json`: a claimed mark that is not there, and a mark at or inside the row that is there and misdescribed. Absence of a mark is never counter-evidence.
4. **TIER WORDS (section 8 item 8; OW-18).** Every count and claim carries its true tier and names the layer or script that holds it. A stronger word than the evidence is a defect; a weaker one is not. Implication is assertion.
5. **QUOTATIONS.** English is quoted only from the WEB, sliced by script, verbatim, under the quotation contract in TOOLKIT.md. Row prose must not reproduce an unquoted witness run (C9).
6. **REGISTER (section 8 items 6 and 7).** Descriptive, third person, plain prose; no devotional or polemical voice; a divided reading is reported neutrally, attributed, never preferred and never moving a seam; cross-tradition material is metadata in prose only; on 'the Jews', the text's referent in its scene (crowd, authorities, Judeans) is described without importing a later reception, and never generalised.
7. **BOTH SIDES (OW-3).** Every seam is assessed from both sides: an onset-only diagnosis is incomplete until the adjacent unit's close is weighed.

**A finding names the FACT and the VERSE to install, never a sentence to paste.** If every reviewer proposes wording, the wording converges and the seven-word gate fails.

## Your lens: ORIGINAL LANGUAGE AND VERSIONAL (OL)

Read in this order: your extract, TOOLKIT.md, strategy sections 3 and 4 and conventions C4, C5, C6 and C9 in section 10, then for each row the RP and SBLGNT lines of its verses and of the neighbouring verses on each side of its seams (in your extract; byte tests against the witness files), then the row. For every row:

1. **Splices.** Byte-collate every Greek string in every field against `John_rp.txt`, or `John_sbl.txt` for a disclosed reading, by script. A string that is not an exact substring of the line it cites is a high finding.
2. **Witness differences (C4).** Where the row's argument quotes RP wording at a verse listed in `rp_sbl_differences`, compute both skeletons with `john_lib.skeleton()` and test whether the quoted words fall on a difference; if they do, the row must disclose the SBLGNT reading, and a quote that crosses an SBLGNT sign reaches only the skeleton tier. Check every claim of agreement the same way.
3. **The seam in Greek, from both sides.** Name the connective, particle, vocative, formula or other Greek signal at the row's onset AND the close of the unit before it; say whether the Greek bears the seam, is neutral, or tells against it.
4. **Marks in both directions.** Test every mark the row claims against `pmarks_John.json` (RP pilcrows, the three mid-verse RP pilcrows, SBLGNT signs), and every RP pilcrow or SBLGNT sign inside the row against what the row says. The SBLGNT double brackets at 7:53 and 8:11 are not counted as sign sites (gap G1). Never let one mark type stand for another.
5. **Versional face.** Where a claim depends on where a WEB verse falls in the Greek (5:4, which SBLGNT does not print; the PA-alternate zones; any verse-face claim), check `web_greek_offset_map.json` and `web_greek_verse_check.json`. A WEB-only feature (footnote, quotation mark, paragraph) offered as Greek evidence is a finding.

Your challenges concern the Greek evidence, the witnesses, the marks and the versional face. A literary-form claim you note only where the Greek contradicts it.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot detect an assembled quotation from your packet alone, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `John_rp.txt` (or `John_sbl.txt` for a disclosed SBLGNT reading, signs kept). Never retype it, strip or add an accent, or construct a variant notation the file does not itself contain.
2. **VERIFY before you write it**: the string must be findable as an exact substring of the line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it.** A description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, confirm each is present, and record the check in `greek_collation`. The landing tool repeats the test.

## Save as you go (the efficiency contract)

After each row is judged, append its finished item as one JSON line to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\work\items.jsonl` and overwrite `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\work\cursor.json` with `{"next_row": "<id or DONE>", "items_saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable below is.

## Deliverable

Write JSON only, LF line endings, to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_prim\OL_c16\final_OL_c16_e1.json`:

```
{"attempt_id":"john_primary_ol_c16_a1","execution_id":"<the execution named at the top of this brief>",
 "book":"John","role":"primary_OL","cluster":"c16",
 "model_ordered":"claude-opus-5-5 (grader_fallback, OW-25)",
 "rows_file":{"path":"John/fixup/draft_rows_fixup4_applied.jsonl","sha256":"<the digest you hashed>"},
 "extract":{"path":"<the extract path>","sha256":"<the digest you hashed>","row_line_sha256_confirmed":true},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "rows_reviewed":["<every row id in your cluster; no sampling>"],
 "items":[{"row_id":"W1-001",
    "verdict":"support | challenge",
    "severity":"high | medium | low   (present EXACTLY when verdict is challenge, and absent on a support)",
    "claim":"the fact, stated by content, with its verse",
    "tier":"MEASURED | EXTRACTED | TRANSCRIBED | REPORTED | INFERRED | ASSUMED   (the true tier of YOUR claim)",
    "decision":"keep | cut at <exact verse> | confidence stands | confidence moves to <level> | reword <field>",
    "both_sides":"what the evidence on EACH side of the row's opening seam says (required on every item)",
    "checks":[{"check":"<your lens step number and name>","result":"<what you found, with the verse>"}],
    "suggested_fix":{"fact":"the fact to install","verse":"the verse it rests on"},
    "evidence":["<exact ref or byte quote>"]}],
 "target_answers":[{"target":"<the target string as given>","rows":["..."],"follows_disposition":true,"evidence":["..."]}],
 "tool_runs":[{"tool":"<tool or your script>","args":"...","rc":0,"result":"<status and counts>"}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"<your script and the witness files>"},
 "summary":{"supports":0,"challenges":0,"by_severity":{"high":0,"medium":0,"low":0}},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one lens on one cluster; candidate-only, non-authorizing research review"}
```

**THE FIELD NAMES ABOVE ARE THE CONTRACT AND THE LANDING TOOL ENFORCES THEM EXACTLY.** `role` is the string `primary_OL`; items are keyed `row_id`; the fact field is `claim`; `summary` uses `supports`, `challenges` and `by_severity`. `severity` takes `high`, `medium` or `low` and is present exactly when `verdict` is `challenge`. `attempt_id`, `execution_id` and `cluster` must equal this brief's exactly. One item per row in your cluster, no more and no fewer, each with a non-empty `claim`, a `tier` from the list, a non-empty `both_sides`, a non-empty `evidence` and **a `checks` list with one entry for every numbered step of your lens**. A row with several findings carries its gravest as the item and the rest inside `evidence`, each named. `summary` must equal the counts recomputed over `items`. `target_answers` carries exactly one entry for each target listed above (an empty list when none is listed). `tool_runs` names at least the validator suite run on your private copy and your own byte-collation script. `rows_file.sha256` must be `06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4`.

**THIN WORK IS REFUSED AT LANDING.** A support is a finding too: it states what you tested and what the bytes showed, by verse. A `checks` entry that only says "ok", "fine", "consistent" or the like, without the verse and the fact found, counts as missing. The landing tool measures this, re-collates every Greek run, and recounts.

## Budget

Keep to roughly 40 tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only: `attempt_id`, `execution_id`, `cluster`, `sources` (exact paths with the digest you took), `deliverable`, `deliverable_sha256`, `rows_reviewed`, `summary`, `changes_made_or_no_change`, `verification_evidence`, `unresolved_uncertainty`, `e19_selfreport`, `limit` ("accountable work summary; not chain of thought and not independent proof").

**Do not soften a challenge to make the round look clean, and do not manufacture one to look thorough.** A row that is right is supported with its reason.
