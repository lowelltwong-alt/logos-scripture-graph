"""Every field of every row: names of churches or schools of teaching, and words for what a tradition teaches. usage: church.py ROWS"""
import json, re, sys
P = re.compile(r"\b(Catholic\w*|Roman|Protestant\w*|Orthodox\w*|Reformed|Reformation|Calvin\w*|Arminian\w*|Lutheran\w*|Luther|Anglican\w*|Wesley\w*|Methodist\w*|Baptist\w*|Pentecostal\w*|evangelical\w*|dispensational\w*|preterist\w*|futurist\w*|church\w*|fathers?|patristic|creeds?|confession\w*|denominat\w*|tradition\w*|teach(?:es|ing)?|taught|holds?|doctrin\w*|dogma\w*|theolog\w*|scholars?|commentat\w*|critic\w*|harmoniz\w*|reception|interpret\w*)\b", re.I)
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, "%s[%d]" % (p, i))
    elif isinstance(o, str): yield p, o
n = 0; fields = set()
for x in open(sys.argv[1], encoding="utf-8"):
    if not x.strip(): continue
    r = json.loads(x)
    for f, s in walk(r):
        fields.add(f.split("[")[0].split(".")[0])
        for z in re.split(r"(?<=[.;])\s+(?=[A-Z\d\"])", s):
            m = sorted({w.lower() for w in P.findall(z)})
            if m: n += 1; print("%s %s | %s | %s" % (r["decision_id"], f, ",".join(m), z[:330]))
print("hits", n, "| fields searched", len(fields), sorted(fields))
