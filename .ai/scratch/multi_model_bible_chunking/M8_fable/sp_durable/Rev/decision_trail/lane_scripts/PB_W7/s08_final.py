# PB W7: final build stages, driven by `s07_build.py build validate|draft|final`.
import json, os, re, sys, subprocess, collections

JOBS = [("suite", "run_validator_suite.py", ["{copy}"]),
        ("tiling", "check_tiling.py", ["{copy}", "--range", "Rev.14.1-Rev.16.21"]),
        ("citation", "citation_sweep.py", ["{copy}"]),
        ("marks", "check_marks.py", ["{copy}"]),
        ("part", "_validate_writer_part_rev.py", ["{copy}", "--part", "W7"])]


def run_tools(M, tag, copy):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    out = []
    for name, tool, args in JOBS:
        a = [copy if x == "{copy}" else x for x in args]
        r = subprocess.run([sys.executable, "-B", M.PIN[tool]["path"]] + a, capture_output=True, text=True,
                           encoding="utf-8", env=env, cwd=M.WORK)
        so, se = (r.stdout or "").replace("\r", ""), (r.stderr or "").replace("\r", "")
        M.wr(os.path.join(M.WORK, "val_%s_%s.txt" % (name, tag)), so + "\n--- STDERR\n" + se)
        out.append({"name": name, "tool": tool, "args": " ".join(os.path.basename(x) if x == copy else x for x in a),
                    "rc": r.returncode, "stdout": so, "stderr": se})
    return out


def brief(o):
    s = o["stdout"].strip()
    try:
        j = json.loads(s)
    except ValueError:
        try:
            j = json.loads(s.split("\n")[-1])
        except ValueError:
            return s[-300:].replace("\n", " / ")
    keep = {}
    for k, v in j.items():
        if isinstance(v, (str, int, float, bool)) or v is None:
            keep[k] = v
        elif isinstance(v, (list, dict)):
            keep[k] = ("len %d" % len(v)) if len(json.dumps(v)) > 160 else v
    return json.dumps(keep, ensure_ascii=False)[:700]


def suite_view(M, copy):
    rep = M.jl(copy + ".validator_report.json")
    out = {"top_keys": list(rep)[:30]}
    for k in ("hard_status", "summary", "per_check"):
        if k in rep:
            out[k] = rep[k]
    return rep, out


def flags_of(node, path="", acc=None):
    """Collect every dict that looks like a flag (has a row id and a message-like string) under the report."""
    acc = [] if acc is None else acc
    if isinstance(node, dict):
        s = json.dumps(node, ensure_ascii=False)
        if any(k in node for k in ("decision_id", "row_id", "row")) and len(s) < 900:
            acc.append((path, s))
        else:
            for k, v in node.items():
                flags_of(v, path + "/" + str(k), acc)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            flags_of(v, path, acc)
    return acc


def validate(M):
    L = []
    P = lambda *a: L.append(" ".join(str(x) for x in a))
    res, corr, problems, after = M.apply_all()
    assert not problems, problems
    base_copy = os.path.join(M.WORK, "W7_rows_base.jsonl")
    corr_copy = os.path.join(M.WORK, "W7_rows_corrected.jsonl")
    with open(base_copy, "wb") as f:
        f.write(M.BASE)
    with open(corr_copy, "wb") as f:
        f.write(res)
    P("corrected copy sha", M.sha(res), "| corrections", len(corr))
    runs = {}
    for tag, copy in (("base", base_copy), ("corr", corr_copy)):
        runs[tag] = run_tools(M, tag, copy)
        for o in runs[tag]:
            P("##", tag, o["tool"], o["args"], "rc", o["rc"], "|", brief(o))
            if o["stderr"].strip():
                P("   stderr:", o["stderr"].strip()[-300:].replace("\n", " / "))
    views = {}
    for tag, copy in (("base", base_copy), ("corr", corr_copy)):
        rep, v = suite_view(M, copy)
        views[tag] = rep
        P("## suite report", tag, json.dumps(v.get("summary"), ensure_ascii=False)[:600])
        P("   members:", "; ".join("%s=%s%s" % (k, x.get("status"), ("(%s)" % x.get("flag_count")) if "flag_count" in x else "")
                                  for k, x in rep.items() if isinstance(x, dict) and k != "summary"))
        P("   ngram7 worst:", json.dumps(rep["ngram7"].get("worst_reuse"), ensure_ascii=False)[:700])
        P("   universals:", json.dumps([(f.get("path"), f.get("claim")) for f in rep["universals"].get("flags", [])], ensure_ascii=False)[:500])
        P("   refs_mirror counts:", json.dumps(rep["refs_mirror"].get("counts"), ensure_ascii=False)[:500])
    fb = collections.Counter(flags_of(views["base"]))
    fc = collections.Counter(flags_of(views["corr"]))
    P("## flag-like records: base", sum(fb.values()), "| corrected", sum(fc.values()))
    new = [k for k in fc if k not in fb]
    gone = [k for k in fb if k not in fc]
    P("## by path, records only in corrected:", dict(collections.Counter(p for p, _ in new)))
    P("## by path, records only in base:", dict(collections.Counter(p for p, _ in gone)))
    for p, s in new:
        if "register" not in p:
            P("   NEW", p, s[:420])
    for p, s in gone:
        if "register" not in p:
            P("   GONE", p, s[:300])
    M.wr(os.path.join(M.WORK, "validate.txt"), "\n".join(L) + "\n")
    M.wr(os.path.join(M.WORK, "validate_runs.json"), json.dumps(
        {t: [{k: (v if k not in ("stdout", "stderr") else v[-600:]) for k, v in o.items()} for o in runs[t]] for t in runs},
        ensure_ascii=False))
    print("wrote validate.txt lines", len(L))


def main(M):
    stage = sys.argv[2]
    if stage == "validate":
        validate(M)
    else:
        import s10_assemble
        s10_assemble.main(M, stage)
