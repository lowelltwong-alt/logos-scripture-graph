import json,glob,sys
for f in ["R01.json","R02.json","R03.json","R04.json"]:
    d=json.load(open(f,encoding="utf-8"))
    for r in d["rows"]:
        for c in r["checked"]:
            if len(c["claim"])<60: print(f,r["decision_id"],c["ref"],len(c["claim"]),c["claim"])
