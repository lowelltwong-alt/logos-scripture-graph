"""early_calls.py TD AGENT UNTIL: each tool call up to transcript line UNTIL that names a plan or records file: line, tool, input excerpt, and size of its result"""
import json, sys
from pathlib import Path
td, ag, until = sys.argv[1], sys.argv[2], int(sys.argv[3])
p = next(Path(td).glob("agent-%s*.jsonl" % ag))
res = {}
L = p.read_text(encoding="utf-8").splitlines()
for n, l in enumerate(L, 1):
    d = json.loads(l); c = (d.get("message") or {}).get("content")
    if isinstance(c, list):
        for b in c:
            if b.get("type") == "tool_result":
                t = b.get("content"); t = json.dumps(t, ensure_ascii=False) if not isinstance(t, str) else t; res[b.get("tool_use_id")] = (n, len(t), t[:160].replace("\\n", " "))
for n, l in enumerate(L[:until], 1):
    d = json.loads(l); c = (d.get("message") or {}).get("content")
    if isinstance(c, list):
        for b in c:
            if b.get("type") == "tool_use":
                s = json.dumps(b.get("input"), ensure_ascii=False)
                if "P_who" in s or "P_plan" in s or "R5_B" in s:
                    r = res.get(b.get("id"), (None, 0, ""))
                    print(n, b.get("name"), s[:230].replace("\\\\", "/"), "| result line", r[0], "chars", r[1], "|", r[2][:150])
