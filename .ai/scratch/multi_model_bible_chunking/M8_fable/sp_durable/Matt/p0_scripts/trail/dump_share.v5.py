"""v5 (mk_lean_k71.py): reads the lane's own plan, lean_reading_plan.<lane>.v1.json. v4 (mk_lean_k70.py): read plan k70 and the viewer v5 (rows b8), lane K70 alone. v3 (mk_lean_v3.py): read plan v3, lanes K50-K68 (the orchestrating session's answer (a), after plan v2's hard stop). Save a lean record reader's whole share, as the lean viewer prints it, into as few files as fit the Read tool (the orchestrating session's ruling, 2026-12-22): for each decision of the
share, in order, the seven parts of p0_scripts/trail/rc_view.v3.py (text, reasons, readers, changes, endreview, entry, story), each under a header line, nothing left out or changed.
A file holds at most CAP characters; a part that does not fit goes on, from a line boundary, in the next file. Create-only. Prints the files with their sizes.
usage: dump_share.v3.py LANE OUTDIR [CAP]   (run from anywhere; default CAP 40000)"""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; M = HERE.parents[1]; V = HERE / "rc_view.v5.py"; lane, O = sys.argv[1], Path(sys.argv[2]); cap = int(sys.argv[3]) if len(sys.argv) > 3 else 40000
plan = json.loads((M / ("decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())).read_text(encoding="utf-8")); me = next(x for x in plan["shares"] if x["lane"] == lane); O.mkdir(parents=True, exist_ok=True)
files, cur = [], []
def size(): return sum(len(l) + 1 for l in cur)
def close():
    global cur
    if cur:
        p = O / ("view_%02d.txt" % (len(files) + 1)); p.open("x", encoding="utf-8", newline="\n").write("".join(l + "\n" for l in cur)); files.append({"file": str(p), "chars": size(), "lines": len(cur)}); cur = []
for d in me["decisions"]:
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        out = subprocess.run([sys.executable, "-B", str(V), c, d[-3:]], cwd=str(M.parent), capture_output=True, text=True, encoding="utf-8")
        if out.returncode or not out.stdout.strip(): sys.exit("STOP: the viewer gave nothing for %s %s: %s" % (c, d, out.stderr[-300:]))
        for l in ["===== %s : %s =====" % (d, c)] + out.stdout.rstrip("\n").split("\n"):
            if cur and size() + len(l) + 1 > cap: close()
            cur.append(l)
close(); print(json.dumps({"lane": lane, "decisions": len(me["decisions"]), "files": files}, ensure_ascii=False, indent=1))
