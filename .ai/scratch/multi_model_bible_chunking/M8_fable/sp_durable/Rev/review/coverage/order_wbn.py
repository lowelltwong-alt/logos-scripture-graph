"""order_wbn.py AGENT: for each passage, was a save made between opening its _1_ packet and its _2_ packet?"""
import json, re, sys
from pathlib import Path
TD = Path(r"C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/9c1714af-600f-4fcc-bdef-ab98f3be8902/subagents"); f = next(TD.rglob("agent-%s.jsonl" % sys.argv[1])); E = []
for l in f.open(encoding="utf-8"):
    d = json.loads(l)
    if not d.get("timestamp"): continue
    for c in ((d.get("message") or {}).get("content") or []):
        if isinstance(c, dict) and c.get("type") == "tool_use":
            s = json.dumps(c["input"]); m = re.search(r"(W\d+_\d+)_([12])_\w+?(?:_(\d))?\.md", s) if c["name"] == "Read" else None
            E.append(("R" + m[2], m[1]) if m else ("S", "") if c["name"] in ("Bash", "Write", "PowerShell") and re.search(r"items|save", s) else ("", ""))
ps = [p for k, p in E if k == "R1"]; bad = []
for p in dict.fromkeys(ps):
    a = max(i for i, e in enumerate(E) if e == ("R1", p)); b = [i for i, e in enumerate(E) if e == ("R2", p)]
    if not b or not any(E[i][0] == "S" for i in range(a, b[0])): bad.append(p)
print(len(set(ps)), "passages; own view saved before the first judge's reasons:", len(set(ps)) - len(bad), "| not shown:", bad)
