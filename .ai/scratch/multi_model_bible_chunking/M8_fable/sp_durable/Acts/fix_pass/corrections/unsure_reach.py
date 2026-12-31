"""unsure_reach.py SP : which of the passages without an entry would be listed if every part's own unsure list counted (R35), beside the readers' final lists."""
import glob, json, re, sys
from pathlib import Path
SP = Path(sys.argv[1]); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); t = lambda s: tuple(int(x) for x in s.split(":")); d = J(SP / "Acts/disputes.json"); D = {e["decision_id"] for e in d.get("entries", d.get("disputes"))}
for l in (SP / "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(l); v = re.findall(r"Acts\.(\d+)\.(\d+)", json.dumps(r.get("spans") or r.get("span") or r.get("passage"))); a, b = (int(v[0][0]), int(v[0][1])), (int(v[-1][0]), int(v[-1][1]))
    if r["decision_id"] in D: continue
    for k in ("RF", "RS"):
        for p in sorted(glob.glob(str(SP / f"Acts/decision_trail/readers/{k}/*/*.json"))):
            o = J(p)
            if not (isinstance(o, dict) and isinstance(o.get("unsure"), list) and "seams" in o): continue
            for s in o["unsure"]:
                x, y = (t(q) for q in s.split("/"))
                if y == a or x == b or (a <= x and y <= b): print(r["decision_id"], v[0], v[-1], k, Path(p).stem, s, "last place that part marked:", (o["seams"] + o["unsure"]) and max(o["seams"] + o["unsure"], key=lambda q: t(q.split("/")[0])))
print("done")
