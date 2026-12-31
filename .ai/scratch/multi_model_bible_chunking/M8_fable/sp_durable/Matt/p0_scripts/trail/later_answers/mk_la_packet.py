"""The paper of the one reader R279 point 1 asks for: the end-review questions that the fix round overtook, old and new record side by side, with the division then and now, the correction and the English text.
usage from SP/Matt: mk_la_packet.py SORT.json CANDIDATE.jsonl OUTDIR   (writes sitting_1_part_1.md and sitting_1_part_2.md)"""
import json, sys, hashlib
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, "tools"); import matt_lib
rd = lambda f: [json.loads(x) for x in open(f, encoding="utf-8") if x.strip()]
LIVE = {x["id"]: x for x in rd("fable_end_review/routed_items.addendum_3.jsonl")}; CAND = {x["id"]: x for x in rd(sys.argv[2])}
OLD, NOW = rd("review/r1/reviewed_rows.jsonl"), rd("review/r1/rows_fixed.b9.jsonl"); T = matt_lib.load_witnesses(); WEB, RP = T["web"], T["rp"]
FIX = {x["n"]: x for x in json.load(open("review/r1/FIX_LIST.b1-b9.json", encoding="utf-8"))["items"]}
SORT = [x for x in json.load(open(sys.argv[1], encoding="utf-8"))["items"] if x["sort"] == "overtaken"]
span = lambda r: [tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-")]
pt = lambda s: tuple(map(int, s.split(":")))
def nm(r): (a, b), (c, d) = span(r); return "%d:%d" % (a, b) if (a, b) == (c, d) else "%d:%d-%d" % (a, b, d) if a == c else "%d:%d-%d:%d" % (a, b, c, d)
no = lambda r: r["decision_id"].split("-")[-1]
hold = lambda rows, v: next(r for r in rows if span(r)[0] <= v <= span(r)[1])
changed = [i for i in LIVE if LIVE[i] != CAND[i]]; assert sorted(changed) == sorted(x["id"] for x in SORT), "the changed lines are not the listed ones"
def head(n): return ["# Matthew: end-review questions and the later answers written for them, part %d of 2" % n, "", "WEB is the World English Bible and RP the Robinson-Pierpont Byzantine text, both taken by script.", ""]
parts = {1: head(1), 2: head(2)}
for k, s in enumerate(SORT, 1):
    out = parts[1 if k <= 6 else 2]
    o, c = LIVE[s["id"]], CAND[s["id"]]; vs = [pt(v) for b in s["breaks_removed"] + s["breaks_made"] for v in b.split("/")] + ([pt(o["verse"].split("-")[0])] if o["verse"] and ":" in o["verse"] else [])
    lo = min(min(span(hold(R, v))[0] for v in vs) for R in (OLD, NOW)); hi = max(max(span(hold(R, v))[1] for v in vs) for R in (OLD, NOW))
    inside = lambda R: "; ".join("passage %s = %s" % (no(r), nm(r)) for r in sorted(R, key=lambda r: span(r)) if span(r)[1] >= lo and span(r)[0] <= hi)
    out += ["### L%03d | %s | asked at %s" % (k, s["id"], o["verse"]), "", "QUESTION (a blind reader's own words, written about the division as it stood then; row numbers are those of that time):", "- " + o["order"], "",
            "DIVISION THEN: " + inside(OLD), "DIVISION NOW: " + inside(NOW), ""]
    for f in s["fix_steps"]:
        x = FIX[f["n"]]; out += ["CORRECTION (%s): %s Decided: %s" % (f["from"], x["wrong"], x["should_stand"]), "- the reason given: " + x["evidence"], "- the strongest case against it: " + str(x.get("strongest_case_against") or "none is recorded in this item"), ""]
    d = {a for a in c if c.get(a) != o.get(a)} | {a for a in o if a not in c}; assert d == {"status", "later_answer"}, d
    out += ["OLD RECORD: status \"%s\"; no later answer." % o["status"], "NEW RECORD: status \"%s\"; later_answer:" % c["status"], "- " + c["later_answer"], "(Every other field of the record is the same in both, compared by script.)", "", "WEB %d:%d to %d:%d:" % (*lo, *hi)]
    out += ["- %d:%d %s" % (*v, " ".join(str(WEB[v]).split())) for v in sorted(WEB) if lo <= v <= hi] + [""]
    bv = sorted({pt(v) for b in s["breaks_removed"] + s["breaks_made"] for v in b.split("/")}); out += ["RP at the places where the division changed:"] + ["- %d:%d %s" % (*v, " ".join(str(RP[v]).split())) for v in bv] + [""]
D = Path(sys.argv[3]); D.mkdir(parents=True, exist_ok=True)
for n, o in parts.items(): (D / ("sitting_1_part_%d.md" % n)).write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n"); print("part", n, sum(x.startswith("### ") for x in o), "items", sum(len(x) for x in o), "chars", len(o), "lines")
