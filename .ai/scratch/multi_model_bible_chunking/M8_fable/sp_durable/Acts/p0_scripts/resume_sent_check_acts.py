"""For a RESUMED run: the message that holds the filed text, and when the run's record received it. The harness may put words round it,
so the filed text must stand in it whole. usage: resume_sent_check_acts.py MESSAGE.txt RECORD.jsonl"""
import json, sys
from pathlib import Path
want = Path(sys.argv[1]).read_bytes().decode("utf-8").strip(); hit = []
for ln in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n"):
    try: r = json.loads(ln)
    except ValueError: continue
    if not isinstance(r, dict) or r.get("type") not in ("user", "attachment"): continue
    c = (r.get("message") or {}).get("content", r.get("attachment"))
    t = c if isinstance(c, str) else "".join(b.get("text", "") for b in c if isinstance(b, dict)) if isinstance(c, list) else (c or {}).get("prompt", "") if isinstance(c, dict) else ""
    if isinstance(t, str) and want in t: hit.append((r["timestamp"], len(t) - len(want)))
if len(hit) != 1: sys.exit("REFUSED: the filed text stands whole in %d messages" % len(hit))
print(json.dumps({"message": Path(sys.argv[1]).name, "whole": True, "received": hit[0][0][:19] + "Z", "characters_round_it": hit[0][1]}))
