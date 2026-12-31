"""Composes OUT/ruling.json, OUT/final_message.md and the second delta from my own result files. Replays the corrections from CK1's bytes."""
import ast, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import findings_src as F
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
CK1 = os.path.join(SP, "Rev", "close", "landed", "CK1_e1")
sha = lambda b: hashlib.sha256(b).hexdigest()
J = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
pins, C, PB, PF, PM, GC = J("pins_verified.json"), J("corrections_resolved.json"), J("proof_mirror_base.json"), J("proof_mirror_final.json"), J("proof_merged.json"), J("gate_compare.json")
corr, exp = C["corrections_in_order"], C["expected_corrected_sha256"]
# replay: plain find/replace, in order, from CK1's bytes
text = {}
for c in corr:
    f = c["file"]
    if f not in text:
        src = os.path.join(CK1, f) if f in ("INSTALL_PLAN.md", "close_spec_pairs.json") else os.path.join(CK1, "install", f.replace("/", os.sep))
        text[f] = open(src, "rb").read().decode("utf-8")
    assert text[f].count(c["find"]) == 1, (c["id"], text[f].count(c["find"]))
    text[f] = text[f].replace(c["find"], c["replace"])
replay = {}
for f, t in text.items():
    disk = open(os.path.join(OUT, "corrected", f.replace("/", os.sep)), "rb").read()
    replay[f] = sha(t.encode("utf-8")) == exp[f] == sha(disk) and b"\r" not in disk
assert all(replay.values()) and set(replay) == set(exp), replay
MSP = os.path.join(OUT, "mirror", "final", "M8_fable", "sp_durable")
in_mirror = {f: sha(open(os.path.join(MSP, f.replace("/", os.sep)), "rb").read()) == exp[f] for f in exp if f.startswith("Rev/")}
assert all(in_mirror.values()), in_mirror
# the corrected other-book list
tree = ast.parse(text["Rev/review/build_close_launch_rev.py"])
node = [n.value for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "OTHER_BOOK"][0]
OB = eval(compile(ast.Expression(node), "x", "eval"), {"re": re})
ob = {w: bool(OB.search("the lane read %s yesterday" % w)) for w in ("Mark", "Acts", "Job", "Ruth", "Kings", "Psalm", "mark", "acts", "Revelation", "Rev")}
assert all(ob[w] for w in ("Mark", "Acts", "Job", "Ruth", "Kings", "Psalm")) and not any(ob[w] for w in ("mark", "acts", "Revelation", "Rev")), ob
ids = {c["id"] for c in corr}
findings = {}
for x in F.FINDINGS:
    assert set(x["remedy_ids"]) <= ids, x["id"]
    findings.setdefault(x["lane"], {})[x["id"]] = {k: v for k, v in x.items() if k not in ("lane", "id")}
cited = {i for x in F.FINDINGS for i in x["remedy_ids"]}
DEC = {"K10": "decided: the 4 L1-only rows listed outside the frame", "K11": "decided: as K10", "K12": "decided: as K10", "K13": "decided: as K10",
       "K14": "decided: E7 is a duty", "K15": "decided: E7 is a duty", "P09": "decided: frame 47 and the duty, in the plan", "K18": "decided: NQ-9 pins"}
uncited = sorted(ids - cited)
assert set(uncited) <= set(DEC), uncited
cnt = lambda lanes, r: sum(1 for x in F.FINDINGS if x["lane"] in lanes and x["ruled"] == r)
up, dis = cnt(("CK1C1", "CK1C2"), "UPHELD"), cnt(("CK1C1", "CK1C2"), "DISMISSED")
twice_ok = all(PF["twice"].values()) and PM["merged_params_second_build_identical"] and all(PM["briefs"][l]["twice_identical"] for l in PM["briefs"])
briefs = {**{L: {k: v[k] for k in ("model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256")} for L, v in PF["briefs"].items()},
          **{L: {k: v[k] for k in ("model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256")} for L, v in PM["briefs"].items()}}
want = {"D1": "claude-opus-5-5", "D2": "claude-opus-5-5", "D3": "claude-fable-5-2", "D5": "claude-fable-5-2", "MERGED_A": "claude-fable-5-2", "MERGED_B": "claude-opus-5-5"}
briefs_ok = all(briefs[L]["model"] == want[L] and briefs[L]["brief_pin_check"] == "MATCH" and briefs[L]["launch_message_check"] == "MATCH" for L in want)
gates_ok = GC["met_in_base_now_unmet"] == []
assert twice_ok and briefs_ok and gates_ok
mirror_results = {
 "mirror": "OUT\\mirror\\final\\M8_fable\\sp_durable (corrected) and OUT\\mirror_base\\M8_fable\\sp_durable (CK1's files as delivered). The root folder is named M8_fable because _launch_message_check.py line 63 wants that name before the ledger's file name; under a root named M8 all four messages were refused with the gap 'ledger path to verify' (MEASURED).",
 "corrections_applied_in_order": {"count": len(corr), "each_find_occurs_exactly_once_when_reached": True, "replay_from_CK1_bytes_gives_expected_sha256": replay,
                                  "corrected_install_files_in_the_mirror_match": in_mirror,
                                  "four_pairs_on_the_installed_spec_bbc4dff8_give_the_corrected_spec": C["pairs_reproduce_corrected_spec"] and PF["spec_sha256"] == exp["Rev/close/close_spec.v1.json"]},
 "generators_rerun_twice_byte_identical": {"result": "PASS", "detail": {**PF["twice"], "gen_merged_params_rev.py --write then --check": PM["merged_params_second_build_identical"],
                                           **{"build_close_launch_rev.py " + l: PM["briefs"][l]["twice_identical"] for l in PM["briefs"]}}},
 "dry_briefs": {"result": "PASS", "the_four_the_brief_names": ["D1", "D2", "D3", "D5"], "also_built_with_stand_ins": ["MERGED_A", "MERGED_B"], "detail": briefs},
 "closer_dry_run": {"result": "PASS", "uncorrected": {"gates": GC["base_gates"], "unmet": GC["base_unmet"]}, "corrected": {"gates": GC["corrected_gates"], "unmet": GC["corrected_unmet"]},
                    "met_before_and_unmet_now": GC["met_in_base_now_unmet"], "gates_only_in_corrected": GC["gates_only_in_corrected"], "gates_only_in_uncorrected": GC["gates_only_in_base"],
                    "newly_met": GC["newly_met"], "dry_report_models": PF["dry_report_models"],
                    "note": "The v3 transcription gate (unmet before) is replaced by the v4 one (unmet in the mirror, where the older carrier generators are absent): no met gate was lost. The uncorrected run's 27 unmet names equal CK1C1's list."},
 "support_sample": PF["support_sample"],
 "merged_parameters_draft_before_stand_ins": {k: PF["gen_merged_params_rev.py"][k] for k in ("sha256", "pins", "named_rows", "item25_rows", "open_ruling_duties")},
 "uncorrected_merged_parameters_draft": {k: PB["gen_merged_params_rev.py"][k] for k in ("pins", "item25_rows", "open_ruling_duties")},
 "merged_path_with_stand_ins": {"stand_ins": PM["stand_ins"], "merged_params": PM["merged_params"], "verify": PM["merged_verify"], "table_roles": PM["table_roles"],
                                "task_merged": PM["task_merged"], "recorder": PM["recorder"], "land_negative_control": PM["land_negative_control"], "land_dry": PM["land_dry"],
                                "land": PM.get("land"), "closer_lane_gates_after_landing": PM["lane_gates_after_landing"],
                                "briefs_hold": {l: {**PM["briefs"][l]["has"], "mandatory_rows": PM["briefs"][l]["mandatory_n"], "mandatory_has_W5-001_and_W5-002": PM["briefs"][l]["mandatory_has_duty_rows"]} for l in PM["briefs"]},
                                "note": "'grader_fallback (OW-25)' is still in each merged brief: it is the shared task's text, which J0 now sets aside in the same brief."},
 "other_book_list_after_K05": ob,
 "web_quote_gate": "untouched: no correction changes a file that implements or feeds it; it was unmet before and is unmet after, as the brief expects",
}
ruling = {
 "attempt_id": "rev_close_kit_boss_ck1b_a1", "model": "claude-fable-5-2",
 "inputs_verified": {"brief_sha256": "eb04386cd035a4065f61c8ed5c6f754df87b701ddc35fa709c32497220ed3fc8 MATCH", "pins": len(pins), "mismatches": sum(1 for p in pins if not p["match"]),
                     "files_with_cr": sum(1 for p in pins if p["cr"]), "files": [{"path": p["path"], "sha256": p["measured"], "match": p["match"]} for p in pins],
                     "moved_since_CK1_copied_them": "five files CK1 listed differ from CK1's copy digests; four are at my brief's pins (the closer, its gate test, make_merged_lanes.py, build_launch.py), the fifth (Rev/rev_phase0_attempt_receipts.jsonl) is append-only and not pinned to me"},
 "findings": findings, "disagreements": F.DISAGREEMENTS,
 "corrections_in_order": corr,
 "corrections_for_decided_items_not_tied_to_a_finding": {i: DEC[i] for i in uncited},
 "expected_corrected_sha256": exp,
 "mirror_results": mirror_results, "check_lanes_judged": F.CHECK_LANES,
 "ruling": "ACCEPT_WITH_CORRECTIONS",
 "ruling_reason": "The port's design is sound and its dry proofs reproduce. Its faults are local and each has an exact, measured correction; with them applied, every step-4 check passes and the merged path runs end to end in the mirror. Nothing needs a rebuild lane.",
 "counts": {"check_lane_findings": up + dis, "upheld": up, "of_which_in_part": sum(1 for x in F.FINDINGS if x.get("ruled_in_part")), "dismissed": dis,
            "boss_findings_upheld": cnt(("BOSS",), "UPHELD"), "corrections": len(corr), "files_corrected": len(exp)},
 "unresolved_uncertainty": F.UNCERTAIN, "what_i_did_not_check": F.NOT_CHECKED,
 "e19_selfreport": "No listing, glob, existence check or recursive search outside my mirror; every pinned file was opened by its exact path. Inside OUT my scripts test for their own outputs. Two of my command outputs were too long and the runtime saved them under C:\\Users\\lowel\\.claude\\projects\\...\\tool-results; I read one. The first mirrors at OUT\\mirror\\M8 and OUT\\mirror_base\\M8 are left in place and unused.",
}
open(os.path.join(OUT, "ruling.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(ruling, ensure_ascii=False, indent=1) + "\n")
rs = sha(open(os.path.join(OUT, "ruling.json"), "rb").read())
msg = """# CK1B (Fable boss) on the Revelation close kit: ACCEPT_WITH_CORRECTIONS
Attempt rev_close_kit_boss_ck1b_a1, claude-fable-5-2. Brief digest MATCH; %d pins, 0 mismatches. ruling.json sha256 %s.
Findings of the two check lanes: %d. UPHELD %d (two of them in part), DISMISSED %d (CK1C1-F8, CK1C2-F8, CK1C2-F9). Boss findings: 4, all upheld.
Corrections: %d exact find/replace, in order, over %d files; corrected files and their LF digests are in OUT\\corrected and ruling.json.
Step 4, in my mirror (OUT\\mirror\\final\\M8_fable\\sp_durable; baseline OUT\\mirror_base\\M8_fable\\sp_durable):
- corrections applied in order: PASS. Each find occurs once; a replay from CK1's bytes gives the expected digest for all %d files.
- one spec edit: the four pairs on the installed spec (bbc4dff8) give 70de628e09ab...; set_spec_text.py ran clean.
- changed generators twice: PASS, byte-identical (parameters, landed manifest, support sample, merged parameters, close evidence, six briefs).
- four dry briefs: PASS. D1 and D2 on claude-opus-5-5, D3 and D5 on claude-fable-5-2; pin check MATCH and launch-message check MATCH for each.
- closer dry run: PASS. Uncorrected 68 gates, 27 unmet; corrected 69 gates, 27 unmet; no gate met before is unmet now; the lane-map gate is new and MET (A claude-fable-5-2, B claude-opus-5-5).
- decided items: frame 47, sample 10, 4 L1-only rows listed (W4-010, W5-006, W5-007, W8-012); item 25 keeps 84 rows; E7 duty carried (open duties none); NQ-9 and NQ-10 added, 63 pins.
- gap closed (checked by neither lane): the merged path with stand-in files. MERGED_A and MERGED_B briefs MATCH/MATCH on their own models; recorder rows hold both keys; land_merged_lanes.py written 14; without the two keys it stops with KeyError (CK1C1-F1 proved).
Changed since my first draft: K19 moved to lane_models.D5.role_text, because task_D5.md has no GROUND token and ground.D5 reaches no brief (measured).
For the coordinator: install the WEB-quote byte fix before any lane or generator that pins the final rows (plan step 4); item10_authority still cites OW-25; see unresolved_uncertainty (12 items).
Mirror limit: the v4 transcription gate is unmet in the mirror (older carrier generators absent); confirm it MET on SP.
Not checked: the non-dry builder path, the end packet tool, the closer's gate test, a line-by-line port diff (REPORTED by both lanes).
I ran no listing and no glob outside my mirror, wrote only in OUT, ran no git, wrote no receipt and touched no registry or SP file.
""" % (len(pins), rs, up + dis, up, dis, len(corr), len(exp), len(exp))
assert len(msg.strip().split("\n")) <= 20
open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n").write(msg)
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "rev_close_kit_boss_ck1b_a1", "execution_id": "rev_close_kit_boss_ck1b_a1#e1",
         "previous": "delta_01_baseline_and_first_corrected_run.json",
         "completed_units": ["U6 K19 moved to role_text and proved in the D5 brief", "U7 step 4 rerun in a fresh corrected mirror (work/proof_mirror_final.json, work/gate_compare.json)",
                             "U8 merged path end to end (work/proof_merged.json)", "U9 ruling.json and final_message.md composed by work/compose_ruling.py"],
         "next_cursor": "none: the review is whole", "pending_checks": [], "status": "complete", "accepted": False,
         "note": "accepted stays false: acceptance is the orchestrator's, after it applies and byte-verifies",
         "final_outputs": {"ruling.json": rs, "final_message.md": sha(msg.encode("utf-8")), "corrected": exp}}
open(os.path.join(OUT, "delta_02_final.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(delta, ensure_ascii=False, indent=1) + "\n")
print("ruling", rs, "| upheld", up, "dismissed", dis, "| corr", len(corr), "files", len(exp), "| uncited", uncited, "| lines", len(msg.strip().split("\n")))
print("final_message", sha(msg.encode("utf-8")), "| keys", list(ruling))
