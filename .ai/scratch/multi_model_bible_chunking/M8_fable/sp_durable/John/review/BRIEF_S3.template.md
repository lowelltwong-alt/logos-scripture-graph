# S3: FRESH DISTINCT-CHECKER REVIEW of the John FIXUP-2 applied rows (M8_fable, hard-book track)

You are the DISTINCT CHECKER S3 for John. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5 (OW-25).

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists. Write your deliverable directly to
`{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. **A content search with a glob or file-type filter is a glob,
even when every file it can reach is pinned:** both earlier spot reviews on this book disclosed exactly that (ruling
S2-10 records the recurrence). Search a named file by its exact path, or read it. State in your final message that you
ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path,
including your own, even if your context names one; if your context is compacted, rebuild from your OUT working files
only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`; every other book's directory under SP; the Greek apparatus and the Swete reference directories under
  `greek_substrate\`; the writers' and the fix-up authors' OUT directories, their final messages (`final_*.json`) and
  every receipt file other than the extract pinned below; the S1 and S2 review deliverables, their briefs and their
  prose; the controlling queues. You judge the rows from the bytes, the strategy, the rulings and your own runs. A
  record of what someone did is a claim to test.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`, and set
  `TEMP`, `TMP` and `TMPDIR` to `{{OUT}}\work\tmp` (create it first; selftests and the fixtures make temporary files),
  then run `python -B`. The suite and the fixtures start child processes; without the variables a child could write
  bytecode under SP, which is a write under SP.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `{{OUT}}\work\` and with every
  output path under `{{OUT}}\work\`:
  `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\ngram7.py`
  (`ROWS.jsonl --gate 10`), `SP\John\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json` beside its
  input, so it must only ever see a copy in your `work\`), `SP\John\writer_lanes\_validate_writer_part_john.py`
  (`ROWS.jsonl --part Wn --book-index COMBINED.jsonl`; it writes nothing), `SP\John\tools\check_register.py` and its
  pre-TF-4 copy `SP\John\tools\check_register.py.pre_a2aa386f3752` (`ROWS.jsonl`, or the selftest flag the code
  defines; each prints JSON), `SP\John\review\cwo_sweep_john.py` and its pre-TF-5 copy
  `SP\John\review\cwo_sweep_john.py.pre_649b6c84a7ea` (`ROWS.jsonl`, or the selftest flag the code defines; each prints
  JSON to standard output: redirect it to a file under your `work\`), and `SP\John\fixup\fx2\fixtures_fx2.py`
  (`SCRATCH_DIR`, a new directory under your `work\`). From your own scripts you may IMPORT
  `SP\John\tools\john_lib.py` and `SP\John\fixup\fx2\fx2_licence.py` (its `licence()`, `part_licence()` and span
  helpers; importing reads the rulings and the TF-5 report, both pinned). `SP\John\fixup\fx2\land_fixup2.py`, its pre
  copy, `make_baseline.py` and `build_fixup2.py` are READ ONLY: run as scripts they write under SP. Every other pinned
  tool is READ ONLY: `normalize_greek_in_json.py --write` and other tools under `SP\John\tools\` write files when run.

## Your role

Nine writer parts (W1-W9, each on claude-opus-5-5, blind to one another) tiled the 879 WEB verses of John. S1 reviewed
the combined draft; a controlling execution ruled once; FIXUP-1 was applied; S2 reviewed the FIXUP-1 applied rows; a
second controlling execution ruled on S2's findings ({{N_RULINGS}} rulings: {{RULING_IDS}}; {{N_UNRES}}
unresolved-uncertainty items; {{N_CWO}} new corpus-wide orders, CWO-JOHN-04, -05 and -06; every round-1 ruling
stands). Three tool fixes were installed by receipt (TF-4 under S2-05, TF-5 for the new sweeps, TF-6 for the FIXUP-2
lander's scope), and FIXUP-2 landed on W1, W2, W3, W4, W5, W6, W7 and W9 (W2 in two executions: the first landed with
a problem and was not applied, the second was applied; W8 was not in FIXUP-2). The orchestrator applied it into
`SP\John\fixup\draft_rows_fixup2_applied.jsonl` ({{ROWS_N}} rows). You authored none of the rows, the strategy, the
tools, any fix-up, any ruling or any earlier review. Your readiness verdict decides whether the two blind row-review
lanes and the ORIGINAL_LANGUAGE_OR_VERSIONAL lens may launch on these rows. This is a spot review, not a lens: it does
not count toward the strategy's §11 lens record.

## THE GATE YOU TEST (verbatim from `gate.s2_conditions` of the round-2 rulings)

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

**Read first:** `SP\John\tools\TOOLKIT.md` and `SP\John\book_strategy_John.md` whole, then the round-2 rulings file
whole, then the round-1 rulings file (`rulings`, `corpus_wide_orders` and `gate` only; they stand). The strategy is
BINDING; you judge the rows against it. Where the toolkit and a tool's code differ, the code is the contract.

## THE ROWS YOU READ IN FULL ({{N_READ}} rows; conditions (b) and (g))

The orchestrator computed these lists from the bytes (MEASURED); confirm each list yourself before you rely on it.

- **S2-01's list ({{S201_N}} rows; copy it from the ruling S2-01 in the round-2 rulings and compare):** {{S201_ROWS}}
- **Rows FIXUP-2 changed ({{FX2_N}} rows; your own diff in question 2 decides):** {{FX2_ROWS}}
- **Union for condition (b): {{B_N}} rows.**
- **Condition (g), rows unchanged by FIXUP-1 and FIXUP-2 outside S1's and S2's samples ({{G_N}} rows):** {{G_ROWS}}.
  The orchestrator MEASURED {{G_N}} eligible rows, fewer than 15, so you read all of them and record the shortfall as
  MEASURED once your own computation agrees. Compute eligibility yourself: a row is unchanged when every field is
  byte-identical across `SP\John\writer\draft_rows_combined.jsonl`, the FIXUP-1 applied rows and the FIXUP-2 applied
  rows. S1's sample ({{S1_N}} ids): {{S1_SAMPLE}}. S2's untouched sample ({{S2U_N}} ids, copied by the orchestrator):
  {{S2U_ROWS}}.

Read the rows in batches of about ten per tool call through a script of your own that prints each row's fields in a
fixed order, and save one bounded unit per batch under `work\` (the row ids read, the verdicts, the findings, the next
cursor) so a compaction cannot lose a batch.

## Questions: answer every one, from the bytes and from your own runs

1. **TOOL-FIX RECEIPTS (condition (f)).** The receipts are rows 35 (TF-4, `check_register.py`), 36 (TF-5,
   `cwo_sweep_john.py`), 37 (the TF-5 coverage report), 38 (the gate flip that let FIXUP-2 launch) and 42 (TF-6,
   `land_fixup2.py` and `fixtures_fx2.py`) of the review receipts, copied in
   `SP\John\review\tool_fixes\s3_receipt_extract.v1.json`. For each: does the receipt name the ruling that ordered it;
   does each tool's `after_sha256` equal the tool on disk and `before_sha256` its pre copy; does each evidence digest
   match in LF or CRLF form; does the evidence support the receipt's `outcome` and `tests`?
   - TF-4: run the selftest of the pre copy and of the installed `check_register.py`; confirm the vector count rises
     by exactly one, the new vector is the one S2-05 ordered, recorded as a LIMIT (an expected miss), and the register
     output on a private copy of the FIXUP-1 applied rows is identical before and after.
   - TF-5: confirm from the code that each new arm is the corresponding `corpus_wide_orders` predicate verbatim, with
     the field sets the rulings give; run the pre copy and the installed sweep on a private copy of the FIXUP-1 applied
     rows and confirm the CWO-JOHN-01/-02/-03 output is identical; run the installed selftest; then PLANT on a private
     slice at least one positive for each of 04, 05a, 05b, 05c, 05d, cor and 06, and the negatives the receipt names
     ("this row's onset seam", "narrative_scene", "sliced by script"), and confirm the must-hit vector
     "(close seam, opening the following unit)" hits. Compare the first counts in rows 36 and 37 with your own run.
   - TF-6: read the lander and its pre copy and say whether the scope test now runs before the cor test and nothing
     else in the sweep rule changed; run `fixtures_fx2.py` with a new scratch directory under `work\` and report each
     fixture's result.
   - Timing: were rows 35-38 recorded before the first FIXUP-2 launch row (39), and row 42 before the first FIXUP-2
     completion row (43)? Did any landing before row 42 depend on the old scope?
2. **FIXUP-2 SPANS, CONFIDENCE, ROUTING (conditions (a) and (i)).** Diff a private copy of
   `SP\John\fixup\draft_rows_fixup1_applied.jsonl` against the FIXUP-2 applied rows, field by field, by `decision_id`.
   List every changed (row, field). Each must appear in the `allowed_change_map` of its part's applied execution,
   inlined in the extract's FIXUP-2 launch rows (for W2, the second execution's), and agree with
   `fx2_licence.licence()`; the change must lie inside the order's exact spans or named fields and do what the cited
   ruling or corpus-wide order ordered, and no more (read the part's pinned FIXUP-2 brief for the exact instruction).
   Every other field of every row must be byte-identical, and every W8 row byte-identical; spans, `parent_collection`
   and `unit_type` must be identical on every row. No `confidence` value may be higher. No frontier question may be
   dropped from a row, and no row may leave the fable_end_review list; `frontier_flag_considered` may change only where
   CTL-04 orders it (W9-005, to true). Confirm that each part's applied landed rows file equals the applied rows on that
   part's rows (the manifest names the execution each part was applied from), that nothing of W2's first execution
   survives where it differs from the second, and compare your list with each part's `fixup2_W<n>_changes.json`, the
   completion rows' `lander_checks` and the manifest's `diff_by_part`.
3. **SUITE, VALIDATORS, TILING, NGRAM7, GREEK, MANIFEST (conditions (d), (e), (h)).** On a private copy of the applied
   rows: `run_validator_suite.py` (report `hard_status`, each member's status, `role_tokens`, the triage flags, dead
   members and `summary.worklists.refs_mirror`); split the copy into the nine part slices by `decision_id` prefix and
   run `_validate_writer_part_john.py <slice> --part Wn --book-index <your copy>` for all nine; `check_tiling.py <copy>
   --range John.1.1-John.21.25`; `ngram7.py <copy> --gate 10`; the suite's `greek_normalize_dryrun` member and your own
   check that every Greek byte in the rows is unchanged from the FIXUP-1 applied rows. Compare the triage flags with
   `SP\John\fixup\fx2\triage_baseline_fixup1_applied.v1.json` (its keys use padded ids such as `W4-010`; the suite and
   the register use unpadded ones such as `W4-10`: normalise before you compare and say whether every count agrees).
   Confirm the manifest records one validator run for each of the nine parts with an output digest, and that every
   digest the manifest records matches the bytes it names. Report every 7-gram shared by 7 or more rows as an early
   warning, classified as tool-induced boilerplate, a register defect or a needed disclosure.
4. **CORPUS-WIDE ORDERS (condition (c)).** Run the installed sweep on a private copy of the applied rows, and write
   your own scan from each round-2 order's stated predicate; compare both with the coverage records in rows 37 and 58.
   Read every remaining CWO-JOHN-04 hit by hand and give your own class (a true hit is a positional or cross-unit
   reference the order forbids; a locating use the order exempts is not); 05 (all four arms), 06 and cor must have 0
   true hits, and cor 0 hits in any field. Read every remaining CWO-JOHN-01 and -02 hit and give your own class; the
   records carry each hit's disposition from the TF-5 report, an orchestrator disposition (INFERRED) you may contest.
   Re-judge the two kept hits whose context moved: CWO-JOHN-02 on W6-007 `device_notes` and CWO-JOHN-04 ('following
   unit') on W4-010 `boundary_rationale`.
5. **RULED FINDINGS.** For every round-2 ruling id ({{RULING_IDS}}), one status: `cured` (the rows, the installed tools
   or the records now show the cure), `not_cured`, `deferred_as_ruled` (S2-06, S2-08, S2-09 route elsewhere; confirm
   the route is recorded) or `not_applicable`, with the evidence. For S2-01, record per row `read_in_full: true` and any
   finding (question 7 holds the rows). For each unresolved-uncertainty item, say in one line whether the applied rows
   bear on it. Then check that no FIXUP-2 change undid a FIXUP-1 cure: for every (row, field) both fix-ups changed,
   say whether the round-1 order still holds.
6. **CARRIED ITEMS.** The fix-up authors, the lander and the orchestrator reported the following. They are reports,
   not adjudicated: claims to test, not findings. For each, say what the bytes show, whether it needs a change, and the
   route (`no_change`, `fixup:W<n>`, `orchestrator_cwo`, `tool_fix`, `controlling_agent`, `fable_end_review`):
   a. ORCH-JOHN-CTLSIG-1 (orchestrator, open): 12 `observed_substrate_signals` elements in 12 rows cite John's own
      `*_control` keys (`hora_any`, `semeion_any`, `heorte_any`, `amen_any`, `eimi_ego_inverted`). No ruling covers
      them and FIXUP-2 did not touch them. Find them, and judge them against CWO-JOHN-05 arm d's field set and the §8
      register.
   b. A generator finding recorded in row 37: the device-inventory builder emits the 15 `cor_control` formulae into
      the writers' formula pool, and the writer validator does not refuse them. Confirm from the code you may read and
      say whether the applied rows carry any trace.
   c. W2: CTL-05 ordered tier tags on claim sentences without one (W2-004, -005, -006, -009). Judge each new tag's tier
      against the claim's own evidence. W2's first execution added a universals flag (claim 'each', W2-014) and was not
      applied; its second execution reworded W2-014 to an EXTRACTED tag and disclosed that it digest-checked the
      strategy and the rulings without re-reading them. Judge W2's applied text against the strategy as if no one had.
   d. W4: the arm-a rewrites (book-plan wording) and their tier tags. Judge each tier.
   e. W1-006 and W1-009 keep grade C (REPORTED) and gained an INFERRED textual reason; W3's changed rows carry INFERRED
      reason clauses. Judge register and tier.
   f. W7: five `device_notes` spans under arm b; the author reported that four of the five stated no question, so none
      was invented. Judge whether each rewrite leaves an honest statement and whether a question was lost (condition
      (i)).
   g. Pre-existing CWO-JOHN-02 hits on W7-016 and W9-012 `boundary_rationale`, outside the FIXUP-2 licence. Class each
      and route it.
   h. W5-010 keeps the upper-case label 'FESTIVAL family' (not an arm-d hit). Judge it against the §8 register.
   i. W9: arm-b disclosures keep the pinned [ASSUMED] tier; W9-005's `frontier_flag_considered` set to true under CTL-04.
   j. The CTL-03 maintainer notice in the manifest and row 58: confirm no `cor_` token is left in any field.
7. **FULL READS (condition (b) and S2-01).** Read in full every row in the condition (b) union above. For each: every
   maximal Greek run (the run pattern in `john_lib.py`) in the fields FIXUP-2 changed is a byte substring of the RP
   line, or for a disclosed SBLGNT reading of the SBLGNT line, at the verse the row cites; every inline token (`web:`,
   `rp:`, `sbl:`) names a real verse; the §8 register holds (no homiletics, no adjudicated divided reading, no
   positional or cross-part reference, no edition mark, chapter, verse, paragraph or punctuation deciding a seam);
   counts and universal claims carry a provenance tier; for S2-01's rows, whatever S2-01's order asks.
8. **UNTOUCHED ROWS (condition (g)).** Read each condition (g) row in full. For each: `unit_type` and its evidence, the
   strategy's granularity and split guards, `strongest_rejected_alternative` is a real rival argued from the bytes, §8
   register, provenance tiers. You are a fresh reader; report what you find even if no earlier review raised it. State
   your eligibility count and whether the shortfall is MEASURED by you.
9. **DIGESTS (condition (h)).** For every (path, sha256) pair in the extract's rows and in the FIXUP-2 manifest:
   classify match, CRLF form (E-73), superseded tool, outside_sp, or drift. Compare with the extract's
   `orchestrator_measured` block and say where you differ.
10. **READINESS (condition (j)).** `fit`, or `fit_with_changes` with every change listed by row, each with its route.
   There is no third value. If a gate condition is not met, that is `fit_with_changes` with the change that would meet
   it, at severity `blocker`.

## Deliverable: `{{OUT}}\{{DELIVERABLE}}`

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution id named at the top of this brief>",
 "readiness":"fit|fit_with_changes",
 "changes_required":[{"id":"S3-01","rows":["..."],"what":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "rows_file_reviewed":{"path":"SP\\John\\fixup\\draft_rows_fixup2_applied.jsonl","sha256":"<digest you read>"},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "conditions":[{"id":"a","text":"<verbatim>","status":"met|not_met","evidence":"...","runs":["<tool + args -> result>"]}],
 "tool_fix_receipts":[{"id":"TF-4","ruling":"S2-05","receipt_row":35,"tools":"match|superseded|drift","evidence_digests":"match|crlf_form|drift","selftest":"...","plants":[{"planted":"...","installed":"...","pre_copy":"..."}],"installed_before_fixup":"...","verdict":"accept|defect","findings":["..."]}],
 "fixup2_spans":{"rows_changed":0,"fields_changed":0,"outside_licence":[],"beyond_order":[],"untouched_fields_identical":true,"w8_identical":true,"confidence_raised":[],"frontier_routing_kept":true,"landed_equals_applied":true,"w2_e1_absent":true,"fixup1_cures_kept":true,"agrees_with_change_records":true,"verdict":"accept|defect","findings":["..."]},
 "suite":{"hard_status":"...","members":{},"role_tokens":"...","triage_flags":0,"triage_vs_baseline":"...","dead_members":[],"part_validators":{"W1":"..."},"manifest_validator_runs":"...","tiling":"...","ngram7":"...","greek":"...","manifest_digests":"...","agrees_with_records":true,"ngram_early_warnings":[]},
 "cwo":{"CWO-JOHN-04":{"hits":0,"true_hits":0,"my_classes":[{"row":"...","field":"...","match":"...","class":"...","evidence":"..."}]},"CWO-JOHN-05":{"a":0,"b":0,"c":0,"d":0,"cor_any_field":0},"CWO-JOHN-06":{"hits":0},"CWO-JOHN-01":{"hits":0,"my_classes":[]},"CWO-JOHN-02":{"hits":0,"my_classes":[]},"context_moved":[{"row":"...","order":"...","judgement":"..."}],"own_scan_agrees":true,"differences":[],"verdict":"accept|defect"},
 "ruled_findings":[{"id":"...","status":"cured|not_cured|deferred_as_ruled|not_applicable","evidence":"..."}],
 "unresolved_uncertainty_bearing":[{"item":"...","bears":"yes|no","note":"..."}],
 "carried_items":[{"item":"a","rows":["..."],"bytes_show":"...","change_needed":true,"route":"..."}],
 "full_reads":{"lists_agree":true,"rows":[{"row":"...","read_in_full":true,"in":["s2_01","fx2_changed"],"bytes":"accept|defect","tokens":"accept|defect","register":"accept|defect","findings":["..."]}]},
 "untouched_rows":{"eligible_count":0,"shortfall_measured":true,"rows":[{"row":"...","verdict":"accept|defect","findings":["..."]}]},
 "digests":{"pairs":0,"match":0,"crlf_form":0,"superseded":0,"outside_sp":0,"drift":[],"differs_from_orchestrator":[]},
 "new_findings":[{"id":"S3-01","severity":"blocker|major|minor|note","row_or_artifact":"...","claim":"...","evidence":"...","suggested_fix":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Do the deterministic parts (questions 1's runs, 2, 3, 4, 7's byte checks, 8's eligibility and 9) with a few scripts of
your own in `work\`, written with the Write tool, so their output is a summary and not a dump. The full reads are about
{{N_READ}} rows of about 2.6 KB each: read them in batches, never the whole file at once. Keep to roughly 140 tool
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
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named; opened no transcript",
 "readiness":"...","new_finding_count":0,"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
