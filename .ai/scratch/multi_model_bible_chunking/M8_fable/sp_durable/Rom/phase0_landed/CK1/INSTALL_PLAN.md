# Romans close: install plan (CK1)

Run from `SP` unless a step says otherwise, with `PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1`. Every `--write` is create-only and
every generator has `--check`, which must print `MATCH`. `[O]` = only the orchestrator. `[OWNER]` = only the owner. `K` = `campaign/close_kit`.
`PARAMS` = `python -B campaign/_make_close_params.py --book Rom --allow-pending`. The digests are what the mirror gave; they hold on SP if the inputs are unchanged.

## Step 0. Install
| # | command or act | writes | precondition | it worked when |
|---|---|---|---|---|
| 0.1 [O] | Answer the decisions in `report.json` (`decisions_for_the_orchestrator`) | nothing | none | D-1 to D-4 are answered |
| 0.2 [O] | Run `campaign/_inflight_pin_guard.py` for the three shared tools of 0.4 | nothing | no live brief pins them | CLEAR for each |
| 0.3 [O] | Copy the 15 files of `OUT\install\sp_durable\Rom` to the same paths under `SP\Rom`, never over an existing file | 15 new files | the digests in `report.json` | each copy has its digest; CR count 0 |
| 0.4 [O] | Apply `OUT\patches\*.diff` (or the whole files beside them) | `campaign/_close_book.py`, `K/ruling_duties.py`, `K/land_merged_lanes.py` | 0.2; before-digests in `report.json` | after-digests in `report.json` |

`close_lanes.v1.json` is a seed. Later steps append to it. Never install it again.

## Step 1. The BOSS record and what rests on the rulings
| # | command | writes | precondition | it worked when |
|---|---|---|---|---|
| 1.1 [O] | `python -B Rom/close/gen_reviewed_book_joined.py --write` | `Rom/close/reviewed_book_joined.v1.jsonl`, `.manifest.json` | D-1 yes | rows `e65cded2...` |
| 1.2 [O] | `python -B Rom/close/gen_row_id_crosswalk.py --write` | `Rom/close/row_id_crosswalk.v1.json` | 1.1 | `fb0e6d00...`, 21 references |
| 1.3 [O] | `python -B Rom/review/gen_rom_boss_audit.py --write` | `Rom/review/rom_boss_audit.v1.json` | rulings unchanged | 18 of 18 met, `c604ecaf...` |
| 1.4 [O] | `python -B Rom/fable_end_review/gen_routed_items_rom.py --write` | `Rom/fable_end_review/routed_items.v1.jsonl` | 1.2 | 95 raw, 9 merged, 86 written, `c48333d8...` |

## Step 2. Final rows
| # | command | writes | precondition | it worked when |
|---|---|---|---|---|
| 2.1 [O] | `PARAMS` | `Rom/close/close_params.v1.json` | step 1 | it names its pending pins |
| 2.2 [O] | `python -B campaign/_build_final_rows.py --book Rom --from sp_durable/Rom/close/reviewed_book_joined.v1.jsonl --written <STAMP> --boss-rows e1=86,0 --holds "<text>" --write`. Text used in the mirror: "No row is held. Every question a ruling sent to the campaign-end review is in Rom/fable_end_review/routed_items.v1.jsonl; the items are questions, not holds." | `Rom/rows_v1_final.jsonl`, `.manifest.json` | 2.1 | rows `07660ca8...` (the manifest digest moves with the stamp) |
| 2.3 [O] | **From `SP\Rom`**: `python -B tools/run_validator_suite.py rows_v1_final.jsonl` | `rows_v1_final.jsonl.validator_report.json` | 2.2 | `hard_status` GREEN. Run from SP, the report names `Rom/rows...` and the parity record turns RED |
| 2.4 [O] | `python -B Rom/tools/check_tiling.py Rom/rows_v1_final.jsonl --range Rom.1.1-Rom.16.24` | nothing | 2.2 | GREEN, 433 of 433 |
| 2.5 [O] | `PARAMS`; `python -B campaign/_cwo_parity.py --book Rom` | `Rom/cwo/cwo_parity.rows_v1_final.json`, `Rom/cwo/cwo_sweep.json` | 2.3 | GREEN, residual 0 |
| 2.6 [O] | `python -B Rom/close/gen_support_sample_rom.py --write` | `Rom/close/support_sample.v1.json` | 2.2 | frame 56, sample 12 |
| 2.7 [O] | `python -B K/retain_scratch_outputs.py` (see its `--help`) for landed outputs that stand only in scratch; then `python -B campaign/_build_landed_manifest.py --book Rom --write` | `Rom/close/rom_landed_outputs_manifest.v1.json` | this lane's completion row is recorded | read `not_matching`: each entry is a scratch-only work file or a loss to repair |
| 2.8 [O] | `cp -n` that file to `Rom/close/rom_landed_outputs_manifest.frozen_for_close_lanes.v1.json` | the frozen copy | 2.7 | `cmp` is silent |
| 2.9 [O] | `PARAMS`, then `python -B campaign/_close_book.py --book Rom --next-book Rev --acf item22 --dry-report <scratch DIR>` | a scratch folder | 2.8 | no unmet gate outside the list in `report.json` |

## Step 3. D1, D2, D3 in parallel
| # | command | writes | precondition | it worked when |
|---|---|---|---|---|
| 3.1 [O] | `python -B K/make_close_lanes.py --params Rom/close/lane_params.v1.json --expect-before <sha of close_lanes> --lanes D1,D2,D3` | `Rom/review/lane_spec_D*.json`, `close_lanes.v1.json` | 2.8 | it prints the new table digest |
| 3.2 [O] | per lane: `python -B Rom/review/build_close_launch.py --spec lane_spec_D1.json` (add `--dry-run` first) | `Rom/review/BRIEF_D1.md`, `launch_message_D1.txt`, the lane's OUT | 3.1 | both checks say MATCH, no gap |
| 3.3 [O] | Launch with the message file's text, then `python -B Rom/review/append_close_row.py launch --lane D1 --agent-id ID --launched-at T --recorded-at T --sent-file F` | one receipt row | 3.2; prelaunch gate | before and after digests printed |
| 3.4 [O] | At landing: `append_close_row.py complete --lane D1 --out DIR --tokens N --tool-uses N --duration-ms N --outcome-file F --recorded-at T` | one receipt row | the result file | every deliverable is at its digest |
| 3.5 [O] | `python -B K/install_close_outputs.py --result R --out DIR --map NAME=REL ...`: raw outputs to `Rom/close/landed/D1_e1/` (D2, D3 alike); then scholar record to `Rom/scholar_record/`, D2's files to `Rom/deliverables/` and `Rom/sidecar_src_rom.jsonl` | the named files | 3.4 | each shipped generator's `--check` says MATCH |

## Step 4. D5, the method record, the shared proposals log
| # | act | writes | precondition | it worked when |
|---|---|---|---|---|
| 4.1 [O] | `make_close_lanes.py ... --lanes D5`, then 3.2 to 3.5 for D5 | D5 spec, brief, rows, `Rom/close/landed/D5_e1/` | D3 installed | as step 3 |
| 4.2 [O] | Move the method record one version by its own generator; append this book's proposals to the shared log | `BIBLE_CHUNKING_METHOD.v<N+1>.md`, its generator and check, `method_change_proposals.v1.jsonl` | 4.1; **re-read the highest version first: five other books write it too** | `check_method_record.py` passes; the log grew by this book's rows only |
| 4.3 [O] | Put in that version: the parsing product (`lexical_substrate/derived/Rom`) was staged after the writers' rows, so `Rom/tools/TOOLKIT.md` ("No morphology layer is staged") and section 7 of the strategy were true for the writers and are out of date | the same version | with 4.2 | the sentence is there. Do not say that the lexical or Greek substrate is committed |
| 4.4 [O] | Rebuild the landed manifest as a new frozen file, `...frozen_for_merged_lanes.v1.json`; write `Rom/close/merged_texts.v1.json` with `item21` and `item23_tail` | 2 files | 4.2 | 5.1 has nothing pending |

## Step 5. Two blind merged lanes
| # | command | writes | precondition | it worked when |
|---|---|---|---|---|
| 5.1 [O] | `python -B Rom/close/gen_merged_params_rom.py --method-version <N+1> --write` | `Rom/close/merged_params.v1.json` | step 4 | `pending` and `open_ruling_duties` are empty |
| 5.2 [O] | `python -B K/make_merged_lanes.py --params Rom/close/merged_params.v1.json --expect-before <sha>` | two lane specs, two tasks, the table | 5.1; patch `ruling_duties.py` | it prints both lanes |
| 5.3 [O] | 3.2 to 3.4 for MERGED_A and MERGED_B, launched together; keep the result files as `Rom/review/MERGED_A_result.json` and `_B_` | briefs, rows, results | 5.2 | both land; neither brief names the other lane's OUT |
| 5.4 [O] | `python -B K/land_merged_lanes.py` (see its `--help`) | `Rom/merged_close/...`, `Rom/rom_merged_close_attempt_receipts.jsonl` | 5.3; patch `land_merged_lanes.py` | the landing manifest names both lanes |
| 5.5 [O] | If a lane returns a factual byte error: one fix and one blind confirming lane (OW-40 rule 3), then rebuild from step 1 | as needed | 5.4 | the rebuilt chain is GREEN |

## Step 6. Evidence, dry run, close
| # | command | writes | precondition | it worked when |
|---|---|---|---|---|
| 6.1 [O] | Write `Rom/close/close_evidence_inputs.v1.json` (items 16, 18, 19; item 16 from `campaign/_book_close_status_ow12.py --count-closed Rom --next-book Rev`); then `python -B Rom/close/gen_close_evidence_rom.py --write` | 2 files | 5.4 | nothing pending |
| 6.2 [O] | Rebuild the landed manifest (the old one moved aside, not overwritten), then `PARAMS` | manifest, params | all receipt rows are in | only the evidence and packet pins may wait |
| 6.3 [O] | `python -B campaign/gen_fable_end_packet.py --book Rom --write` | `Rom/fable_end_review/Rom_fable_end_packet.v1.json` | sidecars, landed manifest | 52 rows, 86 items; `--check` MATCH |
| 6.4 [O] | `python -B campaign/_make_close_params.py --book Rom` (no `--allow-pending`), then the dry run of 2.9 | params; a scratch folder | 6.1 to 6.3 | **0 unmet** of 78 |
| 6.5 [O] | `python -B campaign/_close_book.py --book Rom --close --acf item22 --next-book Rev` (OW-37 point 3) | chunks, sidecars, shared feeds, retention file, completion receipt, progress, model manifest | 6.4 says 0 unmet; D-4 answered; no other book closing | the tool's own post-check |
| 6.6 [O] | Commit, push, PR and status update under the standing close order; leave out the substrate, transcripts and scratch | git | 6.5 | the owner gets the update |
| 6.7 [OWNER] | The public README change needs the owner's own word each time | README | 6.5 | the owner said so |
