"""Why lines of the rebuilt viewer output were not found in a reader's tool results: per command, total / shown / unshown, and of the unshown how many are long (>1900 chars) with their first 300 chars shown (a cut line), or have their first 60 chars shown.
usage: diag_k.py AGENT.jsonl BEFORE DIR [DECISION...]"""
import collections, json, re, sys
from pathlib import Path
rec, before, D = sys.argv[1], sys.argv[2], Path(sys.argv[3]); R = []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l)
    if o.get("timestamp", "") >= before: break
    for c in ((o.get("message") or {}).get("content") if isinstance((o.get("message") or {}).get("content"), list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); C = collections.defaultdict(collections.Counter)
files = [p for p in sorted(D.glob("*.txt")) if not sys.argv[4:] or p.name[:3] in sys.argv[4:]]
for p in files:
    c = p.stem.split("_", 1)[1]
    for x in [x.strip() for x in p.read_text(encoding="utf-8").split("\n") if len(x.strip()) >= 25]:
        k = C[c]; k["lines"] += 1
        if x in blob: k["shown"] += 1; continue
        k["long_cut" if len(x) > 1900 and x[:300] in blob else "start_shown" if x[:60] in blob else "not_at_all"] += 1
print("tool results", len(R), "chars", len(blob))
for c, k in C.items(): print(c, dict(k))
