"""order_check.py AGENT: when each packet was opened and when records were saved (tool calls in time order)."""
import json,re,sys
from pathlib import Path
TD=Path(r"C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/9c1714af-600f-4fcc-bdef-ab98f3be8902/subagents")
f=next(TD.rglob("agent-%s.jsonl"%sys.argv[1])); L=[]
for l in f.open(encoding="utf-8"):
    d=json.loads(l)
    for c in (d.get("message") or {}).get("content") or []:
        if isinstance(c,dict) and c.get("type")=="tool_use":
            s=json.dumps(c["input"],ensure_ascii=False); t=str(d.get("timestamp",""))[11:19]
            if c["name"]=="Read":
                m=re.search(r"([^\\/\"]+\.md)",s); L.append((t,"READ",m[1] if m else "?"))
            elif "before the reviews" in s or "after the reviews" in s: L.append((t,c["name"],"writes: before=%d after=%d"%(s.count("before the reviews"),s.count("after the reviews"))+" "+(re.search(r"([\w]+\.(?:py|jsonl|json))",s) or [""])[0]))
            elif "emit" in s or "items.jsonl" in s: L.append((t,c["name"],"saves "+(re.search(r"\w*emit\w*\.py[^\"|&]{0,30}",s) or ["items"])[0]))
for x in L:
    if "_a_row" in x[2] or "_b_rev" in x[2] or x[1]!="READ" or x[2].startswith("Z"): print(*x)
