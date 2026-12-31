import json, re, sys
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
r = rows[3]
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o
n = 0
for p, s in walk(r):
    for sent in re.split(r"(?<=[.;])\s+", s):
        if re.search(r"18:2\b|18\.2\b", sent) and re.search(r"fall|Fall|WEB|doubl|twice|once", sent):
            n += 1
            if n <= 6: print(p[:44], "|", sent[:330])
print("sentences", n)
