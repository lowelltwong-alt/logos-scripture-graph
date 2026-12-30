"""Join the answers of all rounds of readers for gen_reader_test.py. A place corrected twice stands twice, once for each finding. usage: merge_changes.py ANSWERS.json ANSWERS.json ... OUT.json"""
import json, sys
from pathlib import Path
L = [json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:-1]]; o = {k: [x for d in L for x in d.get(k, [])] for k in ("changed", "not_followed", "other", "answers")}; ids = [{x["finding"] for x in d["answers"]} for d in L]
assert sum(map(len, ids)) == len(set().union(*ids)), "the same finding is answered in two files"; have = {x["finding"] for x in o["changed"] + o["not_followed"] + o["other"]}
o["changed"] += [{"where": "%s/%s" % (x["decision_id"], x["where"]), "finding": x["finding"]} for x in o["answers"] if x["answer"].startswith("followed") and x["finding"] not in have]     # met by a change that another finding also asked for
Path(sys.argv[-1]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print({k: len(v) for k, v in o.items()})
