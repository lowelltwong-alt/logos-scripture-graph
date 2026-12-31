"""Concatenate fixes files (JSON lists) into one, create-only; refuses a repeated (entry, field, old).
usage: combine_fixes.py OUT.json IN1.json IN2.json ..."""
import json, sys
op, ins = sys.argv[1], sys.argv[2:]
F = [x for p in ins for x in json.load(open(p, encoding="utf-8"))]
keys = [(x["entry"], x["field"], x["old"]) for x in F]; assert len(keys) == len(set(keys)), "repeated fix"
with open(op, "x", encoding="utf-8", newline="\n") as fh:
    fh.write("[\n" + ",\n".join(" " + json.dumps(x, ensure_ascii=False) for x in F) + "\n]\n")
print(json.dumps({"fixes": len(F), "from": ins}))
