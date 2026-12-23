"""Second measure, kinder to the reader: each LINE of the source is cut into its own 80-character pieces (whitespace and backslashes removed), so a piece never spans two lines
and a different arrangement of lines cannot hide what was seen. Lines under 20 characters are left out (as in read_coverage_heb.py). Seen = stands in a tool result the run got back.
usage: measure_lines.py RECORD.jsonl SOURCES.json"""
import collections, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from measure_seen import back, sq
B = back(Path(sys.argv[1]).read_text(encoding="utf-8")); src = json.loads(Path(sys.argv[2]).read_bytes()); g = collections.defaultdict(lambda: [0, 0])
for k, t in src.items():
    for ln in t.split("\n"):
        x = sq(ln)
        if len(x) < 20: continue
        for i in range(0, len(x), 80): p = x[i:i + 80]; g[k.split()[0]][0] += p in B; g[k.split()[0]][1] += 1
s, n = sum(v[0] for v in g.values()), sum(v[1] for v in g.values())
print(json.dumps({"overall_pct": round(100 * s / n, 2), "pieces": n, "by_group_pct": {k: round(100 * a / b, 2) for k, (a, b) in sorted(g.items())}}))
