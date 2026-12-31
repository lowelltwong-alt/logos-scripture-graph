"""Pattern U test (the coordinating session's ruling, 2026-12-22): every sentence of the disputes record that says what a reader's own
division or reading held ('own division', 'own reading', 'had read', ...) with a span, tested against that reader's my_reading_first in
its review record (decision_trail/readers/RF/review_fable.json, RS/review_sonnet.json). A claim that a reader ran A-B as one unit is true
when one unit of my_reading_first covers A..B (its division does not cut inside), else false.
usage: pattern_u.py DISPUTES.json RF.json RS.json OUT.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
dp, rf, rs, op = sys.argv[1:5]
D = json.load(open(dp, encoding="utf-8"))
REV = {}
for who, p in (("F", rf), ("S", rs)):
    for r in json.load(open(p, encoding="utf-8"))["rows"]: REV[(who, r["decision_id"])] = r
TRIG = re.compile(r"own division|own divisions|own reading|own blind read|dividing on their own|having read|had read|had kept|had run|own step-2|own text-only", re.I)
SPAN = re.compile(r"(\d+):(\d+)(?:\s*(?:-|to)\s*(?:(\d+):)?(\d+))?")
UNIT = re.compile(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)")


def units(s): return [((int(a), int(b)), (int(c), int(d))) for a, b, c, d in UNIT.findall(s or "")]


def spans(t):
    out = []
    for m in SPAN.finditer(t):
        c1, v1, c2, v2 = m.groups()
        if v2 is None: continue                        # a single verse or a seam X/Y is not a run
        if t[m.end():m.end() + 1] == "/" or t[max(0, m.start() - 1):m.start()] == "/": continue
        out.append(((int(c1), int(v1)), (int(c2) if c2 else int(c1), int(v2))))
    return out


res = []
for e in D["entries"]:
    k = e["decision_id"]
    for f in ("still_open", "would_change_it", "story"):
        t = e.get(f)
        if not isinstance(t, str): continue
        for s in re.split(r"(?<=[.;])\s+", t):
            if not TRIG.search(s): continue
            low = s.lower()
            who = ["F", "S"] if re.search(r"\bboth\b|\beach\b|\btheir own\b", low) else (["F"] if "fable" in low and "sonnet" not in low else ["S"] if "sonnet" in low and "fable" not in low else ["?"])
            sp = spans(s)
            tests = []
            for w in (["F", "S"] if who == ["?"] else who):
                r = REV.get((w, k))
                U = units(r["my_reading_first"]) if r else []
                tests.append({"reader": w, "my_reading_first": r["my_reading_first"] if r else None, "closeness": r.get("closeness") if r else None,
                              "covered": {"%d:%d-%d:%d" % (a[0], a[1], b[0], b[1]): any(u <= a and v >= b for u, v in U) for a, b in sp}})
            res.append({"entry": k, "field": f, "who": who, "sentence": s, "spans": ["%d:%d-%d:%d" % (a[0], a[1], b[0], b[1]) for a, b in sp], "tests": tests})
false = [x for x in res if any(not ok for t in x["tests"] for ok in t["covered"].values())]
nospan = [x for x in res if not x["spans"]]
open(op, "w", encoding="utf-8", newline="\n").write(json.dumps({"sentences": len(res), "with_a_false_claim": len(false), "no_span": len(nospan), "rows": res}, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"sentences": len(res), "with_a_false_claim": len(false), "no_span": len(nospan), "ambiguous_who": sum(1 for x in res if x["who"] == ["?"])}))
for x in res:
    flag = "FALSE" if x in false else ("NOSPAN" if not x["spans"] else "ok")
    if flag != "ok": print(flag, x["entry"][-3:], x["field"], "".join(x["who"]), x["spans"], [(t["reader"], t["my_reading_first"], t["closeness"]) for t in x["tests"]])
