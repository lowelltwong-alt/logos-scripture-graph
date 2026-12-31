"""For each of the 14 questions: every verse its words mention, and whether the passage holding that verse differs between the rows the reader saw and the rows in force. usage from SP/Matt: mentions.py SORT.json"""
import json, re, sys
rd = lambda p: json.load(open(p, encoding="utf-8")); rl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
S = {x["id"]: x for x in rd(sys.argv[1])["items"] if x["sort"] == "overtaken"}
sp = lambda r: [tuple(map(int, a.split(".")[1:])) for a in r["span"].split("-")]
A, B = [[sp(r) for r in rl(p)] for p in ("review/r1/reviewed_rows.jsonl", "review/r1/rows_fixed.b9.jsonl")]
h = lambda R, v: next((x for x in R if x[0] <= v <= x[1]), None); f = lambda x: "%d:%d-%d:%d" % (*x[0], *x[1]) if x else "none"
for q in rl("fable_end_review/routed_items.addendum_3.jsonl"):
    if q["id"] not in S: continue
    own = {b for k in ("breaks_removed", "breaks_made") for b in S[q["id"]][k]}; ownv = {tuple(map(int, v.split(":"))) for b in own for v in b.split("/")}; seen = set()
    for m in re.finditer(r"(\d+):(\d+)(?:[-–](?:(\d+):)?(\d+))?", q["order"]):
        c, v, c2, v2 = m.groups(); pts = [(int(c), int(v))] + ([(int(c2 or c), int(v2))] if v2 else [])
        for p in pts:
            a, b = h(A, p), h(B, p)
            if p in seen: continue
            seen.add(p)
            if a != b and not any(h(B, o) == b for o in ownv): print(q["id"], "mentions %d:%d" % p, "then", f(a), "now", f(b))
            elif b not in [h(B, o) for o in ownv]: print("   ", q["id"], "mentions %d:%d" % p, "same passage then and now", f(b))
