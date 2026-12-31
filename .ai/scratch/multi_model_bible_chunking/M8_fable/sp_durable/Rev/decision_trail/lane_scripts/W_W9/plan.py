import sys, json, re
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
p = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
print("plan keys:", sorted(p.keys()))
for x in p["parents"]:
    if x["id"] in ("P31", "P32", "P33", "P34", "P35", "P36"):
        print(json.dumps(x, ensure_ascii=False))
for x in p["parts"]:
    if x["id"] == "W9":
        print(json.dumps(x, ensure_ascii=False))
RX = re.compile(r"19:(1[1-9]|2[01])|20:\d|21:[1-8]\b|P3[2-5]|W9|kai eidon|thousand|19:21/20:1|20:10/20:11|20:15/21:1|21:5")
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + "[%d]" % i)
    elif isinstance(o, str):
        yield path, o
for k in p:
    if k in ("parents", "parts"):
        continue
    for path, s in walk(p[k], k):
        if RX.search(s):
            print("PLAN", path, "::", s[:700])
