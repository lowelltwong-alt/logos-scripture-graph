"""Was the launch message sent as filed, and on which model did the lane run? Reads only the first message and the model fields of the lane's record. usage: check_sent.py RECORD.jsonl MESSAGE.txt"""
import json, sys
from pathlib import Path
first, ts, models = None, None, set()
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    m = d.get("message") or {}
    if first is None and d.get("type") == "user": c = m.get("content"); first = c if isinstance(c, str) else "".join(x.get("text", "") for x in c if isinstance(x, dict)); ts = d.get("timestamp")
    if m.get("model"): models.add(m["model"])
want = Path(sys.argv[2]).read_bytes().decode("utf-8"); print(json.dumps({"sent_as_filed": first == want or first == want.rstrip("\n"), "first_message_at": ts, "models": sorted(models)}))
