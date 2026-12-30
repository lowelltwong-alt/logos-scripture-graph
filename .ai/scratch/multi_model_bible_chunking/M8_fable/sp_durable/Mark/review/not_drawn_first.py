"""Boundaries of the book that neither reader marked before opening the rows. Usage: not_drawn_first.py SP_BOOK_DIR ROWS OUT.json [--merge "11:7/11:8"] [--add "13:2/13:3"]
First marks: review/r1/reader_F and reader_S, Snn.json (seams = would cut, unsure = could go either way). A packet's own ends are listed apart, since a reader sees them given."""
import glob, json, re, sys
B, ROWS, OUT = sys.argv[1:4]; opt = lambda k: [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == k]
rows = [json.loads(l) for l in open(ROWS, encoding="utf-8") if l.strip()]
sp = lambda s: tuple(tuple(int(n) for n in p.split(".")[1:]) for p in s.split("-")) if "-" in s else (tuple(int(n) for n in s.split(".")[1:]),) * 2
v = lambda t: "%d:%d" % t
E = {}
for a, b in zip(rows, rows[1:]): E["%s/%s" % (v(sp(a["span"])[1]), v(sp(b["span"])[0]))] = (a["decision_id"], b["decision_id"], b["confidence"])
for x in opt("--merge"): E.pop(x)
for x in opt("--add"): E[x] = (None, None, "from the ruling")
M = {}; ends = set()
for r in "FS":
    M[r] = {"seams": {}, "unsure": {}}
    for f in sorted(glob.glob("%s/review/r1/reader_%s/S*.json" % (B, r))):
        d = json.load(open(f, encoding="utf-8"))
        for k in ("seams", "unsure"):
            for s in d.get(k, []): M[r][k][s] = d["packet"]
P = {}
for f in sorted(glob.glob("%s/review/r1/reader_F/R*.json" % B)):
    d = json.load(open(f, encoding="utf-8")); ids = {x["decision_id"] for x in d["rows"]}; last = [r for r in rows if r["decision_id"] in ids][-1]; nx = rows.index(last) + 1
    if nx < len(rows): ends.add("%s/%s" % (v(sp(last["span"])[1]), v(sp(rows[nx]["span"])[0])))
st = lambda r, e: "cut" if e in M[r]["seams"] else "unsure" if e in M[r]["unsure"] else "no mark"
key = lambda e: tuple(int(n) for n in re.findall(r"\d+", e))
T = [{"boundary": e, "after_row": E[e][0], "before_row": E[e][1], "confidence_of_later_row": E[e][2], "packet_end": e in ends, "fable_first": st("F", e), "sonnet_first": st("S", e)} for e in sorted(E, key=key)]
none = [t for t in T if "cut" not in (t["fable_first"], t["sonnet_first"])]
out = {"book": "Mark", "limit": "First marks were made without our rows. From packet 2 on (2:1 onward) they were made after reading the book plan's sections 3 and 5 to 7, which name some candidate places; packet 1 (chapter 1) was marked before that. See decision_trail/seen_before_dividing/.", "boundaries": len(T), "both_cut": sum(t["fable_first"] == t["sonnet_first"] == "cut" for t in T), "one_cut": sum((t["fable_first"] == "cut") != (t["sonnet_first"] == "cut") for t in T), "neither_cut": none,
       "reader_cuts_not_in_the_rows": {r: [e for e in sorted(M[r]["seams"], key=key) if e not in E] for r in "FS"}}
json.dump(out, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(json.dumps({k: (v if k != "neither_cut" else len(v)) for k, v in out.items() if k != "limit"}, ensure_ascii=False)); [print(t) for t in none]
