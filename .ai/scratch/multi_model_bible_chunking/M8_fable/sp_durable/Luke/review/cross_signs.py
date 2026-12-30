"""Every SBLGNT span sign of Luke read over the whole book, not verse by verse: which spans open in one verse and close in another, and what the rows that hold those verses say about signs."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); V = []
for l in open("Luke/Luke_sbl.txt", encoding="utf-8").read().split("\n"):
    m = re.match(r"Luke\.(\d+)\.(\d+)\t(.*)", l)
    if m: V.append((int(m[1]), int(m[2]), m[3]))
PAIR = {"⸂": "⸃", "⸄": "⸅", "⟦": "⟧", "[": "]"}; op = {}; cross = []; bad = []
for c, v, t in V:
    for ch in t:
        if ch in PAIR:
            if ch in op: bad.append((ch, op[ch], (c, v)))
            op[ch] = (c, v)
        for a, b in PAIR.items():
            if ch == b:
                if a not in op: bad.append((ch, "no opening", (c, v)))
                else:
                    if op[a] != (c, v): cross.append((a + b, op[a], (c, v)))
                    op.pop(a)
print("spans over a verse edge:", cross, "| unpaired:", bad, op)
for c, v, t in V:
    if (c, v) in {x for q in cross for x in ([q[1], q[2]] + [(q[1][0], n) for n in range(q[1][1], q[2][1] + 1)])}: print("%d:%d" % (c, v), t)
rows = [json.loads(l) for l in open("Luke/close/rows_final.v5.jsonl", encoding="utf-8") if l.strip()]; pt = lambda s: tuple(map(int, s.split(".")[1:]))  # noqa: E731
for r in rows:
    a, b = (r["span"].split("-") * 2)[:2]; a, b = pt(a), pt(b); hit = [q for q in cross if a <= q[1] <= b or a <= q[2] <= b]
    if not hit: continue
    print("\n==", r["decision_id"], r["span"])
    def walk(o, p=""):
        if isinstance(o, str):
            for s in re.split(r"(?<=[.;])\s+", o):
                if re.search(r"\bsign|bracket|mark(s|ed)?\b|SBLGNT", s): print("  [%s] %s" % (p, s))
        elif isinstance(o, dict): [walk(x, p + "/" + k if p else k) for k, x in o.items()]
        elif isinstance(o, list): [walk(x, p) for x in o]
    walk({k: x for k, x in r.items() if k != "span"})
