"""which escalation values hold an item under a decision the item does not name? usage: disputes.json end_review_dir"""
import json,sys,re
from pathlib import Path
I={}
for f in sorted(Path(sys.argv[2]).glob("routed_items*.jsonl")):
    if ".pre_" in f.name: continue
    for l in open(f,encoding="utf-8"):
        y=json.loads(l); I[y.get("id")]=set(y.get("decision_ids",[]))
out={}
for e in json.load(open(sys.argv[1],encoding="utf-8"))["entries"]:
    t=json.dumps(e["escalation"],ensure_ascii=False)
    for i,ds in I.items():
        if i and re.search(r"(?<![A-Z0-9-])"+re.escape(i)+r"(?![A-Z0-9-])",t) and e["decision_id"] not in ds: out.setdefault(i,[]).append(e["decision_id"][-3:])
print({k:v for k,v in out.items()})
