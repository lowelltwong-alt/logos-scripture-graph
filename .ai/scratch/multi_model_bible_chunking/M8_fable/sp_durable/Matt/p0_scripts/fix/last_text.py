import json, sys
t = None
for l in open(sys.argv[1], encoding="utf-8"):
    try: m = json.loads(l)
    except ValueError: continue
    g = m.get("message") or {}
    if g.get("role") == "assistant" and isinstance(g.get("content"), list):
        x = "".join(b.get("text", "") for b in g["content"] if b.get("type") == "text")
        if x.strip(): t = x
open(sys.argv[2], "xb").write((t.strip() + "\n").encode("utf-8")); print(len(t))
