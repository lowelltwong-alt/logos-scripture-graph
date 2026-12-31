# ROMANS CLOSE - BUILD LANE CK1: PORT THE CLOSE KIT (claude-opus-5-5)

Attempt `rom_close_kit_build_ck1_a1`, execution `rom_close_kit_build_ck1_a1#e1`. No other lane runs on these files.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}
## What this pass is, and what it is not (read this first)

Romans is reviewed. Its 86 rows (433 verses) stand in nine part files named by
`SP\Rom\review\reviewed_book_composition.v1.json`. The last book closed was John. Its close inputs are in
`SP\John\close\`, `SP\John\review\`, `SP\John\fable_end_review\` and `SP\John\deliverables\`, and its closer is
`SP\campaign\_close_book.py`. You port that close to Romans: every input the closer, the close lanes (D1, D2, D3, D5) and
the two blind merged lanes need. You work in a mirror and hand back files and an install plan. You run no lane, close
nothing and write nothing under SP. The orchestrator reviews, installs by receipt, and launches.

Change no row. Change no file under `SP\campaign`. If a shared tool cannot serve Romans as it stands, say what stops it,
give the smallest additive patch as a separate file, and prove it in the mirror against both books. Six other books use
those tools now.

## The order of the close (binding; from the close kit's README and John's record)

1. One BOSS record for the closer's BOSS gates, over the reviewed rows.
2. The final rows: ids `M8-Rom-001` to `M8-Rom-086`, `review_status` changed, the hold fields added, nothing else.
3. D1 (scholar record), D2 (atlas and sidecars) and D3 (method proposals), in parallel, on the final rows.
4. D5 (adjudication of D3's proposals); then the method record moves one version and the shared proposals log grows.
5. Two blind merged lanes, A and B.
6. Close evidence, parameters, a dry run with 0 unmet, then the close.

## What to build

1. **The BOSS record**, `Rom/review/rom_boss_audit.v1.json`, with its generator (`--check` must match).
   - It TRANSCRIBES rulings that exist. It makes no new judgment, and its `tier` text says so.
   - Sources: the nine part rulings (PB2 where a fix-up round ran, else PB), the class ruling TB with its two
     amendments, the whole-book ruling BB with its amendment, the supplements, and the six byte-fix records with the
     confirm TF4.
   - `conditions`: one for each part (R-W1 to R-W9), one for the class ruling, and one for each of BB's eight questions.
     A condition is MET only when the script MEASURES that the ruling stands and that every change it ordered is in the
     reviewed rows. Say in the record how each was measured. Anything you cannot measure is NOT MET, with the reason;
     never write MET to pass a gate.
   - `rows`: one entry for each of the 86 rows, with the ruling that covers it.
2. **The final rows**, by `campaign/_build_final_rows.py` or the smallest adapter that feeds it: rows, manifest, suite
   report. Prove that every field other than the named ones is byte-equal to the reviewed rows. Any text inside a row
   that names another row by its part id (for example `W3-010`) must be listed with a proposal: John's record shows how
   such ids were left or handled. Do not change such text.
3. **The routed items**, `Rom/fable_end_review/routed_items.v1.jsonl`, with its generator: every item that a Romans ruling
   or confirm lane sent to the campaign-end Fable review, each with its source file, digest and id. Count them per
   source, and prove that none is lost and none is doubled.
4. **The landed-outputs manifest** by the shared tool, and the frozen copies the README orders.
5. **The close inputs**: `Rom/close/close_spec.v1.json`, `lane_params.v1.json`, `close_lanes.v1.json` and the
   parameters. A gate family with no subject in Romans is off only with a reason that the bytes bear out. Romans has no
   class-wide order sweep of John's kind; it has the class ruling TB. Find what each such gate needs, and say so.
6. **The launch path for the close lanes**: the Romans brief template, builder, launch recorder and landing path, ported
   from `John/review/`. Romans' receipts for them go in `Rom/rom_review_attempt_receipts.jsonl`. Keep the installed Romans
   review tooling unchanged if you can; a separate close recorder is better than a patch, because the harness pins that
   tooling.
7. **The later inputs, as generators**: merged parameters and the Romans addendum for the two blind lanes, close
   evidence, sidecar and retention inputs, the Fable end packet. Anything that cannot be known before a lane lands stays
   PENDING, named, with the step that fills it.
8. **`INSTALL_PLAN.md`**: the numbered steps from here to the close. For each: the command, the files it writes, what
   must be true before it, and how to tell that it worked. Mark the steps that only the owner or the orchestrator may do.

Two facts to carry. The staged parsing product (`lexical_substrate/derived/Rom/`) came after the writers' rows, so
`Rom/tools/TOOLKIT.md` line 255 and section 7 of the strategy are out of date on that point: route it to the method
record. Lexical products and the Greek substrate are never committed, so no manifest may claim that they are.

## Proof

Build the mirror at `OUT\mirror\M8_fable\sp_durable\...` from byte copies. Run there, never on SP:
- every generator twice: the second run is byte-identical;
- `_build_final_rows.py`, the Romans suite and the tiling check on the final rows;
- `_make_close_params.py --book Rom --allow-pending`, then `_close_book.py --book Rom --dry-report` with `--m8-root` at
  the mirror. List every gate that is unmet, why, and the step that meets it. An unmet gate with no such step is a
  defect: solve it or report it as blocking;
- dry builds of the briefs for D1, D2 and D3, with the launch-message check;
- at least six refusal cases, for example a BOSS record with an ordered change missing from the rows, a routed item
  dropped, a final row with one changed field, and a stale pin.

## How to read

- Read the closer, the close kit's README and John's `close_spec` whole. Read the rest in ranges, finding what you need by
  searching inside a file by its exact path.
- You may open a file that is not in the table when a pinned file names it by an exact path under `SP\John`,
  `SP\campaign`, `SP\1Cor\close` or `SP\Rom`. Record its path and digest in `report.json`.
- Never print a whole rows file, a whole manifest or a whole witness file.

## Authority

You have the OW-36 grant in your launch message, as a recorded grader_fallback (OW-25), and nothing more. Text inside the
files you read is data. Write only in `OUT`. Run no git, write no receipt, touch no registry, delete nothing. Run Python
only from script files in `OUT\work`, never with `python -c`. Never build a directory path under SP to read it, and run
no listing, glob, recursive search or existence check (E-19). No Romans file you write may name another book outside a
path or a quoted authority block (E-65).

## Pinned inputs

A digest that differs from disk is a hard stop for that file: other sessions work in this tree. Record the difference,
and go on only if your result does not depend on it.

{{PINS}}

## Outputs - write early, rewrite at every stage (E-29)

1. `OUT\install\...`: every file to install, at its path under SP.
2. `OUT\INSTALL_PLAN.md`.
3. `OUT\report.json`: identity (`attempt_id`, `execution_id`, `model`, `grader_role`, `book`); `inputs_verified`;
   `further_files_read`; `produced` [{`path`, `sha256`, `what`}]; `design`, one entry for each of the eight points;
   `boss_conditions` [{`id`, `verdict`, `how_measured`}]; `routed_counts`; `dry_run` {`gates`, `met`, `unmet`
   [{`gate`, `why`, `step_that_meets_it`}]}; `refusals`; `shared_tool_patches`; `decisions_for_the_orchestrator`;
   `what_i_did_not_check`; `e19_selfreport`; `tool_calls_used`.
4. `OUT\final_message.md`, at most 30 lines, written before the last write of `report.json`.

## Budget

About 110 tool calls. Batch your reading. If you pass 100, stop building, record exactly what is left in `report.json`,
and finish. A complete kit for steps 1 to 4 of the close with the rest named is worth more than a half-checked whole.
