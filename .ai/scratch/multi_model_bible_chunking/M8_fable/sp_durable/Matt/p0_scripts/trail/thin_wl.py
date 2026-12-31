"""A worklist of the record reader's thin grades (the reason gives no doubt or leaves out the rival that matters), in the form inj_points3.py reads. usage: thin_wl.py RECORD_CHECK.json OUT.json"""
import json, sys
K = json.load(open(sys.argv[1], encoding="utf-8")); out = [{"id": o["decision_id"][-3:], "part": "story", "kind": "thin", "text": "", "why": o["grade_why"], "record": "the record reader's grade of the reason"} for o in K["decisions"] if o["grade"] == "thin"]
json.dump(out, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(out), [o["id"] for o in out])
