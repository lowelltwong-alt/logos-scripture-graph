"""The packet for one fresh reader after a late fix: one row whole, every sentence numbered, the two neighbouring rows, and the text in RP, SBLGNT and WEB. It does not say what was corrected.
v3: the WEB file is read by its [v] marks, as the record packets read it; v2 read it as one verse on a line and printed no WEB text at all (the fault of the packets for M8-Luke-018 and M8-Luke-072). It now refuses to print a verse that any text lacks, except 23:17, which SBLGNT does not print.
usage, from SP: mk_last_packet.v3.py ROWS OUT_DIR DECISION_ID SITTING FIRST LAST     (FIRST and LAST: the verses printed, such as 11.33 12.1)"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); rows, O, ID, SIT, FIRST, LAST = Path(sys.argv[1]), Path(sys.argv[2]), *sys.argv[3:7]; O.mkdir(exist_ok=True); R = [json.loads(x) for x in rows.read_text(encoding="utf-8").split("\n") if x.strip()]
def web():
    W, ch, vs = {}, None, None   # the WEB file is laid out in paragraphs: "[v] N words", and lines that go on
    for l in Path("Luke/Luke_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        m, n = re.match(r"===== LUKE (\d+) =====", l), re.match(r"\[v\] (\d+) ?(.*)", l)
        if m: ch, vs = int(m[1]), None
        elif n: vs = int(n[1]); W["Luke.%d.%d" % (ch, vs)] = n[2].strip()
        elif vs and l.strip() and l.strip() != "\u00b6": k = "Luke.%d.%d" % (ch, vs); W[k] = (W[k] + " " + re.sub(r"^\s*\|\S+\s*", "", l).strip()).strip()
    return W
rd = lambda f: {l.split("\t")[0]: l.split("\t")[1].strip() for l in Path(f).read_text(encoding="utf-8").split("\n") if "\t" in l}; T = [("RP", rd("Luke/Luke_rp.txt")), ("SBL", rd("Luke/Luke_sbl.txt")), ("WEB", web())]; PM = json.loads(Path("Luke/pmarks_Luke.json").read_text(encoding="utf-8"))  # noqa: E731
key = lambda v: tuple(map(int, v.replace("Luke.", "").split("."))); ALL = sorted(T[0][1], key=key); cv = lambda v: v.replace("Luke.", "").replace(".", ":")  # noqa: E731
rng = lambda a, z: [v for v in ALL if key(a) <= key(v) <= key(z)]; sp = lambda r: rng(*r["span"].split("-")) if "-" in r["span"] else [r["span"]]  # noqa: E731
V = rng(FIRST, LAST); gap = [(k, cv(v)) for k, t in T for v in V if not t.get(v) and (k, v) != ("SBL", "Luke.23.17")]; assert not gap, "REFUSED: no text for %s" % gap; r = next(x for x in R if x["decision_id"] == ID); mine = sp(r); a, z = ALL.index(mine[0]), ALL.index(mine[-1]); N = [x for x in R if x is not r and (ALL[a - 1] in sp(x) or ALL[z + 1] in sp(x))]; assert len(N) == 2 and set(mine) <= set(V) and all(set(sp(x)) & set(V) for x in N)
LONG = (("boundary_rationale", "R"), ("strongest_rejected_alternative", "A"), ("device_notes", "D")); LIST = (("observed_substrate_signals", "O"), ("boundary_evidence_refs", "E")); q, ids = [], []; name = "Luke %s to %s" % (cv(mine[0]), cv(mine[-1]))
q += ["# Row %s, %s, its two neighbours, and the text" % (ID, name), "", "RP = Robinson-Pierpont, the first Greek witness. SBL = SBLGNT, the second. WEB = World English Bible. The word in capitals after a sentence says how its writer knew it.", "", "## The row, sentence by sentence", ""]
for f, L in LONG:
    q += ["### " + f, ""]
    P = re.split(r"(?<=\))\. ?(?=[A-Z0-9])", r[f])
    for n, s in enumerate(P, 1): q.append("%s%d: %s" % (L, n, s if n == len(P) else s + ".")); ids.append("%s%d" % (L, n))   # the last one as it stands: only the split took a full stop away
    q.append("")
assert re.sub(r"\s", "", "".join(re.sub(r"^[RAD]\d+: ", "", x) for x in q if re.match(r"[RAD]\d+: ", x))) == re.sub(r"\s", "", "".join(r[f] for f, _ in LONG))
for f, L in LIST:
    q += ["### " + f, ""]
    for n, s in enumerate(r[f], 1): q.append("%s%d: %s" % (L, n, s)); ids.append("%s%d" % (L, n))
    q.append("")
done = [f for f, _ in LONG + LIST]; q += ["### the other fields", ""] + ["- %s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for k, v in r.items() if k not in done]
q += ["", "## The two neighbouring rows, for comparison", ""]
for x in N:
    q += ["### %s, %s" % (x["decision_id"], x["span"].replace("Luke.", "").replace(".", ":")), ""]
    for f in done + ["confidence", "literature_type_guess", "parent_collection", "unit_type"]: q += ["- %s: %s" % (f, x[f] if isinstance(x[f], str) else json.dumps(x[f], ensure_ascii=False))]
    q.append("")
q += ["## The text", "", "Paragraph marks in this stretch. RP begins a paragraph at: %s. WEB begins one at: %s." % tuple(", ".join(cv(v) for v in V if v in PM[k]) for k in ("rp_paragraph_starts", "web_paragraph_starts")), ""]
for v in V: q += ["### " + cv(v)] + ["%s: %s" % (k, t.get(v, "(SBLGNT prints no such verse)")) for k, t in T] + [""]
b = "\n".join(q).encode("utf-8"); fn = "L%02d.md" % int(SIT[1:]); (O / fn).open("xb").write(b)
(O / ("todo_%s.json" % SIT)).open("xb").write((json.dumps({"schema": "m8_luke_last_todo.v2", "sitting": SIT, "decision_id": ID, "rows_sha256": hashlib.sha256(rows.read_bytes()).hexdigest(), "files": {fn: hashlib.sha256(b).hexdigest()}, "parts": [{"part": int(SIT[1:]), "file": fn, "rows": [ID]}], "statements": ids, "verses_of_the_row": [cv(v) for v in mine], "edges": ["begins_at_" + cv(mine[0]), "ends_at_" + cv(mine[-1])], "neighbours": [x["decision_id"] for x in N], "text": "%s-%s" % (cv(V[0]), cv(V[-1]))}, indent=1) + "\n").encode("utf-8"))
print(len(b), "bytes;", len(ids), "statements;", len(V), "verses; neighbours", [x["decision_id"] for x in N], "; longest line", max(map(len, q)))
