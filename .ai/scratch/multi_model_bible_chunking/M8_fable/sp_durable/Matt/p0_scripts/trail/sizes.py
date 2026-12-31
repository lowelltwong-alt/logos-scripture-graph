"""The material a whole reading of each hard decision means, measured: all seven parts of the lean viewer, chars and lines (and lines of 25+ chars, what the measure counts).
usage: sizes.py SP VIEWER OUT.json (create-only)"""
import json, subprocess, sys
from pathlib import Path
SP, V, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); E = json.loads((SP / "Matt/disputes.json").read_text(encoding="utf-8"))["entries"]; per = {}
for e in E:
    d = e["decision_id"][-3:]; x = {}
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        o = subprocess.run([sys.executable, "-B", V, c, d], cwd=str(SP), capture_output=True, text=True, encoding="utf-8").stdout; assert o.strip(), (c, d)
        x[c] = [len(o), o.count("\n"), sum(1 for l in o.split("\n") if len(l.strip()) >= 25)]
    per[d] = {"chars": sum(v[0] for v in x.values()), "lines": sum(v[1] for v in x.values()), "parts": x}
c = sorted(v["chars"] for v in per.values())
rep = {"viewer": V, "disputes_sha256": __import__("hashlib").sha256((SP / "Matt/disputes.json").read_bytes()).hexdigest(), "decisions": len(per), "chars": sum(c), "lines": sum(v["lines"] for v in per.values()),
       "chars_min_median_max": [c[0], c[len(c) // 2], c[-1]], "per": per}
OUT.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({k: rep[k] for k in ("decisions", "chars", "lines", "chars_min_median_max")}))
