"""Save each final message of the judge (one per sitting: an assistant text that holds "attempt_id") whole, create-only, as final_message_sitting<N>.txt. usage: final_msgs.py RECORD.jsonl DIR"""
import json, sys
from pathlib import Path
seen, out = set(), []
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    m = d.get("message") or {}
    if m.get("role") != "assistant" or not isinstance(m.get("content"), list): continue
    for b in m["content"]:
        if isinstance(b, dict) and b.get("type") == "text" and '"attempt_id"' in b.get("text", "") and '"sitting"' in b["text"] and b["text"] not in seen:
            seen.add(b["text"]); out.append(b["text"])
for i, t in enumerate(out, 1):
    with open(Path(sys.argv[2]) / ("final_message_sitting%d.txt" % i), "xb") as fh: fh.write((t.strip() + "\n").encode("utf-8"))
print(json.dumps({"final_messages": len(out), "bytes": [len(t.encode("utf-8")) for t in out]}))
