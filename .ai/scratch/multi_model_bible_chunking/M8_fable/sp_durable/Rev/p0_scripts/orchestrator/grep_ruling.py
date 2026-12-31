import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read())
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o
for p, s in walk(d):
    if "pilot" in p.lower() or "pilot" in s.lower(): print(p, "|", s[:900])
