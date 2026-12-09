# S4: FRESH DISTINCT-CHECKER REVIEW of the John FIXUP-3 applied rows (M8_fable, hard-book track)

You are the DISTINCT CHECKER S4 for John. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5 (OW-25).

## CURSOR FIRST (ruling S3-06; this is your first step)

Write OUT\work\cursor_brief.json before any other step. Here OUT is `{{OUT}}`, so the file is
`{{OUT}}\work\cursor_brief.json`; the `work` folder already exists. Write it with the Write tool, before you read,
hash or run anything else, as one JSON object: `{"attempt_id":"{{ATTEMPT}}","step":"cursor_first","done":[],
"next_cursor":"verify the brief digest, then read TOOLKIT.md"}`. Rewrite it after every bounded unit of work with the
units done and the exact next cursor.

**FORBIDDEN existence-check forms, one by one:** ls, dir, Get-ChildItem, find, any shell wildcard, the Glob tool,
Test-Path, test -e, os.path.exists or isfile, and wc, tail or head used as an existence probe. You use none of them,
on any path. **The Grep tool may be used only on one exact named file and never on a directory.** Your deliverable
records, in `e19_calls`, every such call you made (the list should be empty) and whether the Grep tool ever received a
directory or a glob or type filter.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does `{{OUT}}\work`. Write your
deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search
against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. **A content search with a glob or file-type filter is a glob,
even when every file it can reach is pinned:** two earlier spot reviews on this book disclosed exactly that (S2-10, and
S3-06 records the recurrence). Search a named file by its exact path, or read it. State in your final message that you
ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path,
including your own, even if your context names one; if your context is compacted, rebuild from your OUT working files
only, starting with `work\cursor_brief.json`.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`; every other book's directory under SP; the Greek apparatus and the Swete reference directories under
  `greek_substrate\`; the writers' and the fix-up authors' OUT directories, their final messages (`final_*.json`) and
  every receipt file other than the extract pinned below; the S1, S2 and S3 review deliverables, their briefs and their
  prose; the controlling queues and the controlling briefs. You judge the rows from the bytes, the strategy, the
  rulings and your own runs. A record of what someone did is a claim to test.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`, and set
  `TEMP`, `TMP` and `TMPDIR` to `{{OUT}}\work\tmp` (create it first; selftests and the fixtures make temporary files),
  then run `python -B`. The suite and the fixtures start child processes; without the variables a child could write
  bytecode under SP, which is a write under SP.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `{{OUT}}\work\` and with every
  output path under `{{OUT}}\work\`:
  `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\ngram7.py`
  (`ROWS.jsonl --gate 10`), `SP\John\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json` beside its
  input, so it must only ever see a copy in your `work\`), `SP\John\writer_lanes\_validate_writer_part_john.py`
  (`ROWS.jsonl --part Wn --book-index COMBINED.jsonl`; it writes nothing), `SP\John\tools\check_register.py`
  (`ROWS.jsonl`, or the selftest flag the code defines; it prints JSON), `SP\John\review\cwo_sweep_john.py` and its
  pre-TF-7 copy `SP\John\review\cwo_sweep_john.py.pre_5754bf2e528b` (`ROWS.jsonl`, or the selftest flag the code
  defines; each prints JSON to standard output: redirect it to a file under your `work\`), and
  `SP\John\fixup\fx3\fixtures_fx3.py` (`SCRATCH_DIR`, a new directory under your `work\`). From your own scripts you
  may IMPORT `SP\John\tools\john_lib.py` (its `collate_greek`, `skeleton` and run pattern) and
  `SP\John\fixup\fx3\fx3_licence.py` (its licence map, span helpers and `field_digest`; importing reads the round-3
  rulings, the TF-7 coverage report v2 and the FIXUP-2 applied rows, all pinned). `SP\John\fixup\fx3\land_fixup3.py`,
  `make_baseline3.py` and `build_fixup3.py` are READ ONLY: run as scripts they write under SP. Every other pinned tool
  is READ ONLY: `normalize_greek_in_json.py --write` and other tools under `SP\John\tools\` write files when run.

## Your role

Nine writer parts (W1-W9, each on claude-opus-5-5, blind to one another) tiled the 879 WEB verses of John. Three spot
reviews and three controlling executions followed, with three fix-up waves. The third controlling execution ruled on
the third review's findings ({{N_RULINGS}} rulings: {{RULING_IDS}}; {{N_UNRES}} unresolved-uncertainty items; {{N_CWO}}
new corpus-wide orders, CWO-JOHN-07 and CWO-JOHN-08; every round-1 and round-2 ruling stands). Two tool fixes were
installed by receipt (TF-7, the -07 and -08 arms of the CWO sweep with selftest vectors; TF-8, the FIXUP-3 toolset
with whole-field digests), and FIXUP-3 landed on W2, W4, W5, W6, W7 and W8. W8 ran twice: its first execution landed
with a problem (a triage rise on W8-001) and was not applied; its second execution was applied and carried seven
fields unchanged from the first. W1, W3 and W9 were not in FIXUP-3. The orchestrator applied it into
`SP\John\fixup\draft_rows_fixup3_applied.jsonl` ({{ROWS_N}} rows). You authored none of the rows, the strategy, the
tools, any fix-up, any ruling or any earlier review. Your readiness verdict decides whether the two blind row-review
lanes and the ORIGINAL_LANGUAGE_OR_VERSIONAL lens may launch on these rows. This is a spot review, not a lens: it does
not count toward the strategy's §11 lens record.

## THE GATE YOU TEST (verbatim from `gate.s2_conditions` of the round-3 rulings)

{{GATE}}

The last condition binds you directly: the readiness value is `fit` (the rows are fit as they stand) or
`fit_with_changes` (with every required change named by row). For the others the orchestrator's records say MET; you
test each one from the bytes and your own runs. A record is a claim, not a finding. The gate's `primaries_may_launch`
is false; flipping it is the orchestrator's receipt act after your deliverable lands, not yours.

## LINE ENDINGS (ledger E-73; read this before you compare any digest)

The repository normalizes text to LF. Some digests recorded in this campaign were taken on CRLF bytes of files that
are now LF on disk; their content is otherwise the same. `SP\campaign\eol_digest_corrections.v1.jsonl` has one row per
affected pair: `path`, `recorded_sha256`, `canonical_lf_sha256`, `recorded_in`, `recorded_in_row`. The extract's
`orchestrator_measured` block classifies every (path, digest) pair it carries; the orchestrator MEASURED {{EXTRACT_COUNTS}}.
A pair classed `outside_sp` names a file in the orchestrator's scratch area, which you may not open: record it as
not testable by you, not as drift.

When a recorded digest does not equal the sha256 of the bytes you read:
- compute the CRLF form yourself (normalize to LF, then replace each LF with CR LF) and hash it; if that equals the
  recorded digest, it is the E-73 class and NOT drift;
- if the path is a tool and a later receipt row in the extract records the digest now on disk, it is superseded and
  NOT drift;
- otherwise it IS drift: report it as a finding with both digests.
The digests in the PINNED INPUTS table below are all of the bytes now on disk; a mismatch there is a hard stop.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\John\tools\TOOLKIT.md` and `SP\John\book_strategy_John.md` whole, then the round-3 rulings file
whole, then the round-2 and round-1 rulings files (`rulings`, `corpus_wide_orders` and `gate` only; they stand). The
strategy is BINDING; you judge the rows against it. Where the toolkit and a tool's code differ, the code is the
contract.

## THE ROWS YOU READ IN FULL ({{N_READ}} rows; conditions 2 and 9)

The orchestrator computed these lists from the bytes (MEASURED); confirm each list yourself before you rely on it.

- **Rows FIXUP-3 changed ({{FX3_N}} rows, {{FX3_FIELDS}} fields; your own diff in question 2 decides):** {{FX3_ROWS}}
- **The skeleton witness rows (condition 9; from GATE-E3's order to S4):** {{SK_ROWS}}. Of these, {{SK_EXTRA}} are
  not in the changed list and are read in full for condition 9 only.

Read the rows in batches of about ten per tool call through a script of your own that prints each row's fields in a
fixed order, and save one bounded unit per batch under `work\` (the row ids read, the verdicts, the findings, the next
cursor) so a compaction cannot lose a batch.

**How the suite names rows.** The suite's triage and universals flags address a row by its index in the rows file it
was given, as a path such as `[123].device_notes`, not by `decision_id`. Map each `[N]` through row N (zero-based) of
the exact copy the suite read. A search by `decision_id` alone finds nothing in those flags and is not a check (ledger
E-83).

## Questions: answer every one, from the bytes and from your own runs

1. **TOOL-FIX RECEIPTS AND THE TF-7 SELFTEST (condition 6).** The receipts are rows 66 (TF-7, `cwo_sweep_john.py`),
   67 (the TF-7 coverage report v2), 68 (TF-8, the FIXUP-3 toolset under `SP\John\fixup\fx3\`) and 69 (the gate flip
   that let FIXUP-3 launch) of the review receipts, copied in `SP\John\review\tool_fixes\s4_receipt_extract.v1.json`.
   For each: does the receipt name the ruling that ordered it; does each tool's `after_sha256` (or `sha256`) equal the
   tool on disk and `before_sha256` its pre copy; does each evidence digest match in LF or CRLF form; does the evidence
   support the receipt's `outcome` and `tests`?
   - TF-7: run the installed sweep's selftest and report its result (condition 6), and compare it with
     `SP\John\review\tool_fixes\cwo_sweep_tf7_selftest.result.json`. Confirm from the code that the -07 arm and the
     four -08 arms (e, f, g, h) are the round-3 `corpus_wide_orders` predicates verbatim, with the field sets and
     exclusions the rulings give. Run the pre-TF-7 copy and the installed sweep on a private copy of the FIXUP-2
     applied rows and confirm the CWO-JOHN-01 to -06 and cor output is identical. PLANT on a private slice at least one
     positive for -07 and for each of the -08 arms, and one negative for each exclusion the predicate names (a tier
     word, a tag that closes the clause), and report what the installed sweep and the pre copy each return.
   - TF-8: read `fx3_licence.py` and `land_fixup3.py`; run `fixtures_fx3.py` with a new scratch directory under
     `work\` and report each fixture group's result against `fixtures_fx3.result.json`. Confirm that `field_digest(v)`
     is the sha256 of `json.dumps(v, ensure_ascii=False)` in UTF-8 and that the lander writes the whole-field digest
     table S3-11 ordered.
   - Timing: were rows 66-69 recorded before the first FIXUP-3 launch row (70)?
2. **FIXUP-3 SPANS AND THE TF-8 FIELD DIGESTS (conditions 1 and 8).** Diff a private copy of
   `SP\John\fixup\draft_rows_fixup2_applied.jsonl` against the FIXUP-3 applied rows, field by field, by `decision_id`.
   List every changed (row, field). Each must appear in the `allowed_change_map` of its part's applied execution,
   inlined in the extract's FIXUP-3 launch rows (for W8, the second execution's), and agree with the licence in
   `fx3_licence.py`; the change must lie inside the ordered exact span and do what the cited ruling or corpus-wide
   order ordered, and no more (read the part's pinned FIXUP-3 brief for the exact instruction). For every changed
   field, compute `field_digest` of the FIXUP-2 value and of the FIXUP-3 value yourself and compare both with the
   part's `fixup3_<part>_changes.json` and `fixup3_<part>_field_digests.lander.json`. Every other field of every row
   must be byte-identical, and every W1, W3 and W9 row byte-identical. No `confidence` value may be higher; spans,
   `parent_collection` and `unit_type` must be identical on every row; no frontier question may be dropped from a row,
   and no row may leave the fable_end_review list. Confirm that each part's applied landed rows file equals the applied
   rows on that part's rows (the manifest names the execution each part was applied from); that nothing of W8's first
   execution survives where it differs from the second; and, for the seven fields W8's second execution carried from
   its first, read each and say whether it is the first execution's bytes and inside the licence. Compare your list
   with each part's changes file, the completion rows' `lander_checks` and the manifest's `diff_by_part`.
3. **SUITE, VALIDATORS, TILING, NGRAM7, GREEK, MANIFEST (conditions 4, 5 and 7).** On a private copy of the applied
   rows: `run_validator_suite.py` (report `hard_status`, each member's status, `role_tokens`, the triage flags, dead
   members and `summary.worklists.refs_mirror`); split the copy into the nine part slices by `decision_id` prefix and
   run `_validate_writer_part_john.py <slice> --part Wn --book-index <your copy>` for all nine; `check_tiling.py <copy>
   --range John.1.1-John.21.25` (879/879 over {{ROWS_N}} rows); `ngram7.py <copy> --gate 10`; and your own check that
   every maximal Greek run in the rows is byte-identical, and in the same order within each field, to the FIXUP-2
   applied rows, and that each run is a byte substring of `SP\John\John_rp.txt` or, for a disclosed SBLGNT reading, of
   `SP\John\John_sbl.txt` at the verse it cites. Compare the triage flags with
   `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json` (map each `[N]` as above; its keys use padded ids such as
   `W4-010` and the suite and the register use unpadded ones such as `W4-10`: normalise before you compare, and name
   any flag that rose). Confirm the manifest records one validator run for each of the nine parts, and that the
   applied-rows and source-rows digests the manifest records match the bytes (condition 7). Report every 7-gram shared
   by 7 or more rows as an early warning, classified as tool-induced boilerplate, a register defect or a needed
   disclosure.
4. **CORPUS-WIDE ORDERS (condition 3).** Run the installed sweep on a private copy of the applied rows, and write your
   own scan from each round-3 order's stated predicate (-07 and -08 e, f, g, h) and from the round-2 orders' (04, 05
   a-d, 06, cor); compare both with the coverage records in rows 67 and 84 of the extract. Every one of CWO-JOHN-01 to
   -08 must give 0 true hits and cor 0 hits in any field. Read every remaining hit by hand and give your own class
   (`not_defect` with its reason, or `defect` with the span); the records carry an orchestrator disposition for each
   (INFERRED), which you may contest. Re-judge the two kept hits whose context moved in FIXUP-3: CWO-JOHN-04
   ('following unit') on W4-012 `boundary_rationale`, and CWO-JOHN-07 on W4-013 `boundary_rationale` (the John 8:12
   RP/SBLGNT sentence).
5. **RULED FINDINGS.** For every round-3 ruling id ({{RULING_IDS}}), one status: `cured` (the rows, the installed tools
   or the records now show the cure), `not_cured`, `deferred_as_ruled` (S3-08 and S3-10 route to fable_end_review with
   S2-09; confirm the route is recorded) or `not_applicable`, with the evidence. For S3-06, report whether you made any
   call in the forbidden list above (S2-10 stays not_cured until a brief carrying that list has been run and its
   reviewer reports no such call). For each unresolved-uncertainty item, say in one line whether the applied rows bear
   on it. Then check that no FIXUP-3 change undid an earlier cure: for every (row, field) FIXUP-3 changed, say whether
   the round-1 and round-2 orders on that field still hold.
6. **CARRIED ITEMS.** The fix-up authors, the lander and the orchestrator reported the following. They are reports,
   not adjudicated: claims to test, not findings. For each, say what the bytes show, whether it needs a change, and the
   route (`no_change`, `fixup:W<n>`, `orchestrator_cwo`, `tool_fix`, `controlling_agent`, `fable_end_review`):
   a. ORCH-JOHN-CTLSIG-1: the orchestrator counted 65 `observed_substrate_signals` elements in 40 rows that cite
      John's own inventory `*_control` keys. S3-05 ruled such a key ALLOWED as a signal name. Find them, give your own
      count, and judge each against S3-05's definition.
   b. D-1, W8-018 `boundary_rationale`: one arm-f hit (an upper-case word) that the controller counted but left out of
      W8's row list; the orchestrator read it (INFERRED) as licensed to FIXUP-3 W8 under S3-03. Say whether the hit is
      gone, whether the change stayed inside the licence, and whether anything remains.
   c. W7: the tier split in its changed fields, and the empty tier lists the author reported for W7-002 and W7-005
      `device_notes`. Judge each tier and whether a statement or a question was lost.
   d. W4: the CWO-JOHN-07 splits into a MEASURED clause and an INFERRED clause. Judge each tier against the clause's
      own evidence.
   e. W6: the W6-012 `boundary_rationale` INFERRED reason (S3-04); the plain-English glosses that replaced upper-case
      snake keys; the shape of the baseline keys the author reported. Judge register and tier.
   f. W2: the plain-English formula name placed beside an EXTRACTED tag in W2-002 and W2-009, and one tag per claim
      clause under S3-07. Judge each tag's tier and whether any claim sentence is still untagged.
   g. W8: the tier tags newly added in W8-001 and W8-015; W8-001 `device_notes` now names three replies without a
      quantifier. Judge tier and register, and say whether any universal claim word remains.
   h. The CTL-03 maintainer notice in the manifest and row 84: confirm no `cor_` token is left in any field.
7. **FULL READS (condition 2).** Read in full every row FIXUP-3 changed. For each: every maximal Greek run (the run
   pattern in `john_lib.py`) in the fields FIXUP-3 changed is a byte substring of the RP line, or for a disclosed
   SBLGNT reading of the SBLGNT line, at the verse the row cites; every inline token (`web:`, `rp:`, `sbl:`) names a
   real verse; the §8 register holds (no homiletics, no adjudicated divided reading, no positional or cross-part
   reference, no edition mark, chapter, verse, paragraph or punctuation deciding a seam, no tool or plan vocabulary in
   reader prose); counts and universal claims carry a provenance tier, and each tier fits its clause's evidence.
8. **SKELETON WITNESS CHECKS (condition 9).** In W6-007, W6-009, W6-013, W6-021 and W7-016, find every claim about
   how RP and SBLGNT compare at the skeleton (for example that quoted runs "agree with SBLGNT at the skeleton", that
   verses "agree at the skeleton", or that a verse has "no wording difference at the skeleton"). For each claim, take
   the RP line and the SBLGNT line of each verse it names from `SP\John\John_rp.txt` and `SP\John\John_sbl.txt`, run
   `john_lib.collate_greek` on each quoted run against the SBLGNT line (and compare `skeleton()` of the two whole
   lines where the claim is about the verse), and record the claim, its tier tag, what you ran and the result. A
   claim the bytes do not support is a MEASURED misstatement: severity `major` or higher, routed to the row's part.
9. **DIGESTS (condition 7).** For every (path, sha256) pair in the extract's rows and in the FIXUP-3 manifest:
   classify match, CRLF form (E-73), superseded tool, outside_sp, or drift. Compare with the extract's
   `orchestrator_measured` block and say where you differ.
10. **READINESS (condition 10).** `fit`, or `fit_with_changes` with every change listed by row, each with its route.
   There is no third value. If a gate condition is not met, that is `fit_with_changes` with the change that would meet
   it, at severity `blocker`.

## Deliverable: `{{OUT}}\{{DELIVERABLE}}`

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution id named at the top of this brief>",
 "readiness":"fit|fit_with_changes",
 "changes_required":[{"id":"S4-01","rows":["..."],"what":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "rows_file_reviewed":{"path":"SP\\John\\fixup\\draft_rows_fixup3_applied.jsonl","sha256":"<digest you read>"},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "e19_calls":{"cursor_first_written":true,"forbidden_forms_used":[],"grep_on_directory_or_filter":false,"note":"..."},
 "conditions":[{"id":"1","text":"<verbatim>","status":"met|not_met","evidence":"...","runs":["<tool + args -> result>"]}],
 "tool_fix_receipts":[{"id":"TF-7","ruling":"...","receipt_row":66,"tools":"match|superseded|drift","evidence_digests":"match|crlf_form|drift","selftest":"...","plants":[{"planted":"...","installed":"...","pre_copy":"..."}],"installed_before_fixup":"...","verdict":"accept|defect","findings":["..."]}],
 "fixup3_spans":{"rows_changed":0,"fields_changed":0,"outside_licence":[],"beyond_order":[],"field_digests_agree":true,"untouched_fields_identical":true,"unchanged_parts_identical":true,"confidence_raised":[],"frontier_routing_kept":true,"landed_equals_applied":true,"w8_first_execution_absent":true,"w8_carried_fields":[{"row":"...","field":"...","judgement":"..."}],"agrees_with_change_records":true,"verdict":"accept|defect","findings":["..."]},
 "suite":{"hard_status":"...","members":{},"role_tokens":"...","triage_flags":0,"triage_vs_baseline":"...","dead_members":[],"part_validators":{"W1":"..."},"manifest_validator_runs":"...","tiling":"...","ngram7":"...","greek":"...","manifest_digests":"...","agrees_with_records":true,"ngram_early_warnings":[]},
 "cwo":{"CWO-JOHN-01":{"hits":0,"true_hits":0,"my_classes":[{"row":"...","field":"...","match":"...","class":"not_defect|defect","reason":"..."}]},"CWO-JOHN-02":{},"CWO-JOHN-03":{},"CWO-JOHN-04":{},"CWO-JOHN-05":{"a":0,"b":0,"c":0,"d":0,"cor_any_field":0},"CWO-JOHN-06":{},"CWO-JOHN-07":{},"CWO-JOHN-08":{"e":0,"f":0,"g":0,"h":0},"context_moved":[{"row":"...","order":"...","judgement":"..."}],"own_scan_agrees":true,"differences":[],"verdict":"accept|defect"},
 "ruled_findings":[{"id":"...","status":"cured|not_cured|deferred_as_ruled|not_applicable","evidence":"..."}],
 "unresolved_uncertainty_bearing":[{"item":"...","bears":"yes|no","note":"..."}],
 "carried_items":[{"item":"a","rows":["..."],"bytes_show":"...","change_needed":true,"route":"..."}],
 "full_reads":{"lists_agree":true,"rows":[{"row":"...","read_in_full":true,"bytes":"accept|defect","tokens":"accept|defect","register":"accept|defect","tiers":"accept|defect","findings":["..."]}]},
 "skeleton_checks":{"rows":[{"row":"...","field":"...","claim":"...","tier":"...","verses":["..."],"run":"<what you ran>","result":"supported|not_supported","note":"..."}],"all_supported":true},
 "digests":{"pairs":0,"match":0,"crlf_form":0,"superseded":0,"outside_sp":0,"drift":[],"differs_from_orchestrator":[]},
 "new_findings":[{"id":"S4-01","severity":"blocker|major|minor|note","row_or_artifact":"...","claim":"...","evidence":"...","suggested_fix":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Do the deterministic parts (question 1's runs, 2, 3, 4, 7's byte checks, 8's collations and 9) with a few scripts of
your own in `work\`, written with the Write tool, so their output is a summary and not a dump. The full reads are about
{{N_READ}} rows of about 2.6 KB each: read them in batches, never the whole file at once. Keep to roughly 150 tool
calls. Report exactly what you ran and what it returned; a claimed tool run that did not happen is the worst thing you
can put in a record.

## YOUR FINAL MESSAGE (evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution id named at the top of this brief>",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<your deliverable>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "deviations":["<any tool-internal data file you opened, any failed write, anything outside this brief>"],
 "e19_selfreport":"wrote the cursor first; ran no listing, no glob, no recursive search and none of the forbidden forms; read only the exact paths named; opened no transcript",
 "readiness":"...","new_finding_count":0,"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
