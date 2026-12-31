"""Write OUT/report.json, OUT/final_message.md, the patch diff and OUT/work/progress.json from proof_results.json and exact paths."""
import difflib, hashlib, json
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1")
R = json.loads((OUT / "work/proof_results.json").read_text(encoding="utf-8"))
PINS = {r["rel"]: r["got"] for r in json.loads((OUT / "work/pins_verified.json").read_text(encoding="utf-8"))}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


orig = (SP / "campaign/close_kit/make_merged_lanes.py").read_text(encoding="utf-8")
pat = (OUT / "shared_tool_patches/campaign/close_kit/make_merged_lanes.py").read_text(encoding="utf-8")
diff = "".join(difflib.unified_diff(orig.splitlines(True), pat.splitlines(True), "campaign/close_kit/make_merged_lanes.py (installed)",
                                    "campaign/close_kit/make_merged_lanes.py (patched)"))
(OUT / "shared_tool_patches/make_merged_lanes.py.diff").write_bytes(diff.encode("utf-8"))

INSTALL = ["Rev/close/close_lanes.v1.json", "Rev/close/lane_params.v1.json", "Rev/close/close_spec.v1.json", "Rev/close/gen_support_sample_rev.py",
           "Rev/close/gen_close_evidence_rev.py", "Rev/close/gen_merged_params_rev.py", "Rev/review/BRIEF_CLOSE.template.md",
           "Rev/review/build_close_launch_rev.py", "Rev/review/append_close_row_rev.py", "Rev/review/task_MERGED_rev_addendum.md"]
WHAT = {"Rev/close/close_lanes.v1.json": "close table seed: the BOSS record row; make_close_lanes.py and make_merged_lanes.py append the lanes",
        "Rev/close/lane_params.v1.json": "close-lane parameters for make_close_lanes.py, with lane_models (each lane's model, Agent word, role text, model sentence)",
        "Rev/close/close_spec.v1.json": "REVISED close spec (orchestrator decides): item10_authority per OW-44; LANES filled with the two merged attempt ids",
        "Rev/close/gen_support_sample_rev.py": "generator of Rev/close/support_sample.v1.json (gate item 1)",
        "Rev/close/gen_close_evidence_rev.py": "generator of Rev/close/close_evidence.v1.json (items 1, 14, 16, 18, 19, 25), PENDING-aware",
        "Rev/close/gen_merged_params_rev.py": "generator of Rev/close/merged_params.v1.json with per-lane models; --verify refuses a model swap",
        "Rev/review/BRIEF_CLOSE.template.md": "close-lane brief template with LANE-MODEL and the lane's own model",
        "Rev/review/build_close_launch_rev.py": "close-lane brief and launch-message builder, model per lane, launch check with --lane-model",
        "Rev/review/append_close_row_rev.py": "separate close recorder on Rev/review/rev_review_attempt_receipts.jsonl, model per lane",
        "Rev/review/task_MERGED_rev_addendum.md": "Revelation's addendum to the merged-lane task (J0 models, J1-J4)"}
produced = [{"path": "install/" + f, "sha256": sha(OUT / "install" / f), "what": WHAT[f]} for f in INSTALL]
produced += [{"path": p, "sha256": sha(OUT / p), "what": w} for p, w in (
    ("INSTALL_PLAN.md", "numbered steps from here to the close"), ("close_spec_pairs.json", "set_spec_text.py pairs for the spec revision"),
    ("shared_tool_patches/campaign/close_kit/make_merged_lanes.py", "additive patch: per-lane role text from merged_params lane_roles"),
    ("shared_tool_patches/make_merged_lanes.py.diff", "the patch as a unified diff"), ("work/proof_results.json", "every proof result, MEASURED"),
    ("dry_close/gates.json", "the closer's gates on the mirror"), ("dry_close/dry_report.json", "the closer's dry report on the mirror"))]
for L in ("D1", "D2", "D3", "D5"):
    for n in ("BRIEF_%s.md" % L, "launch_message_%s.txt" % L):
        produced.append({"path": "dry/dry_review/" + n, "sha256": sha(OUT / "dry/dry_review" / n), "what": "dry build on the mirror (stub digests for M8-root and Daniel pins)"})


def rom(p):
    return {"rom_source_path": "sp_durable/" + p, "rom_source_sha256": PINS[p]}


port = [
    {"rev_path": "Rev/close/close_lanes.v1.json", **rom("Rom/close/close_lanes.v1.json"), "changes": [
        {"what": "seeded with the BOSS_RECORD row only; deliverable rev_boss_audit.v1.json", "why": "make_close_lanes.py appends to a table that ends in a lane row; Revelation's lanes are added by the kit, not copied"},
        {"what": "role text names the record's written_by script and the Fable rulings", "why": "Revelation's BOSS record joins Fable rulings (OW-42); Romans' text named its own generator"},
        {"what": "'what' says each lane's model is in lane_params lane_models", "why": "OW-42/OW-44: lanes carry their own models"}]},
    {"rev_path": "Rev/close/lane_params.v1.json", **rom("Rom/close/lane_params.v1.json"), "changes": [
        {"what": "book names, prefix rev, boss record Rev/review/rev_boss_audit.v1.json", "why": "Revelation's identity, read from its files"},
        {"what": "22 ruling files read from the 26 conditions of the BOSS record", "why": "Revelation's rounds differ (ten part rulings, PB2 for W3 and W5, PBRW2/4/4B, WBQ1/WBQ2/WBC with follow-ups)"},
        {"what": "method_record v10, marked INFERRED", "why": "Romans' merged_texts item21 runs gen_method_v10.py; the method record is outside CK1's read scope"},
        {"what": "ground texts rewritten from Revelation's facts (witness licences from the MESSAGE, 12:18 from FAMILIES, 50 low rows measured, its rounds from the BOSS record)", "why": "E-65: no Romans fact passes"},
        {"what": "lane_models added: D1, D2, MERGED_B claude-opus-5-5; D3, D5, MERGED_A claude-fable-5-2; model sentences from Rev/phase0_lanes/build_launch.py constants", "why": "the orchestrator's ruling under OW-42 and OW-44"}]},
    {"rev_path": "Rev/close/close_spec.v1.json", "rom_source_path": None, "rom_source_sha256": None, "changes": [
        {"what": "facts.TEXT.item10_authority: the 'one model family: one voice (OW-19)' clause replaced", "why": "OW-44 point 1: one Fable and one Opus lane are decorrelated, so OW-19 is met"},
        {"what": "facts.LANES: PENDING -> [[A, rev_merged_close_lane_a_a1], [B, rev_merged_close_lane_b_a1]]", "why": "the attempt ids make_merged_lanes.py gives (prefix rev, suffix a1); orchestrator decides"}]},
    {"rev_path": "Rev/review/BRIEF_CLOSE.template.md", **rom("Rom/review/BRIEF_CLOSE.template.md"), "changes": [
        {"what": "'You run on claude-opus-5-5 (OW-25)' -> 'You run on {{MODEL}}, {{MODEL_ROLE}}' and one 'LANE-MODEL: {{MODEL}}' line", "why": "each lane's own model; the launch check reads LANE-MODEL"},
        {"what": "tiers sentence: Opus and Fable lanes decorrelated (OW-44), never cross-provider", "why": "Romans' sentence called every lane one voice, false under OW-44"},
        {"what": "final message names the model; Revelation in the title and E-65 line", "why": "the closer and land_merged_lanes.py read the lane's model from its files"}]},
    {"rev_path": "Rev/review/build_close_launch_rev.py", **rom("Rom/review/build_close_launch.py"), "changes": [
        {"what": "model, Agent word, role text and model sentence from lane_params lane_models; refuses a lane without them and a sentence that does not name the model once", "why": "OW-42/OW-44 per-lane models"},
        {"what": "MESSAGE and the model sentences read by ast from Rev/phase0_lanes/build_launch.py, never imported", "why": "OW-43 a: copied from the tool; importing loads the Phase 0 harness"},
        {"what": "launch check run with --lane-model; brief must hold one LANE-MODEL line", "why": "a brief, message and launch call that disagree are refused"},
        {"what": "own other-book list; pin guard and launch check with --book Rev; SCR under this session", "why": "Revelation's review builder is not imported; book identity"}]},
    {"rev_path": "Rev/review/append_close_row_rev.py", **rom("Rom/review/append_close_row.py"), "changes": [
        {"what": "receipts file Rev/review/rev_review_attempt_receipts.jsonl", "why": "the brief names it; land_merged_lanes.py reads the merged lanes' launch rows there (source_receipts_rel)"},
        {"what": "--model-ordered and --agent-model must equal lane_models; LANE-MODEL and the message sentence checked; launch check with --lane-model", "why": "per-lane models; refuses a model swap"},
        {"what": "no OW-25 grader_fallback fields; producer '(L, model; OW-42, OW-44)' as Revelation's review rows", "why": "OW-42 superseded OW-25 for Revelation"},
        {"what": "launch row outcome RUNNING, agent_model; completion outputs_digest_basis", "why": "the shape of Revelation's existing review rows (MEASURED keys)"}]},
    {"rev_path": "Rev/review/task_MERGED_rev_addendum.md", **rom("Rom/review/task_MERGED_rom_addendum.md"), "changes": [
        {"what": "J0 added: lane models and blindness", "why": "OW-44 points 1 and 2"},
        {"what": "J1: both first lenses L1 and L1F; J2: fix-up rows of W3 and W5 and the late changes; J4: routed_items.v1.jsonl", "why": "Revelation's own lens pair, repairs and routed file"}]},
    {"rev_path": "Rev/close/gen_support_sample_rev.py", **rom("Rom/close/gen_support_sample_rom.py"), "changes": [
        {"what": "two lenses (L1, L1F) on ten parts; row->span through each report's own rows_file, digest-checked", "why": "Revelation has two first lenses; no writer-path guess"},
        {"what": "frame = both lenses read, no DEFECT of either; also counts the L1-alone frame", "why": "a choice the orchestrator rules on (47 vs 51 rows)"}]},
    {"rev_path": "Rev/close/gen_close_evidence_rev.py", **rom("Rom/close/gen_close_evidence_rom.py"), "changes": [
        {"what": "item 14 files: fixup_W3/W5 changes, reviewed_book_changes, confirm_WBF and its follow-up", "why": "Revelation's repairs and its one blind confirmation (BOSS R-LATE, R-CONFIRM)"},
        {"what": "item 1 and 25 texts from Revelation's lenses and models; support sample may be PENDING", "why": "E-65; the sample is written at step 9"}]},
    {"rev_path": "Rev/close/gen_merged_params_rev.py", **rom("Rom/close/gen_merged_params_rom.py"), "changes": [
        {"what": "Revelation pins; rulings from lane_params", "why": "book identity"},
        {"what": "named rows and item-25 rows MEASURED from fix-up id_maps, the support sample and the late changes", "why": "Romans listed its rows by hand; Revelation's are derived from its records"},
        {"what": "questions NQ-1..NQ-8 written from Revelation's records; no disputes-record question", "why": "E-65; the decision trail's files were not in CK1's inputs"},
        {"what": "lane_models, lane_roles, LANE_A/B_MODEL fill, --verify", "why": "per-lane models (OW-44); refuses a swapped file"},
        {"what": "NO_DUTY empty", "why": "a ruling on a duty sentence is the orchestrator's, not a port's"}]}]
for p, why in (("Rom/close/gen_reviewed_book_joined.py", "kept Revelation's own Rev/close/gen_reviewed_book_joined_rev.py"),
               ("Rom/close/gen_row_id_crosswalk.py", "kept Revelation's own Rev/close/gen_row_id_crosswalk_rev.py"),
               ("Rom/review/cwo_sweep_rom.py", "Revelation has its own review/cwo_sweep_rev.py (close_params CWO.sweep_tool)"),
               ("Rom/review/gen_rom_boss_audit.py", "Revelation's BOSS record is installed (written_by names its script)"),
               ("Rom/fable_end_review/gen_routed_items_rom.py", "Revelation's routed items are installed with their generator"),
               ("Rom/close/merged_texts.v1.json", "the orchestrator's texts after D5 (step 9); not portable"),
               ("Rom/close/close_evidence_inputs.v1.json", "the orchestrator's items 16/18/19 (step 14); not portable"),
               ("Rom/close/merged_params.v1.json", "regenerated by gen_merged_params_rev.py"), ("Rom/close/close_spec.v1.json", "Revelation has its own spec")):
    port.append({"rev_path": None, **rom(p), "changes": [{"what": "not ported", "why": why}]})

LEDGER = (SP.parent / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8").split("\n")
QUOTES = [("lane_params D3 role", "ARCHITECT: they draft the book strategy and any method change.", 3985),
          ("lane_params D5 role", "BOSS: a Fable lane rules on every reconciliation, on every accept or reject of a strategy, toolkit or writer part,", 3988),
          ("lane_params D1/D2 role", "Opus 5.5 subagents do bounded build and writer work (staging builders, tool ports, writer parts), always checked by", 3990),
          ("close spec revision, MERGED roles", "Every check from here has two blind lanes, ONE Fable and ONE Opus. The two are decorrelated, so OW-19 is met.", 4141),
          ("close spec revision, J0", "A Fable BOSS lane rules on each reconciliation and on each accept or reject.", 4142),
          ("porting rule", "A book-name swap never runs over quoted authority text: owner words, OW lists, grant names and authorization", 4089)]
quotes = [{"file": f, "quote": q, "source_path": "M8_fable/ERROR_PATTERN_LEDGER.v1.md", "source_line": n, "checked": q in LEDGER[n - 1]} for f, q, n in QUOTES]
S = R["steps"]
cd = S["close_dry"]
STEP = {
    "no parameter is PENDING (every pin measured from disk)": ("CLOSE_EVIDENCE_PIN and NEXT_BOOK_EXPECTED are PENDING (LANES and LANDED_* filled on the mirror)", "step 14 (close evidence) and step 17 (the coordinator names the next book)"),
    "sidecar source present (sidecar_src_rev.jsonl)": ("D2 has not run", "step 7 (land D2)"), "sidecar set == low/medium_low rows": ("D2 has not run", "step 7"),
    "sidecar fields present": ("D2 has not run", "step 7"), "why_low_confidence not boilerplate": ("D2 has not run", "step 7"),
    "gen_sidecars.py --check MATCH": ("D2 has not run", "step 7"),
    "WEB quote fidelity GREEN": ("BLOCKING: the pinned suite report Rev/rows_v1_final.jsonl.validator_report.json (byte copy, SUITE_PIN cb0c7a1d...) says web_quotes status FLAGS, flag_count 5 (MEASURED by the closer on the mirror)", "NONE in the kit: the orchestrator resolves the five flags (adjudicate, or repair under OW-40 with a confirm lane and re-issue the final rows and suite report) before step 17"),
    "CWO parity record reproduces (_cwo_parity.py --check MATCH, GREEN)": ("on the mirror the parity tool printed nothing; its inputs beyond close_params' CWO list were not copied (MIRROR LIMIT, cause not measured)", "the orchestrator's dry run on SP at step 17; if it fails there it is blocking"),
    "grader carrier still transcribes the ledger (gen_grader_models_v3.py --check MATCH)": ("on the mirror the carrier generator did not say MATCH; its inputs beyond the ledger were not copied (MIRROR LIMIT, cause not measured)", "the orchestrator's dry run on SP at step 17, after step 16 changes the carrier"),
    "close evidence pinned, holding a value for every item due at the close act, none UNAVAILABLE": ("close_evidence.v1.json not written", "step 14"),
    "landing manifest present (merged_close/landing_manifest.v1.json)": ("the merged lanes have not run", "step 12"),
    "two distinct blind lanes, both landed and both read": ("the merged lanes have not run", "step 12"),
    "scholar record installed (generator, checker, record, check record)": ("D1 has not run", "step 7 (land D1)"),
    "scholar record check says PASS": ("D1 has not run", "step 7"), "scholar record check is bound to the record's bytes": ("D1 has not run", "step 7"),
    "fable end packet and its generator installed": ("packet not generated", "step 15"), "fable end packet reproduces (--check MATCH)": ("packet not generated", "step 15"),
    "fable end packet over this corpus, rows == low/medium_low": ("packet not generated", "step 15"),
    "fable end packet carries the 280 routed items": ("packet not generated", "step 15"), "fable end packet carries the installed sidecars": ("packet not generated", "step 15"),
    "fable end packet records DEFERRED and no held row": ("packet not generated", "step 15"),
    "targets: every gate of this group could be evaluated": ("MIRROR LIMIT: marathon_progress.yaml, model_manifest.yaml and the shared feeds sit at the M8 root, outside CK1's read scope, so the mirror lacks them", "evaluated on SP at step 17 (anchors: Rom complete, current_book Rev, books_completed 30)"),
    "--acf chosen (the owner's choice between lam_pattern and item22)": ("no --acf in a dry run", "step 17, the owner's choice"),
    "item-22 feed installed; its rows name only chunks of this book": ("D2 has not run", "step 7"),
    "low_confidence_register rows meet the coverage validator's per-book rule": ("no sidecars yet", "step 7"),
    "frontier_escalation_queue rows meet the coverage validator's per-book rule": ("no sidecars yet", "step 7"),
    "shared feed shapes: every gate of this group could be evaluated": ("MIRROR LIMIT: atlas_candidate_feed.jsonl is at the M8 root, outside CK1's read scope", "evaluated on SP at step 17")}
unmet = [{"gate": g, "why": STEP.get(g, ("not classified", "UNKNOWN"))[0], "step_that_meets_it": STEP.get(g, ("", "UNKNOWN"))[1]} for g in cd["unmet"]]
unmet += [{"gate": "lane A: completion receipt COMPLETED on claude-opus-5-5 (not yet evaluated: no landing manifest)", "why": "INFERRED from _close_book.py lines 450-452: the closer wants model_actual == the carrier's one model, MEASURED claude-opus-5-5 on the mirror; lane A runs on claude-fable-5-2", "step_that_meets_it": "the orchestrator installs the per-lane model change (step 16)"},
          {"gate": "lane A: final check names the carrier's model (not yet evaluated: no landing manifest)", "why": "INFERRED from _close_book.py lines 462-464: final_check and lane_meta must name the carrier's model; lane A names claude-fable-5-2", "step_that_meets_it": "the orchestrator installs the per-lane model change (step 16)"}]
report = {
    "attempt_id": "rev_close_kit_build_ck1_a1", "execution_id": "rev_close_kit_build_ck1_a1#e1", "model": "claude-opus-5-5", "book": "Rev",
    "status": "complete for the launch path of D1, D2, D3, D5 and the merged inputs; the closer dry run lists every unmet gate with its step; one gate is BLOCKING",
    "inputs_verified": {"pinned": 54, "mismatches": 0, "brief_sha256": "996c64c8eeaab81372e9cfee0e17b68bd5527c5fa0c3382eb61b2bb1e02f7bf5",
                        "contract_sha256": "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66", "detail": "work/pins_verified.json"},
    "further_files_read": {"note": "opened by exact paths that pinned files name; digests of every byte copy are in work/proof_results.json 'copied'",
                           "read_in_context": [{"path": p, "sha256": sha(SP / p)} for p in ("Rev/phase0_lanes/build_launch.py", "campaign/_launch_message_check.py",
                                               "campaign/m8_execution_efficiency.py", "Rev/rev_phase0_attempt_receipts.jsonl", "Rev/review/landed/lens_L1_W1.json",
                                               "Rev/review/landed/lens_L1F_W1.json", "Rev/close/reviewed_book_changes.v1.json", "Rev/review/landed/fixup_W3_changes.json",
                                               "Rev/review/landed/fixup_W5_changes.json", "Rev/review/landed/ruling_PB_W1.json", "Rev/review/coverage/ruling_WBQ1.json",
                                               "Rev/review/coverage/ruling_WBC.json", "Rev/review/coverage/confirm_WBF.json", "Rev/review/coverage/confirm_WBF_followup.json")],
                           "workspace_policy": "C:/Users/lowel/.agent-governance/WORKSPACE_LIFECYCLE.md lines 15-54 (preflight scope)",
                           "byte_copies": len(R["copied"]), "copy_failed": R["copy_failed"]},
    "produced": produced, "port_table": port, "authority_quotes": quotes,
    "lane_models": {"D1": "claude-opus-5-5 (opus)", "D2": "claude-opus-5-5 (opus)", "D3": "claude-fable-5-2 (fable)", "D5": "claude-fable-5-2 (fable)",
                    "MERGED_A": "claude-fable-5-2 (fable)", "MERGED_B": "claude-opus-5-5 (opus)", "reconciliation_boss": "a Fable lane (OW-44 point 2), not built by CK1",
                    "dry_builds": {L: {k: S["brief_" + L]["out"].get(k) for k in ("model", "agent_model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256", "message_sha256")} for L in ("D1", "D2", "D3", "D5")}},
    "close_spec_revision": {"old_text": json.loads((OUT / "close_spec_pairs.json").read_text(encoding="utf-8"))[0][0],
                            "new_text": json.loads((OUT / "close_spec_pairs.json").read_text(encoding="utf-8"))[0][1],
                            "second_pair": json.loads((OUT / "close_spec_pairs.json").read_text(encoding="utf-8"))[1],
                            "spec_before": "bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f", "spec_after": sha(OUT / "install/Rev/close/close_spec.v1.json"),
                            "applied_on_mirror": S["set_spec_text"]["out"]},
    "dry_run": {"tool": "mirror copy of campaign/_close_book.py (bc0e73af...) --book Rev --m8-root OUT/mirror2/M8_fable --dry-report OUT/dry_close",
                "params": "remade on the mirror by _make_close_params.py --allow-pending over the revised spec", "gates": cd["gates_total"],
                "met": cd["gates_total"] - cd["gates_unmet"], "unmet": unmet, "grader_model_from_carrier": cd.get("grader_model_from_carrier")},
    "generators_twice": R["twice"],
    "refusals": [{k: x[k] for k in ("case", "expected", "refused_as_expected", "said")} for x in R["refusals"]]
                + [{"case": "positive control: recorder launch of D1 on the built message", "expected": "accepted (dry run)", "refused_as_expected": S["recorder_positive_control_D1"]["rc"] == 0, "said": S["recorder_positive_control_D1"]["out"]}],
    "shared_tool_patches": [{"tool": "campaign/close_kit/make_merged_lanes.py", "installed_sha256": PINS["campaign/close_kit/make_merged_lanes.py"],
                             "patched_sha256": sha(OUT / "shared_tool_patches/campaign/close_kit/make_merged_lanes.py"),
                             "what_stops_it": "line 131 writes 'on Opus as a recorded grader_fallback (OW-25)' into both merged table rows; lane A runs on claude-fable-5-2 and the recorder copies the role into the receipt",
                             "patch": "role = merged_params lane_roles[L] when present, else the old text (one expression; diff in shared_tool_patches/make_merged_lanes.py.diff)",
                             "proof_revelation": S.get("rev_merged_roles"), "proof_romans": {"identical_table_specs_task_stdout": S["rom_patch_equivalence"]["identical"],
                                                                                           "results": S["rom_patch_equivalence"]["results"]}},
                            {"tool": "campaign/_close_book.py and campaign/grader_models.v3.json", "patch": "NONE by CK1 (the brief: the orchestrator prepares the per-lane model change)"}],
    "measured_for_the_merged_lanes": S["merged_params_measured"] | {"ruling_duty_sentences": S["ruling_duty_sentences"]},
    "decisions_for_the_orchestrator": [
        "Close spec: apply the two pairs in close_spec_pairs.json (item10_authority under OW-44; LANES filled) or not (INSTALL_PLAN step 3).",
        "BLOCKING: the suite report pinned for the final rows says web_quotes FLAGS with 5 flags; the closer's 'WEB quote fidelity GREEN' gate cannot be met by any step of the kit.",
        "Method record: lane_params names BIBLE_CHUNKING_METHOD.v10.md (INFERRED); confirm before make_close_lanes.py.",
        "Support sample frame: both first lenses (47 rows, sample of 10, MEASURED) or L1 alone (51 rows).",
        "J2 load: ITEM25_ROWS measures 84 of 95 rows, because the late changes touched most rows; narrow it (for example to the 17 rows the fix-ups rebuilt and the changes WBF flagged) or keep it.",
        "Open ruling duty E7 (sha256 f498c99689fc..., /unresolved_uncertainty/1/why_it_matters, text 'OW-19 and OW-44 set two blind lanes as the floor for a check;'): it is in the seventh ruling file of lane_params order, INFERRED Rev/review/landed/ruling_PB2_W5.json. A NO_DUTY entry could say it restates the floor the merged pair itself meets; the orchestrator rules.",
        "Install the make_merged_lanes.py patch (shared tool, additive; Romans equivalence MEASURED) or carry lane roles another way.",
        "D3's model sentence is new text (no Revelation constant names an architect of method changes); D5 and MERGED_A use FABLE_BOSS_LINE and FABLE_CHECK_LINE with 'Fable' filled as claude-fable-5-2 by one exact replacement; MERGED_B uses OPUS_CHECK_LINE, whose text CK1 did not read (the builder reads it; the MERGED_B brief was not built).",
        "The receipts gain an agent_model field; Revelation's earlier Fable launch rows wrote model 'fable', these write claude-fable-5-2.",
        "Romans' NQ-9 (the disputes record) has no Revelation twin here: the decision trail's file names were not in CK1's inputs; add a pin and a question if wanted.",
        "Rev/review/coverage/corrections_26.json is listed among the rulings in reviewed_book_changes.v1.json but named by no BOSS condition; CK1 did not pin it as a ruling.",
        "The Fable boss on the merged reconciliation (OW-44 point 2) has no tool in the kit: build its brief as the book's other BOSS rulings."],
    "what_i_did_not_check": [
        "CAMPAIGN_CLOSE_GATE.v1.md, METHOD_PROPOSER_BRIEF.md, the method record, the shared proposals log and the Daniel templates: outside the read scope; mirror stubs stand in, so the dry briefs' digests for those pins are the stubs'.",
        "Why _cwo_parity.py and gen_grader_models_v3.py did not say MATCH on the mirror (their extra inputs were not identified).",
        "The MERGED_A and MERGED_B briefs: not dry-built, because their pins name files that exist only after steps 7-10.",
        "_test_close_book_gates.py, _book_close_status_ow12.py, gen_fable_end_packet.py, land_merged_lanes.py, install_close_outputs.py, add_close_lane.py, retain_scratch_outputs.py and build_lf_support_sample.py were not run; only their argument lines or the parts named above were read.",
        "The non-dry builder path (pin guard, write-once on SP) and a real recorder write: only dry runs.",
        "The landed manifest on SP: the mirror's (58 outputs, 608 not matching) reflects a mirror without the landed files.",
        "The truth of the ground texts beyond the files cited in port_table; the decision trail's closing check."],
    "e19_selfreport": ("I ran no listing and no glob, and no Grep, Glob or Read on a directory: every call named one exact file. I opened only pinned files and "
                       "files that pinned files name by exact path, plus the workspace policy file. My scripts opened named paths only; the mirror was filled "
                       "by exact-path byte copies. Two disclosures: the shared tools under test did what they do inside OUT's mirror (the landed-manifest "
                       "builder walks LANDED_ROOTS and the closer tests file presence there), as the brief ordered; and a first harness draft held a mirror "
                       "rmtree and unlinks, removed before any run, so nothing was deleted. I wrote only under OUT, ran no git, wrote no receipt, touched no registry."),
    "workspace_record": {"path": str(OUT), "owner": "this lane (rev_close_kit_build_ck1_a1#e1)", "purpose": "CK1 mirror, proofs and install candidates",
                         "git": "none (not a worktree)", "retained_temporary_paths": [str(OUT / "mirror"), str(OUT / "mirror2"), str(OUT / "romeq_make_merged_lanes"),
                                                                                       str(OUT / "romeq_make_merged_lanes_patched"), str(OUT / "dry"), str(OUT / "dry_close"), str(OUT / "work")],
                         "final_disposition": "retained for the orchestrator's review; cleanup is the orchestrator's under the workspace policy"},
    "tool_calls_used": "about 88 at this write (the lane's own count; the runtime's count is authoritative)"}
fm = OUT / "final_message.md"
fm.write_bytes(("\n".join([
    "# CK1 (rev_close_kit_build_ck1_a1#e1, claude-opus-5-5): Revelation close kit port",
    "",
    "- Inputs: 54/54 pins matched; brief and contract digests verified.",
    "- Built in OUT/install (10 files): close table seed, lane_params with lane_models, revised close spec, close builder,",
    "  close recorder and template (each lane's own model), support-sample, close-evidence and merged-params generators, merged addendum.",
    "- Models: D1, D2, MERGED_B claude-opus-5-5; D3, D5, MERGED_A claude-fable-5-2. Dry briefs D1, D2, D3, D5 each name their model;",
    "  brief pin check MATCH and launch-message check MATCH (with --lane-model) on all four.",
    "- Every generator run twice: byte-identical (%d of %d)." % (sum(1 for v in R["twice"].values() if v), len(R["twice"])),
    "- Refusals: %d of %d cases refused as expected, plus a positive control." % (sum(1 for x in R["refusals"] if x["refused_as_expected"]), len(R["refusals"])),
    "- Closer dry run on the mirror: %d gates, %d unmet; each has its step in report.json, and the two lane-A model gates are listed" % (cd["gates_total"], cd["gates_unmet"]),
    "  for step 16 (the orchestrator's per-lane model change).",
    "- BLOCKING: the pinned suite report says web_quotes FLAGS (5); no step of the kit meets 'WEB quote fidelity GREEN'.",
    "- Shared tool: additive patch to make_merged_lanes.py (lane roles per lane); Romans output identical old vs new; Revelation rows",
    "  name their own models. _close_book.py and the carrier were not touched.",
    "- Close spec: 'one model family: one voice (OW-19)' replaced per OW-44 point 1; LANES filled. The orchestrator decides.",
    "- Decisions waiting: 12 (report.json). Not checked: 7 items (report.json).",
    "- E-19: no listing, no glob, no directory given to any tool. Wrote only in OUT; no git, no receipt, no registry, nothing deleted.",
    "- Files: OUT/INSTALL_PLAN.md, OUT/report.json, OUT/install/..., OUT/shared_tool_patches/..., OUT/work/proof_results.json."]) + "\n").encode("utf-8"))
(OUT / "work/progress.json").write_bytes((json.dumps({"execution_id": "rev_close_kit_build_ck1_a1#e1", "completed_units": ["pins", "install files", "mirror", "proofs",
    "install plan", "report"], "next_cursor": "none: ready_for_final_check", "status": "ready_for_final_check", "accepted": False}, indent=1) + "\n").encode("utf-8"))
report["produced"].append({"path": "final_message.md", "sha256": sha(fm), "what": "the final message, at most 30 lines"})
(OUT / "report.json").write_bytes((json.dumps(report, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"quotes_checked": [q["checked"] for q in quotes], "unmet": len(unmet), "produced": len(report["produced"]),
                  "final_message_lines": len(fm.read_text(encoding="utf-8").splitlines())}))
