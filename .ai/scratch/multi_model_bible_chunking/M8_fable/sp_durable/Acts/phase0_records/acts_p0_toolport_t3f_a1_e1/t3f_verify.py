"""Acts T3F verification. usage: t3f_verify.py test | broken | suite
All tool output files land in OUT/tmp; every file this script writes in OUT is LF-only JSON."""
import hashlib, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
OUT = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(OUT, "tmp")
AT = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools")
TEST = os.path.join(AT, "_test_marks_tools_acts.py")
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", TMP=TMP, TEMP=TMP, TMPDIR=TMP)
sha = lambda b: hashlib.sha256(b).hexdigest()


def wjson(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1); f.write("\n")


def run_test(tools_dir, manifest):
    args = [sys.executable, "-B", TEST, "--manifest", manifest] + (["--tools-dir", tools_dir] if tools_dir else [])
    p = subprocess.run(args, capture_output=True, env=ENV, cwd=TMP)
    try:
        summ = json.loads(p.stdout.decode("utf-8"))
    except Exception:
        summ = {"stdout_tail": p.stdout.decode("utf-8", "replace")[-400:]}
    res = []
    try:
        res = json.load(open(manifest, encoding="utf-8"))["results"]
    except Exception as e:
        summ["manifest_error"] = repr(e)[:200]
    failed = [r["name"] for r in res if not r["ok"]]
    return {"exit": p.returncode, "checks": len(res), "ok": len(res) - len(failed), "failed": len(failed),
            "summary_line": {k: summ.get(k) for k in ("checks", "passed", "failed", "vectors", "ported") if k in summ},
            "failed_checks": failed[:15], "failed_t3f": [n for n in failed if "T3F" in n or "exact-verse RP start" in n],
            "stderr_tail": p.stderr.decode("utf-8", "replace")[-300:]}


mode = sys.argv[1]
if mode == "test":
    r = run_test(None, os.path.join(TMP, "test_manifest.json"))
    r["command"] = "python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_test_marks_tools_acts.py --manifest OUT\\tmp\\test_manifest.json"
    r["tool_sha256"] = {n: sha(open(os.path.join(AT, n), "rb").read()) for n in
                        ("check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py")}
    wjson("test_run.json", r)
    print(json.dumps({k: r[k] for k in ("exit", "checks", "ok", "failed", "summary_line", "failed_checks")}, ensure_ascii=False))

elif mode == "broken":
    adj = json.load(open(os.path.join(OUT, "adjacent_rp_starts.json"), encoding="utf-8"))["verses"]
    CM, NORM = "check_marks.py", "normalize_greek_in_json.py"
    faults = [
        ("cm_drop_rp_start_12_25", CM, "the loader (build_marks) drops the RP start at 12:25",
         '    for k in pm.get("rp_paragraph_starts", []):\n        add(k, "RP")\n',
         '    for k in pm.get("rp_paragraph_starts", []):\n        if k == "Acts.12.25":   # BROKEN (T3F): drop the RP start at 12:25\n'
         '            continue\n        add(k, "RP")\n'),
        ("cm_conflate_web_rp", CM, "the loader reads every WEB mark as an RP mark too (types conflated)",
         '        add(k, "WEB")\n', '        add(k, "WEB")\n        add(k, "RP")   # BROKEN (T3F): WEB read as RP\n'),
        ("cm_accept_sbl_28_29", CM, "an SBL sign claim naming 28:29 is accepted (SBLGNT prints no 28:29)",
         '                if absent_:\n                    continue\n                c, v = named_[0]\n',
         '                if absent_ or (want_type == "SBL" and (28, 29) in named_):   # BROKEN (T3F)\n'
         '                    continue\n                c, v = named_[0]\n'),
        ("norm_accept_nfd_only", NORM, "a run that matches a witness only in its NFC form (an NFD copy) is counted ok, not fixed",
         '                return "fixed", sp\n', '                return "ok", sp   # BROKEN (T3F): NFD-only match accepted\n'),
    ]
    for v in adj:
        c, vv = v.split(":")
        faults.append(("cm_drop_adjacent_rp_start_%s_%s" % (c, vv), CM,
                       "main() drops only the RP start at %s from the marks it judges claims against (build_marks untouched)" % v,
                       "    marks = build_marks(pm)\n",
                       '    marks = build_marks(dict(pm, rp_paragraph_starts=[k for k in pm.get("rp_paragraph_starts", []) '
                       'if k != "Acts.%s.%s"]))   # BROKEN (T3F)\n' % (c, vv)))
    jobs = []
    for name, tool, what, old, new in faults:
        d = os.path.join(OUT, "broken", name)
        os.makedirs(d, exist_ok=True)
        for n in ("check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py"):
            shutil.copyfile(os.path.join(OUT, "stage", n), os.path.join(d, n))
        t = open(os.path.join(d, tool), encoding="utf-8").read()
        n_old = t.count(old)
        if n_old != 1:
            jobs.append((name, tool, what, None, "anchor count %d" % n_old)); continue
        with open(os.path.join(d, tool), "w", encoding="utf-8", newline="\n") as f:
            f.write(t.replace(old, new))
        jobs.append((name, tool, what, d, None))

    def one(j):
        name, tool, what, d, err = j
        if err:
            return {"copy": name, "fault": what, "error": err}
        r = run_test(d, os.path.join(TMP, "broken_%s.manifest.json" % name))
        return {"copy": "broken/%s/%s" % (name, tool), "fault": what, "copy_sha256": sha(open(os.path.join(d, tool), "rb").read()),
                "exit": r["exit"], "checks": r["checks"], "failed": r["failed"], "failed_checks": r["failed_checks"],
                "failed_t3f": r["failed_t3f"], "stderr_tail": r["stderr_tail"] if r["checks"] == 0 else ""}
    with ThreadPoolExecutor(max_workers=4) as ex:
        out = list(ex.map(one, jobs))
    wjson("broken_copy_runs.json", out)
    for o in out:
        print(json.dumps({"copy": o["copy"], "exit": o.get("exit"), "checks": o.get("checks"), "failed": o.get("failed"),
                          "t3f": len(o.get("failed_t3f", [])), "first": (o.get("failed_checks") or [o.get("error")])[:2]},
                         ensure_ascii=False)[:600])

elif mode == "suite":
    sd = os.path.join(TMP, "suite")
    os.makedirs(sd, exist_ok=True)
    rows = [
        {"decision_id": "T3F-S1", "span": "Acts.9.10-Acts.9.20",
         "boundary_rationale": "Synthetic row for the T3F suite run; it quotes no witness text.",
         "boundary_evidence_refs": ["rp:Acts.9.10 [WARRANT-onset:near] onset of the synthetic unit",
                                    "rp:Acts.9.20 [WARRANT-close:near] close of the synthetic unit"]},
        {"decision_id": "T3F-S2", "span": "Acts.28.25-Acts.28.31",
         "boundary_rationale": "Synthetic row for the T3F suite run; it quotes no witness text.",
         "boundary_evidence_refs": ["rp:Acts.28.25 [WARRANT-onset:near] onset of the synthetic unit"]},
    ]
    rf = os.path.join(sd, "rows.jsonl")
    with open(rf, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    p = subprocess.run([sys.executable, "-B", os.path.join(AT, "run_validator_suite.py"), rf], capture_output=True, env=ENV, cwd=TMP)
    rep = json.load(open(rf + ".validator_report.json", encoding="utf-8"))
    members = {}
    for k, v in rep.items():
        if k in ("rows_file", "summary"):
            continue
        sub = v.get("files") if isinstance(v, dict) else None
        one_obj = isinstance(v, dict) and v.get("status") != "ERROR" and (sub is None or all(s.get("status") != "ERROR" for s in sub))
        members[k] = {"one_json_object": one_obj, "status": v.get("status"), "exit": v.get("_exit"),
                      "flag_count": v.get("flag_count"),
                      "entries_read": (v.get("counts") or {}).get("entries_read") if k == "role_tokens" else None,
                      "error_tail": (v.get("stderr") or "")[-200:] if v.get("status") == "ERROR" else None}
    writes = {}
    for n in ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "ngram7.py", "cap_sweep.py",
              "check_register.py", "check_role_tokens.py", "check_placeholders.py", "check_marks.py",
              "normalize_greek_in_json.py", "run_validator_suite.py"):
        src = open(os.path.join(AT, n), encoding="utf-8").read().splitlines()
        writes[n] = ["%d: %s" % (i, l.strip()[:110]) for i, l in enumerate(src, 1)
                     if re.search(r"write_text\(|write_bytes\(|open\([^)]*['\"][wa]", l)][:6]
    res = {"command": "python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\run_validator_suite.py OUT\\tmp\\suite\\rows.jsonl",
           "rows": rows, "suite_exit": p.returncode, "summary": rep.get("summary"), "members": members,
           "all_but_citation_sweep_one_object": all(m["one_json_object"] for k, m in members.items() if k != "citation_sweep"),
           "citation_sweep_dead": members.get("citation_sweep", {}).get("status") == "ERROR",
           "report_file": "tmp/suite/rows.jsonl.validator_report.json (written by the suite itself)",
           "member_write_sites": writes}
    wjson("suite_run.json", res)
    print(json.dumps({k: res[k] for k in ("suite_exit", "all_but_citation_sweep_one_object", "citation_sweep_dead")}),
          json.dumps({k: (m["one_json_object"], m["status"], m["entries_read"]) for k, m in members.items()}),
          json.dumps(writes, ensure_ascii=False)[:1500])
