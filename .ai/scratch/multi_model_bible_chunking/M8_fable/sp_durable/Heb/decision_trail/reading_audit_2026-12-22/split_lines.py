"""Line-by-line share of one viewer view, split by kind of line, to say what a reader's cut removed. usage: split_lines.py RECORD.jsonl SOURCES.json GROUP"""
import collections, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from measure_seen import back, sq
B = back(Path(sys.argv[1]).read_text(encoding="utf-8")); src = json.loads(Path(sys.argv[2]).read_bytes()); G = sys.argv[3]; g = collections.defaultdict(lambda: [0, 0]); sec = None
for k, t in src.items():
    if k.split()[0] != G: continue
    for ln in t.split("\n"):
        if ln.startswith("-- "): sec = ln[3:].split()[0]
        x = sq(ln)
        if len(x) < 20: continue
        kind = (sec or "") + (" span" if ln.startswith("  > ") else " other") if G == "text" else ("positions[0]" if ln.lstrip().startswith("positions[0].") else "other")
        for i in range(0, len(x), 80): g[kind][0] += x[i:i + 80] in B; g[kind][1] += 1
print(json.dumps({"group": G, "by_kind": {k: {"pct": round(100 * a / b, 1), "pieces": b} for k, (a, b) in sorted(g.items())}}, ensure_ascii=False))
