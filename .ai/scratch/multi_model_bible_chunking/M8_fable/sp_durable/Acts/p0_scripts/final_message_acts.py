"""Save a lane's final message from the harness record, by script (never typed): the text of the last assistant message; if it is one
JSON object (in a fence or not) the object alone is kept and must parse. Create-only. usage: final_message_acts.py RECORD.jsonl OUT.json"""
import json, re, sys
from pathlib import Path
last = None
for ln in Path(sys.argv[1]).read_bytes().decode("utf-8").split("\n"):
    try: r = json.loads(ln)
    except ValueError: continue
    m = r.get("message") if isinstance(r, dict) else None
    if isinstance(m, dict) and m.get("role") == "assistant":
        t = "".join(b.get("text", "") for b in m.get("content") or [] if isinstance(b, dict) and b.get("type") == "text")
        if t.strip(): last = t.strip()
if last is None: sys.exit("REFUSED: no assistant text in the record")
x = last[last.index("{"):last.rindex("}") + 1]; o = json.loads(x)
with open(sys.argv[2], "xb") as f: f.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"saved": sys.argv[2][-40:], "keys": len(o), "execution_id": o.get("execution_id"), "deliverable_sha256": o.get("deliverable_sha256"), "text_outside_the_object": len(last) - len(x)}))
