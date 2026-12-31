"""Characters of the record fields the confirm view must show whole (positions, escalation, ruling, before_after, outcome), as indented JSON, per entry and
in all, from the disputes facts. usage: measure_confirm_fields.py FACTS.json"""
import json, sys
E = json.load(open(sys.argv[1], encoding="utf-8"))["entries"]; K = ("positions", "escalation", "ruling", "before_after", "outcome")
n = [len(json.dumps({k: e[k] for k in K if k in e}, ensure_ascii=False, indent=1)) for e in E]
print(json.dumps({"entries": len(E), "record_field_chars": sum(n), "max_entry": max(n), "min_entry": min(n)}))
