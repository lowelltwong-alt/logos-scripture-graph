import json, re, sys
from pathlib import Path
for a in sys.argv[2:]:
    p = next(Path(sys.argv[1]).rglob("agent-%s.jsonl" % a)); v = set()
    for l in p.read_text(encoding="utf-8").splitlines():
        d = json.loads(l)
        if d.get("type") == "assistant":
            for c in d["message"].get("content", []):
                if c.get("type") == "tool_use": v |= set(re.findall(r"\b(?:T|SP|TOOLS|D)=[^\s;&]+", str(c["input"].get("command", ""))))
    print(a[:6], sorted(v))
