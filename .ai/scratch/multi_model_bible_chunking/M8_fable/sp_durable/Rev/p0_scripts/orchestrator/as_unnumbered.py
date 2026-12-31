import json, sys
from pathlib import Path
d = Path(sys.argv[1]); tot = 0; lem = {}
def keys(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if v == "K_AS_LEMMA_UNNUMBERED" or (isinstance(v, list) and "K_AS_LEMMA_UNNUMBERED" in v): yield path + "/" + k, o.get("tier")
            yield from keys(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from keys(v, path + "/*")
for i in range(1, 11):
    p = d / ("W%d_word_study.v1.jsonl" % i); n = 0; shapes = set()
    for l in p.read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        for path, tier in keys(r):
            n += 1; shapes.add((path, tier)); lem.setdefault(str(r.get("lemma") or r.get("id")), set()).add("W%d" % i)
    tot += n; print("W%d" % i, n, sorted(shapes)[:2])
print("total", tot, "distinct", len(lem), {k: sorted(v) for k, v in lem.items()})
