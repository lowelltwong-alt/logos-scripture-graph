"""Measure one sitting of Matthew's confirm lane FC on landing (99% shown, the orchestrating session's ruling; R48): every line of 25 characters or more of the sitting's part files,
found whole in the run's own tool results (the Read tool's line numbers taken off). accepted only if every part is at 0.99 or more. Refuses if a part file is not the one the brief pinned.
usage, from SP: measure_fixconf.py BRIEF AGENT.jsonl OUT.json (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
brief, rec, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); SP = Path.cwd(); bt = brief.read_text(encoding="utf-8"); sha = lambda b: hashlib.sha256(b).hexdigest()
pins = dict(re.findall(r"\| `SP\\\\([^`]+)` \| `([0-9a-f]{64})` \|", bt)); parts = [k for k in pins if re.search(r"sitting_\d+_part_\d+\.md$", k)]
assert parts, "no part files pinned in the brief"
R = []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l); c_ = (o.get("message") or {}).get("content")
    for c in (c_ if isinstance(c_, list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); per = {}
for k in parts:
    p = SP / k.replace("\\", "/"); b = p.read_bytes()
    if sha(b) != pins[k]: sys.exit("STOP: %s is not the file the brief pinned" % k)
    L = [x.strip() for x in b.decode("utf-8").split("\n") if len(x.strip()) >= 25]; g = sum(x in blob for x in L); per[k.replace("\\", "/")] = {"lines": len(L), "shown": g, "share": round(g / len(L), 4)}
low = sorted(k for k, x in per.items() if x["share"] < 0.99)
rep = {"schema": "m8_fixconf_measure.v1", "brief": brief.name, "brief_sha256": sha(brief.read_bytes()), "run_record": Path(rec).name, "parts": len(per), "lines": sum(x["lines"] for x in per.values()), "shown": sum(x["shown"] for x in per.values()),
       "least_share": min(x["share"] for x in per.values()), "under_99": low, "accepted": not low, "rule": "every part at 0.99 or more (the orchestrating session's ruling, R48); a sitting under it is refused whole and goes again as a new execution", "per_part": per}
rep["share"] = round(rep["shown"] / rep["lines"], 4); OUT.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: rep[k] for k in ("brief", "parts", "share", "least_share", "accepted", "under_99")}))
