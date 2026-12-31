"""The last text a lane sent, word for word, to a new file. usage: final_text.py RECORD.jsonl OUT.txt"""
import hashlib, json, sys
last = None
for l in open(sys.argv[1], encoding="utf-8"):
    try: m = json.loads(l).get("message") or {}
    except ValueError: continue
    if m.get("role") == "assistant" and isinstance(m.get("content"), list):
        t = "".join(b.get("text", "") for b in m["content"] if isinstance(b, dict) and b.get("type") == "text")
        if t.strip(): last = t
with open(sys.argv[2], "xb") as h: h.write((last + "\n").encode("utf-8"))
print(len(last), hashlib.sha256((last + "\n").encode("utf-8")).hexdigest()[:12])
