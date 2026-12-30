"""The packet for the one Fable ruling on the boundaries Mark's two blind readers disagree about ("Fable decides if they disagree
on a boundary", owner_words_2026-12-14.md). RULING_text.md: the verses only, for the judge's own first division. RULING_case.md: the
rows as they stand, both positions word for word with no reader or model named, the first divisions both readers made before they saw
the rows, the editions' paragraph marks, and the book's present division. todo.json binds the answers to the rows. Judges nothing.
usage: mk_ruling_packet.py ROWS READER_F_DIR READER_S_DIR OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent if (HERE.parent / "tools").is_dir() else Path("Mark").resolve(); sys.path.insert(0, str(BK / "tools"))
import mark_lib  # noqa: E402
rows_p, F, S, out = map(Path, sys.argv[1:5]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
R = [json.loads(x) for x in rows_p.read_text(encoding="utf-8").split("\n") if x]; I = {r["decision_id"]: r for r in R}
rev = [{x["decision_id"]: x for x in json.loads((d / "review.json").read_text(encoding="utf-8"))["rows"]} for d in (F, S)]
seams = [{s for p in sorted(d.glob("S[0-9][0-9].json")) for s in json.loads(p.read_text(encoding="utf-8"))["seams"]} for d in (F, S)]
cv = lambda r: tuple(int(x) for x in r.split(".")[-2:]); ends = lambda r: [cv(x) for x in (r["span"].split("-") * 2)[:2]]  # noqa: E731
short = lambda r: "%d:%d-%d:%d" % (*ends(r)[0], *ends(r)[1])  # noqa: E731
Q = [{"q": 1, "rows": ["W8-001", "W8-002"], "window": [(11, 1), (11, 11)], "show": [(10, 46), (11, 19)]},
     {"q": 2, "rows": ["W9-007"], "window": [(13, 1), (13, 4)], "show": [(12, 38), (13, 13)], "parallels": ["W4-013", "W4-014", "W6-003", "W6-004", "W7-001", "W7-002"]}]
# the readers must really differ, and nowhere else on a boundary
sp = lambda x: tuple(x.get("proposed") or ()) if x["verdict"] == "change" and x.get("kind") == "boundary" else ()  # noqa: E731
diff = sorted(d for d in I if sp(rev[0][d]) != sp(rev[1][d]))
if diff != sorted(d for q in Q for d in q["rows"]): sys.exit("REFUSED: the boundary disagreements are %s" % diff)
W, pm = mark_lib.load_witnesses(), mark_lib.load_pmarks(); web = sorted(W["web"]); ref = lambda v: "Mark.%d.%d" % v  # noqa: E731
t = ["# Ruling packet, text", "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Two stretches of Mark. No division is shown.", ""]
for q in Q:
    t += ["# Stretch %d: %d:%d-%d:%d" % (q["q"], *q["show"][0], *q["show"][1]), ""]
    for v in web:
        if q["show"][0] <= v <= q["show"][1]:
            t.append("## %d:%d" % v); t += ["%s: %s" % (n, " ".join(W[k][v].split()) if v in W[k] else "(this edition does not print the verse)") for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB"))] + [""]
o = ["# Ruling packet, the case", "", "Open this only after your own first division is written.", ""]
def show(r):
    L = ["### %s  Mark %s" % (r["decision_id"], short(r)), ""]
    for k in ("parent_collection", "unit_type", "confidence", "literature_type_guess"): L.append("- %s: %s" % (k, r.get(k)))
    for k, v in r.items():
        if k in ("decision_id", "span", "parent_collection", "unit_type", "confidence", "literature_type_guess", "chunk_index_in_book", "strong_or_hebrew_tags_used") or v in (None, "", [], {}): continue
        if isinstance(v, (list, dict)): L += ["", "**%s**" % k] + ["- %s" % (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) for x in (v if isinstance(v, list) else ["%s: %s" % kv for kv in v.items()])]
        elif isinstance(v, str) and len(v) > 40: L += ["", "**%s**" % k, v]
    return L + [""]
for q in Q:
    a, b = q["window"]; o += ["# Question %d: how is %d:%d-%d:%d divided?" % (q["q"], *a, *b), "", "## The rows as they stand", ""]
    for d in q["rows"]: o += show(I[d])
    keep, chg = (0, 1) if all(rev[0][d]["verdict"] == "keep" for d in q["rows"]) else (1, 0)
    if any(rev[chg][d].get("kind") != "boundary" for d in q["rows"]): sys.exit("REFUSED: not one keep side and one change side")
    o += ["## Position A: keep the rows as they stand", "", "The rows' own reasons above are its main case. The reader who kept them wrote:", ""]
    o += ["- On %s: %s" % (d, rev[keep][d].get("note") or "(no note)") for d in q["rows"]] + ["", "## Position B: divide as %s" % " and ".join(rev[chg][q["rows"][0]]["proposed"]), ""]
    o += ["- On %s: %s" % (d, rev[chg][d]["note"]) for d in q["rows"]] + ["", "## What each reader had marked before seeing any row", "", "The readers are not named, and the order here is by letter of their positions.", ""]
    for name, i in (("the reader who holds Position A", keep), ("the reader who holds Position B", chg)):
        s = sorted((x for x in seams[i] if a <= tuple(int(n) for n in x.split("/")[1].split(":")) <= (b[0], b[1] + 1) and ":" in x.split("/")[1]), key=lambda x: tuple(int(n) for n in x.split("/")[0].split(":")))
        o.append("- %s marked a division at: %s" % (name, ", ".join(s) or "none in this window"))
    o += ["", "## Where the editions begin a paragraph, from the verse before the window to the verse after it", ""]
    lo, hi = web[web.index(a) - 1], web[web.index(b) + 1]
    for n, k in (("RP", "rp_paragraph_starts"), ("WEB", "web_paragraph_starts")): o.append("- %s: %s" % (n, ", ".join("%d:%d" % cv(x) for x in pm[k] if lo <= cv(x) <= hi) or "none"))
    o += ["- SBLGNT: its paragraphs are not in the data this book uses.", "", "Edition paragraphs inform a boundary and never decide one alone.", ""]
    if q.get("parallels"):
        o += ["## The places both positions cite: how the book divides them now", ""]
        for d in q["parallels"]: o += ["### %s  Mark %s (%s)" % (d, short(I[d]), I[d]["confidence"]), "", "**boundary_rationale**", I[d]["boundary_rationale"], "", "**strongest_rejected_alternative**", str(I[d]["strongest_rejected_alternative"]), ""]
o += ["# How the whole book is divided now", "", "For consistency only. A row's place in this list is not evidence.", ""] + ["- %s %s, %s, %s" % (r["decision_id"], short(r), r["unit_type"], r["confidence"]) for r in R]
out.mkdir(parents=True, exist_ok=True); files = {}
for n, L in (("RULING_text.md", t), ("RULING_case.md", o)):
    b = ("\n".join(L).rstrip("\n") + "\n").encode("utf-8"); files[n] = sha(b)
    with open(out / n, "xb") as fh: fh.write(b)
low = "\n".join(o).lower(); named = [x for x in ("fable", "sonnet", "opus", "reader_f", "reader_s") if x in low]
if named: sys.exit("REFUSED: the case names %s" % named)
todo = {"schema": "m8_mark_ruling_todo.v1", "book": "Mark", "rows_sha256": sha(rows_p.read_bytes()), "readers": {"position_A": {}, "note": "who held which position is in the reviews, not here"}, "files": files,
        "questions": [{"q": q["q"], "rows": q["rows"], "window": [ref(x) for x in q["window"]], "show": [ref(x) for x in q["show"]]} for q in Q]}; todo.pop("readers")
with open(out / "todo.json", "xb") as fh: fh.write((json.dumps(todo, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"questions": len(Q), "disagreements": diff, "text_bytes": (out / "RULING_text.md").stat().st_size, "case_bytes": (out / "RULING_case.md").stat().st_size, "files": files}))
