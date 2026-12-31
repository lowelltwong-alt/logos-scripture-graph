import json, re, sys
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
print("keys", list(rows[0].keys())[:8])
r = rows[3]
print("row 4 ids", [v for k, v in r.items() if isinstance(v, str) and v.startswith("W8-")], r.get("range") or r.get("ref_range") or "")
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o
n = 0
for p, s in walk(r):
    for sent in re.split(r"(?<=[.;])\s+", s):
        if "18:2" in sent and re.search(r"SBLGNT|RP\b", sent) and re.search(r"fallen|Fallen|once|twice|doubl|count|times|\d x|x\d", sent):
            n += 1; print(p[:50], "|", sent[:380])
print("sentences", n)
