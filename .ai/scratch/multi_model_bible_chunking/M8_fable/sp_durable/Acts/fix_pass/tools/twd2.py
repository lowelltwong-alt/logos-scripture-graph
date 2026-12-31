import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rp = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"; N = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); res = {}
live = sorted(p for p in Path(sys.argv[2]).iterdir() if p.name.startswith("routed_items") and p.name.endswith(".jsonl") and ".pre_" not in p.name)
def lines(p): return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]
want = {}
for p in live:
    for it in lines(p):
        for d in it.get("decision_ids", []): want.setdefault(d, []).append(it["id"])
have = {e["decision_id"]: [x["item"] for x in e.get("end_review_items") or []] for e in N["entries"]}
res["files"] = len(live); res["items"] = sum(map(len, want.values())); res["A_differs"] = sorted(d for d in set(want) | set(have) if want.get(d, []) != have.get(d, []))
rows = [json.loads(x) for x in Path(rp).read_text(encoding="utf-8").split("\n") if x.strip()]
def vv(s): return s.split(".")[1] + ":" + s.split(".")[2]
sp = sorted(((tuple(int(x) for x in vv(r["span"].split("-")[0]).split(":")), r["decision_id"], r["span"]) for r in rows))
bounds = {"%s/%s" % (vv(a[2].split("-")[1]), vv(b[2].split("-")[0])): {a[1], b[1]} for a, b in zip(sp, sp[1:])}
listed, names = {}, {}
for p in live:
    for it in lines(p):
        listed.setdefault(it["id"], set()).update(it.get("decision_ids", [])); w = it.get("what") or it["decision"] + " " + it["order"]; got = names.setdefault(it["id"], set())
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
    for p in live:
        for it in lines(p):
            want = (across.get(str(it.get("verse")), set()) - listed[it["id"]])
            if not want or it["id"] in left: continue
            tag = "%s>%s" % (it["id"], ",".join(sorted(x[-3:] for x in want)))
            if not want - (want - ent): e_noent.append(tag)
            elif re.search(r"\d+:\d+\s*/\s*\d+:\d+", it["what"]) or names[it["id"]]: e_out.append(tag)
            else: e_gaps.append(tag)
    res["E_edge_gaps"], res["E_gaps_on_rows_without_entry"], res["E_outside_scope"], res["E_left"] = sorted(set(e_gaps)), sorted(set(e_noent)), sorted(set(e_out)), sorted(left)
print(json.dumps(res, ensure_ascii=False))
