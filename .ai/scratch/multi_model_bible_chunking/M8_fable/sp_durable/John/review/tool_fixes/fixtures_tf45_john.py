#!/usr/bin/env python3
"""Fixtures for John TF-4 and TF-5 (john_controlling_rulings_r2_a1#e1: S2-05 and gate.tool_fixes_before_fixup), run
from the INSTALLED location. Before = the .pre_<sha12> copy beside each file; after = the installed file.

Checks: check_register selftest GREEN with the TF-4 vector present and passing as a LIMIT (expected miss); register
output on the pinned FIXUP-1 applied rows identical before and after (TF-4 is fixture only); cwo_sweep_john selftest
GREEN; sweep output on the same rows identical before and after for every CWO-JOHN-01/02/03 key (TF-5 adds, narrows
none), with the new 04/05/06 counts recorded. Read-only on SP; writes only --out.
usage: fixtures_tf45_john.py --out RESULT.json
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
JOHN = Path(__file__).resolve().parents[2]
REG, SWEEP = JOHN / "tools" / "check_register.py", JOHN / "review" / "cwo_sweep_john.py"
PRE = {REG: "a2aa386f3752", SWEEP: "649b6c84a7ea"}
ROWS = JOHN / "fixup" / "draft_rows_fixup1_applied.jsonl"
ROWS_SHA = "5fd13617982e7c496313a684004479efde9e8879564f7132ef14a88242ca3cc7"
TF4 = "no mark_as_agent: LIMIT (TF-4): dotted citation in the gap, boundary_rationale"
NEW = ("CWO-JOHN-04", "CWO-JOHN-05a", "CWO-JOHN-05b", "CWO-JOHN-05c", "CWO-JOHN-05d", "CWO-JOHN-05cor", "CWO-JOHN-06")
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONPATH=str(JOHN / "tools"))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run_json(*argv):
    r = subprocess.run([sys.executable, "-B", *map(str, argv)], capture_output=True, text=True, encoding="utf-8", env=ENV)
    out = "\n".join(l for l in r.stdout.splitlines() if "SCRATCH_WRITE_GUARD" not in l)
    return json.loads(out[out.index("{"):])


ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
a = ap.parse_args()
if sha(ROWS.read_bytes()) != ROWS_SHA:
    raise SystemExit("REFUSED: the applied rows are not at the pinned digest")
res = {"rows": {"path": "sp_durable/John/fixup/" + ROWS.name, "sha256": ROWS_SHA}, "files": {}, "checks": {}}
for p, old12 in PRE.items():
    res["files"][p.name] = {"after_sha256": sha(p.read_bytes()), "pre": p.name + ".pre_" + old12,
                            "pre_sha256": sha(p.with_name(p.name + ".pre_" + old12).read_bytes())}
st = run_json(REG, "--selftest")
v = [x for x in st["results"] if x["vector"] == TF4]
res["register_selftest"] = {"vectors": st["vectors"], "failed": st["failed"], "tf4_vector": v}
res["checks"]["tf4_selftest"] = {"ok": st["verdict"] == "GREEN" and len(v) == 1 and v[0]["ok"] and v[0]["classes"] == [],
                                 "tf4_vector_kind": "LIMIT (expected miss; mark_as_agent not reached)"}
rb = run_json(REG.with_name(REG.name + ".pre_" + PRE[REG]), ROWS)
ra = run_json(REG, ROWS)
res["register_on_rows"] = {"before_flags": rb["flag_count"], "after_flags": ra["flag_count"],
                           "before_by_class": rb["by_class"], "after_by_class": ra["by_class"]}
res["checks"]["tf4_detection_unchanged"] = {"ok": rb == ra}
ss = run_json(SWEEP, "--selftest")
res["sweep_selftest"] = {"vectors": ss["vectors"], "failed": ss["failed"],
                         "by_kind": {k: sum(1 for x in ss["results"] if x["kind"] == k) for k in
                                     sorted({x["kind"] for x in ss["results"]})}}
res["checks"]["tf5_selftest"] = {"ok": ss["verdict"] == "GREEN"}
ob = run_json(SWEEP.with_name(SWEEP.name + ".pre_" + PRE[SWEEP]), ROWS)
oa = run_json(SWEEP, ROWS)
res["checks"]["tf5_01_03_unchanged"] = {"ok": all(ob[k] == oa[k] for k in ob), "keys_compared": len(ob)}
res["tf5_counts"] = {c: {"hits": len(oa[c]), "rows": oa[c + "_rows"], "per_part": oa[c + "_per_part"]} for c in NEW}
res["tf5_scanned"] = dict(oa["tf5_scanned"], rows=oa["rows_scanned"])
res["verdict"] = "ALL_PASS" if all(c["ok"] for c in res["checks"].values()) else "FAIL"
Path(a.out).write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"verdict": res["verdict"], "checks": {k: c["ok"] for k, c in res["checks"].items()},
                  "register_vectors": st["vectors"], "sweep_vectors": ss["vectors"]}))
