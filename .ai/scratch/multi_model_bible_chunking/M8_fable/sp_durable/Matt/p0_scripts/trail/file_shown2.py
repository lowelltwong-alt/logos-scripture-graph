"""As file_shown.py, but a line counts as shown if it appears in ANY tool result of the reader (lines of 25+ characters only, so generic short lines cannot inflate it); also reports lines shown only by calls that name the file.
usage: file_shown2.py AGENT.jsonl WORKDIR PATTERN OUT.json (create-only)"""
import json, re, sys
from pathlib import Path
rec, wd, pat, out = sys.argv[1:5]; R = []
for l in open(rec, encoding="utf-8"):
    m = json.loads(l).get("message") or {}
    for c in (m.get("content") if isinstance(m.get("content"), list) else []):
        if c.get("type") == "tool_result":
            t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R)
rep = {}; low = []
for f in sorted(Path(wd).glob(pat)):
    L = [x.strip() for x in f.read_text(encoding="utf-8", errors="replace").split("\n") if len(x.strip()) >= 25]
    seen = sum(1 for x in L if x in blob); p = round(100 * seen / len(L), 2) if L else 100.0; rep[f.name] = {"lines": len(L), "shown": seen, "pct": p}
    if p < 99: low.append((f.name, p, len(L)))
tl, ts = sum(v["lines"] for v in rep.values()), sum(v["shown"] for v in rep.values())
json.dump({"files": len(rep), "lines": tl, "shown": ts, "pct": round(100 * ts / tl, 2), "under_99": low, "per_file": rep}, open(out, "x", encoding="utf-8", newline="\n"), indent=1)
print({"files": len(rep), "lines": tl, "shown": ts, "pct": round(100 * ts / tl, 2), "under_99_n": len(low), "under_99": low[:30]})
