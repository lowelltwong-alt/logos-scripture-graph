import json, sys
from pathlib import Path
# model_check.py TASKDIR AGENT: models used per assistant message, with first/last times (never prints content)
p = next(Path(sys.argv[1]).rglob("agent-%s.jsonl" % sys.argv[2])); seen = []
for l in p.read_text(encoding="utf-8").splitlines():
    d = json.loads(l)
    if d.get("type") == "assistant":
        m = d["message"].get("model"); t = d.get("timestamp")
        if seen and seen[-1][0] == m: seen[-1][2] = t; seen[-1][3] += 1
        else: seen.append([m, t, t, 1])
for s in seen[-4:]: print(s)
