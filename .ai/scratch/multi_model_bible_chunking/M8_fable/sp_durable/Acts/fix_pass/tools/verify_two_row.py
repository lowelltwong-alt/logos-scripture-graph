"""Second, differently built check of the two-row fix (R206 item 5). It shares no code with fix_two_row.py.
A. Every entry's end_review_items, recomputed from ALL routed files (the live ones plus the new file) in merge_finish_acts.py's order (sorted file names,
   one element per decision id per line), equals the new disputes record's list; and the old record equals the same recomputation without the new file.
B. Apart from end_review_items the old and new records are equal (whole entries and top-level keys).
C. Each new routed line copies id, kind, verse and words from a line of the file it names, whose digest it carries.
D. Detection by another method: for each item, row numbers named in a window after 'row'/'rows', or as M8-Acts-NNN, plus every boundary string 'a:b/c:d'
   generated from the rows and found in the words; after the fix no item names exactly one row more than it is listed under, across all its lines.
usage (from SP): verify_two_row.py ROWS.jsonl OLD_DISPUTES NEW_DISPUTES NEW_ROUTED.jsonl"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rp, op, np_, nr = sys.argv[1:5]; H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
live = sorted(p for p in Path("Acts/fable_end_review").iterdir() if p.name.startswith("routed_items") and p.name.endswith(".jsonl") and ".pre_" not in p.name)
new = Path(nr); inst = [p for p in live if p.name == new.name]   # after install: the live copy must be byte-identical to NEW, and is checked as NEW
assert all(p.read_bytes() == new.read_bytes() for p in inst), "the installed routed file differs from NEW"; live = [p for p in live if p.name != new.name]
def lines(p): return [json.loads(x) for x in p.read_text(encoding="utf-8").split("\n") if x.strip()]
def recompute(files):
    want = {}
    for p in sorted(files, key=lambda q: q.name):
        rel = "sp_durable/Acts/fable_end_review/" + p.name; h = H(p)
        for it in lines(p):
            for k in it.get("decision_ids", []): want.setdefault(k, []).append({"item": it["id"], "words": it["what"], "file": rel, "sha256": h})
    return want
O, N = json.loads(Path(op).read_text(encoding="utf-8")), json.loads(Path(np_).read_text(encoding="utf-8")); res = {}
wo, wn = recompute(live), recompute(live + [new])
res["A_old"] = sum((e.get("end_review_items") or []) != wo.get(e["decision_id"], []) for e in O["entries"])
res["A_new"] = sum((e.get("end_review_items") or []) != wn.get(e["decision_id"], []) for e in N["entries"])
res["A_ids_without_entry"] = sorted(set(wn) - {e["decision_id"] for e in N["entries"]})
strip = lambda e: {k: v for k, v in e.items() if k != "end_review_items"}  # noqa: E731
res["B_top"] = {k: O[k] == N[k] for k in O if k != "entries"} == {k: True for k in O if k != "entries"} and list(O) == list(N)
res["B_entries"] = len(O["entries"]) == len(N["entries"]) and all(strip(a) == strip(b) for a, b in zip(O["entries"], N["entries"]))
res["B_added"] = sum(len(b.get("end_review_items") or []) - len(a.get("end_review_items") or []) for a, b in zip(O["entries"], N["entries"]))
res["B_prefix_kept"] = all((b.get("end_review_items") or [])[:len(a.get("end_review_items") or [])] == (a.get("end_review_items") or []) for a, b in zip(O["entries"], N["entries"]))
src = {}
for p in live:
    for it in lines(p): src.setdefault(("sp_durable/Acts/fable_end_review/" + p.name, it["id"]), it)
c_bad = [o["id"] for o in lines(new) if not ((o["also_about"]["file"], o["id"]) in src and H(o["also_about"]["file"].replace("sp_durable/", "", 1)) == o["also_about"]["sha256"]
         and all(src[(o["also_about"]["file"], o["id"])].get(k) == o.get(k) for k in ("kind", "verse", "what")))]
res["C_lines"], res["C_bad"] = len(lines(new)), c_bad
rows = [json.loads(x) for x in Path(rp).read_text(encoding="utf-8").split("\n") if x.strip()]
def vv(s): return s.split(".")[1] + ":" + s.split(".")[2]
sp = sorted(((tuple(int(x) for x in vv(r["span"].split("-")[0]).split(":")), r["decision_id"], r["span"]) for r in rows))
bounds = {"%s/%s" % (vv(a[2].split("-")[1]), vv(b[2].split("-")[0])): {a[1], b[1]} for a, b in zip(sp, sp[1:])}
listed, names = {}, {}
for p in live + [new]:
    for it in lines(p):
        listed.setdefault(it["id"], set()).update(it.get("decision_ids", [])); w = it["what"]; got = names.setdefault(it["id"], set())
        got |= {"M8-Acts-" + m for m in re.findall(r"M8-Acts-(\d{3})", w)}
        for m in re.finditer(r"\brows?\b", w): got |= {"M8-Acts-" + n for n in re.findall(r"\b(\d{3})\b", w[m.end():m.end() + 24])}
        for s, pair in bounds.items():
            if re.search(r"(?<![\d:])" + re.escape(s).replace("/", r"\s*/\s*") + r"(?![\d:])", w): got |= pair
gap = {i: sorted(names[i] - listed[i]) for i in names if names[i] - listed[i]}
res["D_two_row_gaps_left"] = sorted(i for i in gap if len(names[i] | listed[i]) == 2)
res["D_wider_left"] = sorted(i for i in gap if len(names[i] | listed[i]) > 2)
# R209 mode (--r209 LEFT.json): no wider item may be left either, and E: every item whose verse (a plain 'C:V') is the first or last verse of a row is listed
# under the row across that edge, except the items LEFT.json names and rows with no entry in the record (reported). Edges by string lookup on the spans.
r209 = "--r209" in sys.argv
if r209:
    left = {o["item"] for o in json.loads(Path(sys.argv[sys.argv.index("--r209") + 1]).read_text(encoding="utf-8"))["left"]}
    ordered = [r for _, _, r in sp]; ent = {e["decision_id"] for e in N["entries"]}; across = {}
    for a, b in zip(ordered, ordered[1:]):
        ra = next(r["decision_id"] for r in rows if r["span"] == a); rb_ = next(r["decision_id"] for r in rows if r["span"] == b)
        across.setdefault(vv(a.split("-")[1]), set()).add(rb_); across.setdefault(vv(b.split("-")[0]), set()).add(ra)
    # R209's scope: items whose words name no seam ('a:b/c:d' anywhere) and no row. An edge item outside that scope (its words name a seam or a row
    # elsewhere) is not failed: it is reported under E_outside_scope for a ruling.
    e_gaps, e_noent, e_out = [], [], []
    for p in live + [new]:
        for it in lines(p):
            want = (across.get(str(it.get("verse")), set()) - listed[it["id"]])
            if not want or it["id"] in left: continue
            tag = "%s>%s" % (it["id"], ",".join(sorted(x[-3:] for x in want)))
            if not want - (want - ent): e_noent.append(tag)
            elif re.search(r"\d+:\d+\s*/\s*\d+:\d+", it["what"]) or names[it["id"]]: e_out.append(tag)
            else: e_gaps.append(tag)
    res["E_edge_gaps"], res["E_gaps_on_rows_without_entry"], res["E_outside_scope"], res["E_left"] = sorted(set(e_gaps)), sorted(set(e_noent)), sorted(set(e_out)), sorted(left)
print(json.dumps(res, ensure_ascii=False))
ok = (not r209 or (not res["D_wider_left"] and not res["E_edge_gaps"])) and res["A_old"] == 0 and res["A_new"] == 0 and not res["A_ids_without_entry"] and res["B_top"] and res["B_entries"] and res["B_prefix_kept"] and not c_bad and not res["D_two_row_gaps_left"]
print("VERDICT", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
