"""R209 (coordinating session, 2026-12-22), the rest of K3's pattern, after fix_two_row.py:
  edge: an item whose words name no row and no seam, whose verse is the first or last verse of a row, is listed under the row across that edge too
        (except the items given with --leave, each with its reason, written to LEFT.json);
  multi: an item whose words name three or more rows (with the rows it is listed under) is listed under every row it names.
'Listed' is the union of decision_ids over every routed line with that id. Writes a NEW routed file (routed_items.two_row_b.v1.jsonl, which sorts after
routed_items.two_row.v1.jsonl) whose lines copy id, kind, verse and words from the item's first line, with decision_ids = the rows it lacked, and a copy of
the disputes record with the items appended in merge_finish's form. Create-only, LF; refuses unless the edge set is --edge-count and the multi set --multi-count.
usage (from SP): fix_edge_rows.py ROWS.jsonl DISPUTES_IN.json ROUTED_OUT.jsonl DISPUTES_OUT.json LEFT.json --edge-count N --multi-count M --leave ID=REASON ..."""
import glob, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rp, dp, rop, dop, lp = sys.argv[1:6]; NEW = "routed_items.two_row_b.v1.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ec, mc = int(sys.argv[sys.argv.index("--edge-count") + 1]), int(sys.argv[sys.argv.index("--multi-count") + 1])
leave = dict(sys.argv[i + 1].split("=", 1) for i, x in enumerate(sys.argv) if x == "--leave")
assert Path(rop).name == NEW and not any(Path(p).exists() for p in (rop, dop, lp)), "outputs must be new, the routed one named " + NEW
rows = [json.loads(l) for l in Path(rp).read_text(encoding="utf-8").splitlines() if l.strip()]
def v(s): _, c, n = s.split("."); return (int(c), int(n))
span = {r["decision_id"]: tuple(v(x) for x in r["span"].split("-")) for r in rows}; order = sorted(span, key=lambda k: span[k][0])
seam = {(span[a][1], span[b][0]): (a, b) for a, b in zip(order, order[1:])}; prev = dict(zip(order[1:], order)); nxt = dict(zip(order, order[1:]))
first = {span[k][0]: k for k in order}; last = {span[k][1]: k for k in order}; num = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
db = Path(dp).read_bytes(); D = json.loads(db); E = {e["decision_id"]: e for e in D["entries"]}
files = sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x); assert not any(Path(f).name == NEW for f in files)
items, listed = {}, {}
for f in files:
    b = Path(f).read_bytes(); h = sha(b)
    for ln in b.decode("utf-8").splitlines():
        if ln.strip():
            it = json.loads(ln); listed.setdefault(it["id"], set()).update(it.get("decision_ids", [])); items.setdefault(it["id"], (it, f, h))
edge, multi = {}, {}
for i, (it, f, h) in items.items():
    w = it.get("what", ""); named = set(re.findall(r"M8-Acts-\d{3}", w)); seams = False
    for m in re.finditer(r"\brows? (\d{3})(?:(?:, | and | or )(\d{3}))*", w): named |= {"M8-Acts-" + x for x in re.findall(r"\d{3}", m.group(0))}
    for m in re.finditer(r"(\d+:\d+)\s*/\s*(\d+:\d+)", w):
        seams = True; k = (num(m.group(1)), num(m.group(2)))
        if k in seam: named |= set(seam[k])
    if len(named | listed[i]) >= 3 and named - listed[i]: multi[i] = sorted(named - listed[i]); continue
    vs = str(it.get("verse", ""))
    if named or seams or not re.fullmatch(r"\d+:\d+", vs): continue
    vv, across = num(vs), set()
    if vv in first and first[vv] in prev: across.add(prev[first[vv]])
    if vv in last and last[vv] in nxt: across.add(nxt[last[vv]])
    if across - listed[i]: edge[i] = sorted(across - listed[i])
assert set(leave) <= set(edge), ("a --leave id is not in the edge set", sorted(set(leave) - set(edge)))
for i in leave: edge.pop(i)
assert (len(edge), len(multi)) == (ec, mc), ("counts", len(edge), len(multi))
lines, adds, no_entry = [], [], []
RULE = {"edge": "R209: an item whose verse is the first or last verse of a row is listed under the row across that edge too",
        "multi": "R209: an item whose words name three or more rows is listed under every row it names"}
for kind, sel in (("edge", edge), ("multi", multi)):
    for i in sorted(sel):
        it, f, h = items[i]; got = [k for k in sel[i] if k in E]; no_entry += [{"item": i, "row": k} for k in sel[i] if k not in E]
        if not got: continue
        lines.append({"id": i, "book": "Acts", "kind": it["kind"], "decision_ids": got, "verse": it.get("verse"), "what": it["what"],
                      "also_about": {"file": "sp_durable/" + f.replace("\\", "/"), "sha256": h, "listed_there": sorted(listed[i])}, "rule": RULE[kind],
                      "routed_by": "R209 (the coordinating session, 2026-12-22), applied by Acts/fix_pass/tools/fix_edge_rows.py"})
        adds += [(k, i, it["what"]) for k in got]
lines.sort(key=lambda o: o["id"]); rb = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in lines).encode("utf-8"); rh = sha(rb); rel = "sp_durable/Acts/fable_end_review/" + NEW
for k, i, w in sorted(adds, key=lambda t: t[1]):
    assert not any(x.get("item") == i for x in E[k].get("end_review_items", [])), (k, i)
    E[k].setdefault("end_review_items", []).append({"item": i, "words": w, "file": rel, "sha256": rh})
out = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert (json.dumps(json.loads(db), ensure_ascii=False, indent=1) + "\n").encode("utf-8") == db and b"\r" not in out and b"\r" not in rb
left = {"schema": "acts_edge_items_left.v1", "ruling": "R209 (the coordinating session, 2026-12-22): leave I053 and RS-25 with the reason",
        "left": [{"item": i, "verse": items[i][0].get("verse"), "listed": sorted(listed[i]), "reason": r} for i, r in sorted(leave.items())]}
Path(rop).write_bytes(rb); Path(dop).write_bytes(out); Path(lp).write_bytes((json.dumps(left, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"edge": len(edge), "multi": len(multi), "lines": len(lines), "adds": len(adds), "rows": sorted({k for k, _, _ in adds}), "no_entry": no_entry,
                  "routed_sha256": rh, "disputes_in": sha(db), "disputes_out": sha(out)}, ensure_ascii=False))
