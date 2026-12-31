<!-- TEMPLATE-HEADER (build_review_launch.py strips this first line before rendering): ported 2026-12-09 by lane rom_review_tooling_r0_a1 from SP\Rev\review\BRIEF_PB.template.md. Changed: BOSS on claude-fable-5-2 by the owner's answer of 2026-12-09; two blind Opus lenses (no L1F); Romans strategy sections and rules; lexical outputs re-read where a lens rests on them. R2 (attempt rom_review_tooling_r2_a1, under the owner's third answer of 2026-12-09, owner_answers_2026-12-09c.md, which puts lens L2 on claude-fable-5-2): the §11 staffing note names each lens's model and the answers that put the BOSS and lens L2 on claude-fable-5-2; the binding-sections heading says the owner's answers. -->
# BOSS RULING BRIEF {{LANE}}: Romans part {{PART}} (M8_fable, Romans review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's letter to the Romans, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and rule on review findings about proposed reading-unit boundaries. The task is textual and literary review.

You are the BOSS for part {{PART}}: you rule on the blind lenses' findings and decide the part's verdict. You authored none of the rows and none of the findings. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) travels in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when its filter names only pinned files: give every call one exact file path. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`; the part validator and the suite start child processes, and without the variable a child could write bytecode under `SP\Rom\tools\`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. The one exception is the ruling applier `SP\Rom\review\apply_part_ruling.py`: RUN it in place and only with `--digest-only`, because it reads the part's rows from its own location under SP; so run, it writes nothing. From your own scripts you may IMPORT `SP\Rom\tools\rom_lib.py`; it binds `greek_lib.py` by its exact path, which you never run. Every other file is READ ONLY. Never pass `--write` to any tool.

## What you see

The part's rows at their digest, the two lens deliverables listed below (installed by receipt), the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files, the writer template's row contract, the lexical outputs listed below and the tools. You never see another part's reviews, any byte-fix record, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rom\review\` beyond the files named in PINNED INPUTS; `SP\Rom\freeze\`; every file under `M8\lexical_substrate\` that PINNED INPUTS does not name; the SBLGNT apparatus and the Swete reference directories under `greek_substrate\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## Your round

{{ROUND}}

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every tool on the copy. The rows' 23 fields are those of the writer template's OUTPUT section; the `span` field is `Rom.C.V-Rom.C.V` on the WEB face.

{{PART_FACTS}}

{{SEAM_CONTEXT}}

## Questions you are given, and must answer

These are the strategy plan's scrutiny targets that name this part, each with its own disposition, copied by script. Give one `target_answers` entry for each: does each row the target touches follow the disposition, and on what evidence? They are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

## The lens deliverables you rule on

{{LENS_INPUTS}}

## Round-1 orders

{{ORDERS}}

## The lexical outputs

{{LEXICAL}}

### Rules for reading these outputs (binding)

These rules restate what the layer tool's own BOSS (claude-fable-5-2) ruled the lens may rely on and must not
do. That ruling was made on another book's products, and its counts are not given here. The
tier in the table above ("producer's tier") is one word per output, chosen when the outputs were pinned: the layer
tool tiers each field, never a whole output, so that word is neither a ceiling nor a floor. lemma and parsing say
REPORTED because their lemma and parse content is copied from the editions (beside MEASURED alignment and twin
fields in parsing, and the SBLGNT Strong's numbers in lemma, INFERRED or UNRESOLVED); the concordance says INFERRED
because it groups SBLGNT words by INFERRED Strong's numbers.

1. Every field object carries its own `tier`, and its `src` and `key` where the layer records them (`twin` and
   `aligned` carry a `rule` instead; `lexeme_keys` and `contested_keys` are bare lists with no tier). That field is the
   authority, never a summary sentence of a manifest and never the table above. Never raise a tier.
2. A lexicon entry (Abbott-Smith, TBESG, LSJ) is stored whole and is that lexicon's claim, tier REPORTED, never a
   measurement. Period usage comes from the LSJ entries only. The layer writes no gloss of its own.
3. An INFERRED link may point you to an entry; alone it carries no boundary and no meaning claim. That covers an
   SBLGNT word's Strong's number and everything reached through it, the SBLGNT-side concordance, and a Hebrew link by
   a form key or under a lettered key. An `other_letter` LexicalIndex or BDB entry is not the lettered word's own
   entry.
4. Compare a Byzantine-side lemma with an SBLGNT-side lemma by lexeme key, or after NFC; never by bytes. A lemma
   difference after NFC is two editions' lemma conventions, not a textual difference between the witnesses.
5. Whenever a claim rests on a token's case, gender or number, read both twins' parses first. Where they differ, cite
   both and say they disagree; give neither as the parse. A tense or voice label that differs between the two parsing
   schemes is not a disagreement: no harmonisation is staged. An SBLGNT case held under `assumed_elements` is tier
   ASSUMED (the staged README lacks that case value): cite it as ASSUMED, never as REPORTED.
6. A contested number (`contested_keys`), an `alternative_parses` field or an UNRESOLVED field is never presented as
   the word's meaning or parse. A choice between candidates is your reading: say so, and tier it INFERRED. A word
   with `contested_keys` is in no concordance row under those candidates, and a candidate key that no word carries in
   `lexeme_keys` has no concordance row, so its lexicon entries are in no review output.
7. Never decode from the layer the set A parse code written as the three capitals H, E and B (it marks an
   untransliterated Hebrew word; 7 Byzantine tokens in Romans), and never borrow a code-table line that ends in it.
8. A concordance total is never the word's New Testament count, and the SBLGNT per-book figure is not the row's own
   count.
9. An absent Hebrew link is not "no Hebrew background": no tagged Hebrew or Septuagint text is staged. Moulton-Milligan,
   papyri and Old Testament usage counts are UNAVAILABLE from this layer.
10. A Hebrew link whose `ambiguous_by_letter` is true stores every lettered TBESH row for that number: say the
    homonym is not chosen, and choose none.
11. An Abbott-Smith entry whose `key` is K_AS_LEMMA_UNNUMBERED (matched by lemma form, with no G number) has
    REPORTED text but an INFERRED attachment to the word: never cite the attachment as REPORTED. In Romans
    this is G4412, G6074, G9577 and G20329 (MEASURED); they go to the Fable end review.

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief, with one exception: the model of every lane follows the owner's answers of 2026-12-09, which post-date the strategy)

### §5: the seam grades, and the rows of this part's parents and of the parent after them

{{STRAT5}}

### §8, whole

{{STRAT8}}

Note on §8 rule 2, outside the copy: in the rows the `span` field is written `Rom.C.V-Rom.C.V`, the schema form the writer template sets and the part validator enforces; rule 2's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

Note on §11, outside the copy: this round staffs the floor of two blind lanes on every part, a literary-form lens (L1) on claude-opus-5-5 and an original-language lens (L2) on claude-fable-5-2. §11's conditional third lane is not staffed: a third claude-opus-5-5 lane would be one correlated voice, so by §11's own condition the count falls to the floor of two, and the original-language order is L2's. §11's last sentence (every role on claude-opus-5-5) predates the owner's answers of 2026-12-09, which put the BOSS and lens L2 on claude-fable-5-2; neither difference is a finding against this brief.

## Ruling discipline

- Rule on EVERY finding id listed above, exactly once, in `rulings`. You may add an id only for a defect you find in the bytes yourself, prefixed `PB-`.
- Re-measure by script, against the witness, mark and lexical files, every byte fact a ruling relies on: a lens's evidence is REPORTED to you until you measure it. A lexical claim you cannot re-read from a pinned output line goes to `for_fable_end_review`.
- The two lenses are blind lanes of one model family: one correlated voice as to their prior (§11; the grader carrier's downgrade statement). A split between them is decided on the bytes and the binding strategy, never by count, and their agreement is not by itself proof.
- Byte, row and tier findings are ruled: a correction, a FIXUP order (round 1 only), or a dismissal. A tier word stronger than, or other than, its evidence (§8 rule 8, OW-18) is corrected when the exact correction is one you have re-measured; where you cannot correct it exactly, it goes to `for_fable_end_review` with the reason. Wording findings that change no fact go to `for_fable_end_review` (OW-40), never to a correction or an order.
- Each dismissal carries its reason, naming the bytes or the strategy rule it rests on.
- No ruling adjudicates a divided reading (§8 rule 7), selects a textual reading or tradition, makes a disputed passage's status a reason for a seam or against one (§8 rule 6), or lets a WEB-only feature drive a seam (§8 rule 3). Where a finding touches one, say so and route it to `for_fable_end_review`.
- A correction is exact: (`row_id`, `field`, `old`, `new`), where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field). Corrections apply in your order, each to the result of those before it. A correction never splits or merges rows and never changes `span`: the applier refuses a `span` correction, because moving a seam needs a writer (a FIXUP order in round 1, otherwise `for_fable_end_review`).
- A FIXUP order (round 1 only) is for a remedy that needs a writer: moving a seam, splitting or merging rows, or rewriting a rationale from the bytes. Each order names the row, the field or fields, the exact span(s) to change or the seam, the fact to install and the verse it rests on. The order set must be complete, because the part gets one fix-up execution (OW-40).
- `expected_rows_sha256_after`: for ACCEPT, the rows' digest above; for ACCEPT_WITH_CORRECTIONS, the digest of the rows after your corrections, computed by RUNNING `SP\Rom\review\apply_part_ruling.py --part {{PART}} --ruling <your draft ruling under work\> --digest-only` (it writes nothing); for FIXUP, null. The applier rewrites only a corrected row's line, as `json.dumps(row, ensure_ascii=False)`, and keeps every other line's bytes; the orchestrator then runs it for real, and the part validator must say GREEN on the result or nothing is accepted.

## Verdicts: {{VERDICTS}}

- ACCEPT: no correction and no order.
- ACCEPT_WITH_CORRECTIONS: at least one correction and no order.
- FIXUP: at least one order and no correction (fold any exact correction into the orders).

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rom_rp.txt` (or `Rom_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain. Never quote Greek from TOOLKIT.md, the strategy or a lexical output: they carry slices for their own use.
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
 "book":"Rom","lane":"{{LANE}}","part":"{{PART}}","model_ordered":"<the model your launch message names>",
 "rows_file":{"path":"<SP-relative path of the rows you ruled on, forward slashes>","sha256":"<the digest you hashed>"},
 "lens_inputs":[{"lane":"<L1 | L2>","path":"<SP-relative path>","sha256":"<the digest you hashed>"}],
 "verdict":"<one of: {{VERDICTS}}>",
 "rulings":[{"finding_id":"<id>","lane":"<lane>","disposition":"correction | fixup_order | dismissed | for_fable_end_review","ref":"<correction n or order id, or null>","reason":"..."}],
 "corrections_in_order":[{"n":1,"row_id":"<id>","field":"<field>","old":"<exact text or whole value>","new":"<replacement>","from_findings":["<ids>"],"reason":"..."}],
 "expected_rows_sha256_after":"<64 hex, or null for FIXUP>",
 "fixup_orders":[{"id":"FX-{{PART}}-01","row_id":"<id>","fields":["<field>"],"order":"...","exact_spans":["<exact text>"],"fact":"...","verse":"<C:V>","from_findings":["<ids>"]}],
 "dismissed":[{"finding_id":"<id>","lane":"<lane>","reason":"..."}],
 "for_fable_end_review":[{"finding_id":"<id>","lane":"<lane>","what":"...","why":"..."}],
 "target_answers":[{"target":"<the target as given>","rows":["<ids>"],"follows_disposition":true,"evidence":["..."]}],
 "verification":[{"claim":"...","how":"<script + input, or the exact bytes>","result":"confirmed | refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one BOSS ruling on one part; candidate-only, non-authorizing research"}
```

Every finding id appears once in `rulings`; each `dismissed` and `for_fable_end_review` entry has its `rulings` entry too. For ACCEPT both lists of changes are empty; the applier refuses a ruling whose corrections do not each match exactly once in order, or whose result is not at `expected_rows_sha256_after`.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `verdict`; the counts of corrections, orders, dismissals and end-review items; `expected_rows_sha256_after`; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
