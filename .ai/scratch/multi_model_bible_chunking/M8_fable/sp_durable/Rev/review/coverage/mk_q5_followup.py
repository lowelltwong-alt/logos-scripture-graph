"""mk_q5_followup.py: the follow-up to the judge of Q5 to Q10: the confidence rule tested on every row graded high. Step 1: the Greek at both edges, both editions, no grade shown beyond the fact that these rows are graded high. Step 2: each row's own reasons, the seam table's grade where the edge is a parent seam, line 233, and a table of all 95 rows."""
import json, re
from pathlib import Path
H = Path(__file__).resolve().parent; OUT = H.parent / "lane_WBQ2"; R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); ST = (R / "book_strategy_Rev.md").read_text(encoding="utf-8"); st = ST.split("\n")
wrap = lambda l: [l[i:i + 1150] for i in range(0, len(l), 1150)] or [""]
T = {w: {} for w in ("rp", "sbl")}
for w in T:
    for l in (R / ("Rev_%s.txt" % w)).open(encoding="utf-8"):
        m = re.match(r"Rev\.(\d+)\.(\d+)\t(.*)", l)
        if m: T[w][(int(m[1]), int(m[2]))] = m[3]
V = list(T["rp"]); B = [json.loads(l) for l in (H / "draft_book.jsonl").open(encoding="utf-8")]; k = lambda s: tuple(map(int, s.replace("Rev.", "").split("."))); f = lambda v: "%d:%d" % v
def ends(r): a, b = r["span"].split("-"); return k(a), k(b)
def show(v): return ["%s %s  %s" % (n, f(v), T[w].get(v, "(no such verse)")) for w, n in (("rp", "RP"), ("sbl", "SBLGNT"))]
hi = [r for r in B if r["confidence"] == "high"]; A = json.loads((OUT / "ruling_WBQ2.json").read_text(encoding="utf-8")); C3 = next(c["new"] for c in A["corrections_on_draft"] if c["row_id"] == "W4-011"); rule = next(a for a in A["answers"] if a["question"] == "Q5")["general_rule"]
o = ["# Follow-up on Q5, step 1: the text at the edges", "", "Your ruling on Q5 states a general rule and tests it on four rows, one of them graded high. The draft book has %d rows graded high. This step asks what your rule says of each, from the Greek at its edges." % len(hi), "", "Your rule, as you wrote it:", ""] + wrap(rule) + ["",
     "For each edge below give a strength (strong, medium or weak) with the reason from the words on both sides, and then the highest confidence your rule allows the row. The edges of 7:9-7:12 are among them, so that every row is judged by one measure. The rows' own reasons and the strategy's seam grades are in step 2.", ""]
for r in hi:
    a, b = ends(r); i, j = V.index(a), V.index(b); o += ["## The row %s to %s" % (f(a), f(b)), ""]
    o += ["### Its first edge: " + ("the beginning of the book" if i == 0 else "%s/%s" % (f(V[i - 1]), f(a))), ""] + (show(V[i - 1]) if i else []) + show(a) + ["", "### Its last edge: %s/%s" % (f(b), f(V[j + 1])), ""] + show(b) + show(V[j + 1]) + [""]
(OUT / "followup_1_text.md").write_text("\n".join(x for l in o for x in wrap(l)), encoding="utf-8", newline="\n")
par = {}
for l in st:
    m = re.match(r"\| (P\d+) \| (\d+):(\d+)-", l)
    if m: g = re.search(r"\| \[([ABC])\]", l); par[(int(m[2]), int(m[3]))] = (m[1], g[1] if g else "-", l)
o = ["# Follow-up on Q5, step 2: the rows' reasons and the strategy's grades", "", "Open this only after your answers to step 1 are saved.", "", "## Strategy line 233", ""] + wrap(st[232]) + ["", "## What the strategy's seam table says at the edges that are parent seams", ""]
for r in hi:
    a, b = ends(r); n = V[V.index(b) + 1]
    for v in (a, n):
        if v in par and par[v][2] not in o: o += wrap(par[v][2])
o += ["", "## What each row says of its own confidence and edges", ""]
for r in hi:
    a, b = ends(r); o += ["### %s-%s, %s" % (f(a), f(b), r["unit_type"]), ""] + wrap(r["boundary_rationale"]) + ["", "The rival it sets aside:", ""] + wrap(r["strongest_rejected_alternative"]) + [""]
o += ["## All 95 rows: confidence, and the grade of an edge that is a parent seam", "", "An edge inside a parent has no grade in the strategy and is printed as a dot.", ""]; buf = []
for r in B:
    a, b = ends(r); j = V.index(b) + 1; n = V[j] if j < len(V) else None; buf.append("%s-%s %s (%s, %s)" % (f(a), f(b), r["confidence"], par[a][1] if a in par else ".", (par[n][1] if n in par else ".") if n else "end"))
o += wrap("; ".join(buf)) + ["", "## What to decide", "", "### 1. The confidence rule", "", "Line 233 speaks of parent seams only. Your rule also reaches edges inside a parent, and so it reaches rows of every grade. Say whether the rule stands as you wrote it, or should say less, and why.", "",
      "Compare step 1 with the rows. Where a row's confidence is higher than the rule allows, either the confidence changes (give the exact correction, with the words of the row that state it) or the rule changes. If you keep the wider rule, name from the table and from your packets any row below high that it would also lower, or say that you cannot tell without reading its edges. If you narrow the rule, say what then becomes of your correction at 7:9-7:12. No outcome is preferred, and no boundary is in question.", "", "### 2. The reason given at 8:2-8:5", ""] + wrap("Your correction to the row for 8:2-8:5 now reads: \"" + C3 + "\"") + ["", "The rival it speaks of makes 8:3-8:5 a row and joins 8:2 to 8:1. The text at the places concerned:", ""] + sum([show(v) for v in ((8, 1), (8, 2), (8, 3), (8, 5), (8, 6))], []) + ["",
      "An earlier reviewer remarked that the row itself also ends before 8:6. Under the row, 8:6 stands in another row than 8:2; under the rival it does too, with 8:3-8:5 as a row between them. Your ruling keeps the reason from 8:6 and does not mention the remark.", "",
      "Say whether the reason from 8:6 tells for the row and against the rival. If it does, say how, and word the sentence so that a reader sees it. If it does not, say what the rejection rests on, and give the exact correction. The same sentence in the row for 8:1 ('the angels and trumpets of 8:2 are taken up again at 8:6') may be looked at in the same way.", ""]
(OUT / "followup_2_rows.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
for n in ("followup_1_text.md", "followup_2_rows.md"): t = (OUT / n).read_text(encoding="utf-8"); print(n, len(t), "longest line", max(map(len, t.split("\n"))), "| edges", t.count("### Its"), "| table rows", t.count("|\n") + t.count("|\r"))
bad = [(b.split(" ")[0], b) for b in buf if re.search(r" high \([^)]*C", b)]; print(len(hi), "high rows; high beside a C-graded parent seam:", bad, "| parents", len(par))
