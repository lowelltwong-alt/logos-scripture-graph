"""Save a landed lane's last message, whole, create-only. Prints its digest and size, not its text. usage: final_message.py RECORD.jsonl OUT"""
import hashlib, json, sys
last = None
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    if d.get("type") == "assistant":
        t = "".join(x.get("text", "") for x in (d.get("message") or {}).get("content") or [] if isinstance(x, dict) and x.get("type") == "text")
        if t.strip(): last = t
last = last.strip(); fence = last.startswith("```json\n") and last.endswith("\n```"); last = last[8:-4].strip() if fence else last
b = (last + "\n").encode("utf-8"); json.loads(last)  # a code fence around the JSON is left out, nothing else
with open(sys.argv[2], "xb") as f: f.write(b)
print("final message" + (" (code fence left out)" if fence else ""), len(b), hashlib.sha256(b).hexdigest()[:12])
