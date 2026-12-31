"""Table of the record-check findings that stand (read-only). usage (SP): find_table.py OUT.json"""
import collections, glob, json, sys
from pathlib import Path
D = {e.get("decision_id") or e.get("id"): e for e in json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8"))["entries"]}
rows, keys, fields = [], collections.Counter(), collections.Counter()
SET = {"K4": (30, 31), "K5": (33,), "K6": (17, 27, 35), "K8": (25,)}
for f in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json")):
    d = json.loads(Path(f).read_text(encoding="utf-8")); r = d["reader"]
    for x in d["findings"]:
        keys.update(x.keys()); fields[(r, x.get("field") or x.get("where"))] += 1; rows.append({"reader": r, **x})
Path(sys.argv[1]).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(len(rows), "findings; keys", dict(keys)); print(collections.Counter(x["reader"] for x in rows)); print(json.dumps(rows[25], ensure_ascii=False)[:900])
