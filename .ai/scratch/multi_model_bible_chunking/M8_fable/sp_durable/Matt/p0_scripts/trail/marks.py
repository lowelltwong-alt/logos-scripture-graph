"""A lean reader's marks per decision: grade, entry, story, and the count of entry/story faults. usage: marks.py record_check.json"""
import json, sys
r = json.load(open(sys.argv[1], encoding="utf-8"))
for d in r["decisions"]: print(d["decision_id"][-3:], d.get("grade"), "entry", d.get("entry"), len(d.get("entry_faults") or []), "story", d.get("story"), len(d.get("story_faults") or []))
print("keys:", sorted(r.keys()))
