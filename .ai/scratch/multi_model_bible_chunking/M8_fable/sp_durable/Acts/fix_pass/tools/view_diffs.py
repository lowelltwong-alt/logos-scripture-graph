"""Print the differing items of a compare_answers.py result: for each, e1's way and new text (or reason) beside e2's. usage: view_diffs.py COMPARE.json [WAYKIND]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); kind = sys.argv[2] if len(sys.argv) > 2 else None
for x in d["diffs"]:
    a, b = x.get("e1") or {}, x.get("e2") or {}
    if kind and "%s->%s" % (a.get("way"), b.get("way")) != kind: continue
    print("n%s %s %s" % (x["n"], a.get("row"), a.get("field")))
    print("   e1 %s: %s" % (a.get("way"), (a.get("new") if a.get("way") == "FIX" else a.get("why")) or ""))
    print("   e2 %s: %s" % (b.get("way"), (b.get("new") if b.get("way") == "FIX" else b.get("why")) or ""))
