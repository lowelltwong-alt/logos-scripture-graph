#!/usr/bin/env python3
"""Fixtures for John TF-1..TF-3 (john_controlling_rulings_r1_a1#e1: S1-03 + CWO-JOHN-01, S1-04, S1-11), run from the
INSTALLED location. Before = the .pre_<sha12> copy beside each tool; after = the installed tool.

Checks: both selftests GREEN (installed); TF-2 slice fixture through the installed suite (W1, W5, W6 slices report
refs_mirror 0, 45, 52, reconciled with the listed worklist); the full pinned draft through the installed suite (hard
GREEN, dead_members empty, worklists.refs_mirror 97 reconciled, triage_flags beside it); register flags per part and
class and universals claims/flags per part, before and after. Every row file the suite reads is a COPY in --scratch
(the suite writes its report beside its input; E-67).
usage: fixtures_tf_john.py --scratch DIR --out RESULT.json
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parents[2] / "tools"
DRAFT = TOOLS.parent / "writer" / "draft_rows_combined.jsonl"
DRAFT_SHA = "6ac79882d151e4f997cca29f898837bf08d15081c5387e50f7fc370b29e644b0"
PRE = {"check_register.py": "a15e558b89e2", "check_universals.py": "227c5445e987"}
SLICE_WANT = {"W1": 0, "W5": 45, "W6": 52}
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")


def run_json(*argv):
    r = subprocess.run([sys.executable, "-B", *map(str, argv)], capture_output=True, text=True, encoding="utf-8", env=ENV)
    out = "\n".join(l for l in r.stdout.splitlines() if "SCRATCH_WRITE_GUARD" not in l)
    return json.loads(out[out.index("{"):])


ap = argparse.ArgumentParser()
ap.add_argument("--scratch", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
scratch = Path(a.scratch)
scratch.mkdir(parents=True, exist_ok=False)
b = DRAFT.read_bytes()
if hashlib.sha256(b).hexdigest() != DRAFT_SHA:
    raise SystemExit("REFUSED: the combined draft is not at the pinned digest")
rows = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
files = {}
for p in sorted({r["writer_part"] for r in rows}):
    f = scratch / ("part_%s.jsonl" % p)
    f.write_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows if r["writer_part"] == p).encode("utf-8"))
    files[p] = f
full = scratch / "draft_rows_combined.jsonl"
full.write_bytes(b)

res = {"draft_sha256": DRAFT_SHA, "tools": {}, "checks": {}}
for n in ("check_register.py", "check_universals.py", "run_validator_suite.py"):
    res["tools"][n] = hashlib.sha256((TOOLS / n).read_bytes()).hexdigest()
reg_st = run_json(TOOLS / "check_register.py", "--selftest")
uni_st = run_json(TOOLS / "check_universals.py", "--selftest")
res["checks"]["register_selftest"] = {"vectors": reg_st["vectors"], "failed": reg_st["failed"], "ok": reg_st["verdict"] == "GREEN"}
res["checks"]["universals_selftest"] = {"cases": uni_st["cases"], "failed": uni_st["failed"], "ok": not uni_st["failed"]}

res["per_part"] = {}
for p, f in files.items():
    rb = run_json(TOOLS / ("check_register.py.pre_" + PRE["check_register.py"]), f)
    ra = run_json(TOOLS / "check_register.py", f)
    ub = run_json(TOOLS / ("check_universals.py.pre_" + PRE["check_universals.py"]), f)
    ua = run_json(TOOLS / "check_universals.py", f)
    res["per_part"][p] = {"register_before": rb["flag_count"], "register_after": ra["flag_count"],
                          "register_by_class_before": rb["by_class"], "register_by_class_after": ra["by_class"],
                          "universals_claims_before": ub["claims_seen"], "universals_flags_before": ub["flag_count"],
                          "universals_claims_after": ua["claims_seen"], "universals_flags_after": ua["flag_count"]}
tot = lambda k: sum(v[k] for v in res["per_part"].values())
res["totals"] = {k: tot(k) for k in ("register_before", "register_after", "universals_claims_before",
                                     "universals_flags_before", "universals_claims_after", "universals_flags_after")}
# TF-1 must only ADD register flags: every class count after >= before, in every part
res["checks"]["tf1_only_adds"] = {"ok": all(v["register_by_class_after"].get(c, 0) >= n
                                            for v in res["per_part"].values()
                                            for c, n in v["register_by_class_before"].items())}

res["tf2_slices"] = {}
for p, want in SLICE_WANT.items():
    run_json(TOOLS / "run_validator_suite.py", files[p])
    s = json.loads((scratch / ("part_%s.jsonl.validator_report.json" % p)).read_text(encoding="utf-8"))["summary"]
    w = s["worklists"]
    res["tf2_slices"][p] = dict(w, want=want, ok=w["refs_mirror"] == want and w["refs_mirror_reconciled"])
res["checks"]["tf2_slices"] = {"ok": all(v["ok"] for v in res["tf2_slices"].values())}
run_json(TOOLS / "run_validator_suite.py", full)
s = json.loads((scratch / "draft_rows_combined.jsonl.validator_report.json").read_text(encoding="utf-8"))["summary"]
res["full_draft_suite"] = s
res["checks"]["full_draft_suite"] = {"ok": s.get("hard_status") == "GREEN" and s.get("dead_members") == []
                                     and s["worklists"]["refs_mirror"] == 97 and s["worklists"]["refs_mirror_reconciled"]}
res["verdict"] = "ALL_PASS" if all(c["ok"] for c in res["checks"].values()) else "FAIL"
Path(a.out).write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"verdict": res["verdict"], "checks": {k: v["ok"] for k, v in res["checks"].items()},
                  "totals": res["totals"]}))
