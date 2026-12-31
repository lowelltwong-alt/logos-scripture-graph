import json, re, sys
md = open(sys.argv[1], encoding="utf-8").read(); want = {}
for b in re.split(r"(?m)^(?=## \d{3} \| )", md)[1:]:
    n = len(re.findall(r"(?m)^\d+\. The record reader says this", b))
    if n: want[b[3:6]] = n
got = json.load(open(sys.argv[2], encoding="utf-8")); g = {k: len(v) for k, v in got.items()}
print("decisions with points", len(want), "points", sum(want.values()), "| answered decisions", len(g), "answers", sum(g.values()))
print("mismatch", {k: (want.get(k), g.get(k)) for k in set(want) | set(g) if want.get(k) != g.get(k)})
from collections import Counter; print(Counter(a["answer"] for v in got.values() for a in v))
