"""v5 (mk_lean_k71.py): the lane's own plan, lean_reading_plan.<lane>.v1.json. v4 (mk_measure_v4.py): plan k70 and the viewer v5, lane K70. Measure one lean record reader (v3: plan v3, lanes K50-K68; made by mk_lean_v3.py) on landing, against the lean viewer's own output on the record it read (the orchestrating session's ruling, option 2): for each decision of its
share, all seven parts of p0_scripts/trail/rc_view.v5.py, every line of 25 characters or more, found whole in the run's own tool results. accepted only if every decision is at 0.99 or more.
Stops if Matt/disputes.json is no longer the record of the plan (then the measure must run on a saved copy of the version read). usage, from SP: measure_lean.py LANE AGENT.jsonl OUT.json (create-only)"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
lane, rec, OUT = sys.argv[1], sys.argv[2], Path(sys.argv[3]); SP = Path.cwd(); M = SP / "Matt"; V = M / "p0_scripts/trail/rc_view.v5.py"
plan = json.loads((M / ("decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())).read_text(encoding="utf-8")); me = next(x for x in plan["shares"] if x["lane"] == lane)
if hashlib.sha256((M / "disputes.json").read_bytes()).hexdigest() != plan["disputes_sha256"]: sys.exit("STOP: Matt/disputes.json is not the record of the plan; measure on a saved copy of the version read")
R = []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l)
    for c in ((o.get("message") or {}).get("content") if isinstance((o.get("message") or {}).get("content"), list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); per = {}
for d in me["decisions"]:
    by = {}
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        out = subprocess.run([sys.executable, "-B", str(V), c, d[-3:]], cwd=str(SP), capture_output=True, text=True, encoding="utf-8").stdout; assert out.strip(), (c, d)
        L = [x.strip() for x in out.split("\n") if len(x.strip()) >= 25]; by[c] = [sum(x in blob for x in L), len(L)]
    n, g = sum(v[1] for v in by.values()), sum(v[0] for v in by.values()); per[d] = {"lines": n, "shown": g, "share": round(g / n, 4), "by_part": by}
least = min(x["share"] for x in per.values()); low = sorted(d for d, x in per.items() if x["share"] < 0.99)
rep = {"schema": "m8_lean_reader_measure.v1", "reader": lane, "run_record": Path(rec).name, "viewer": "Matt/p0_scripts/trail/rc_view.v5.py", "viewer_sha256": hashlib.sha256(V.read_bytes()).hexdigest(),
       "disputes_sha256": plan["disputes_sha256"], "decisions": len(per), "lines": sum(x["lines"] for x in per.values()), "shown": sum(x["shown"] for x in per.values()), "least_share": least,
       "under_99": low, "accepted": not low, "rule": "every decision at 0.99 or more (the orchestrating session's ruling); a share under it is refused whole and goes once more to a new reader", "per_decision": per}
rep["share"] = round(rep["shown"] / rep["lines"], 4); OUT.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: rep[k] for k in ("reader", "decisions", "share", "least_share", "accepted", "under_99")}))
