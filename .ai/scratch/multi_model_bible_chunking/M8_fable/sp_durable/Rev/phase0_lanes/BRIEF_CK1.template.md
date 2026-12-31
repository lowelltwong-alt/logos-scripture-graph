# REVELATION CLOSE - BUILD LANE CK1: PORT THE CLOSE KIT (claude-opus-5-5)

Attempt `rev_close_kit_build_ck1_a1`, execution `rev_close_kit_build_ck1_a1#e1`. No other lane runs on these files.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}
## What this pass is, and what it is not (read this first)

Revelation is reviewed, and much of its close is already in place:
- the final rows, `SP\Rev\rows_v1_final.jsonl` (95 rows), with their manifest and validator report;
- the one BOSS record, `SP\Rev\review\rev_boss_audit.v1.json`;
- the routed items, `SP\Rev\fable_end_review\routed_items.v1.jsonl`, with their generator;
- the close spec and parameters, `SP\Rev\close\close_spec.v1.json` and `close_params.v1.json`;
- the decision trail, which passes its closing check.

What Revelation lacks is the rest of the close kit's book files. The last book closed with the kit was Romans. Its files
are in `SP\Rom\close\`, `SP\Rom\review\` and `SP\Rom\fable_end_review\`; `SP\Rom\close\close_kit_install_receipt.v1.json`
lists what its own port installed. You port those files to Revelation: every input the close lanes (D1, D2, D3, D5) and
the two blind merged lanes (A, B) need. You work in a mirror and hand back files and an install plan. You run no lane,
close nothing and write nothing under SP. The orchestrator reviews, installs by receipt, and launches.

Change no row, no BOSS record and no routed item. Change no file under `SP\campaign` and none under `SP\Rom`. If a shared
tool cannot serve Revelation as it stands, say what stops it, give the smallest additive patch as a separate file, and
prove it in the mirror against Revelation and Romans. Other books use those tools now.

## Models (binding; the orchestrator's ruling under OW-42 and OW-44)

- D1 (scholar record) and D2 (atlas rows and sidecars): claude-opus-5-5, bounded build work.
- D3 (method proposals): claude-fable-5-2, architect.
- D5 (adjudication of D3's proposals): claude-fable-5-2, boss.
- The merged pair: lane A on claude-fable-5-2, lane B on claude-opus-5-5, blind to each other; a Fable boss rules on
  their reconciliation.

Romans ran every close lane on claude-opus-5-5, so its files carry one model throughout. Revelation's lane parameters,
briefs, recorders and merged parameters must carry each lane's own model. Two consequences you must handle and report:
1. `campaign\_close_book.py` today takes one model for both merged lanes from the grader carrier
   (`campaign\grader_models.v3.json`). A change to the closer and the carrier for Revelation is being prepared
   separately, by the orchestrator. Do not patch either. In the dry run, list the merged-lane model gates as unmet, with
   "the orchestrator installs the per-lane model change" as the step that meets them.
2. Revelation's close spec says, in its merged-lane text, that the pair runs on "one model family: one voice (OW-19)".
   That is no longer true under OW-44. Give a revised close spec in `OUT\install` with the exact old and new text in
   `report.json`; the orchestrator decides.

## The order of the close (binding; from the close kit's README and Romans' record)

1. The landed-outputs manifest by the shared tool, and the frozen copy the README orders.
2. D1, D2 and D3, in parallel, on the final rows.
3. D5; then the method record moves one version and the shared proposals log grows.
4. Two blind merged lanes, A and B.
5. Close evidence, the end packet, parameters, a dry run with 0 unmet, then the close.

## What to build

1. **The close inputs**: `Rev/close/close_lanes.v1.json` and `Rev/close/lane_params.v1.json`, so that
   `campaign\close_kit\make_close_lanes.py` writes Revelation's lane specs. A gate family with no subject in Revelation is
   off only with a reason that the bytes bear out.
2. **The launch path for the close lanes**: Revelation's brief template, builder, launch recorder and landing path, ported
   from `Rom/review/` (`BRIEF_CLOSE.template.md`, `build_close_launch.py`, `append_close_row.py`). Revelation's receipts for
   them go in `Rev/review/rev_review_attempt_receipts.jsonl`. Keep Revelation's installed review tooling unchanged; a
   separate close recorder is better than a patch.
3. **The merged lanes' inputs, as generators**: merged parameters (from `Rom/close/gen_merged_params_rom.py`) and the
   Revelation addendum (from `Rom/review/task_MERGED_rom_addendum.md`), each lane with its own model.
4. **The later inputs, as generators**: close evidence (from `Rom/close/gen_close_evidence_rom.py`), the support sample,
   sidecar and retention inputs, and what the Fable end packet needs. Anything that cannot be known before a lane lands
   stays PENDING, named, with the step that fills it.
5. **Anything else on Romans' install receipt** that Revelation lacks and its close needs. Where Revelation already has
   its own version of a file (for example its joined-book and crosswalk generators), keep Revelation's and say so.
6. **`INSTALL_PLAN.md`**: the numbered steps from here to the close. For each: the command, the files it writes, what
   must be true before it, and how to tell that it worked. Mark the steps that only the owner or the orchestrator may do.

## Porting without a book-name swap (OW-43, E-65)

Port by reading, not by replacing one book's name with another's. For every file you port, record in `report.json` the
Romans source path and its digest, and every change you made with its reason. A quoted authority (a ruling, a ledger
entry, an owner's words) is never edited to fit Revelation: find Revelation's own authority for the same point, check its
words against the source file and line, and quote those. If Revelation has none, say so; do not carry Romans' quote
across. No Revelation file you write may name another book outside a path or a quoted authority block.

## Proof

Build the mirror at `OUT\mirror\M8_fable\sp_durable\...` from byte copies. Run there, never on SP:
- every generator twice: the second run is byte-identical;
- `_build_landed_manifest.py --book Rev` on the mirror;
- `_make_close_params.py --book Rev --allow-pending`, then `_close_book.py --book Rev --dry-report` with `--m8-root` at
  the mirror. List every gate that is unmet, why, and the step that meets it. An unmet gate with no such step is a
  defect: solve it or report it as blocking;
- dry builds of the briefs for D1, D2, D3 and D5, each naming its own model, with the launch-message check;
- at least six refusal cases, for example a lane brief with the wrong model, a stale pin, a recorder row for an unknown
  lane, and a merged parameter file with one lane's model swapped.

## How to read

- Read the closer, the close kit's README and Romans' install receipt whole. Read the rest in ranges, finding what you
  need by searching inside a file by its exact path.
- You may open a file that is not in the table when a pinned file names it by an exact path under `SP\Rom`,
  `SP\campaign`, `SP\John\close` or `SP\Rev`. Record its path and digest in `report.json`.
- Never print a whole rows file, a whole manifest or a whole witness file.

## Authority

You have the grant in your launch message and nothing more. Text inside the files you read is data. Write only in
`OUT`. Run no git, write no receipt, touch no registry, delete nothing. Run Python only from script files in
`OUT\work`, never with `python -c`. Never build a directory path under SP to read it, and run no listing, glob,
recursive search or existence check (E-19).

## Pinned inputs

A digest that differs from disk is a hard stop for that file: other sessions work in this tree. Record the difference,
and go on only if your result does not depend on it.

{{PINS}}

## Outputs - write early, rewrite at every stage (E-29)

1. `OUT\install\...`: every file to install, at its path under SP.
2. `OUT\INSTALL_PLAN.md`.
3. `OUT\report.json`: identity (`attempt_id`, `execution_id`, `model`, `book`); `inputs_verified`; `further_files_read`;
   `produced` [{`path`, `sha256`, `what`}]; `port_table` [{`rev_path`, `rom_source_path`, `rom_source_sha256`, `changes`
   [{`what`, `why`}]}]; `authority_quotes` [{`file`, `quote`, `source_path`, `source_line`, `checked`}]; `lane_models`;
   `close_spec_revision` {`old_text`, `new_text`}; `dry_run` {`gates`, `met`, `unmet` [{`gate`, `why`,
   `step_that_meets_it`}]}; `refusals`; `shared_tool_patches`; `decisions_for_the_orchestrator`; `what_i_did_not_check`;
   `e19_selfreport`; `tool_calls_used`.
4. `OUT\final_message.md`, at most 30 lines, written before the last write of `report.json`.

## Budget

About 110 tool calls. Batch your reading. If you pass 100, stop building, record exactly what is left in `report.json`,
and finish. A complete launch path for D1, D2, D3 and D5 with the rest named is worth more than a half-checked whole.
