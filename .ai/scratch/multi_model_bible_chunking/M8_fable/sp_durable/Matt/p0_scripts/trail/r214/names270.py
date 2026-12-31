"""for the R values: does the routed item name the decision by the check's own item_names / entry_decisions? usage (from M8 root): names270.py SORT.json"""
import json, sys, collections as C
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True; sys.path.insert(0, "sp_durable/campaign/decision_index")
import check_minimum_trail as T  # noqa: E402
m8 = Path("."); rows = [json.loads(l) for l in open("sp_durable/Matt/review/r1/rows_fixed.b8.jsonl", encoding="utf-8") if l.strip()]
span_id = {r["span"]: r["decision_id"] for r in rows}; E = {e["decision_id"]: e for e in json.load(open("sp_durable/Matt/disputes.json", encoding="utf-8"))["entries"] if e.get("decision_id")}
R = C.defaultdict(list)
for _, o in T.end_review_list(m8, "Matt"): R[str(o.get("id") or o.get("item_id"))].append(o)
import re
S = json.load(open(sys.argv[1], encoding="utf-8"))["values"]; res = {}
for v in S:
    if v["class"] != "R": continue
    u = v["path"].split("/")[0]; ids = sorted({i for c in v["corrections"] for i in c["by"]}); mine = T.entry_decisions(E[u], span_id)
    ok = [i for i in ids if any(u in n or (mine and mine <= n) for n in map(T.item_names, R.get(i, [])))]
    alt = [i for i, os in R.items() if i not in ids and any(u in T.item_names(o) for o in os)]
    res.setdefault(u, [ids, ok, alt, len(R.get(ids[0], []))])
for u, x in res.items(): print(u, x)
