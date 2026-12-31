"""One packet for the confirm reader of a lean book, from a fix pass that check_fix_pass.py passed.
CONFIRM_text.md  the verses of every changed row and its neighbours in RP, SBLGNT and the WEB, with margins of uneven length (1 to 3 verses before, 2 to 5 after, fixed by a digest), and "Places to judge": every edge
                 of the final rows inside that text, mixed with as many other places (breaks that only a reader drew, places a reader was unsure of, paragraph starts of RP or the WEB). The file never says which
                 is which, nor which verses belong to a row, nor what changed: the reader answers it in Dnn.json before opening the rows (order of the M8 parent, 2026-12-21).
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
ap.add_argument("--part-kb", type=int, default=0); a = ap.parse_args(); bk = Path(a.sp) / a.book; sys.path.insert(0, str(bk / "tools")); lib = importlib.import_module(a.book.lower() + "_lib")
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); rep, lst, log = j(a.report), j(a.list), j(a.log)
if rep.get("status") != "PASS": sys.exit("REFUSED: the fix pass check is not PASS")
for k, p in (("before", a.before), ("after", a.after), ("list", a.list), ("log", a.log)):
    if rep[k + "_sha256"] != cfp.sha(p): sys.exit("REFUSED: %s is not the file the check passed" % k)
B, after = {r["decision_id"]: r for r in cfp.rows(a.before)}, cfp.rows(a.after); A = {r["decision_id"]: r for r in after}
cv = lambda r: tuple(int(x) for x in r.replace(":", ".").split(".")[-2:]); sp2 = lambda r: [cv(x) for x in (r["span"].split("-") * 2)[:2]]  # noqa: E731
short = lambda r: "%d:%d-%d:%d" % (*sp2(r)[0], *sp2(r)[1])  # noqa: E731
W = lib.load_witnesses(); web = sorted(W["web"]); ix = {v: i for i, v in enumerate(web)}; full = [k for k in A if k in rep["content_changed"] or k in rep["neighbours"] or k in rep["open_rows"]]
txt = lambda v: "\n".join("- %s" % x for x in v) if isinstance(v, list) else str(v)  # noqa: E731
order = [r["decision_id"] for r in after if r["decision_id"] in full]; declined = []; ans = {x["n"]: x for x in log["items"]}; oldi = {k: r[cfp.IDX] for k, r in B.items()}
ren = [k for k in rep["closer_needs"] if k not in full]


PM = j(bk / ("pmarks_%s.json" % a.book)); edge = {sp2(r)[0] for r in after} - {web[0]}; dig = lambda *x: int(hashlib.sha256(("%s|" % a.book + "|".join(map(str, x))).encode()).hexdigest(), 16)  # noqa: E731
def drawn():
    """places a blind reader drew or was unsure of, from the readers' own first divisions"""
    o = set()
    for p in sorted((bk / "decision_trail/readers").glob("R[SF]/*/S[0-9][0-9].json")):
        x = j(p); o |= {cv(q.split("/")[-1]) for q in x["seams"]} | {cv((q if isinstance(q, str) else q["seam"]).split("/")[-1]) for q in x.get("unsure", [])}
    return o


other1 = {v for v in drawn() if v in ix} - edge - {web[0]}; other2 = {cv(v) for k in ("rp_paragraph_starts", "web_paragraph_starts") for v in PM[k]} & set(ix) - edge - other1 - {web[0]}


def text(ids, head):
    show = set()
    for k in ids:
        s, e = (ix[x] for x in sp2(A[k])); show |= set(range(max(0, s - 1 - dig("before", k) % 3), min(len(web), e + 3 + dig("after", k) % 4)))
    t = ["# Confirm packet%s, text: %s" % (head, a.book), "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Where the text jumps there is a line of dashes. A stretch begins and ends at an arbitrary verse, which says nothing about any division.", ""]; last = None
    for i in sorted(show):
        if last is not None and i != last + 1: t += ["---", ""]
        last = i; t.append("## %d:%d" % web[i])
        for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")): t.append("%s: %s" % (n, " ".join(W[k][web[i]].split()) if web[i] in W[k] else "(this edition does not print the verse)"))
        t.append("")
    inner = {web[i] for i in show if i - 1 in show}; mine = sorted(inner & edge); pool = sorted(inner & other1, key=lambda v: dig("place", v)) + sorted(inner & other2, key=lambda v: dig("place", v)) + sorted(inner - edge - other1 - other2, key=lambda v: dig("place", v))
    L = sorted(set(mine) | set(pool[:len(mine)])); places = ["%d:%d" % v for v in L]
    t += ["---", "", "## Places to judge", "", "Some of these verses open a passage in the division you will check, and some do not. The list does not say which, nor does it say what was changed.", "", ", ".join(places), ""]
    return "\n".join(t) + "\n", places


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


table = [] if not ren else ["## Part 3. Rows with no change in content", "", "The checking script compared every field: these differ from the reviewed rows in their position number only, or stand next to such a row.", "", "| row | span | position before | position now |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % (k, short(A[k]), oldi.get(k), A[k][cfp.IDX]) for k in ren] + [""]
owner = {}
for it in lst["items"]:
    ids = [k for k in order if k in it["rows"] or k in [q["decision_id"] for q in it.get("new_rows") or []]]; owner.setdefault(ids[0] if ids else order[0], []).append(it)
G = [[]]; size = 0; body = {k: "\n".join(row(k)) for k in order}
for k in order:
    n = len(body[k].encode("utf-8")) + sum(len("\n".join((i["wrong"], i["evidence"], i["should_stand"])).encode("utf-8")) for i in owner.get(k, []))
    if a.part_kb and G[-1] and size + n > a.part_kb * 1000: G.append([]); size = 0
    G[-1].append(k); size += n
out = Path(a.out); out.mkdir(parents=True, exist_ok=True); files, parts = {}, []


def put(n, s):
    b = s.encode("utf-8"); assert b"\r" not in b
    with open(out / n, "xb") as fh: fh.write(b)
    return hashlib.sha256(b).hexdigest()


for i, g in enumerate(G, 1):
    I = [it for k in g for it in owner.get(k, [])]; head = " %d of %d" % (i, len(G)) if a.part_kb else ""; nm = ("P%02d_text.md" % i, "P%02d_rows.md" % i) if a.part_kb else ("CONFIRM_text.md", "CONFIRM_rows.md")
    o = ["# Confirm packet%s, rows: %s" % (head, a.book), "", "## Part 1. The changes that were asked for%s" % (" in these rows" if a.part_kb else ""), ""] + [x for it in I for x in item(it)] + ["## Part 2. The changed rows, with their neighbours, in book order", ""] + [body[k] for k in g] + (table if i == len(G) else [])
    tx, places = text(g, head); files[nm[0]] = put(nm[0], tx); files[nm[1]] = put(nm[1], "\n".join(o) + "\n"); parts.append({"part": i, "files": list(nm), "rows": g, "items": [it["n"] for it in I], "places": places})
man = {"book": a.book, "rows_sha256": rep["after_sha256"], "fix_list_sha256": rep["list_sha256"], "judge_rows": order, "renumbered_rows": ren, "items": [i["n"] for i in lst["items"]], "not_made": sorted(declined, key=lambda x: x["n"]), "files": files}
if a.part_kb: man["parts"] = parts
put("todo.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({"judge": len(order), "renumbered": len(ren), "items": len(man["items"]), "parts": len(G), "bytes": sum(f.stat().st_size for f in out.iterdir()), "largest": max(f.stat().st_size for f in out.iterdir())}))
