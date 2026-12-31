"""Look for faults a join can leave in the corrected prose, and list only those the version before doesn't have. usage: joins.py BEFORE.json AFTER.json"""
import json, re, sys
L = lambda p: {e["decision_id"]: e for e in json.load(open(p, encoding="utf-8"))["entries"]}
def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, p + "/%d" % i)
    elif isinstance(x, str): yield p, x
R = {"two spaces": r"  ", "space before a mark": r" [.,;:?](?!\w)", "marks doubled": r"[,;:][,;:.]|\.\.(?!\.)|;\.", "no space after a mark": r"[a-z][.;,][A-Za-z]{2}(?!\w*\.(?:json|md))", "small letter after a full stop": r"(?<!v)(?<!vv)(?<!cf)(?<!e\.g)(?<!i\.e)(?<!\.)[a-z)\]]\. [a-z]", "word doubled": r"\b(\w+) \1\b", "no end mark": r"[\w)]$"}
A, B = L(sys.argv[1]), L(sys.argv[2]); n = 0
for u, e in B.items():
    was = dict(leaves(A.get(u, {}))); allwas = " \n ".join(was.values())
    for p, t in leaves(e):
        if was.get(p) == t or re.search(r"/(file|sha256|item|who|source|decision_id|story_by|story_date|by|reason_written_by|decision)$|listed_because|spans|before_after", p): continue
        for name, r in R.items():
            if name == "no end mark" and not re.search(r"story|reason|still_open", p): continue
            for m in re.finditer(r, t):
                c = t[max(0, m.start() - 35):m.end() + 25]
                if t[max(0, m.start() - 12):m.end() + 12] in allwas: continue
                n += 1; print(u[-3:], p, "|", name, "|", c)
print("found", n)
E = B["M8-Acts-121"]["ruling"]["reason"]; print("121 end:", E[-520:]); print("129:", json.dumps(B["M8-Acts-129"]["positions"][2], ensure_ascii=False)[:1300])
