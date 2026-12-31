"""Did the lane receive exactly the message file? Prints the record's first time, the model seen so far and both digests. usage: sent.py RECORD.jsonl MESSAGE"""
import hashlib, json, sys
from pathlib import Path
t = first = None; models = set()
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    m = d.get("message") or {}; first = first or d.get("timestamp")
    if t is None and d.get("type") == "user": c = m.get("content"); t = c if isinstance(c, str) else "".join(b.get("text", "") for b in c if isinstance(b, dict))
    if m.get("model"): models.add(m["model"])
f = Path(sys.argv[2]).read_bytes().decode("utf-8"); h = lambda x: hashlib.sha256(x.strip().encode("utf-8")).hexdigest()[:16]
print("launched_at", first[:19] + "Z", "| same text:", h(t) == h(f), h(t), "| models", sorted(models)); sys.exit(0 if h(t) == h(f) else 1)
