"""lean_reading_plan.k70.v1.json: the one share of the record reader K70, decision M8-Matt-034 alone (the three new entries 034, 070, 164 come to 82,117 characters through the
viewer, over the coordinating session's 50,000 for one sitting, and any two together pass it; 034 goes first). Measures the share's characters with the viewer v5 as dump_share.v4
writes them, and refuses above 50,000. usage (from SP/Matt): mk_plan_k70.py OUT.json (create-only)"""
import hashlib, json, subprocess, sys
from pathlib import Path
V = Path("p0_scripts/trail/rc_view.v5.py").resolve(); dec = ["M8-Matt-034"]; n = 0
for d in dec:
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        o = subprocess.run([sys.executable, "-B", str(V), c, d[-3:]], cwd=str(V.parents[3]), capture_output=True, text=True, encoding="utf-8"); assert not o.returncode and o.stdout.strip(), (c, d)
        n += len("===== %s : %s =====\n" % (d, c)) + sum(len(l) + 1 for l in o.stdout.rstrip("\n").split("\n"))
assert n <= 50000, n
fz = Path("decision_trail/readers/entry_freeze_034_070_164.v1.json")
rep = {"schema": "m8_lean_reading_plan.k70.v1", "book": "Matt", "viewer": "p0_scripts/trail/rc_view.v5.py", "viewer_sha256": hashlib.sha256(V.read_bytes()).hexdigest(),
       "disputes_sha256": hashlib.sha256(Path("disputes.json").read_bytes()).hexdigest(), "decisions": len(dec), "chars": n, "cap": 50000,
       "made_from": {"answers": "the coordinating session, 2026-12-22T17:16:46Z (R205 B) and 17:19:07Z (R206, clarified): one reader sitting of at most 50,000 characters, passage text included",
                     "freeze": {"path": "Matt/" + fz.as_posix(), "sha256": hashlib.sha256(fz.read_bytes()).hexdigest()},
                     "why_one_decision": "034 29,762, 070 25,698, 164 26,657 characters through the viewer (all 7 parts): any two together pass 50,000"},
       "shares": [{"lane": "K70", "decisions": dec}]}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print("chars", n, "disputes", rep["disputes_sha256"][:12])
