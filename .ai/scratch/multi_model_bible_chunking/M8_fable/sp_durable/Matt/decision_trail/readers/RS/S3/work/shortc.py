import json,sys,glob
for n in (9,10,11,12):
    d=json.load(open(f"../R{n:02d}.json",encoding="utf-8"))
    for r in d["rows"]:
        for c in r["checked"]:
            if len(c["claim"])<60:
                print(n,r["decision_id"][-3:],c["ref"],len(c["claim"]),c["claim"])
