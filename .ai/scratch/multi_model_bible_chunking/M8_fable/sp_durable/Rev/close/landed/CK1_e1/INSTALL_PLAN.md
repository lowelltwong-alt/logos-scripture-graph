# Revelation close: install plan (CK1, rev_close_kit_build_ck1_a1#e1)

Candidate-only and NON-AUTHORIZING. `OUT` = `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1`.
Run every command from SP (`...\M8_fable\sp_durable`) with `PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 python -B`. **[ORCH]** = only the
orchestrator; **[OWNER]** = only the owner (or the coordinator they name). Every write to SP goes through the pin guard
(`campaign/_inflight_pin_guard.py`) and a receipt; run guard_all after every launch row (a launch row naming a missing brief pins every book).
Step numbers are the ones the generators print as `filled_at_step`.

0. **[ORCH] Check CK1.** OW-42/OW-44: one Fable and one Opus blind check of this output; a Fable boss rules. Read `report.json`
   `decisions_for_the_orchestrator` first. Worked when: the boss ruling accepts or names fixes.
1. **[ORCH] Install the files** in `OUT\install\` at the same paths under SP, byte for byte (`report.json` `produced` gives each digest):
   `Rev/close/close_lanes.v1.json`, `Rev/close/lane_params.v1.json`, `Rev/close/gen_support_sample_rev.py`, `Rev/close/gen_close_evidence_rev.py`,
   `Rev/close/gen_merged_params_rev.py`, `Rev/review/BRIEF_CLOSE.template.md`, `Rev/review/build_close_launch_rev.py`,
   `Rev/review/append_close_row_rev.py`, `Rev/review/task_MERGED_rev_addendum.md`. Before: none of them exists on SP (all are new);
   pin guard CLEAR. Worked when: each re-hash equals `produced`; write an install receipt. Kept unchanged: Revelation's
   `close/gen_reviewed_book_joined_rev.py`, `close/gen_row_id_crosswalk_rev.py` and all installed review tooling.
2. **[ORCH] Confirm the method record version.** `lane_params.v1.json` names `BIBLE_CHUNKING_METHOD.v10.md` (INFERRED). If another version
   is current, change that one value before step 5. Worked when: the named file is the newest method record.
3. **[ORCH decides] Revise the close spec.** `python -B campaign/close_kit/set_spec_text.py --spec Rev/close/close_spec.v1.json --expect-before
   bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f --pairs OUT\close_spec_pairs.json --dry-run`, then without `--dry-run`.
   Writes: `Rev/close/close_spec.v1.json` (facts TEXT and LANES change). Worked when: sha256 = the digest of `OUT\install\Rev\close\close_spec.v1.json`
   (a42964288a73...). Then `python -B campaign/_make_close_params.py --book Rev --allow-pending` (writes `Rev/close/close_params.v1.json`).
4. **[ORCH] Landed manifest and its frozen copy.** `python -B campaign/_build_landed_manifest.py --book Rev --write`, then copy
   `Rev/close/rev_landed_outputs_manifest.v1.json` byte for byte to `Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json`.
   Worked when: `--check` says MATCH and `not_matching` is understood (on the mirror it was 608, because the mirror held no landed files).
5. **[ORCH] Close lane specs.** `python -B campaign/close_kit/make_close_lanes.py --params Rev/close/lane_params.v1.json --expect-before
   <sha256 of Rev/close/close_lanes.v1.json as installed>` (first with `--dry-run`). Writes `Rev/review/lane_spec_{D1,D2,D3,D5}.json` and four
   table rows. Worked when: the printout names the four lanes and the new table digest.
6. **[ORCH] Build, launch and record D1, D2, D3 (in parallel; at most 3 in flight).** For each lane:
   `python -B Rev/review/build_close_launch_rev.py --spec lane_spec_<L>.json` (dry first with `--dry-run --scr <dir>`). Writes
   `Rev/review/BRIEF_<L>.md` and `launch_message_<L>.txt`. Worked when: `brief_pin_check` MATCH, `launch_message_check` MATCH, gaps [], and
   `model`/`agent_model` = D1, D2 claude-opus-5-5/opus, D3 claude-fable-5-2/fable. Launch with the message file's exact text and that Agent
   model (Fable launches only after a probe and under the 80% rule, OW-42 point 5, OW-44 point 3). Record:
   `python -B Rev/review/append_close_row_rev.py launch --lane <L> --agent-id <id> --model-ordered <model> --agent-model <word>
   --launched-at <T> --recorded-at <T> --sent-file <the file sent> --expect-before <receipts sha>`.
7. **[ORCH] Land D1, D2, D3.** Record completion (`append_close_row_rev.py complete ... --model-actual` only if the usage block names it), then
   install by receipt: the scholar record to `Rev/scholar_record/` (the four SCHOLAR_FILES), the feed, sidecar and generators to
   `Rev/deliverables/` and `Rev/sidecar_src_rev.jsonl`, D3's files to `Rev/close/landed/D3_e1/`. Worked when: each generator's `--check`
   says MATCH with default paths.
8. **[ORCH] D5.** Build (`--spec lane_spec_D5.json`; it pins D3's landed files, so it cannot be built before step 7), launch on
   claude-fable-5-2, record, land to `Rev/close/landed/D5_e1/`.
9. **[ORCH] Method record moves one version; the shared proposals log grows** (as in the books before). Write
   `Rev/deliverables/method_change_proposals.Rev.adjudicated.jsonl`, `Rev/close/method_proposals_shared_append.v1.json` and
   `Rev/close/merged_texts.v1.json` (`{"item21": ..., "item23_tail": ...}`). Run `python -B Rev/close/gen_support_sample_rev.py --write`
   (writes `Rev/close/support_sample.v1.json`; `--check` MATCH). **[ORCH decides]** both lenses (frame 47, sample 10) or L1 alone (frame 51).
10. **[ORCH] Merged lane inputs.** Install the additive patch `OUT\shared_tool_patches\campaign\close_kit\make_merged_lanes.py` (shared tool;
    Romans equivalence proven, `report.json` `shared_tool_patches`). Rule on the open ruling duty (E7, f498c99689fc) and enter it in
    `gen_merged_params_rev.py` NO_DUTY or carry it. Copy the live landed manifest to `Rev/close/rev_landed_outputs_manifest.frozen_for_merged_lanes.v1.json`.
    `python -B Rev/close/gen_merged_params_rev.py --method-version <N> --draft`, then `--write` (writes `Rev/close/merged_params.v1.json`),
    then `--verify` (VERIFIED: lane A claude-fable-5-2, lane B claude-opus-5-5). Then
    `python -B campaign/close_kit/make_merged_lanes.py --params Rev/close/merged_params.v1.json --expect-before <table sha>`.
    Worked when: the table rows MERGED_A/MERGED_B name their own models in `role`.
11. **[ORCH] Build, launch and record MERGED_A (claude-fable-5-2) and MERGED_B (claude-opus-5-5)**, blind to each other, with steps 6's commands.
12. **[ORCH] Land the pair.** `python -B campaign/close_kit/land_merged_lanes.py --params Rev/close/merged_params.v1.json` (dry first). Writes
    `Rev/merged_close/lane_{a,b}_e1/`, `Rev/merged_close/landing_manifest.v1.json`, `Rev/rev_merged_close_attempt_receipts.jsonl`.
13. **[ORCH] Fable boss on the reconciliation of A and B (OW-44 point 2).** Not built by CK1: a Revelation BOSS brief, as the books' other
    rulings. Worked when: a recorded ruling.
14. **[ORCH] Close evidence.** Write `Rev/close/close_evidence_inputs.v1.json` (items 16, 18, 19), then
    `python -B Rev/close/gen_close_evidence_rev.py --draft` (no pending) and `--write` (writes `Rev/close/close_evidence.v1.json`).
15. **[ORCH] Fable end packet.** `python -B campaign/gen_fable_end_packet.py --book Rev --write` (after the sidecars are installed).
16. **[ORCH] Install the per-lane model change** to `campaign/_close_book.py` and `campaign/grader_models.v3.json` (prepared separately; CK1 did
    not touch them). Meets: "lane A: completion receipt COMPLETED on <model>" and "lane A: final check names the carrier's model".
17. **[ORCH/OWNER] Close.** Resolve the WEB quote gate (BLOCKING, `report.json`). **[OWNER/coordinator]** names the next book; set
    NEXT_BOOK_EXPECTED in the spec with set_spec_text.py. Rebuild the live landed manifest, `_make_close_params.py --book Rev` (no
    `--allow-pending`), `_close_book.py --book Rev --dry-report <dir outside M8> --acf <lam_pattern|item22, the owner's choice> --next-book <B>`
    until 0 unmet, then `--close` with the same arguments.
