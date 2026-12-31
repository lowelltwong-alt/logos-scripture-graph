"""Print the citation_sweep part of a validator report compactly: its keys, counts and up to N problems. usage: sweep_problems.py REPORT.json N"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); n = int(sys.argv[2])
def find(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if "citation" in k.lower(): yield path + "/" + k, v
            else: yield from find(v, path + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from find(v, "%s[%d]" % (path, i))
for p, v in find(d):
    print("PATH", p, type(v).__name__)
    s = json.dumps(v, ensure_ascii=False)
    print(s[:300])
    probs = v.get("problems") if isinstance(v, dict) else None
    if isinstance(probs, list):
        print("problems", len(probs))
        for q in probs[:n]: print("  ", json.dumps(q, ensure_ascii=False)[:260])
