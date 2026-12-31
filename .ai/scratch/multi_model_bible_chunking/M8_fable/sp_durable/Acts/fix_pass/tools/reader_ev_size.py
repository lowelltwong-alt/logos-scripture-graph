"""Characters of the readers' position evidence (not shown in the compact confirm view): over all entries, over the entries of D4, and over
the entries that have at least one FLAG in the given verdicts files.
usage: reader_ev_size.py DISPUTES.json PLAN.json VERDICTS.jsonl ..."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
E = {e["decision_id"]: e for e in json.load(open(sys.argv[1], encoding="utf-8"))["entries"]}; plan = json.load(open(sys.argv[2], encoding="utf-8"))
ev = {k: sum(len(str(p.get("evidence", ""))) for p in e["positions"] if "reader" in p["who"]) for k, e in E.items()}
order = list(E); d4 = [x for x in plan["shares"] if x["share"] == "D4"][0]; D4 = order[order.index(d4["first"]): order.index(d4["last"]) + 1]
fl = set()
for vf in sys.argv[3:]:
    for l in open(vf, encoding="utf-8"):
        if l.strip() and json.loads(l).get("verdict") == "FLAG": fl.add(json.loads(l)["entry"])
print(json.dumps({"all_entries": [len(ev), sum(ev.values())], "D4_entries": [len(D4), sum(ev[k] for k in D4)], "flagged_entries": [len(fl), sum(ev[k] for k in fl)]}))
