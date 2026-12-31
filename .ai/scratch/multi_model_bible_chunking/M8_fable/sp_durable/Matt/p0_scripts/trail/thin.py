"""Decisions a record check grades other than real, with the reason. usage: thin.py record_check.json"""
import json, sys
for d in json.load(open(sys.argv[1], encoding="utf-8"))["decisions"]:
    if d.get("grade") != "real": print(d["decision_id"], d.get("grade"), "|", str(d.get("grade_why"))[:500])
