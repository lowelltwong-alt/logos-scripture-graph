"""Item ids newly present in each decision's Q/Q0 facts between two facts files, with whether the decision is in the item's decision_ids. usage: q_added.py FACTS_OLD FACTS_NEW ADDENDUM"""
import json, re, sys, collections
A = {json.loads(l)["id"]: json.loads(l)["decision_ids"] for l in open(sys.argv[3], encoding="utf-8") if l.strip()}
def ids(path):
    o = {}
    for f in json.load(open(path, encoding="utf-8")):
        t = " ".join(str(v.get("text")) for k, v in f["facts"].items() if k.startswith("Q")); o[f["decision_id"]] = set(re.findall(r"\b(?:THIN-\d+|ROWQ-24|WEBHEAD-01|CAPITALS-02|RECORD-04)\b", t))
    return o
a, b = ids(sys.argv[1]), ids(sys.argv[2]); c = collections.Counter()
for d in sorted(b):
    for i in sorted(b[d] - a.get(d, set())): own = d in A[i]; c["own" if own else "text"] += 1; print(d[-3:], i, "own" if own else "BY TEXT") if not own else None
print(dict(c))
