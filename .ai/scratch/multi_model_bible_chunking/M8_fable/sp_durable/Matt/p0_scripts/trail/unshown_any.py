"""Print the unshown 25+ char lines of a file (vs every tool result of the reader). usage: unshown_any.py AGENT.jsonl FILE"""
import json, re, sys
R = []
for l in open(sys.argv[1], encoding="utf-8"):
    m = json.loads(l).get("message") or {}
    for c in (m.get("content") if isinstance(m.get("content"), list) else []):
        if c.get("type") == "tool_result":
            t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R)
for x in open(sys.argv[2], encoding="utf-8").read().split("\n"):
    if len(x.strip()) >= 25 and x.strip() not in blob: print("UNSHOWN", len(x), x.strip()[:260])
