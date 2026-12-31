"""shown_by_call.py RECORD.jsonl DOC[:FROM-TO] ... : figures only. For each document, how many of its lines (12 characters or more) stand in the result of each tool call."""
import json, re, sys
from pathlib import Path
name, res, n, kinds = {}, {}, 0, {}
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line); m = r.get("message") or {}
    for c in m.get("content") if isinstance(m.get("content"), list) else []:
        if c.get("type") == "tool_use":
            kinds[(r.get("type"), c["id"] in name)] = kinds.get((r.get("type"), c["id"] in name), 0) + 1
            if r.get("type") == "assistant" and c["id"] not in name: n += 1; name[c["id"]] = n
        elif c.get("type") == "tool_result" and c.get("tool_use_id") in name: res[name.get(c.get("tool_use_id"))] = c["content"] if isinstance(c.get("content"), str) else "\n".join(x.get("text", "") for x in c.get("content") or [])
for a in sys.argv[2:]:
    q = re.match(r"(.+?)(?:@(\d+)-(\d+))?$", a); L = Path(q[1]).read_text(encoding="utf-8").splitlines(); L = L[int(q[2]) - 1:int(q[3])] if q[2] else L; L = [x.strip() for x in L if len(x.strip()) >= 12]
    print(Path(q[1]).name, q[2] or "", "lines", len(L), {k: sum(x in v for x in L) for k, v in res.items() if any(x in v for x in L)})
print("tool_use blocks by record type and repeat", kinds)
for k in (3,):
    if k in res: print("call 3 shows a line of a rules output:", "RULE" in res[k].upper(), "| 64-digit digests in it:", len(re.findall(r"\b[0-9a-f]{64}\b", res[k])), "| says it was cut:", bool(re.search("truncat|omitted|too large", res[k], re.I)))
print("characters in the result of call 3", len(res[3]))
