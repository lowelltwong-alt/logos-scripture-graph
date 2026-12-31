"""lean_reading_plan.<lane>.v1.json: one lane's own share, a list of decisions, measured in characters as dump_share.v5 writes them through the viewer v5; refuses above the cap.
usage (from SP/Matt): mk_plan_k71.py LANE CAP OUT.json NNN [NNN ...]   (create-only; the order given is the reading order)"""
import hashlib, json, subprocess, sys
from pathlib import Path
lane, cap, out, dec = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), ["M8-Matt-" + x for x in sys.argv[4:]]; assert dec and len(set(dec)) == len(dec)
assert out.name == "lean_reading_plan.%s.v1.json" % lane.lower(), out.name
V = Path("p0_scripts/trail/rc_view.v5.py").resolve(); per = {}
for d in dec:
    n = 0
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        o = subprocess.run([sys.executable, "-B", str(V), c, d[-3:]], cwd=str(V.parents[3]), capture_output=True, text=True, encoding="utf-8"); assert not o.returncode and o.stdout.strip(), (c, d)
        n += len("===== %s : %s =====\n" % (d, c)) + sum(len(l) + 1 for l in o.stdout.rstrip("\n").split("\n"))
    per[d] = n
n = sum(per.values()); assert n <= cap, (n, cap)
rep = {"schema": "m8_lean_reading_plan.lane.v1", "book": "Matt", "viewer": "p0_scripts/trail/rc_view.v5.py", "viewer_sha256": hashlib.sha256(V.read_bytes()).hexdigest(),
       "disputes_sha256": hashlib.sha256(Path("disputes.json").read_bytes()).hexdigest(), "decisions": len(dec), "chars": n, "cap": cap, "chars_per_decision": per,
       "made_from": "the coordinating session's rulings on Matthew's last record reads: which decisions need a read of the record as it stands now, and the most characters one reader is given",
       "shares": [{"lane": lane, "decisions": dec}]}
out.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(lane, "chars", n, "of", cap, "disputes", rep["disputes_sha256"][:12])
