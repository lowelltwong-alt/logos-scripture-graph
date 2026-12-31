# Revelation close: install plan (CK1, rev_close_kit_build_ck1_a1#e1)

Candidate-only and NON-AUTHORIZING. `OUT` = `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1`.
Run every command from SP (`...\M8_fable\sp_durable`) with `PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 python -B`. **[ORCH]** = only the
orchestrator; **[OWNER]** = only the owner (or the coordinator they name). Every write to SP goes through the pin guard
(`campaign/_inflight_pin_guard.py`) and a receipt; run guard_all after every launch row (a launch row naming a missing brief pins every book).
Step numbers are the ones the generators print as `filled_at_step`.

0. **[ORCH] Check CK1.** OW-42/OW-44: one Fable and one Opus blind check of this output; a Fable boss rules. Read `report.json`
   `decisions_for_the_orchestrator` first. Worked when: the boss ruling accepts or names fixes.
1. **[ORCH] Install the files** at their paths under SP, byte for byte, as CORRECTED by the boss ruling CK1B: its `ruling.json`
   `expected_corrected_sha256` gives each digest and its `corrected\` folder holds the bytes. Seven are corrected:
   `Rev/close/lane_params.v1.json`, `Rev/close/gen_support_sample_rev.py`, `Rev/close/gen_merged_params_rev.py`,
   `Rev/review/BRIEF_CLOSE.template.md`, `Rev/review/build_close_launch_rev.py`, `Rev/review/append_close_row_rev.py`,
   `Rev/review/task_MERGED_rev_addendum.md`. Two are installed as CK1 wrote them (`report.json` `produced` gives their digests):
   `Rev/close/close_lanes.v1.json`, `Rev/close/gen_close_evidence_rev.py`. Before: none of the nine exists on SP (all are new); pin
   guard CLEAR on every one of them before the first write. Worked when: each re-hash equals its digest; write an install receipt.
   Kept unchanged: Revelation's `close/gen_reviewed_book_joined_rev.py`, `close/gen_row_id_crosswalk_rev.py` and all installed review
   tooling. `gen_close_evidence_rev.py` (item-1 and item-25 texts) and NQ-7 of `gen_merged_params_rev.py` hold the lanes' model ids as
   literals: if `lane_params.v1.json` `lane_models` ever changes, re-read those three texts.
2. **[ORCH] Confirm the method record version.** `lane_params.v1.json` names `BIBLE_CHUNKING_METHOD.v10.md` (INFERRED): the record the
   D lanes read. If another version is current, change that one value before step 5 and record the file's new digest. Worked when: the
   named file is the newest method record. Step 10's `--method-version` is NOT this number: it is the version step 9 writes.
3. **[ORCH] Revise the close spec, in ONE edit** (ruled by the coordinating session, 2026-12-22): the merged-lane text, LANES and the
   carrier. `python -B campaign/close_kit/set_spec_text.py --spec Rev/close/close_spec.v1.json --expect-before
   bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f --pairs <the corrected close_spec_pairs.json> --dry-run`, then without
   `--dry-run`. Writes: `Rev/close/close_spec.v1.json` (facts CARRIER_GEN_REL, CARRIER_REL, LANES and TEXT change). Before:
   `campaign/grader_models.v4.json` and `campaign/gen_grader_models_v4.py` are installed. Worked when: sha256 =
   70de628e09ab824d5c6ff8b27e3f0df8dbe788a8c90f98bbdd4bb10d544c8c53. Then `python -B campaign/_make_close_params.py --book Rev --allow-pending`
   (writes `Rev/close/close_params.v1.json`).
4. **[ORCH] Landed manifest and its frozen copy.** Before: the WEB-quote byte fix of the final rows has landed and been confirmed, or the
   coordinator has ruled that the close lanes run on the rows as they stand. Every lane from here pins the bytes of
   `Rev/rows_v1_final.jsonl`; a later change of them stales every brief, the support sample and the merged parameters.
   `python -B campaign/_build_landed_manifest.py --book Rev --write`, then copy `Rev/close/rev_landed_outputs_manifest.v1.json` byte for
   byte to `Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json`. Worked when: `--check` says MATCH and `not_matching`
   is understood (on the mirror it was 608, because the mirror held no landed files).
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
7. **[ORCH] Land D1, D2, D3.** Record completion (`append_close_row_rev.py complete ... --model-actual` only if the usage block names it).
   File the lane's result file at `Rev/review/<L>_result.json`, byte for byte from the lane's OUT (the first output path of its
   completion row), write-once, under the pin guard and with a receipt. The kit has no tool for this: `land_merged_lanes.py` names
   `_land_lane.py`, which was among neither CK1's inputs nor the checks'. Then install by receipt with
   `python -B campaign/close_kit/install_close_outputs.py --result Rev/review/<L>_result.json --out <lane OUT> --map NAME=TARGET ...`
   (dry first): the scholar record to `Rev/scholar_record/` (the four SCHOLAR_FILES), the feed, sidecar and generators to
   `Rev/deliverables/` and `Rev/sidecar_src_rev.jsonl`, D3's files to `Rev/close/landed/D3_e1/`. Land without delay: every lane's OUT
   is under this session's scratchpad (the builder's SCR), which routine cleanup can clear. Worked when: each generator's `--check`
   says MATCH with default paths.
8. **[ORCH] D5.** Build (`--spec lane_spec_D5.json`; it pins D3's landed files, so it cannot be built before step 7), launch on
   claude-fable-5-2, record, file `Rev/review/D5_result.json` as in step 7, land to `Rev/close/landed/D5_e1/`.
9. **[ORCH] Method record moves one version; the shared proposals log grows** (as in the books before). Write
   `Rev/deliverables/method_change_proposals.Rev.adjudicated.jsonl`, `Rev/close/method_proposals_shared_append.v1.json` and
   `Rev/close/merged_texts.v1.json` (`{"item21": ..., "item23_tail": ...}`). Run `python -B Rev/close/gen_support_sample_rev.py --write`
   (writes `Rev/close/support_sample.v1.json`; `--check` MATCH). RULED: the frame is the rows both first lenses read. On the pinned
   corpus that is 47 rows and a sample of 10, and the record lists the 4 rows L1 alone would keep (W4-010, W5-006, W5-007, W8-012)
   outside the frame, each with the lens finding that excludes it. Worked when: the printout gives those numbers, or the corpus moved.
10. **[ORCH] Merged lane inputs.** The additive patch to `campaign/close_kit/make_merged_lanes.py` is the coordinator's to install; it is
    in place when that file's sha256 is 84149a6d036e7c97f5a8a580c60a35fdc8ccd5f92cb3cd91a08495f7dbbbf7dc. The ruling duty E7
    (f498c99689fc, `Rev/review/landed/ruling_PB2_W5.json`) is RULED a duty and is carried in `gen_merged_params_rev.py` (DUTY, DUTY_ROWS,
    NQ-10): nothing is entered by hand. Copy the live landed manifest to
    `Rev/close/rev_landed_outputs_manifest.frozen_for_merged_lanes.v1.json`. Run
    `python -B Rev/close/gen_merged_params_rev.py --method-version <N> --draft`, where N is the version step 9 wrote (the pin it fills is
    the method record AFTER this book): `pending` and `open_ruling_duties` must both be empty. A pin PENDING with `filled_at_step` 0
    (`Rev/disputes.json` or the decision index) means a file that should be installed is not at that path: stop and report. Then
    `--write` (writes `Rev/close/merged_params.v1.json`), then `--verify` (VERIFIED: lane A claude-fable-5-2, lane B claude-opus-5-5).
    `unit_regex` (`^### Revelation `) is INFERRED from the form of the books before: if make_merged_lanes.py refuses for too few units,
    check the scholar record's headings against it. Then
    `python -B campaign/close_kit/make_merged_lanes.py --params Rev/close/merged_params.v1.json --expect-before <table sha>`.
    Worked when: the table rows MERGED_A and MERGED_B name their own models in `role`, and `Rev/review/task_MERGED.md` ends with J0 to J4.
11. **[ORCH] Build, launch and record MERGED_A (claude-fable-5-2) and MERGED_B (claude-opus-5-5)**, blind to each other, with step 6's
    commands. After each completion row, file `Rev/review/MERGED_<L>_result.json` as in step 7. Keep both lanes' OUT folders until
    step 12 has run.
12. **[ORCH] Land the pair.** Before: `Rev/review/MERGED_A_result.json` and `Rev/review/MERGED_B_result.json` are filed; both lanes'
    OUT folders still hold their six files (the tool takes the folder from the completion row's first output path); each completion
    row carries `tool_uses` and `tokens_notification_unit` (the corrected recorder writes both).
    `python -B campaign/close_kit/land_merged_lanes.py --params Rev/close/merged_params.v1.json` (dry first). Writes
    `Rev/merged_close/lane_{a,b}_e1/`, `Rev/merged_close/landing_manifest.v1.json`, `Rev/rev_merged_close_attempt_receipts.jsonl`.
    Worked when: the printout says `"written": 14, "lanes": ["A", "B"]`.
13. **[ORCH] Fable boss on the reconciliation of A and B (OW-44 point 2).** Not built by CK1: a Revelation BOSS brief, as the books' other
    rulings. Worked when: a recorded ruling.
14. **[ORCH] Close evidence.** Write `Rev/close/close_evidence_inputs.v1.json` (items 16, 18, 19), then
    `python -B Rev/close/gen_close_evidence_rev.py --draft` (no pending) and `--write` (writes `Rev/close/close_evidence.v1.json`).
15. **[ORCH] Fable end packet.** `python -B campaign/gen_fable_end_packet.py --book Rev --write` (after the sidecars are installed).
16. **[ORCH] The per-lane models at the close: nothing is left to install.** The closer on SP already reads the carrier's per-lane map
    (`campaign/_close_book.py` 0c84ae72c55f..., `lane_map_of`); `campaign/grader_models.v4.json` holds `book_close_lane_models.Rev`
    (lane A claude-fable-5-2, lane B claude-opus-5-5); step 3 points the spec at it. Worked when: the dry report gives
    `merged_lane_models_from_carrier` as A claude-fable-5-2 and B claude-opus-5-5, and the gate "carrier's per-lane model map for
    Revelation names each merged lane once, on distinct models, with its ledger authority" is met. The gates "lane A: completion receipt
    COMPLETED on claude-fable-5-2" and "lane B: completion receipt COMPLETED on claude-opus-5-5" are then met at step 12. The close
    kit's common pin of `campaign/grader_models.v3.json` in the D briefs (`campaign/close_kit/close_kit_lanes.v1.json`) still shows the
    D lanes the carrier without the map. That file is shared with other books: whether the pin stands is the coordinator's.
17. **[ORCH/OWNER] Close.** The WEB quote gate (BLOCKING, `report.json`) is resolved outside the kit, by the orchestrator's byte fix of two
    rows and a Fable confirm lane (see step 4 for its place in the order); no kit file may weaken that gate. **[OWNER/coordinator]**
    names the next book; set NEXT_BOOK_EXPECTED in the spec with set_spec_text.py. Rebuild the live landed manifest,
    `_make_close_params.py --book Rev` (no `--allow-pending`), `_close_book.py --book Rev --dry-report <dir outside M8> --acf
    <lam_pattern|item22, the owner's choice> --next-book <B>` until 0 unmet, then `--close` with the same arguments.
