"""Proof for the guarded viewer fix: run the installed viewer and the fixed run-copy on every decision of the plan and every part of the lean read; compare exit code and stdout bytes.
Writes OUT (create-only) with the digests, the counts and every difference. usage (from SP): prove_v3fix.py PLAN.json RUNCOPY CANDIDATE OUT.json"""
import hashlib, json, subprocess, sys
from pathlib import Path
plan, runc, cand, out = sys.argv[1:5]; V = "Matt/p0_scripts/trail/rc_view.v3.py"; parts = ("text", "reasons", "readers", "changes", "endreview", "entry", "story")
h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def go(v, c, d): r = subprocess.run([sys.executable, "-B", v, c, d], capture_output=True); return r.returncode, r.stdout
ids = [d for x in json.load(open(plan, encoding="utf-8"))["shares"] for d in x["decisions"]]; diff = []; n = 0
for d in ids:
    for c in parts:
        a, b = go(V, c, d[-3:]), go(runc, c, d[-3:]); n += 1
        if a != b: diff.append({"decision": d, "part": c, "installed_exit": a[0], "fixed_exit": b[0], "installed_bytes": len(a[1]), "fixed_bytes": len(b[1]), "fixed_sha256": hashlib.sha256(b[1]).hexdigest()})
rep = {"schema": "m8_viewer_fix_proof.v1", "installed_viewer": V, "installed_sha256": h(V), "candidate_sha256": h(cand), "runcopy_sha256": h(runc),
       "runcopy_differs_from_candidate_only_in": "the root line: B pinned to the Matt folder so it runs from scratch",
       "decisions": len(ids), "parts": list(parts), "runs_compared": n, "differences": diff,
       "result": "identical everywhere except: " + "; ".join("%s %s" % (x["decision"], x["part"]) for x in diff) if diff else "identical everywhere"}
open(out, "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(rep["result"], "| runs", n)
