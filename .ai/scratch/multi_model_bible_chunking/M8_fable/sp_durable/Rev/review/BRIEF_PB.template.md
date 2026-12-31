# BOSS RULING BRIEF {{LANE}}: Revelation part {{PART}} (M8_fable, Revelation review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, the book of Revelation, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and rule on review findings about proposed reading-unit boundaries. The task is textual and literary review.

You are the BOSS for part {{PART}}: you rule on the blind lenses' findings and decide the part's verdict. You authored none of the rows and none of the findings. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**HARD STOP (outside OUT):** never write outside `{{OUT}}`. Every command uses absolute paths; a background job sets its own folder inside the job and never relies on the shell's current folder. Never run any harness, test or tool from its installed folder: copy it into `{{OUT}}\work\` and run the copy. The one exception is a tool that the PINNED INPUTS mark RUN: run it by its exact pinned path, never a copy of it, and only as GOVERNANCE below orders, with every output path inside `{{OUT}}`. If you find that anything was written outside `{{OUT}}`, stop at once, write nothing more, and report the exact paths in your final message.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. The one exception is the ruling applier `SP\Rev\review\apply_part_ruling.py`: RUN it in place and only with `--digest-only`, because it reads the part's rows from its own location under SP; so run, it writes nothing. From your own scripts you may IMPORT `SP\Rev\tools\rev_lib.py`. Every other file is READ ONLY. Never pass `--write` to any tool.

## What you see

The part's rows at their digest, the lens deliverables listed below (installed by receipt), the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see another part's reviews, the cross-book lens, any byte-fix record, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rev\review\` beyond the files named in PINNED INPUTS; `SP\Rev\freeze\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

{{WORD_STUDY}}## Your round

{{ROUND}}

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every tool on the copy.

{{PART_FACTS}}

{{SEAM_CONTEXT}}

## Questions you are given, and must answer

These are the strategy plan's scrutiny targets that name this part, each with its own disposition, copied by script. Give one `target_answers` entry for each: does each row the target touches follow the disposition, and on what evidence? They are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

## The lens deliverables you rule on

{{LENS_INPUTS}}

## Round-1 orders

{{ORDERS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief)

### §8, whole

{{STRAT8}}

Note on §8 rule 1, outside the copy: in the rows the `span` field is written `Rev.C.V-Rev.C.V`, the grammar the writer brief's row schema sets and the part validator enforces; rule 1's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding; the wording difference is recorded for the strategy's next version.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

## Ruling discipline

- Rule on EVERY finding id listed above, exactly once, in `rulings`. You may add an id only for a defect you find in the bytes yourself, prefixed `PB-`.
- Re-measure by script, against the witness and mark files, every byte fact a ruling relies on: a lens's evidence is REPORTED to you until you measure it.
- The lenses are decorrelated voices (OW-44), not a vote: a split between them is decided on the bytes and the binding strategy, never by count (strategy §11).
- The two Greek lenses, L2 and L2O, run on different model families and each re-checked every grammar, lemma and meaning claim of every row against the installed layer (`layer_recheck`). Rule on every `CONFLICTS` record of both, and on every point where L2 and L2O disagree: a finding one gives and the other does not on the same row and field, different verdicts on the same claim, or different readings of the same layer row. Re-measure each against the part's word-study extract by script and record it in `layer_rulings`; what the LAYER RULES send to the end review goes to `for_fable_end_review`, and both lenses' `end_review` entries are carried into your own `end_review`.
- Byte, row and tier findings are ruled: a correction, a FIXUP order (round 1 only), or a dismissal. A tier word stronger than, or other than, its evidence (§8 rule 3, OW-18) is corrected when the exact correction is one you have re-measured; where you cannot correct it exactly, it goes to `for_fable_end_review` with the reason. Wording findings that change no fact go to `for_fable_end_review` (OW-40), never to a correction or an order.
- Each dismissal carries its reason, naming the bytes or the strategy rule it rests on.
- No ruling adjudicates a divided reading, selects a textual reading or tradition, identifies a figure (§8 rule 5) or moves a seam on an allusion (§8 rule 8). Where a finding touches one, say so and route it to `for_fable_end_review`.
- A correction is exact: (`row_id`, `field`, `old`, `new`), where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field). Corrections apply in your order, each to the result of those before it. A correction never splits or merges rows and never changes `span`: the applier refuses a `span` correction, because moving a seam needs a writer (a FIXUP order in round 1, otherwise `for_fable_end_review`).
- A FIXUP order (round 1 only) is for a remedy that needs a writer: moving a seam, splitting or merging rows, or rewriting a rationale from the bytes. Each order names the row, the field or fields, the exact span(s) to change or the seam, the fact to install and the verse it rests on. The order set must be complete, because the part gets one fix-up execution (OW-40).
- `expected_rows_sha256_after`: for ACCEPT, the rows' digest above; for ACCEPT_WITH_CORRECTIONS, the digest of the rows after your corrections, computed by RUNNING `SP\Rev\review\apply_part_ruling.py --part {{PART}} --ruling <your draft ruling under work\> --digest-only` (it writes nothing); for FIXUP, null. The applier rewrites only a corrected row's line, as `json.dumps(row, ensure_ascii=False)`, and keeps every other line's bytes.

## LAYER RULES

The items below are copied by script from the original-language layer's Fable boss ruling (X1R2B): what a lens may rely on, then what a lens must not do, each item one bullet in the ruling's order. Two rules follow them; the first carries the owner's answer.

### A lens may rely on

- AFTER install, by pinned digest only: words 18be8aac1fe8bb69cb71a9267acbd9c70b7de76cc86e81c7fe7843e2abc0301d, lemmas 7fb2192df755201e0cc2af46210706f0c7ecbf4f1d4a6ce9ee8f6516257c34b9, manifest 307139d0e84781a0a881e105df46842fb46d8f1d032d0be03e63db627a2031ef, tool 152665497ee20deb68d2d326590d2cd09adad21b6543f7fa8e3a870f9709f0bc. The words and lemmas digests are those two blind lanes rebuilt; B1 and B2 do not change them.
- Tier REPORTED: for the Byzantine witness, each word's Strong's number, parse code, lemma and TEGMC decode, with the alternative parse where recorded; for the SBLGNT witness, each word's MorphGNT lemma, raw parse code and README decode, except the case element of the 9 case-V tokens (ASSUMED).
- Tier REPORTED: the lexicon entries (Abbott-Smith, TBESG, LSJ) of a lemma row, stored whole. What a lexicon says is that lexicon's claim, never a measurement. Period usage: LSJ entries only.
- Tier MEASURED: the twin of each token under rule W1 (9374 pairs), and the set A New Testament concordance by Strong's number (first parse only).
- Tier INFERRED: an SBLGNT word's Strong's number, the entries and glosses reached through it, the set B concordance, the 4 suffix-rule decodes, Hebrew links by a form key (1117 + 246), and every LexicalIndex or BDB entry under a lettered Hebrew key (60 elements). An INFERRED link may point a reader to an entry; alone it carries no boundary and no meaning claim.
- Hebrew, tier REPORTED: links by K_HEB_STRONG on a number with no letter (1411 items; where ambiguous_by_letter is true every lettered TBESH row is stored and the lens says the homonym is not chosen), and the TBESH rows of the 20 upper-case lettered numbers by K_HEB_USTRONG_TBESH (every row of the publisher's uStrong column, the dStrong-equal row marked).
- Each link's own tier, key and aug_relation fields, which are the authority over any summary sentence in the manifest.

### A lens must not

- Must not read the manifest's tiers.INFERRED sentence as the complete list of INFERRED links: it omits the 60 lettered-key LexicalIndex and BDB links. Read each element's own link.
- Must not treat an other_letter LexicalIndex or BDB entry (24 elements, 23 pairs under 19 keys) as the lettered word's own entry, nor a no_aug or same_letter one as more than an INFERRED pointer.
- Must not compare a Byzantine-side lemma with an SBLGNT-side lemma by bytes: compare by lexeme key, or after NFC as the manifest declares; and must not read a lemma difference after NFC (177 pairs) as a textual difference between the witnesses: it is two editions' lemma conventions.
- Must not give one witness's parsing as the parse where the twin's decoded case, gender or number differs: at the 18 twin pairs of unit_02_parse_disagreements.json (three in Rev 5:6) cite both parsings and say they disagree. Whenever a claim rests on a token's case, gender or number, read both twins' parse first.
- Must not count tense or voice label differences between the two parsing schemes as disagreements without a declared harmonisation (none is staged).
- Must not present an INFERRED link, a contested number (62 tokens, 13 pairs) or an UNRESOLVED field as the word's meaning, nor choose between contested candidates without saying the choice is the reviewer's reading.
- Must not decode HEB or N-NPM-S (18 Byzantine tokens) from the layer, nor borrow TEGMC's '-HEB' lines.
- Must not read either concordance total as the word's New Testament count, nor the set B per-book figure as the row's own SBLGNT count (they differ on 48 rows).
- Must not treat a gloss as the layer's own (it writes none), nor an absent Hebrew link as 'no Hebrew background' (262 unresolved; no tagged Hebrew or Septuagint text is staged), nor cite Moulton-Milligan, papyri or Old Testament usage counts from this layer (UNAVAILABLE).
- Must not use the X1 or X1R products, nor the landed X1R2 manifest bf17db1a, once the fixed build is installed.

### The two rules

- Parse disagreements (owner's answer to X1R2B's question, verbatim: "Lens rule + end review (Recommended)"): where the two editions parse an identical form differently, cite both parsings, say they disagree, and choose neither. List each such token in the deliverable's `end_review` field; the list goes to fable_end_review.
- Abbott-Smith attachments: an Abbott-Smith entry whose key is K_AS_LEMMA_UNNUMBERED carries REPORTED text but an INFERRED attachment (the link is a lemma-form match; the installed layer stamps one tier on the whole entry). Never cite the attachment as REPORTED. Such rows go to fable_end_review.

## Verdicts: {{VERDICTS}}

- ACCEPT: no correction and no order.
- ACCEPT_WITH_CORRECTIONS: at least one correction and no order.
- FIXUP: at least one order and no correction (fold any exact correction into the orders).

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rev_rp.txt` (or `Rev_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each finding is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"Rev","lane":"{{LANE}}","part":"{{PART}}",
 "rows_file":{"path":"<SP-relative path of the rows you ruled on, forward slashes>","sha256":"<the digest you hashed>"},
 "lens_inputs":[{"lane":"<L1 | L1F | L2 | L2O>","path":"<SP-relative path>","sha256":"<the digest you hashed>"}],
 "verdict":"<one of: {{VERDICTS}}>",
 "rulings":[{"finding_id":"<id>","lane":"<lane>","disposition":"correction | fixup_order | dismissed | for_fable_end_review","ref":"<correction n or order id, or null>","reason":"..."}],
 "corrections_in_order":[{"n":1,"row_id":"<id>","field":"<field>","old":"<exact text or whole value>","new":"<replacement>","from_findings":["<ids>"],"reason":"..."}],
 "expected_rows_sha256_after":"<64 hex, or null for FIXUP>",
 "fixup_orders":[{"id":"FX-{{PART}}-01","row_id":"<id>","fields":["<field>"],"order":"...","exact_spans":["<exact text>"],"fact":"...","verse":"<C:V>","from_findings":["<ids>"]}],
 "dismissed":[{"finding_id":"<id>","lane":"<lane>","reason":"..."}],
 "for_fable_end_review":[{"finding_id":"<id>","lane":"<lane>","what":"...","why":"..."}],
 "layer_rulings":[{"lane":"<L2 | L2O | both>","row_id":"<id>","claim":"<the claim's field and exact text>","what":"CONFLICTS | DISAGREEMENT","ruling":"upheld | dismissed | for_fable_end_review","finding_ids":["<ids>"],"reason":"<the layer rows re-measured, by id or key>"}],
 "end_review":[{"rule":"parse_disagreement | abbott_smith_attachment","row_id":"<id>","tokens":["<word-row id>"],"from":["<lane>"],"what":"..."}],
 "verification":[{"claim":"...","how":"<script + input, or the exact bytes>","result":"confirmed | refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one BOSS ruling on one part; candidate-only, non-authorizing research"}
```

Every finding id appears once in `rulings`; each `dismissed` and `for_fable_end_review` entry has its `rulings` entry too. For ACCEPT both lists of changes are empty; the applier refuses a ruling whose corrections do not each match exactly once in order, or whose result is not at `expected_rows_sha256_after`.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `verdict`; the counts of corrections, orders, dismissals and end-review items; `expected_rows_sha256_after`; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
