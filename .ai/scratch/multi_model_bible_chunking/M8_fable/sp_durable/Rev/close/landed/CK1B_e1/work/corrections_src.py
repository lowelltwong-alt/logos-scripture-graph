# The boss's corrections to CK1's files, in order. Each `find` is unique in its file at the moment it is applied.
# A correction with `step` rewrites that whole numbered step of INSTALL_PLAN.md (its `find` is resolved by apply_corrections.py).
RCD = "Rev/review/append_close_row_rev.py"
BLD = "Rev/review/build_close_launch_rev.py"
TPL = "Rev/review/BRIEF_CLOSE.template.md"
ADD = "Rev/review/task_MERGED_rev_addendum.md"
SUP = "Rev/close/gen_support_sample_rev.py"
MRG = "Rev/close/gen_merged_params_rev.py"
LPF = "Rev/close/lane_params.v1.json"
SPC = "Rev/close/close_spec.v1.json"
PRS = "close_spec_pairs.json"
PLN = "INSTALL_PLAN.md"
CORR = []


def c(id, file, find, replace, why, **kw):
    CORR.append({"id": id, "file": file, "find": find, "replace": replace, "why": why, **kw})


c("K01", RCD, '"tool_calls_used": a.tool_uses,', '"tool_calls_used": a.tool_uses, "tool_uses": a.tool_uses,',
  "CK1C1-F1 / CK1C2-F1: land_merged_lanes.py line 93 reads done[\"tool_uses\"] from the completion row")
c("K02", RCD, '"subagent_tokens": a.tokens,', '"subagent_tokens": a.tokens, "tokens_notification_unit": a.tokens,',
  "CK1C1-F1 / CK1C2-F1: land_merged_lanes.py line 93 reads done[\"tokens_notification_unit\"] from the completion row")
c("K03", RCD, "completion of one attempt is refused. What differs from the Romans recorder:",
  "completion of one attempt is refused. What differs from the recorder it was ported from:",
  "CK1C1-F7 / CK1C2-F7 (E-65): another book named outside a path; the source's path already stands two lines above")
c("K04", BLD, r'''# Every other book of the canon, by campaign id and by English name. Words that are also common English ("Acts", "Mark",
# "Numbers", "Judges", "Job", "Ruth") are matched only in their id form, so a sentence about a mark is not a book.''',
  r'''# Every other book of the canon, by campaign id and by English name, case-sensitive. "Mark", "Acts", "Job", "Ruth", "Kings" and
# "Psalm" are hits with their capital, so a sentence about a mark is not a book. "Numbers" and "Judges" are matched by id only (Num, Judg).''',
  "CK1C1-F2 / CK1C2-F2: the comment was false; it now says what the list does")
c("K05", BLD, 'r"Peter)\\b")', 'r"Peter|Ruth|Job|Mark|Acts|Kings|Psalm)\\b")',
  "CK1C1-F2 / CK1C2-F2 (E-65): Mark, Acts, Job and Ruth were not refused; Kings and Psalm (measured unmatched too, and in the source's list) join them")
c("K06", TPL, r'''- **FORBIDDEN:** every path not named in this brief, including other lanes' OUT directories, the Greek apparatus and Swete
  directories, and all final-message files.''',
  r'''- **FORBIDDEN:** every path not named in this brief, including other models' directories, other lanes' OUT directories, the
  Greek apparatus and Swete directories, and all final-message files.''',
  "CK1C1-F6 / CK1C2-F6: the source's ban on other models' directories was dropped with no Revelation fact behind it")
c("K07", ADD, r'''not read, ask for or infer the other lane's work.
''', r'''not read, ask for or infer the other lane's work.
Three sentences of the task above do not apply to this book, because OW-42 superseded OW-25 for Revelation and OW-44 point 1 set this
pair: under "What this pass is not", the sentence that the model is the recorded fallback; under Verdict 2, the sentence that `model` is
the carrier's `declared_fallback_model`; and the sentence that `grader_role` is `grader_fallback (OW-25)`. In their place: `model` is the
id on your LANE-MODEL line, ONLY if that is the model you are in fact running as. If you know you are a different model, or cannot tell,
write what you know, say so in `limits`, and treat it as the task's last hard stop, with the LANE-MODEL value in the place of the
carrier's. `grader_role` is `blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1)`. Record no fallback and no
downgrade for yourself: none is in force for this pair.
''', "CK1C1-F3 / CK1C2-F4: the shared task text told lane A to record an OW-25 fallback role that OW-42 superseded for this book")
c("K08", SUP, "of kind DEFECT, as the Romans lens reports do. Each report names", "of kind DEFECT. Each report names",
  "CK1C1-F7 / CK1C2-F7 (E-65): another book named outside a path")
c("K09", SUP, r'''(the rule Romans' tool states for gate item 1). The record also
counts the frame under L1 alone, so the orchestrator can see what the choice of both lenses changes. The audit is the merged''',
  r'''(the rule of gate item 1). RULED 2026-12-22 (the coordinating session; applied by
the CK1B boss): the frame is the rows BOTH first lenses read. The record also counts the frame under L1 alone and lists, by id and with the
lens findings that exclude it, each row L1 alone would keep: those rows stand outside the frame. The audit is the merged''',
  "decided item (support frame) and CK1C1-F7 / CK1C2-F7 (E-65); CK1C2-F9 is closed by the decision")
c("K10", SUP, r'''    defect = {L: set() for L in LENSES}
''', r'''    defect = {L: set() for L in LENSES}
    why = {}
''', "decided item (support frame): keep the finding that excludes a row, so the excluded rows carry their reason")
c("K11", SUP, r'''            defect[L] |= {span[f["row_id"]] for f in d["findings"] if f.get("kind") == "DEFECT" and f.get("row_id") in span}
''', r'''            for f in d["findings"]:
                if f.get("kind") == "DEFECT" and f.get("row_id") in span:
                    defect[L].add(span[f["row_id"]])
                    why.setdefault(span[f["row_id"]], []).append("%s %s" % (L, f.get("id") or f.get("finding_id") or "W%d finding" % i))
''', "decided item (support frame): same DEFECT set as before, with each finding's id kept")
c("K12", SUP, r'''    frame_l1 = sorted(r["decision_id"] for r in rows if r["span"] in read["L1"] and r["span"] not in defect["L1"])
''', r'''    frame_l1 = sorted(r["decision_id"] for r in rows if r["span"] in read["L1"] and r["span"] not in defect["L1"])
    l1_only = [{"row_id": r["decision_id"], "span": r["span"],
                "reason": ("a DEFECT finding stands on this row: " + ", ".join(sorted(why[r["span"]])))
                if r["span"] in bad else "the second first lens (L1F) did not read this span as it now stands"}
               for r in rows if r["decision_id"] in set(frame_l1) - set(frame)]
''', "decided item (support frame): the rows L1 alone would keep, each by id with the measured reason it is outside the frame")
c("K13", SUP, '"frame_size_l1_alone": len(frame_l1), "frame_size": len(frame),',
  '"frame_size_l1_alone": len(frame_l1), "rows_l1_alone_would_keep_outside_the_frame": l1_only,\n            "frame_size": len(frame),',
  "decided item (support frame): the excluded rows are in the record")
c("K14", MRG, r'''# sentences the duty finder catches that lay no duty on the close lanes; sha256 prefix -> why. Empty at the port: the orchestrator
# fills it, sentence by sentence, from the finder's output at step 10 (--draft prints every open duty).
NO_DUTY = {}
''', r'''# sentences the duty finder catches that lay no duty on the close lanes; sha256 prefix -> why. Empty: the finder's one sentence is a duty.
NO_DUTY = {}
# sentences that DO lay a duty on the merged pair; sha256 prefix -> what carries it. RULED 2026-12-22 (the coordinating session; applied by
# the CK1B boss). E7 is Rev/review/landed/ruling_PB2_W5.json /unresolved_uncertainty/1: no blind lens read W5-001 or W5-002.
DUTY = {"f498c99689fc": "DUTY, carried: W5-001 and W5-002 are named rows, so both merged lanes read them whole; they stand in ITEM25_ROWS (J2); "
                        "and NQ-10 has each lane, blind to the other, confirm their prose on the witness bytes. The pair, one Fable and one "
                        "Opus lane, is the blind confirmation that OW-19 and OW-44 point 1 set as the floor; the readers of the record are not blind"}
DUTY_ROWS = ["W5-001", "W5-002"]
''', "decided item (E7 = DUTY): the duty sentence is entered with what carries it, in the generator and not by hand at step 10")
c("K15", MRG, r'''    entered = [{**x, "carried_by": NO_DUTY[x["sha256"][:12]]} for x in said if x["sha256"][:12] in NO_DUTY]
''', r'''    carried = {**NO_DUTY, **DUTY}
    entered = [{**x, "carried_by": carried[x["sha256"][:12]]} for x in said if x["sha256"][:12] in carried]
    if not set(DUTY_ROWS) <= set(repaired) or not set(DUTY_ROWS) <= set(named):
        raise SystemExit("REFUSED: the duty rows %s are not all among the named rows and the item-25 rows" % ", ".join(DUTY_ROWS))
''', "decided item (E7 = DUTY): W5-001 and W5-002 must be in ITEM25_ROWS and among the rows both lanes read whole, or the build stops")
c("K16", MRG, r'''    "**NQ-7 models.** The writers, lenses L1, L2O and L3 and the fix-ups ran on claude-opus-5-5; lenses L1F and L2, every ruling and the one blind "
    "confirmation ran on claude-fable-5-2; close lanes D1 and D2 on claude-opus-5-5, D3 and D5 on claude-fable-5-2; merged lane A on "
    "claude-fable-5-2 and lane B on claude-opus-5-5. Does every record of the close say so: the receipts, the close spec and parameters, the "
    "lanes' own files? Name any record that still says one model ran every close lane.",
''', r'''    "**NQ-7 models.** Under OW-42 and OW-44 the lanes of this book ran on two models of one provider's family, each lane on its own, and J0 "
    "names this pair's. From the records you are pinned to (the BOSS record, the frozen landed-outputs manifest, the scholar record, the "
    "deliverables' README, the adjudication), list by script the model each record gives for each lane or kind of lane, and every lane for "
    "which no pinned record gives one. Does any pinned record say that one model ran every lane of the review or of the close, or give a "
    "lane a model that another pinned record contradicts? What no record gives is UNAVAILABLE, never inferred.",
''', "CK1C2-F8 / CK1C1-F11: NQ-7 stated as fact models that the receipts do not bear out, sent the lanes to receipts they may not read, and held model ids as literals")
c("K17", MRG, r'''swapped, or were rewritten. Re-count them on the final rows by script. Does any row still carry wording the ruling ordered changed?"]
''', r'''swapped, or were rewritten. Re-count them on the final rows by script. Does any row still carry wording the ruling ordered changed?",
    "**NQ-9 the decision trail.** `disputes.json` is this book's record of its disputes, and `decision_trail\\index\\decision_index_Rev.v1.jsonl` "
    "its decision index. Learn the shape of each by script; do not print either whole. Take three entries of the disputes record, one of them "
    "the entry with the longest record. Follow each to the lens finding, the ruling and the change it names, in the files you are pinned to. "
    "Does the record say what those files say, with the model and role of each voice, and is what was not recorded said to be UNAVAILABLE? "
    "Does the index reach every one of your mandatory rows, and does each such line lead to the ruling that decided the row? Name every row "
    "the index does not reach and every entry that says more than its sources.",
    "**NQ-10 the two rows no blind lens read.** The second ruling on part 5 (`review\\landed\\ruling_PB2_W5.json`, under `unresolved_uncertainty`) "
    "records that W5-001 and W5-002 were written by the fix-up round after the lenses had run, so that no blind lens read them and the ruling "
    "lane was their only reviewer in that round. You and the other lane, each blind to the other, are their blind confirmation; the ruling's "
    "view of them is not yours to adopt. Read both rows whole, with the row before W5-001 and the row after W5-002. For each row, by script "
    "extract from the witness files: does the witness show each edge where the row puts it? Does every quotation stand in the witness it is "
    "attributed to? Does the stated confidence follow from the stated grounds? Does any sentence give as measured what is judged? Answer for "
    "each row `confirmed` or `not_confirmed`, with the bytes that show it, and class the answer by what a reader of the row would be misled about."]
''', "decided items: the NQ-9 twin (CK1C1-F9) and the named question by which the merged blind pair confirms W5-001 and W5-002 (E7)")
c("K18", MRG, r'''         ("Rev/fable_end_review/routed_items.v1.jsonl", "READ by line", "every item sent to the end review (NQ-6)", "0"),
''', r'''         ("Rev/fable_end_review/routed_items.v1.jsonl", "READ by line", "every item sent to the end review (NQ-6)", "0"),
         ("Rev/disputes.json", "READ by script", "the disputes record of this book (NQ-9)", "0"),
         ("Rev/decision_trail/index/decision_index_Rev.v1.jsonl", "READ by script", "the decision index of this book (NQ-9)", "0"),
''', "decided item (NQ-9 twin, CK1C1-F9): the two files the question reads are pinned; an absent one shows as PENDING at step 0 and stops --write")
c("K19", LPF, "not on D3's account of them.\"",
  "not on D3's account of them. Two sentences of your task do not apply to this book, because OW-42 superseded OW-25 for it: where the task has you state that you are one reader 'on the fallback model', state that you are one reader on claude-fable-5-2, of one model family with the proposer; where it asks for 'the fallback it is recorded as', write that no fallback is in force for this lane (OW-42 point 1).\"",
  "CK1C2-F5: the shared D5 task tells the Fable boss it runs on the fallback model")
c("K20", LPF, "Lenses L1, L2O and L3 and the fix-ups ran on claude-opus-5-5; lenses L1F and L2 and every ruling ran on claude-fable-5-2 (OW-42, OW-44).\"",
  "By the review receipts, lenses L1, L2O and L3 and the fix-ups were launched on claude-opus-5-5, and lenses L1F and L2 and the part rulings on Fable lanes (OW-42, OW-44). Take the model of any other lane from the record that names it, and treat a model that no record gives as UNAVAILABLE, never inferred.\"",
  "CK1C2-F8: 'every ruling ran on claude-fable-5-2' is not borne out by the receipts for the coverage and whole-book rulings (OW-18)")
c("K21", SPC, '"CARRIER_REL": "campaign/grader_models.v3.json"', '"CARRIER_REL": "campaign/grader_models.v4.json"',
  "decided item (one close-spec edit) and CK1C1-F5 / CK1C2-F3: the carrier with the per-lane map")
c("K22", SPC, '"CARRIER_GEN_REL": "campaign/gen_grader_models_v3.py"', '"CARRIER_GEN_REL": "campaign/gen_grader_models_v4.py"',
  "decided item (one close-spec edit) and CK1C1-F5 / CK1C2-F3: the v4 carrier's generator")
c("K23", PRS, r'''  "\"LANES\": [[\"A\", \"rev_merged_close_lane_a_a1\"], [\"B\", \"rev_merged_close_lane_b_a1\"]]"
 ]
]''', r'''  "\"LANES\": [[\"A\", \"rev_merged_close_lane_a_a1\"], [\"B\", \"rev_merged_close_lane_b_a1\"]]"
 ],
 [
  "\"CARRIER_REL\": \"campaign/grader_models.v3.json\"",
  "\"CARRIER_REL\": \"campaign/grader_models.v4.json\""
 ],
 [
  "\"CARRIER_GEN_REL\": \"campaign/gen_grader_models_v3.py\"",
  "\"CARRIER_GEN_REL\": \"campaign/gen_grader_models_v4.py\""
 ]
]''', "decided item (one close-spec edit): set_spec_text.py applies all four pairs in one run")

c("P01", PLN, None, r'''1. **[ORCH] Install the files** at their paths under SP, byte for byte, as CORRECTED by the boss ruling CK1B: its `ruling.json`
   `expected_corrected_sha256` gives each digest and its `corrected\` folder holds the bytes. Seven are corrected:
   `Rev/close/lane_params.v1.json`, `Rev/close/gen_support_sample_rev.py`, `Rev/close/gen_merged_params_rev.py`,
   `Rev/review/BRIEF_CLOSE.template.md`, `Rev/review/build_close_launch_rev.py`, `Rev/review/append_close_row_rev.py`,
   `Rev/review/task_MERGED_rev_addendum.md`. Two are installed as CK1 wrote them (`report.json` `produced` gives their digests):
   `Rev/close/close_lanes.v1.json`, `Rev/close/gen_close_evidence_rev.py`. Before: none of the nine exists on SP (all are new); pin
   guard CLEAR on every one of them before the first write. Worked when: each re-hash equals its digest; write an install receipt.
   Kept unchanged: Revelation's `close/gen_reviewed_book_joined_rev.py`, `close/gen_row_id_crosswalk_rev.py` and all installed review
   tooling. `gen_close_evidence_rev.py` holds the lanes' model ids as literals in its item-1 and item-25 texts: if `lane_params.v1.json`
   `lane_models` ever changes, re-read those two texts.
''', "the corrected files are what is installed (both check lanes, step 1); CK1C1-F11's literals are named where they stand", step=1)
c("P02", PLN, None, r'''2. **[ORCH] Confirm the method record version.** `lane_params.v1.json` names `BIBLE_CHUNKING_METHOD.v10.md` (INFERRED): the record the
   D lanes read. If another version is current, change that one value before step 5 and record the file's new digest. Worked when: the
   named file is the newest method record. Step 10's `--method-version` is NOT this number: it is the version step 9 writes.
''', "CK1C1-F10: the two version numbers are told apart", step=2)
c("P03", PLN, None, r'''3. **[ORCH] Revise the close spec, in ONE edit** (ruled by the coordinating session, 2026-12-22): the merged-lane text, LANES and the
   carrier. `python -B campaign/close_kit/set_spec_text.py --spec Rev/close/close_spec.v1.json --expect-before
   bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f --pairs <the corrected close_spec_pairs.json> --dry-run`, then without
   `--dry-run`. Writes: `Rev/close/close_spec.v1.json` (facts CARRIER_GEN_REL, CARRIER_REL, LANES and TEXT change). Before:
   `campaign/grader_models.v4.json` and `campaign/gen_grader_models_v4.py` are installed. Worked when: sha256 =
   {SPEC_SHA}. Then `python -B campaign/_make_close_params.py --book Rev --allow-pending`
   (writes `Rev/close/close_params.v1.json`).
''', "decided item (one close-spec edit); the expected digest is the corrected spec's", step=3)
c("P04", PLN, None, r'''4. **[ORCH] Landed manifest and its frozen copy.** Before: the WEB-quote byte fix of the final rows has landed and been confirmed, or the
   coordinator has ruled that the close lanes run on the rows as they stand. Every lane from here pins the bytes of
   `Rev/rows_v1_final.jsonl`; a later change of them stales every brief, the support sample and the merged parameters.
   `python -B campaign/_build_landed_manifest.py --book Rev --write`, then copy `Rev/close/rev_landed_outputs_manifest.v1.json` byte for
   byte to `Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json`. Worked when: `--check` says MATCH and `not_matching`
   is understood (on the mirror it was 608, because the mirror held no landed files).
''', "a gap neither check named: the two-row byte fix of the final rows must come before the lanes that pin those rows", step=4)
c("P07", PLN, None, r'''7. **[ORCH] Land D1, D2, D3.** Record completion (`append_close_row_rev.py complete ... --model-actual` only if the usage block names it).
   File the lane's result file at `Rev/review/<L>_result.json`, byte for byte from the lane's OUT (the first output path of its
   completion row), write-once, under the pin guard and with a receipt. The kit has no tool for this: `land_merged_lanes.py` names
   `_land_lane.py`, which was among neither CK1's inputs nor the checks'. Then install by receipt with
   `python -B campaign/close_kit/install_close_outputs.py --result Rev/review/<L>_result.json --out <lane OUT> --map NAME=TARGET ...`
   (dry first): the scholar record to `Rev/scholar_record/` (the four SCHOLAR_FILES), the feed, sidecar and generators to
   `Rev/deliverables/` and `Rev/sidecar_src_rev.jsonl`, D3's files to `Rev/close/landed/D3_e1/`. Land without delay: every lane's OUT
   is under this session's scratchpad (the builder's SCR), which routine cleanup can clear. Worked when: each generator's `--check`
   says MATCH with default paths.
''', "CK1C1-F4 (no step filed a lane's result file) and CK1C2-F10 (the lanes' OUT is a scratchpad)", step=7)
c("P08", PLN, None, r'''8. **[ORCH] D5.** Build (`--spec lane_spec_D5.json`; it pins D3's landed files, so it cannot be built before step 7), launch on
   claude-fable-5-2, record, file `Rev/review/D5_result.json` as in step 7, land to `Rev/close/landed/D5_e1/`.
''', "CK1C1-F4: the result file is filed for D5 too", step=8)
c("P09", PLN, None, r'''9. **[ORCH] Method record moves one version; the shared proposals log grows** (as in the books before). Write
   `Rev/deliverables/method_change_proposals.Rev.adjudicated.jsonl`, `Rev/close/method_proposals_shared_append.v1.json` and
   `Rev/close/merged_texts.v1.json` (`{"item21": ..., "item23_tail": ...}`). Run `python -B Rev/close/gen_support_sample_rev.py --write`
   (writes `Rev/close/support_sample.v1.json`; `--check` MATCH). RULED: the frame is the rows both first lenses read. On the pinned
   corpus that is 47 rows and a sample of 10, and the record lists the 4 rows L1 alone would keep (W4-010, W5-006, W5-007, W8-012)
   outside the frame, each with the lens finding that excludes it. Worked when: the printout gives those numbers, or the corpus moved.
''', "decided item (support frame); CK1C2-F9 is closed by it", step=9)
c("P10", PLN, None, r'''10. **[ORCH] Merged lane inputs.** The additive patch to `campaign/close_kit/make_merged_lanes.py` is the coordinator's to install; it is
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
''', "decided items (patch to the coordinator; E7 a duty) and CK1C1-F10", step=10)
c("P11", PLN, None, r'''11. **[ORCH] Build, launch and record MERGED_A (claude-fable-5-2) and MERGED_B (claude-opus-5-5)**, blind to each other, with step 6's
    commands. After each completion row, file `Rev/review/MERGED_<L>_result.json` as in step 7. Keep both lanes' OUT folders until
    step 12 has run.
''', "CK1C1-F4: land_merged_lanes.py reads both result files and both OUT folders", step=11)
c("P12", PLN, None, r'''12. **[ORCH] Land the pair.** Before: `Rev/review/MERGED_A_result.json` and `Rev/review/MERGED_B_result.json` are filed; both lanes'
    OUT folders still hold their six files (the tool takes the folder from the completion row's first output path); each completion
    row carries `tool_uses` and `tokens_notification_unit` (the corrected recorder writes both).
    `python -B campaign/close_kit/land_merged_lanes.py --params Rev/close/merged_params.v1.json` (dry first). Writes
    `Rev/merged_close/lane_{a,b}_e1/`, `Rev/merged_close/landing_manifest.v1.json`, `Rev/rev_merged_close_attempt_receipts.jsonl`.
    Worked when: the printout says `"written": 14, "lanes": ["A", "B"]`.
''', "CK1C1-F1 / CK1C2-F1 and CK1C1-F4: what must be true before the pair can be landed", step=12)
c("P16", PLN, None, r'''16. **[ORCH] The per-lane models at the close: nothing is left to install.** The closer on SP already reads the carrier's per-lane map
    (`campaign/_close_book.py` 0c84ae72c55f..., `lane_map_of`); `campaign/grader_models.v4.json` holds `book_close_lane_models.Rev`
    (lane A claude-fable-5-2, lane B claude-opus-5-5); step 3 points the spec at it. Worked when: the dry report gives
    `merged_lane_models_from_carrier` as A claude-fable-5-2 and B claude-opus-5-5, and the gate "carrier's per-lane model map for
    Revelation names each merged lane once, on distinct models, with its ledger authority" is met. The gates "lane A: completion receipt
    COMPLETED on claude-fable-5-2" and "lane B: completion receipt COMPLETED on claude-opus-5-5" are then met at step 12. The close
    kit's common pin of `campaign/grader_models.v3.json` in the D briefs (`campaign/close_kit/close_kit_lanes.v1.json`) still shows the
    D lanes the carrier without the map. That file is shared with other books: whether the pin stands is the coordinator's.
''', "CK1C1-F5 / CK1C2-F3: step 16 was out of date; the closer and the v4 carrier are installed and the spec edit is step 3", step=16)
c("P17", PLN, None, r'''17. **[ORCH/OWNER] Close.** The WEB quote gate (BLOCKING, `report.json`) is resolved outside the kit, by the orchestrator's byte fix of two
    rows and a Fable confirm lane (see step 4 for its place in the order); no kit file may weaken that gate. **[OWNER/coordinator]**
    names the next book; set NEXT_BOOK_EXPECTED in the spec with set_spec_text.py. Rebuild the live landed manifest,
    `_make_close_params.py --book Rev` (no `--allow-pending`), `_close_book.py --book Rev --dry-report <dir outside M8> --acf
    <lam_pattern|item22, the owner's choice> --next-book <B>` until 0 unmet, then `--close` with the same arguments.
''', "the WEB-quote gate's fix is named as decided, with its place in the order", step=17)


# ---- amendments after measurement (work/facts3.json): the phase-0 and writer receipts DO bear out the models that K20 and the first
# K16 doubted, so K20 is withdrawn and K16 is cut down to the part that stands: NQ-7 sent the lanes to records they are not pinned to.
CORR[:] = [x for x in CORR if x["id"] != "K20"]
for _x in CORR:
    if _x["id"] == "K16":
        _x["find"] = ('    "claude-fable-5-2 and lane B on claude-opus-5-5. Does every record of the close say so: the receipts, the close spec and parameters, the "\n'
                      '    "lanes\' own files? Name any record that still says one model ran every close lane.",\n')
        _x["replace"] = ('    "claude-fable-5-2 and lane B on claude-opus-5-5. Does every record you are pinned to say so: the BOSS record, the frozen landed-outputs "\n'
                         '    "manifest, the lanes\' landed files? Name any pinned record that says one model ran every lane, and answer UNAVAILABLE where no pinned "\n'
                         '    "record gives a lane\'s model. You read no receipts file.",\n')
        _x["why"] = ("boss finding B1: NQ-7 sent the merged lanes to the receipts, the close spec and the close parameters, none of which is "
                     "pinned to them, and the shared task has them read no receipts file; the question now names records they hold")
    if _x["id"] == "P01":
        _x["replace"] = _x["replace"].replace(
            "`gen_close_evidence_rev.py` holds the lanes' model ids as literals in its item-1 and item-25 texts: if `lane_params.v1.json`\n   `lane_models` ever changes, re-read those two texts.",
            "`gen_close_evidence_rev.py` (item-1 and item-25 texts) and NQ-7 of `gen_merged_params_rev.py` hold the lanes' model ids as\n   literals: if `lane_params.v1.json` `lane_models` ever changes, re-read those three texts.")
        assert "three texts" in _x["replace"]


# ---- second amendment (MEASURED): campaign/close_kit/task_D5.md has no GROUND token, so lane_params ground.D5 reaches no brief and
# the first K19 changed nothing a lane reads. The note goes where the D5 brief does read it: lane_models.D5.role_text (the template's
# "You run on <model>, <role>." line).
for _x in CORR:
    if _x["id"] == "K19":
        _x["find"] = '"role_text": "as the BOSS on the method proposals (OW-42 point 1, OW-44 point 2)",'
        _x["replace"] = ('"role_text": "as the BOSS on the method proposals (OW-42 point 1, OW-44 point 2). OW-42 superseded OW-25 for this book, so no '
                         "fallback is in force for this lane: where your task has you state that you are one reader 'on the fallback model', state that "
                         "you are one reader on claude-fable-5-2, of one model family with the proposer; where it asks for 'the fallback it is recorded "
                         "as', write that none is in force\",")
        _x["why"] = ("CK1C2-F5: the shared D5 task tells the Fable boss it runs on the fallback model. The lane's remedy (ground.D5) reaches no brief, "
                     "because task_D5.md has no GROUND token (MEASURED); role_text does reach it")
