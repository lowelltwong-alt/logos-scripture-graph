# REVELATION CLOSE - LANE CK1B: THE BOSS RULING ON THE CLOSE-KIT PORT CK1 AND ITS TWO CHECKS (Fable BOSS, OW-42, OW-44)

Attempt `rev_close_kit_boss_ck1b_a1`. An Opus build lane (CK1) ported Romans' close kit to Revelation in a scratch
mirror: 10 install files, a shared-tool patch, a close-spec revision and an install plan. Its outputs and its brief are
pinned below, filed under `Rev/close/landed/CK1_e1/`. Two blind lanes then checked it on the same brief, as OW-44 rule 1
requires: CK1C1 on Fable and CK1C2 on Opus. Each read the port against Romans' files and ran it in its own mirror. Their
outputs are pinned below, filed under `Rev/close/landed/CK1C1_e1/` and `Rev/close/landed/CK1C2_e1/`.

Under OW-42 and OW-44 rule 2 you are the BOSS. The orchestrator does not rule. It applies what you rule, by guarded
edits, and byte-verifies the result. Your ruling decides whether CK1's files are installed as they are, installed with
your corrections, or sent back for rework.

## Already decided: apply these, do not re-rule them

The coordinating session ruled on CK1's own twelve decisions. Its record, quoted word for word: "CK1 decisions:
support-sample frame = 47 rows both first lenses read (sample 10; 4 L1-only rows listed outside the frame); ITEM25_ROWS
keep 84; E7 = DUTY: W5-001/W5-002 in ITEM25_ROWS + named question for the merged blind pair (Fable+Opus) = the blind
confirmation (record readers are not blind); make_merged_lanes.py patch to me; Rev twin of NQ-9 added."

It also ruled that the close spec changes in ONE edit: CK1's two close-spec pairs, plus `CARRIER_REL` set to
`campaign/grader_models.v4.json` and `CARRIER_GEN_REL` set to `campaign/gen_grader_models_v4.py`. Both are installed
and pinned below; the closer pinned below already reads their per-lane model map. The coordinator installs the
`make_merged_lanes.py` patch itself. The WEB-quote gate (5 flags) is fixed separately, by an orchestrator byte fix of two
rows and a Fable confirm lane. It is not this lane's to fix, and no kit file may weaken that gate.

## Your method: adjudication by evidence

1. List every finding either check lane raised, and every point where they disagree or where one found what the other
   did not. Rule each UPHELD or DISMISSED, with your reason. Where the evidence does not settle it, measure it yourself
   with a short script in a mirror, and say that you did. Never rule by majority or by which lane sounds surer.
2. For each UPHELD finding, give the remedy as an EXACT correction to one of CK1's files. Each correction is a find
   and replace that is unique in that file. A correction to INSTALL_PLAN.md may rewrite a whole step.
3. Also give exact corrections that carry out the decided items above where they change CK1's files:
   - the support frame and its 4 excluded rows, each listed by id with the reason;
   - W5-001 and W5-002 in ITEM25_ROWS, and a named question by which the merged blind pair grades their prose;
   - the NQ-9 twin: a question pinning `Rev/disputes.json` and Revelation's decision index;
   - the close-spec edit.
   Each named question's text is yours to write. Write it as a question a blind grader can answer from the pinned
   rows.
4. Apply all corrections in order, in your mirror. Then:
   - rerun every changed generator twice: the outputs must be byte-identical;
   - rebuild the four dry briefs: each must pass the pin check and the launch-message check on its own ruled model;
   - rerun the closer's dry run: no gate the uncorrected port met may become unmet.
   Report each result.
5. Judge the check lanes (OW-42 makes Fable check its subagents). Did each do what its brief asked? Is anything
   material checked by neither? A gap you find is yours to close or to name.
6. Give one ruling for CK1: `ACCEPT`, `ACCEPT_WITH_CORRECTIONS` or `REWORK`.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}

## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP.

Build your mirror under `OUT\mirror\M8\sp_durable`:
- copy from the pins whose use line says to copy them, and from the files that CK1's `work/proof_results.json`
  'copied' list names, by those exact paths;
- verify each copy's digest;
- run tools only there.
Set `PYTHONUTF8=1` for anything that prints Greek. Your scripts live in `OUT` and run from there with `python -B`. They
open pinned files read-only, by exact path. Never print a whole file of rows; print counts and short slices.

## Budget

About 70 tool calls.

## Pinned inputs

{{PINS}}

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 20 lines. Write it FIRST and rewrite it at the end. Give the ruling, the count of
   findings upheld and dismissed, and each result of step 4.
2. **`OUT\ruling.json`** with these keys:
   - `attempt_id`, `model`, `inputs_verified` (each pin's path and digest as you measured it);
   - `findings`: one entry per finding, keyed by lane and id, each with `ruled` (UPHELD or DISMISSED), `why`, `measured`
     (what you ran, if anything) and `remedy_ids`;
   - `disagreements`: each point where the lanes differ, and how you ruled it;
   - `corrections_in_order`: each `{id, file, find, replace, why}`, where `file` is the install path as CK1 wrote it
     (for example `Rev/review/append_close_row_rev.py`, or `INSTALL_PLAN.md`);
   - `expected_corrected_sha256`: for each corrected file, the sha256 of its LF bytes after every correction;
   - `mirror_results`: the step 4 results;
   - `check_lanes_judged`;
   - `ruling`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`.
3. **`OUT\corrected\`**: each corrected file at its install path, written with `newline="\n"`.

## E-19

Never run any existence check, listing, glob or recursive search outside your mirror. Every path you need is written
here: open each by that exact path. State in your final message that you ran no listing and no glob outside your
mirror.
