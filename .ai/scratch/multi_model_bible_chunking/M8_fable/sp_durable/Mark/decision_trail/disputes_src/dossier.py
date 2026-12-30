import json, re, sys, glob
from pathlib import Path
O = Path(sys.argv[1]); J = lambda p: json.load(open(p, encoding="utf-8")); L = lambda p: [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]
z = lambda s: re.sub(r"\s+", " ", re.sub(r"\s*\((?:(?:INFERRED|EXTRACTED|MEASURED|REPORTED|ASSUMED|UNAVAILABLE)[^)]*|(?:rp|sbl|web):[^)]*)\)", "", s)).strip()  # noqa: E731
R = L("Mark/review/r1/fix_out_v2/rows_fixed.jsonl"); Q = {r["decision_id"]: r for r in L("Mark/review/r1/reviewed_rows.jsonl")}; c = lambda q: tuple(map(int, q.split(".")[1:])); a = lambda r: c(r["span"].split("-")[0]); b = lambda r: c(r["span"].split("-")[-1]); t = lambda v: "%d:%d" % v  # noqa: E731
why = {}
for l in open(O / "trail.txt", encoding="utf-8"):
    m = re.match(r"UNMET T3: (W\d+-\d+): no entry \((.*)\)\s*$", l)
    if m: why[m.group(1)] = m.group(2).replace("claude-fable-5-2", "F").replace("claude-sonnet-5-5", "S").replace("first saw no break at one of its edges", "no first mark at an edge").replace("could go either way on a break here", "either way")
SE = {r: ({s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % r) for s in J(f)["seams"]}, {s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % r) for s in J(f)["unsure"]}) for r in "FS"}
N = {r: {x["decision_id"]: x for f in glob.glob("Mark/review/r1/reader_%s/R*.json" % r) for x in J(f)["rows"]} for r in "FS"}; IT = J("Mark/review/r1/FIX_LIST.v2.json")["items"]; mk = lambda r, s: "cut" if s in SE[r][0] else "unsure" if s in SE[r][1] else "none"  # noqa: E731
json.dump({"why": why, "marks": {s: {r: mk(r, s) for r in "FS"} for i in range(len(R) - 1) for s in [t(b(R[i])) + "/" + t(a(R[i + 1]))]}}, open(O / "facts.json", "w", encoding="utf-8"), indent=0); out = []
for i, r in enumerate(R):
    k = r["decision_id"]
    if k not in why: continue
    e = [t(b(R[i - 1])) + "/" + t(a(r)) if i else None, t(b(r)) + "/" + t(a(R[i + 1])) if i + 1 < len(R) else None]; inn = sorted({s for q in "FS" for w in (0, 1) for s in SE[q][w] if a(r) < tuple(map(int, s.split("/")[1].split(":"))) <= b(r)})
    o = ["## %s %s-%s %s | %s" % (k, t(a(r)), t(b(r)), r["confidence"], why[k]), "EDGES " + "; ".join("%s F=%s S=%s" % (s, mk("F", s), mk("S", s)) for s in e if s) + (" | marks inside: " + ", ".join("%s F=%s S=%s" % (s, mk("F", s), mk("S", s)) for s in inn) if inn else ""), "WHY " + z(r["boundary_rationale"]), "RIVAL " + z(r["strongest_rejected_alternative"])]
    for q in "FS":
        x = N[q].get(k)
        if x: o.append("%s %s: %s" % (q, x["verdict"], x["note"] or "-") + ("" if x["verdict"] == "keep" else " " + json.dumps({p: v for p, v in x.items() if p not in ("decision_id", "verdict", "note", "checked")}, ensure_ascii=False)))
    for x in IT:
        if k in x["rows"] and x["wrong"] and x["fields" if "fields" in x else "kind"] != ["strong_or_hebrew_tags_used"]: o.append("ITEM %d (%s, from %s) %s" % (x["n"], x["kind"], x.get("source"), x["wrong"][:170]))
        elif k in x["rows"]: o.append("ITEM %d word list only" % x["n"])
    out.append("\n".join(o))
P = 20
for j in range(0, len(out), P): (O / ("d%d.md" % (j // P + 1))).write_text("\n\n".join(out[j:j + P]) + "\n", encoding="utf-8", newline="\n")
print(len(out), [f.stat().st_size for f in sorted(O.glob("d*.md"))])
