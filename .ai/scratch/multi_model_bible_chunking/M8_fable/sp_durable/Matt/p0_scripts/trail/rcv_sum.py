"""Summary of rcv_proof.json: per layer the count, the ids, and for endreview the new item-id prefixes counted; for reasons/changes the ids. usage: rcv_sum.py PROOF ROWS_B6 ROWS_B7"""
import collections, json, sys
P = json.load(open(sys.argv[1], encoding="utf-8"))
L = lambda p: {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(p, encoding="utf-8")}
b6, b7 = L(sys.argv[2]), L(sys.argv[3]); changed = sorted(d for d in b7 if b6[d] != b7[d]); print("decisions", P["decisions"], "| rows b6->b7 changed:", changed)
for lay, v in P["layers"].items():
    ids = [x["id"] for x in v["list"]]; print(lay, v["differ"], ids if lay != "endreview" else "")
    if lay == "endreview":
        c = collections.Counter(n.split("-")[0] for x in v["list"] for n in x["ids_new"]); print("  new ids by prefix:", dict(c), "| ids gone:", sum(len(x["ids_gone"]) for x in v["list"]))
