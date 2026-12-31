"""Lane T3 verification driver. One mode per invocation (each test-bearing mode is one verification run):
  copy      copy the 4 staged files into the mirror's Acts/tools (byte-exact; sha checked against adapter_report.json)
  test      _test_marks_tools_acts.py --manifest OUT/test_manifest.json          (in the mirror)
  selftest  check_marks.py --marks3d-selftest                                     (in the mirror)
  suite     run_validator_suite.py OUT/synthetic_rows.jsonl                      (in the mirror)
  brief     check_brief_vs_suite.py --selftest                                    (in the mirror, against the staged suite)
  broken    build OUT/broken/ copies and run the test against them once
Every child: python -B, PYTHONUTF8=1, TMP/TEMP/TMPDIR = OUT/tmp, cwd = OUT. Logs are written LF by this process."""
import hashlib, json, os, shutil, subprocess, sys
OUT = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools")
STAGE = os.path.join(OUT, "stage")
FILES = ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py"]
ENV = dict(os.environ, PYTHONUTF8="1", TMP=os.path.join(OUT, "tmp"), TEMP=os.path.join(OUT, "tmp"),
           TMPDIR=os.path.join(OUT, "tmp"))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def wr(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text.replace("\r\n", "\n"))


def run(args, log):
    cmd = [sys.executable, "-B"] + args
    p = subprocess.run(cmd, cwd=OUT, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace")
    wr(log, "$ " + " ".join(cmd) + "\n--- exit %d\n--- stdout\n%s\n--- stderr\n%s\n" % (p.returncode, p.stdout, p.stderr))
    return p, " ".join(["python", "-B"] + args)


def last_json(s):
    for line in reversed(s.strip().splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                pass
    try:
        return json.loads(s)
    except ValueError:
        return None


def short(x, n=170):
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    return s[:n]


def test_summary(p, cmd, tag):
    j = last_json(p.stdout) or {}
    res = {"command": cmd, "exit": p.returncode, "checks": j.get("checks"), "passed": j.get("passed"),
           "failed": j.get("failed"), "vectors": j.get("vectors"), "ported": j.get("ported"),
           "failures": [short(f) for f in j.get("failures", [])], "stderr_tail": p.stderr.strip().splitlines()[-6:]}
    wr("verify_%s.json" % tag, json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False)[:6000])


mode = sys.argv[1]
if mode == "copy":
    rep = json.load(open(os.path.join(OUT, "adapter_report.json"), encoding="utf-8"))
    out = {}
    for f in FILES:
        src, dst = os.path.join(STAGE, f), os.path.join(TOOLS, f)
        shutil.copyfile(src, dst)
        h = sha(dst)
        out[f] = {"sha256": h, "matches_adapter_report": h.startswith(rep["tools"][f]["sha256"][:16]),
                  "crlf": open(dst, "rb").read().count(b"\r\n")}
    wr("copy_report.json", json.dumps(out, indent=1))
    print(json.dumps(out))
elif mode == "test":
    p, cmd = run([os.path.join(TOOLS, "_test_marks_tools_acts.py"), "--manifest", os.path.join(OUT, "test_manifest.json")],
                 "verify_test.log")
    test_summary(p, cmd, "test")
elif mode == "selftest":
    p, cmd = run([os.path.join(TOOLS, "check_marks.py"), "--marks3d-selftest"], "verify_selftest.log")
    j = last_json(p.stdout) or {}
    bad = [c for c in j.get("cases", []) if isinstance(c, (list, dict)) and not (c[1] if isinstance(c, list) else c.get("ok", True))]
    res = {"command": cmd, "exit": p.returncode, "keys": sorted(j)[:12], "summary": {k: j[k] for k in j if k != "cases"},
           "cases": len(j.get("cases", [])), "failed_cases": [short(b) for b in bad][:20],
           "stdout_head": p.stdout[:300] if not j else "", "stderr_tail": p.stderr.strip().splitlines()[-6:]}
    wr("verify_selftest.json", json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False)[:4000])
elif mode == "suite":
    rows = [{"decision_id": "t3syn_001", "span": "Acts.9.10-Acts.9.15",
             "boundary_rationale": "Synthetic row for the T3 suite run; it makes no claim about any mark."},
            {"decision_id": "t3syn_002", "span": "Acts.24.5-Acts.24.8",
             "boundary_rationale": "Synthetic row for the T3 suite run across the 24:7 zone; it makes no claim about any mark."}]
    wr("synthetic_rows.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    p, cmd = run([os.path.join(TOOLS, "run_validator_suite.py"), os.path.join(OUT, "synthetic_rows.jsonl")], "verify_suite.log")
    j = last_json(p.stdout)
    wr("verify_suite_stdout.json", p.stdout)
    view = {}
    if isinstance(j, dict):
        for k, v in j.items():
            view[k] = short(v, 260)
    res = {"command": cmd, "exit": p.returncode, "parsed": isinstance(j, dict), "top": view,
           "stdout_head": "" if j else p.stdout[:400], "stderr_tail": p.stderr.strip().splitlines()[-6:]}
    wr("verify_suite.json", json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False)[:6000])
elif mode == "brief":
    p, cmd = run([os.path.join(TOOLS, "check_brief_vs_suite.py"), "--selftest"], "verify_brief.log")
    j = last_json(p.stdout) or {}
    res = {"command": cmd, "exit": p.returncode, "result": j, "stderr_tail": p.stderr.strip().splitlines()[-6:]}
    wr("verify_brief.json", json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False)[:3000])
elif mode == "broken":
    B = os.path.join(OUT, "broken")
    os.makedirs(B, exist_ok=True)
    cm = open(os.path.join(STAGE, "check_marks.py"), encoding="utf-8").read()
    anchor = '\nif __name__ == "__main__":\n'
    assert cm.count(anchor) == 1
    cm_break = '''
# ---- BROKEN COPY (T3 broken-copy run; never installed): drops one RP pilcrow verse, conflates WEB and RP, accepts an
# SBL sign claim at 28:29
_t3_orig_build_marks = build_marks


def build_marks(pm):
    m = {k: list(v) for k, v in _t3_orig_build_marks(pm).items()}
    web0 = {k for k, ts in m.items() if "WEB" in ts}
    mid = set(pm.get("rp_paragraph_midverse", {}))
    drop = sorted(k for k in pm["rp_paragraph_starts"] if k not in web0 and k not in mid)[0]
    m[drop] = [t for t in m[drop] if t != "RP"]
    for ts in m.values():
        if "WEB" in ts and "RP" not in ts:
            ts.append("RP")
        if "RP" in ts and "WEB" not in ts:
            ts.append("WEB")
    m.setdefault("Acts.28.29", []).append("SBL")
    global T3_DROPPED
    T3_DROPPED = drop
    return m
'''
    nz = open(os.path.join(STAGE, "normalize_greek_in_json.py"), encoding="utf-8").read()
    assert nz.count(anchor) == 1
    nz_break = '''
# ---- BROKEN COPY (T3 broken-copy run; never installed): accepts an NFD-only match as ok
_t3_orig_classify = classify


def classify(run, idx):
    tier, src = _t3_orig_classify(run, idx)
    return ("ok", src) if tier == "fixed" else (tier, src)
'''
    with open(os.path.join(B, "check_marks.py"), "w", encoding="utf-8", newline="\n") as f:
        f.write(cm.replace(anchor, cm_break + anchor))
    with open(os.path.join(B, "normalize_greek_in_json.py"), "w", encoding="utf-8", newline="\n") as f:
        f.write(nz.replace(anchor, nz_break + anchor))
    shutil.copyfile(os.path.join(STAGE, "run_validator_suite.py"), os.path.join(B, "run_validator_suite.py"))
    pm = json.load(open(os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "pmarks_Acts.json"), encoding="utf-8"))
    webk = set(pm["web_paragraph_starts"]) | set(pm["web_paragraph_midverse"])
    key_ = lambda k: tuple(int(x) for x in k.split(".")[1:])  # noqa: E731
    drop = sorted((k for k in pm["rp_paragraph_starts"] if k not in webk and k not in pm["rp_paragraph_midverse"]))[0]
    p, cmd = run([os.path.join(TOOLS, "_test_marks_tools_acts.py"), "--tools-dir", B, "--manifest",
                  os.path.join(OUT, "broken_manifest.json")], "verify_broken.log")
    print(json.dumps({"dropped_rp_key_lexicographic_first": drop}))
    test_summary(p, cmd, "broken")
