"""which_lines.py RECORD.jsonl DOC CALL : the numbers of DOC's lines that stand whole in the result of tool call CALL, and those of which only a beginning or an end of 30 characters stands there."""
import hashlib, json, re, sys
from pathlib import Path
name, res, n = {}, {}, 0; raw = Path(sys.argv[1]).read_bytes()
for line in raw.decode("utf-8").splitlines():
    r = json.loads(line); m = r.get("message") or {}
    for c in m.get("content") if isinstance(m.get("content"), list) else []:
        if c.get("type") == "tool_use" and r.get("type") == "assistant" and c["id"] not in name: n += 1; name[c["id"]] = n
        elif c.get("type") == "tool_result" and c.get("tool_use_id") in name: res[name[c["tool_use_id"]]] = c["content"] if isinstance(c.get("content"), str) else "\n".join(x.get("text", "") for x in c.get("content") or [])
L = [x.strip() for x in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines()]; v = res[int(sys.argv[3])]
whole = [i for i, x in enumerate(L, 1) if len(x) >= 12 and x in v]; part = [i for i, x in enumerate(L, 1) if i not in whole and len(x) >= 40 and (x[:30] in v or x[-30:] in v)]
print("record sha256", hashlib.sha256(raw).hexdigest()); print("calls", n, "| characters in call", sys.argv[3], len(v)); print("whole", whole, "| in part", part)
flag = re.compile(r"\d+:\d+|M8-|passage|break|boundary|reader|judge|division|unit", re.I)
for i in whole + part: print(i, "WHOLE" if i in whole else "PART", "| words to look at:", flag.findall(L[i - 1]), "\n  ", L[i - 1])
