"""For each packet item id given: its decision, and each position of the entry that names a rival, cut to the rival sentence and what it says the rival loses on (window W chars from 'rival').
usage: rival_answer.py ITEMS.json DISPUTES.json W ID..."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); I = json.load(open(sys.argv[1], encoding="utf-8")); D = json.load(open(sys.argv[2], encoding="utf-8")); w = int(sys.argv[3])
its = {x["id"]: x for x in (I["items"] if isinstance(I, dict) else I)}; E = {e["decision_id"]: e for e in D["entries"]}
for i in sys.argv[4:]:
    d = its[i]["decision"]; e = E["M8-Matt-" + d]; print("==", i, d, its[i]["where"])
    for k, p in enumerate(e["positions"]):
        for f in ("view", "evidence"):
            s = p.get(f) or ""; m = re.search(r"[Rr]ival", s)
            if m: print("  pos%d.%s who=%s | %s" % (k, f, (p.get("who") or p.get("by") or "")[:40], s[max(0, m.start() - 20): m.start() + w].replace("\n", " ")))
