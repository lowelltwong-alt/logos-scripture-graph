"""One packet for the confirm reader of a lean book, from a fix pass that check_fix_pass.py passed.
CONFIRM_text.md  the verses of every changed row and its neighbours in RP, SBLGNT and the WEB, 2 verses before and 3 after.
CONFIRM_rows.md  the numbered changes asked for (not who asked); each changed row with the old and new text of each changed
                 field and then the whole final row; the neighbours whole; a table of rows that only changed position.
todo.json        the ids and item numbers the reader must answer, for assemble_confirm.py.
Create-only; LF only. Greek books only: it reads the witnesses through <book>_lib.load_witnesses().
usage: mk_confirm_packet.py SP BOOK --before F --after F --list F --log F --report F --out DIR [--part-kb 45]
With --part-kb the packet comes in numbered parts, P01_text.md and P01_rows.md and so on, each holding whole rows, the verses of those rows
and the changes asked for in them; the reader answers part i in Aii.json before it opens the next."""
import argparse, hashlib, importlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_fix_pass as cfp  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("sp"); ap.add_argument("book")
for k in ("before", "after", "list", "log", "report", "out"): ap.add_argument("--" + k, required=True)
ap.add_argument("--part-kb", type=int, default=0); ap.add_argument("--first-part", type=int, default=1, help="the number of the first part, for a packet that follows an earlier one"); ap.add_argument("--rows-note", help="JSON {row id: text}: the text stands at the head of the rows file that holds the row, and in no other"); ap.add_argument("--groups", default="", help="the parts by hand: row ids with a comma between them and a slash between the parts, in book order; for a packet whose rows stand close together, so that the rows of one part do not show the edges of the next"); ap.add_argument("--small-letters", action="store_true", help="the capitals of a Greek edition can follow its own paragraphs, and the WEB repeats its opening quotation mark at each new paragraph of a running speech: both Greek texts in small letters, and the repeated marks left out"); ap.add_argument("--hold", default="", help="row ids kept for a later sitting, with a comma between them; their items are held too"); a = ap.parse_args(); bk = Path(a.sp) / a.book; sys.path.insert(0, str(bk / "tools")); lib = importlib.import_module(a.book.lower() + "_lib")
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); rep, lst, log = j(a.report), j(a.list), j(a.log)
if rep.get("status") != "PASS": sys.exit("REFUSED: the fix pass check is not PASS")
for k, p in (("before", a.before), ("after", a.after), ("list", a.list), ("log", a.log)):
    if rep[k + "_sha256"] != cfp.sha(p): sys.exit("REFUSED: %s is not the file the check passed" % k)
B, after = {r["decision_id"]: r for r in cfp.rows(a.before)}, cfp.rows(a.after); A = {r["decision_id"]: r for r in after}
cv = lambda r: tuple(int(x) for x in r.replace(":", ".").split(".")[-2:]); sp2 = lambda r: [cv(x) for x in (r["span"].split("-") * 2)[:2]]  # noqa: E731
short = lambda r: "%d:%d-%d:%d" % (*sp2(r)[0], *sp2(r)[1])  # noqa: E731
W = lib.load_witnesses(); web = sorted(W["web"]); ix = {v: i for i, v in enumerate(web)}; full = [k for k in A if k in rep["content_changed"] or k in rep["neighbours"] or k in rep["open_rows"]]
H = {x for x in a.hold.split(",") if x}; stand = lambda i: {k for k in i["rows"] + [q["decision_id"] for q in i.get("new_rows") or []] if k in A}; heldi = [i["n"] for i in lst["items"] if H and stand(i) <= H]
if H - set(A): sys.exit("REFUSED: --hold names rows that do not exist: %s" % sorted(H - set(A)))
if any(not stand(i) for i in lst["items"]): sys.exit("REFUSED: none of an item's rows stands")
if any(stand(i) & H for i in lst["items"] if i["n"] not in heldi): sys.exit("REFUSED: an item names a held row and another")
lst["items"] = [i for i in lst["items"] if i["n"] not in heldi]; full = [k for k in full if k not in H]
txt = lambda v: "\n".join("- %s" % x for x in v) if isinstance(v, list) else str(v)  # noqa: E731
order = [r["decision_id"] for r in after if r["decision_id"] in full]; declined = []; ans = {x["n"]: x for x in log["items"]}; oldi = {k: r[cfp.IDX] for k, r in B.items()}
ren = [k for k in rep["closer_needs"] if k not in full and k not in H]


def wide(v, lo, n): return lo + hashlib.sha256(("%d:%d" % v).encode()).digest()[0] % n  # how much text stands around rows differs from place to place, so that a passage's ends say nothing


EDGE = {ix[sp2(r)[0]] for r in list(A.values()) + list(B.values())}  # where a row begins now or began before; a passage may not begin or end there
small = lambda s, k: "".join(c.lower() if c.isupper() or c.istitle() else c for c in s) if a.small_letters and k != "web" else s  # letter by letter, so that nothing else can change
once, op = {}, False  # the WEB without an opening quotation mark while the speech is already open
for v in web:
    o = []
    for c in " ".join(W["web"][v].split()):
        if not (c == "“" and op): o.append(c)
        op = True if c == "“" else False if c == "”" else op
    once[v] = "".join(o)


def text(ids, head):
    show, core = set(), set()
    for k in ids:
        s, e = (ix[x] for x in sp2(A[k])); core |= set(range(s, e + 1)); lo, hi = max(0, s - wide(web[s], 2, 4)), min(len(web), e + 1 + wide(web[e], 3, 4))
        while 0 < lo and lo in EDGE: lo -= 1
        while hi < len(web) and hi in EDGE: hi += 1
        show |= set(range(lo, hi))
    t = ["# Confirm packet%s, text: %s" % (head, a.book), "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. A line of dashes parts two passages. A passage may begin or end in the middle of a unit.%s" % (" Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units." if a.small_letters else ""), ""]; last = None
    for i in sorted(show):
        if last is not None and i != last + 1: t += ["---", ""]
        last = i; t.append("## %d:%d" % web[i])
        for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")): t.append("%s: %s" % (n, small(once.get(web[i]) if k == "web" and a.small_letters else " ".join(W[k][web[i]].split()), k) if web[i] in W[k] else "(this edition does not print the verse)"))
        t.append("")
    S = sorted(show); P = []
    for i in S:
        if P and i == P[-1][-1] + 1: P[-1].append(i)
        else: P.append([i])
    v = lambda i: "%d:%d" % web[i]  # noqa: E731
    zone = sorted({x for k in ids for x in range(ix[sp2(A[k])[0]], ix[sp2(A[k])[1]] + 2) if x < len(web)} & {i for q in P for i in q[1:]}); st = {ix[sp2(r)[0]] for r in after}
    PASS[len(PASS) + a.first_part] = {"passages": [{"from": v(q[0]), "to": v(q[-1]), "verses": [v(i) for i in q]} for q in P], "edge_zone": [v(i) for i in zone], "row_starts": [v(i) for i in zone if i in st],
                           "touch": {v(i): [k for k in ids if ix[sp2(A[k])[0]] - 1 <= i - 1 <= ix[sp2(A[k])[1]]] for i in zone}}
    return "\n".join(t) + "\n"


def item(it):
    x = ans.get(it["n"]) or {"status": "not for the writer: ruled that no change is made", "note": "Ruled by %s. %s" % (it.get("ruled_by"), it.get("reason"))}
    if x["status"] != "done": declined.append({"n": it["n"], "rows": it["rows"], "why": x["note"]})
    o = ["### Item %s (%s), rows %s" % (it["n"], it["kind"], ", ".join(it["rows"])), "- What was wrong: %s" % it["wrong"], "- Evidence given: %s" % it["evidence"], "- What should stand: %s" % it["should_stand"]]
    if it.get("new_rows"): o.append("- Rows that replace them: %s" % "; ".join("%s %s" % (q["decision_id"], q["span"]) for q in it["new_rows"]))
    return o + ["- The answer: %s%s" % (x["status"], ". " + x["note"] if x.get("note") else ""), "- Fields changed: %s" % ("; ".join("%s: %s" % (k, ", ".join(v)) for k, v in (x.get("rows") or {}).items()) or "none"), ""]


def row(k):
    r = A[k]; ch = rep["content_changed"].get(k); o = ["### %s  %s %s  %s" % (k, a.book, short(r), "CHANGED" if ch else "not changed; a change was asked for" if k in rep["open_rows"] else "neighbour, not changed")]
    if ch and k not in B: o.append("(a new row; there is no older version under this id)")
    for f in (ch or []) if k in B else []: o += ["", "**%s, BEFORE** (what it says now is in the whole row below)" % f, txt(B[k].get(f))]
    return o + ["", "**The whole row as it stands now**"] + ["- %s: %s" % (f, json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v) for f, v in r.items() if f not in ("decision_id", "book", "model_id", cfp.IDX)] + [""]


PASS = {}; NOTE = j(a.rows_note) if a.rows_note else {}
table = [] if not ren else ["## Part 3. Rows with no change in content", "", "The checking script compared every field: these differ from the reviewed rows in their position number only, or stand next to such a row.", "", "| row | span | position before | position now |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % (k, short(A[k]), oldi.get(k), A[k][cfp.IDX]) for k in ren] + [""]
owner = {}
for it in lst["items"]:
    ids = [k for k in order if k in it["rows"] or k in [q["decision_id"] for q in it.get("new_rows") or []]]; owner.setdefault(ids[0] if ids else order[0], []).append(it)
G = [[]]; size = 0; body = {k: "\n".join(row(k)) for k in order}
for k in order:
    n = len(body[k].encode("utf-8")) + sum(len("\n".join((i["wrong"], i["evidence"], i["should_stand"])).encode("utf-8")) for i in owner.get(k, []))
    if a.part_kb and G[-1] and size + n > a.part_kb * 1000: G.append([]); size = 0
    G[-1].append(k); size += n
if a.groups:
    G = [x.split(",") for x in a.groups.split("/")]
    if [k for g in G for k in g] != order: sys.exit("REFUSED: --groups does not name the rows of the packet once and in book order: %s" % order)
    if any(len({n for n, g in enumerate(G) for k in g if k in stand(i)}) > 1 for i in lst["items"]): sys.exit("REFUSED: --groups parts the rows of one asked change")
out = Path(a.out); out.mkdir(parents=True, exist_ok=True); files, parts = {}, []


def put(n, s):
    b = s.encode("utf-8"); assert b"\r" not in b
    with open(out / n, "xb") as fh: fh.write(b)
    return hashlib.sha256(b).hexdigest()


for i, g in enumerate(G, a.first_part):
    I = [it for k in g for it in owner.get(k, [])]; head = " %d of %d" % (i, len(G) + a.first_part - 1) if a.part_kb else ""; nm = ("P%02d_text.md" % i, "P%02d_rows.md" % i) if a.part_kb else ("CONFIRM_text.md", "CONFIRM_rows.md")
    o = ["# Confirm packet%s, rows: %s" % (head, a.book), ""] + [x for k in g if k in NOTE for x in ("**About row %s.** %s" % (k, NOTE[k]), "")] + ["## Part 1. The changes that were asked for%s" % (" in these rows" if a.part_kb else ""), ""] + [x for it in I for x in item(it)] + ["## Part 2. The changed rows, with their neighbours, in book order", ""] + [body[k] for k in g] + (table if i == len(G) + a.first_part - 1 else [])
    files[nm[0]] = put(nm[0], text(g, head)); files[nm[1]] = put(nm[1], "\n".join(o) + "\n"); parts.append({"part": i, "files": list(nm), "rows": g, "items": [it["n"] for it in I], **PASS[i]})
man = {"book": a.book, "rows_sha256": rep["after_sha256"], "fix_list_sha256": rep["list_sha256"], "judge_rows": order, "renumbered_rows": ren, "items": [i["n"] for i in lst["items"]], "held_back": {"rows": sorted(H), "items": heldi}, "not_made": sorted(declined, key=lambda x: x["n"]), "files": files}
if a.part_kb: man["parts"] = parts; man["text_first"] = True
put("todo.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({"judge": len(order), "renumbered": len(ren), "items": len(man["items"]), "parts": len(G), "bytes": sum(f.stat().st_size for f in out.iterdir()), "largest": max(f.stat().st_size for f in out.iterdir())}))
