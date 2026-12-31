"""mk_wbq.py ROWS_JSONL OUTDIR: reading files for the whole-book ruling on open questions (WBQ). Per question: Qn_1_rows (the question and the accepted rows whole) and Qn_2_statements (what every reviewer and judge wrote about the place, word for word). Lines under 1,200 characters, files under 38,000."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); from mentions import mentions
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True); SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); strat = (SP / "Rev/book_strategy_Rev.md").read_text(encoding="utf-8").split("\n")
def key(s): return tuple(map(int, s.split(":")))
def cover(*vs):
    out = []
    for r in rows:
        a, b = [tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-")]
        if any(a <= key(v) <= b for v in vs): out.append(r)
    return out
SKIP = {"book", "model_id", "non_authorizing", "review_status", "writer_attempt_id", "language", "writer_decision_id", "chunk_index_in_book"}
def wrap(l): return [l[i:i + 1150] for i in range(0, len(l), 1150)] or [""]
def show(r):
    out = ["", "### Row %s, %s" % (r["decision_id"], r["span"]), ""]
    for k, v in r.items():
        if k in SKIP: continue
        if isinstance(v, list): out += ["- **%s**:" % k] + [y for x in v for y in wrap("  - " + str(x))]
        else: out += wrap("- **%s**: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
    return out
def sl(*ns): return ["", "### Strategy lines, copied (book_strategy_Rev.md)", ""] + [y for n in ns for y in wrap("- line %d: %s" % (n, strat[n - 1]))]
idx = []
def write(name, lines):
    buf, n, size = [], 1, 0
    def flush():
        nonlocal buf, n, size
        p = O / ("%s_%d.md" % (name, n)); p.write_text("\n".join(buf) + "\n", encoding="utf-8", newline="\n"); idx.append((p.name, sum(map(len, buf)) + len(buf))); buf = []; n += 1; size = 0
    for l in lines:
        if size + len(l) > 36500: flush()
        buf.append(l); size += len(l) + 1
    flush()
def special(x):
    if x == "@LATE":
        return ["%s, %s, field %s. OLD: %s NEW: %s (from %s) Reason: %s" % (c["row_id"], next(r["span"] for r in rows if r["decision_id"] == c["row_id"]), c["field"], c["old"], c["new"], c["source"].split("/")[-1], re.sub(r"\s+", " ", str(c.get("reason", "")))) for c in json.loads((H.parent / "close/book_corrections.json").read_text(encoding="utf-8"))["corrections"]]
    if x == "@L3":
        out = []
        for h in "AB":
            d = json.loads((SP / ("Rev/review/landed/lens_L3_%s.json" % h)).read_text(encoding="utf-8"))
            out += ["FINDING " + re.sub(r"\s+", " ", json.dumps(f, ensure_ascii=False)) for f in d["findings"]] + ["LIMIT OR DISCLOSURE POINT " + re.sub(r"\s+", " ", json.dumps(u, ensure_ascii=False)) for u in d["unresolved_uncertainty"]]
        return out
    return [x]
Q = json.loads(Path(sys.argv[3] if len(sys.argv) > 3 else H / "questions.json").read_text(encoding="utf-8"))
for q in Q:
    head = ["# Question %s: %s" % (q["id"], q["title"]), ""] + [y for x in q["ask"] for y in wrap(x)]
    body = head + (sl(*q["strategy"]) if q.get("strategy") else []) + ["", "## The accepted rows"] * bool(q.get("verses")) + [y for r in cover(*q.get("verses", [])) for y in show(r)]
    write("%s_1_rows" % q["id"], body)
    st = []
    for rx, parts in q.get("mentions", []):
        for f, p, s in mentions(rx, parts): st += wrap("- [%s %s] %s" % (f, p, re.sub(r"\s+", " ", s)))
    for x in q.get("texts", []):
        for t in special(x): st += wrap("- " + t)
    if st: write("%s_2_statements" % q["id"], ["# Question %s, second file: what reviewers and judges wrote, word for word" % q["id"], "", "Open this only after your own view is saved. A statement may speak of an earlier version of a row.", ""] + st)
print(len(idx), "files,", sum(s for _, s in idx), "characters"); [print(" ", a, b) for a, b in idx]
