import json
p="../R12.json"
d=json.load(open(p,encoding="utf-8"))
for r in d["rows"]:
    for c in r["checked"]:
        if c["claim"]=="Closing aside.":
            c["claim"]="The row says the aside 'until today' parallels 11:23 and 27:8; the phrase stands in this verse and in 11:23 (script)."
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
