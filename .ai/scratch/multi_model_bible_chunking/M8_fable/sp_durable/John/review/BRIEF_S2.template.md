# S2: FRESH DISTINCT-CHECKER REVIEW of the John FIXUP-1 applied rows (M8_fable, hard-book track)

You are the DISTINCT CHECKER S2 for John. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5 (OW-25).

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists. Write your deliverable directly to
`{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. **A content search with a glob or file-type filter is a glob,
even when every file it can reach is pinned:** the spot review S1 on this book disclosed one Grep over the John
directory with a glob filter limited to three brief-named files, and that is the case this law forbids. Search a named
file by its exact path, or read it. State in your final message that you ran no listing and no glob. **Never open any
session or agent transcript, `.output` file or compaction summary path, including your own, even if your context names
one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`; every other book's directory under SP; the Greek apparatus and the Swete reference directories under
  `greek_substrate\`; the writers' and the fix-up authors' OUT directories, their final messages (`final_*.json`) and
  every receipt file other than the extract pinned below; the S1 review deliverable and its prose; the controlling
  queue. You judge the rows from the bytes, the strategy, the rulings and your own runs. A record of what someone did is
  a claim to test.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`, and set
  `TEMP`, `TMP` and `TMPDIR` to `{{OUT}}\work\tmp` (create it first; two checkers' selftests and the fixtures make
  temporary files), then run `python -B`. The suite and the fixtures start child processes; without the variables a
  child could write bytecode under SP, which is a write under SP.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `{{OUT}}\work\` and with every
  output path under `{{OUT}}\work\`:
  `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\ngram7.py`
  (`ROWS.jsonl --gate 10`), `SP\John\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json` beside its
  input, so it must only ever see a copy in your `work\`), `SP\John\writer_lanes\_validate_writer_part_john.py`
  (`ROWS.jsonl --part Wn --book-index COMBINED.jsonl`; it writes nothing), `SP\John\tools\check_register.py` and
  `SP\John\tools\check_universals.py` (`ROWS.jsonl`; each prints JSON), their pre-fix copies
  `SP\John\tools\check_register.py.pre_a15e558b89e2` and `SP\John\tools\check_universals.py.pre_227c5445e987` (same
  arguments), `SP\John\tools\run_validator_suite.py.pre_59d7db369247` (as the suite), `SP\John\review\cwo_sweep_john.py`
  (`ROWS.jsonl`; it prints JSON to standard output: redirect it to a file under your `work\`), and
  `SP\John\review\tool_fixes\fixtures_tf_john.py` (`--scratch DIR --out FILE.json`; `DIR` must be a new directory under
  your `work\`). You may import `SP\John\tools\john_lib.py` from your own scripts. Every other pinned tool is READ ONLY:
  `normalize_greek_in_json.py --write` and other tools under `SP\John\tools\` write files when run.

## Your role

Nine writer parts (W1-W9, each on claude-opus-5-5, blind to one another) tiled the 879 WEB verses of John; S1 reviewed
the combined draft; a controlling execution ruled on S1's findings once ({{N_RULINGS}} rulings, {{N_UNRES}}
unresolved-uncertainty items, {{N_CWO}} corpus-wide orders); three tool fixes (TF-1 for S1-03 and CWO-JOHN-01, TF-2 for
S1-04, TF-3 for S1-11) were installed by receipt; FIXUP-1 on W2, W3, W4, W5, W6, W7 and W8 landed (W4 in two
executions: the first landed with a problem and was not applied, the second was applied), and the orchestrator applied
it into `SP\John\fixup\draft_rows_fixup1_applied.jsonl` ({{ROWS_N}} rows). You authored none of the rows, the strategy,
the tools, any fix-up, any ruling or any earlier review. Your readiness verdict decides whether the two blind row-review
lanes and the ORIGINAL_LANGUAGE_OR_VERSIONAL lens may launch on these rows. This is a spot review, not a lens: it does
not count toward the strategy's §11 lens record.

## THE GATE YOU TEST (verbatim from `gate.s2_conditions` of the rulings)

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

**Read first:** `SP\John\tools\TOOLKIT.md` and `SP\John\book_strategy_John.md` whole, then the rulings file whole.
The strategy is BINDING; you judge the rows against it. Where the toolkit and a tool's code differ, the code is the
contract.

**S1's sampled rows (condition 11; copied from S1's `row_sample` by the orchestrator, {{S1_N}} ids):** {{S1_SAMPLE}}

## Questions: answer every one, from the bytes and from your own runs

1. **TOOL-FIX RECEIPTS.** The receipts are rows 7 (TF-1, `check_register.py`), 8 (TF-2, `run_validator_suite.py`) and
   9 (TF-3, `check_universals.py`) of the review receipts, copied in `SP\John\review\tool_fixes\s2_receipt_extract.v1.json`;
   row 10 is the gate flip that let FIXUP-1 launch. For each: does the receipt name the ruling that ordered it; does
   each tool's `after_sha256` equal the tool on disk and `before_sha256` its pinned pre copy; does each evidence digest
   match in LF or CRLF form; does the evidence support the receipt's `outcome` and `tests`? Re-run the fixture script
   yourself and compare with the recorded result. Then PLANT, on private slices, each with the pre copy and the
   installed tool: for TF-1, a sentence in which a pilcrow or sign is the agent of a boundary (use the verbs the ruling
   S1-03 adds, for example "tipped the decision") must flag `mark_as_agent` installed and not before, the same sentence
   with an "informs" clause must not flag, and "staged mark inventory" and "as C1 asks" must flag their classes; for
   TF-2, a slice with a known number of unmirrored in-window citations must report that number in
   `summary.worklists.refs_mirror` while `triage_flags` and `hard_red` keep their old definitions; for TF-3, confirm
   from the code and a run that the masks remove only the three exact phrases and the word "arrest", that a bare "only"
   elsewhere in the same sentence still flags, and that the refs label `rp:John.9.5 [WARRANT-rival:far] 9.4/9.5
   one-faced only` still flags. Were all three installed and the gate flipped before any FIXUP-1 launch (compare
   `recorded_at` of rows 7-10 with `launched_at` of the FIXUP-1 launch rows in the extract)?
2. **FIXUP-1 SPANS AND CONFIDENCE (conditions 3 and 8).** Diff a private copy of `SP\John\writer\draft_rows_combined.jsonl`
   against the applied rows, field by field, by `decision_id`. List every changed (row, field). Each must appear in the
   `allowed_change_map` of its part's applied execution, inlined in the extract's FIXUP-1 launch rows (for W4, the
   second execution's map), and the change must do what the cited rulings or corpus-wide orders ordered, and no more
   (read the part's pinned fix-up brief for the exact instruction). Every other field of every row must be
   byte-identical; spans, `parent_collection` and `unit_type` must be identical on every row. No `confidence` value may
   be higher than in the pinned draft. Report anything outside. Confirm that each part's applied landed rows file
   equals the applied rows on that part's rows (the manifest names which execution each part was applied from), and
   compare your list with each part's `fixup1_W<n>_changes.json`, the completion rows' `lander_checks` and the manifest.
3. **SUITE, VALIDATORS, TILING, NGRAM7, REFS, GREEK (conditions 1, 2, 4, 5, 7).** On a private copy of the applied
   rows: `run_validator_suite.py` (report `hard_status`, each member's status, `role_tokens`, the triage flags, dead
   members and `summary.worklists.refs_mirror`); then split your copy into the nine part slices by `decision_id` prefix
   and run `_validate_writer_part_john.py <slice> --part Wn --book-index <your copy of the applied rows>` for all nine;
   then run the suite on each slice and report `summary.worklists.refs_mirror` per part; `check_tiling.py <copy> --range
   John.1.1-John.21.25`; `ngram7.py <copy> --gate 10`; the suite's `greek_normalize_dryrun` member and your own check
   that every Greek byte in the rows is unchanged from the pinned draft or spliced from the witness. Compare with the
   manifest. Report every 7-gram shared by 7 or more rows as an early warning, classified as tool-induced boilerplate, a
   register defect or a needed disclosure.
4. **CORPUS-WIDE ORDERS (condition 6).** Read the {{N_CWO}} orders in `corpus_wide_orders` of the rulings. Run the pinned
   sweep on a private copy, and also write your own scan from each order's stated predicate; compare both with
   `SP\John\review\cwo_john_post_fixup1_report.v1.json` (and its baseline, `cwo_john_baseline_report.v1.json`) and explain
   any difference. Read every hit the post report lists by hand and give your own class; the report carries each hit's
   disposition from the baseline, a claim to test. Count `mark_as_agent` flags of the installed `check_register.py` on
   W8 rows. Two known limits, recorded by the orchestrator and NOT adjudicated: (a) the order's gap between mark and verb
   admits no dot, so a dotted verse citation between them is not reached; the orchestrator MEASURED 7 such sentences on
   the pinned draft, all in W8 (W8-002, W8-003, W8-005, W8-006, W8-007, W8-014, W8-017), inside the S1-02 rewrite: read
   each in the applied rows and judge it against the order's intent and the strategy; (b) the rulings call the
   not-defect noun uses ("close side", "mark inventory", a seam named as a position) a negative vector for TF-1, but the
   verbatim predicate flags them, so they remain register triage flags recorded not_defect; judge each remaining
   register flag on the applied rows.
5. **CLAIMS AND FLAGS PER PART (condition 9).** Run `check_universals.py` and `check_register.py` in three states: the
   pre-fix copy on the pinned draft, the installed tool on the pinned draft, the installed tool on the applied rows.
   Report `claims_seen` and `flag_count`, with flags per part by row (universals flags carry a 0-based `[i].field`
   path into the rows file; register flags carry a `decision_id` that may be unpadded, `W4-1` for `W4-001`). Compare with
   `SP\John\review\john_claims_flags_per_part.v1.json` and say where you differ.
6. **SCRUTINY TARGETS (condition 10).** Re-derive the ten scrutiny targets from section 7 of
   `SP\John\book_strategy_John.md`, verbatim, from the pinned bytes. For each: the rows that cover it, the rows you read
   in full there, and whether the applied rows meet what the strategy asks there.
7. **RULED FINDINGS.** For every ruling id in the rulings ({{RULING_IDS}}), one status: `cured` (the rows or the
   installed tools now show the cure), `not_cured`, or `not_applicable` (rejected, recorded only, or routed elsewhere),
   with the evidence. For each unresolved-uncertainty item, say in one line whether the applied rows bear on it.
8. **CARRIED ITEMS.** The fix-up authors and the lander reported the following. They are reports, not adjudicated:
   claims to test, not findings. For each, say what the bytes show, whether it needs a change, and the route
   (`no_change`, `fixup:W<n>`, `orchestrator_cwo`, `tool_fix`, `controlling_agent`, `fable_end_review`):
   a. W4's first execution landed with a problem (the lander MEASURED W4-019 universals 0 -> 1 from a new tag qualifier
      "[MEASURED: absent from the SBLGNT bytes]") while its author's report said universals 0; the second execution was
      applied. Confirm the applied W4 rows are the second execution's, none of the first's survives, and W4-019 is clean.
   b. The W4 change records' `tier` field allows only MEASURED or INFERRED, so retags to EXTRACTED were recorded with
      tier INFERRED; the second execution kept some INFERRED tags where the row now says EXTRACTED. Judge the row tags
      against the CWO-JOHN-02 remedy.
   c. W5-012 `strongest_rejected_alternative`: its licence entry has no spans list; the author used the span quoted in
      the brief. Check the change does exactly what the brief quotes.
   d. W7-014 `boundary_rationale` was licensed but left unchanged; judge whether the order required a change there
      (a regrade with no explanatory sentence).
   e. W7-015, a row left byte-identical, carries an informational `far_side_citations_detail` entry in the refs member.
   f. W3-006 `strongest_rejected_alternative` was rewritten under CTL-01 and CWO-JOHN-01; the tipping reason now carries
      an INFERRED tag. Judge register and tier.
   g. W2's two span changes added "(INFERRED)" tags in the new text. Judge.
   h. The W8 fix-up run was interrupted by a rate limit and resumed. Confirm W8's landed rows are complete and the change
      record agrees with your diff.
9. **CHANGED ROWS (condition 11, first half).** Read in full every row FIXUP-1 changed and list the ids. For each: every
   maximal Greek run (the run pattern in `john_lib.py`) in the changed fields is a byte substring of the RP line, or for
   a disclosed SBLGNT reading of the SBLGNT line, at the verse the row cites; every inline token (`web:`, `rp:`, `sbl:`)
   names a real verse; the §8 register holds in the new words (no homiletics, no adjudicated divided reading, no
   positional or cross-part reference, no edition mark, chapter, verse, paragraph or punctuation deciding a seam);
   counts and universal claims carry a provenance tier.
10. **UNTOUCHED ROWS (condition 11, second half).** At least 15 rows that no fix-up changed and that are not in S1's
   sample above, drawn across all nine parts W1-W9, chosen by a rule you state before you look. Read each in full and
   list the ids. For each: `unit_type` and its evidence, the strategy's granularity and split guards,
   `strongest_rejected_alternative` is a real rival argued from the bytes, §8 register, provenance tiers. You are a
   fresh reader; report what you find even if no earlier review raised it.
11. **DIGESTS.** For every (path, sha256) pair in the extract's rows and in the manifest: classify match, CRLF form
   (E-73), superseded tool, or drift. Compare with the extract's `orchestrator_measured` block and say where you
   differ.
12. **READINESS (condition 13).** `fit`, or `fit_with_changes` with every change listed by row, each with its route.
   There is no third value. If a gate condition is not met, that is `fit_with_changes` with the change that would meet
   it, at severity `blocker`.

## Deliverable: `{{OUT}}\{{DELIVERABLE}}`

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution id named at the top of this brief>",
 "readiness":"fit|fit_with_changes",
 "changes_required":[{"id":"S2-01","rows":["..."],"what":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "rows_file_reviewed":{"path":"SP\\John\\fixup\\draft_rows_fixup1_applied.jsonl","sha256":"<digest you read>"},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "conditions":[{"n":1,"text":"<verbatim>","status":"met|not_met","evidence":"...","runs":["<tool + args -> result>"]}],
 "tool_fix_receipts":[{"id":"TF-1","ruling":"S1-03","receipt_row":7,"tools":"match|superseded|drift","evidence_digests":"match|crlf_form|drift","fixture_rerun":"...","plant":{"planted":"...","installed":"...","pre_copy":"..."},"installed_before_fixup":"...","verdict":"accept|defect","findings":["..."]}],
 "fixup1_spans":{"rows_changed":0,"fields_changed":0,"outside_licence":[],"beyond_order":[],"untouched_fields_identical":true,"confidence_raised":[],"landed_equals_applied":true,"agrees_with_change_records":true,"verdict":"accept|defect","findings":["..."]},
 "suite":{"hard_status":"...","members":{},"role_tokens":"...","triage_flags":0,"dead_members":[],"part_validators":{"W1":"..."},"refs_mirror_per_part":{"W1":0},"tiling":"...","ngram7":"...","greek":"...","agrees_with_records":true,"ngram_early_warnings":[]},
 "cwo":{"CWO-JOHN-01":{"hits":0,"open_row_defect":0,"hits_read_by_hand":0,"my_classes":[{"row":"...","field":"...","class":"...","evidence":"..."}]},"CWO-JOHN-02":{"hits":0,"open_row_defect":0,"my_classes":[]},"CWO-JOHN-03":{"hits":0},"w8_mark_as_agent":0,"dotted_gap_sentences":[{"row":"...","judgement":"..."}],"register_flags_judged":[{"row":"...","class":"...","judgement":"..."}],"differences":[],"verdict":"accept|defect"},
 "claims_flags":{"universals":{"<state>":{"claims_seen":0,"flag_count":0,"per_part":{}}},"register":{},"agrees_with_report":true,"differences":[]},
 "scrutiny_targets":[{"target":"<verbatim>","rows":["..."],"read_in_full":["..."],"verdict":"accept|defect","findings":["..."]}],
 "ruled_findings":[{"id":"...","status":"cured|not_cured|not_applicable","evidence":"..."}],
 "unresolved_uncertainty_bearing":[{"item":"...","bears":"yes|no","note":"..."}],
 "carried_items":[{"item":"a","rows":["..."],"bytes_show":"...","change_needed":true,"route":"..."}],
 "changed_rows":[{"row":"...","fields":["..."],"bytes":"accept|defect","tokens":"accept|defect","register":"accept|defect","findings":["..."]}],
 "untouched_sample":{"selection_rule":"...","rows":[{"row":"...","verdict":"accept|defect","findings":["..."]}]},
 "digests":{"pairs":0,"match":0,"crlf_form":0,"superseded":0,"drift":[],"differs_from_orchestrator":[]},
 "new_findings":[{"id":"S2-01","severity":"blocker|major|minor|note","row_or_artifact":"...","claim":"...","evidence":"...","suggested_fix":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Do the deterministic parts (questions 2, 3, 4, 5, 9's byte checks, 11 and the sample selection) with a few scripts of
your own in `work\`, written with the Write tool, so their output is a summary and not a dump. Keep to roughly 110 tool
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
