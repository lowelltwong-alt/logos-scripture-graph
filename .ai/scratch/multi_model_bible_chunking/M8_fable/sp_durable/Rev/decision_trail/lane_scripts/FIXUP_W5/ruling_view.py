import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
r = json.load(open(SP + r"\Rev\review\landed\ruling_PB_W5.json", encoding="utf-8"))
brief = open(SP + r"\Rev\review\BRIEF_FIXUP_W5.md", encoding="utf-8").read()
m = re.search(r"```json\n(\[.*?\n\])\n```", brief, re.S)
print("orders in brief == ruling:", json.loads(m.group(1)) == r["fixup_orders"])
for k, v in r.items():
    if k == "fixup_orders":
        continue
    print("##", k)
    if isinstance(v, list):
        for x in v:
            print("-", json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x)
    else:
        print(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
