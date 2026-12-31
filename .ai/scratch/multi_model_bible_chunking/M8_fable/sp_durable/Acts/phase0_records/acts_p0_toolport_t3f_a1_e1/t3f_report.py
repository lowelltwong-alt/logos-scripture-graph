"""Acts T3F: write final_message.md first, then report.json (LF only) carrying final_message.md's sha256."""
import hashlib, json, os, sys
sys.dont_write_bytecode = True
OUT = os.path.dirname(os.path.abspath(__file__))
MIR = os.path.join(OUT, "mirror", "M8", "sp_durable")
sha = lambda b: hashlib.sha256(b).hexdigest()
J = lambda n: json.load(open(os.path.join(OUT, n), encoding="utf-8"))
fsha = lambda p: sha(open(os.path.join(OUT, p), "rb").read())
crlf = lambda p: open(os.path.join(OUT, p), "rb").read().count(b"\r\n")
iv, base, ad, adj, tr, br, su = (J(n) for n in ("inputs_verified.json", "baseline_stage.json", "adapter_report.json",
                                                 "adjacent_rp_starts.json", "test_run.json", "broken_copy_runs.json", "suite_run.json"))
man = J(os.path.join("tmp", "test_manifest.json"))
t3f_res = [{"name": r["name"], "ok": r["ok"]} for r in man["results"] if "T3F" in r["name"]]
t3f_vec = [r["name"] for r in man["results"] if "exact-verse RP start" in r["name"]]
# measured for the record: WEB-side adjacency and shared WEB keys (not in this lane's vector scope)
sys.path.insert(0, os.path.join(MIR, "Acts", "tools"))
import acts_lib  # noqa: E402
pm = json.load(open(os.path.join(MIR, "Acts", "pmarks_Acts.json"), encoding="utf-8"))
WS, WM = set(pm["web_paragraph_starts"]), set(pm["web_paragraph_midverse"])
pair = lambda k: tuple(int(x) for x in k.split(".")[1:])
wo = sorted(acts_lib.WEB_VERSES)
wn = lambda p: min((q for q in wo if q > p), default=None)
web_adj = sorted((k for k in WS if pair(k) in acts_lib.WEB_VERSES and wn(pair(k)) and "Acts.%d.%d" % wn(pair(k)) in WS | WM), key=pair)
files = {n: {"sha256": fsha(os.path.join("stage", n)), "adapter_printed_sha16": ad["tools"][n]["sha256"]} for n in ad["tools"]}
bl = {b["copy"]: b for b in br}
fm = ["# Acts T3F (fix-up round 1) - acts_p0_toolport_t3f_a1#e1, claude-opus-5-5, grader_fallback (OW-25)",
      "Residual: baseline stage0 0 (stage 1/4); T3F stage 0, all four files compile (stage 2/4). Not installed.",
      "Added: 2 exact SUBS on _test_marks_tools_acts.py (created vectors only; logic_changes empty; 3 tools byte-identical to baseline).",
      "  (a) loaded-set checks: build_marks fed each pmarks list ALONE (RP starts 100, RP mid 10, WEB starts 271, WEB mid 22,",
      "      SBL 677), entry by entry and type-pure; the module's own load path per type both ways; MIDVERSE RP/WEB; types only RP/WEB/SBL.",
      "  (b) adjacent RP starts measured by script: %d (%s); one exact-verse absence vector each (no span, no 'after':" % (adj["count"], ", ".join(adj["verses"])),
      "      reads N alone, W1 out of play). 12:25 is not adjacent (its next, 13:1, carries no RP mark).",
      "Test (mirror): exit %d, %d/%d checks (was 1898/1898), %s vectors." % (tr["exit"], tr["ok"], tr["checks"], tr["summary_line"].get("vectors"))]
fm.append("Broken copies (each one fault, each run with --tools-dir): all %d fail." % len(br))
for b in br[:4]:
    fm.append("  %s: %d failed, e.g. %s" % (b["copy"].split("/")[1], b["failed"], "; ".join(b["failed_checks"][:2])[:200]))
fm.append("  9 adjacent copies (main() drops only that start): each fails exactly its own exact-verse vector (t3cm_1275..t3cm_1283), nothing else.")
fm.append("Suite (2 synthetic rows with boundary_evidence_refs): every member but the dead citation_sweep returned one JSON object;")
fm.append("  role_tokens GREEN, entries_read 3; mark_symmetry FLAGS (synthetic rows); suite exit 1 (dead member is HARD, by design).")
fm.append("Could not / did not: run check_brief_vs_suite --selftest; read the OW-48 ledger range (digest verified only); claim-path")
fm.append("  exact-verse vectors for WEB/SBL (loader-level only); a 24:10 start dropped in main() is unobservable (its mid-verse key is identical).")
fm.append("Finding: the test's --manifest and the suite's report use write_text without newline='\\n' -> CRLF on Windows (measured). Not changed.")
assert len(fm) <= 20, len(fm)
with open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(fm) + "\n")
out_sha = fsha("final_message.md")
report = {
    "attempt_id": "acts_p0_toolport_t3f_a1", "execution_id": "acts_p0_toolport_t3f_a1#e1", "model": "claude-opus-5-5",
    "grader_role": "grader_fallback (OW-25)", "book": "Acts",
    "inputs_verified": {"count": len(iv["rows"]), "all_match": iv["all_match"], "copies_byte_exact": all(r.get("copy_match", True) for r in iv["rows"]),
                        "file": "inputs_verified.json", "file_sha256": fsha("inputs_verified.json")},
    "spec_sha256": fsha("spec_t3.py"),
    "baseline_stage": {"residual_count": base["residual_count"], "sha256": {n: v["sha256"] for n, v in base["files"].items()},
                       "note": "stage run 1/4; the adapter exited 0; its stdout was captured by a PowerShell redirect (BOM) and parsed with utf-8-sig, so stage0_report.raw is not an LF artifact; adapter_report.json is the T3F stage's"},
    "adapter_run": {"command": ad["_command"], "residual_count": ad["residual_count"], "files": files, "stage_runs_used": 2,
                    "unchanged_from_baseline": [n for n in files if files[n]["sha256"] == base["files"][n]["sha256"]]},
    "substitutions_added": [
        {"tool": "_test_marks_tools_acts.py", "old_prefix": "for k in sorted(RPM):\\n    cmv(\"RP mid-verse pilcrow\", JL(217, C)",
         "what": "after the RP mid-verse vectors: ADJ_RP computed by code (RP starts whose next RP-face verse carries an RP start or mid-verse key), a check pinning its measured count (9), and one created exact-verse vector per adjacent start: 'No pilcrow stands at N.' with no span, expecting false_mark_absence_claim",
         "why": "gap 1: W1 lets the neighbour meet a positive claim at N, so 'every RP start' cannot see N dropped; check_marks' absence arm reads readings(N) only unless an 'after' word is present (check_marks.py lines 878-882), and with no span there is no seam exclusion"},
        {"tool": "_test_marks_tools_acts.py", "old_prefix": "_spec.loader.exec_module(_cmm)\\n",
         "what": "after the in-process import of the check_marks under test: 5 isolated loaded-set checks (build_marks fed each pmarks list alone, compared entry by entry, type-pure), 3 per-type checks on the module's own load path (its load_pmarks then build_marks) both ways, 1 type-vocabulary check, 2 MIDVERSE checks",
         "why": "gap 1: compare every loaded set with pmarks_Acts.json entry by entry, whatever W1 allows; isolation prevents masking (24:10 is both an RP start and an RP mid-verse key)"}],
    "logic_changes": [],
    "adjacent_rp_starts": adj,
    "loaded_set_checks": {"how": "in-process, against TOOLS/check_marks.py (the copy under test, so --tools-dir broken copies are seen); isolated sets catch a loader drop even where another list carries the same key; the load-path checks catch an added or dropped key per type; they do not see a drop made inside main() - the claim-path vectors cover that",
                          "results_on_staged_tools": t3f_res,
                          "exact_verse_vectors": t3f_vec},
    "test_run": {"command": tr["command"], "exit": tr["exit"], "checks": tr["checks"], "ok": tr["ok"], "failed": tr["failed"],
                 "summary_line": tr["summary_line"], "tool_sha256": tr["tool_sha256"]},
    "broken_copy_runs": [{"copy": b["copy"], "fault": b["fault"], "copy_sha256": b.get("copy_sha256"), "exit": b.get("exit"),
                          "checks": b.get("checks"), "failed": b.get("failed"), "failed_checks": b.get("failed_checks"),
                          "failed_t3f_checks": b.get("failed_t3f")} for b in br],
    "suite_run": {k: su[k] for k in ("command", "rows", "suite_exit", "summary", "members", "all_but_citation_sweep_one_object",
                                     "citation_sweep_dead", "report_file", "member_write_sites")},
    "for_fable_end_review": [],
    "adapter_findings": [
        {"finding": "E-73 hazard: _test_marks_tools_acts.py writes --manifest with Path.write_text(...) and no newline='\\n' (staged line 920), and run_validator_suite.py writes its report the same way (line 154); on Windows both carry CRLF",
         "evidence": {"tmp/test_manifest.json_crlf": crlf(os.path.join("tmp", "test_manifest.json")),
                      "tmp/suite/rows.jsonl.validator_report.json_crlf": crlf(os.path.join("tmp", "suite", "rows.jsonl.validator_report.json"))},
         "action": "not changed (an output-encoding fix is a behaviour change this round did not order); this lane re-emitted LF copies of what it needed (test_run.json, suite_run.json); the likely cause of the earlier lane's CRLF manifests"},
        {"finding": "before T3F, the test could not see any of the 9 adjacent RP starts dropped inside main(): each adjacent broken copy fails exactly one check, its own new exact-verse vector", "evidence": "broken_copy_runs.json"},
        {"finding": "inherent: a drop of the RP start at 24:10 inside main() changes no observable verdict (24:10 is also an RP mid-verse key, read as RP at the same key); only the isolated loader check sees a loader-level drop there", "evidence": "check_marks.build_marks lines 138-141"},
        {"finding": "WEB-side adjacency, measured for the record (outside this round's vector scope): WEB starts on the WEB face whose next WEB-face verse carries a WEB mark",
         "count": len(web_adj), "first": [k.split(".", 1)[1].replace(".", ":") for k in web_adj[:12]], "web_start_and_midverse_shared_keys": len(WS & WM)}],
    "e19_selfreport": "I ran no listing and no glob: no ls/dir/Get-ChildItem, no Glob tool, no Grep glob or type filter, no shell wildcard, no existence check. Every path was opened by its exact name; Grep was used once inside one named file (WORKSPACE_LIFECYCLE.md), and my scripts searched inside named files only.",
    "tool_calls_used": 37,
    "what_i_did_not_check": [
        "check_brief_vs_suite.py --selftest (not in this round's steps)",
        "the OW-48 ledger range 4165-4224 (its digest was verified; the text was not read)",
        "WINDOWS_ADAPTER.md and ACTIVE_WORKTREES.yaml (WORKSPACE_LIFECYCLE.md lines 18-47 read: its preflight targets git clones, worktrees, branches and build roots; this lane ran no git and created only directories under the brief's OUT in the session scratchpad)",
        "claim-path exact-verse vectors for WEB starts, WEB mid-verse marks and SBL sites (the loader-level loaded-set checks cover a loader drop for every set)",
        "the write sites listed in suite_run.member_write_sites (check_web_quotes 236, check_universals 215 look like selftest paths; the suite run wrote only its report beside the rows, under OUT/tmp)",
        "the earlier lane's 18 logic changes and five grade or class questions (no vector of mine fails on the staged tools, so no evidence against any)"],
    "limit": {"stage_runs": "2 of 4", "verification_runs": "3 of 4 (test, broken copies, suite); spare unused", "tool_calls": "about 37 of about 40"},
    "continuation": {"status": "ready_for_final_check", "accepted": False, "next_cursor": None, "pending_checks": [],
                     "completed_units": {n: fsha(n) for n in ("inputs_verified.json", "baseline_stage.json", "spec_t3.py", "adapter_report.json",
                                                               "adjacent_rp_starts.json", "mirror_install.json", "test_run.json",
                                                               "broken_copy_runs.json", "suite_run.json")}},
    "retained_temp_paths": ["tmp (test and broken-copy manifests as the test wrote them, CRLF; the suite's rows and report)", "stage0", "stage", "broken", "mirror"],
    "output_sha256": out_sha,
}
with open(os.path.join(OUT, "report.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(report, f, ensure_ascii=False, indent=1); f.write("\n")
print(json.dumps({"final_message_lines": len(fm), "output_sha256": out_sha, "report_crlf": crlf("report.json"),
                  "final_crlf": crlf("final_message.md"), "t3f_checks_ok": all(r["ok"] for r in t3f_res), "n_t3f": len(t3f_res),
                  "n_vec": len(t3f_vec), "web_adj": len(web_adj), "web_shared": len(WS & WM),
                  "manifest_crlf": report["adapter_findings"][0]["evidence"]}))
