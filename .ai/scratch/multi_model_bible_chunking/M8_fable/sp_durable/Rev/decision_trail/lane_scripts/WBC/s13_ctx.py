import json, os, re, sys
WORK = os.path.dirname(os.path.abspath(__file__))
rows = {}
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
# args: triples row_id field needle ; prints context around the needle with Greek masked, and how often the needle occurs
a = sys.argv[1:]
before = int(a[0]); after = int(a[1]); a = a[2:]
for k in range(0, len(a), 3):
    d, f, needle = a[k], a[k + 1], a[k + 2]
    v = rows[d][f]
    p = v.find(needle)
    t = v[max(0, p - before):p + len(needle) + after]
    print(d, f[:2], "count", v.count(needle), "|", re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019]+", "~", t).replace("\n", " // "))
