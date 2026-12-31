"""R212 point 1 (coordinating session, 2026-12-23): list the three items about 9:31 under M8-Acts-048 too, where both blind readers' lost break is in dispute.
Port of fix_edge_r212.py; only the wording of the rule differs. The pairs are given, not found: --pair ITEM=ROW.
Writes a NEW routed file whose lines copy id, kind, verse and words from the item's first line, with decision_ids = the added row, and a copy of the disputes
record with the item appended to that row's end_review_items in merge_finish's form. Refuses an unknown item, a row without an entry, a row the item is already
listed under, a row that does not touch the item's verse at its edge, or a count other than --count. Create-only, LF.
usage (from SP): fix_edge_r212_p1.py ROWS.jsonl DISPUTES_IN.json ROUTED_OUT.jsonl DISPUTES_OUT.json --count N --pair ITEM=ROW ..."""
import glob, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rp, dp, rop, dop = sys.argv[1:5]; cnt = int(sys.argv[sys.argv.index("--count") + 1]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
pairs = [tuple(sys.argv[i + 1].split("=")) for i, x in enumerate(sys.argv) if x == "--pair"]; NEW = Path(rop).name
assert len(pairs) == cnt == len(set(pairs)), ("count", len(pairs)); assert re.fullmatch(r"routed_items\.two_row_[c-z]\.v1\.jsonl", NEW), NEW
assert not Path(rop).exists() and not Path(dop).exists(), "outputs must be new"
rows = [json.loads(l) for l in Path(rp).read_text(encoding="utf-8").splitlines() if l.strip()]
v = lambda s: tuple(int(x) for x in s.split(".")[1:])  # noqa: E731
span = {r["decision_id"]: (v(r["span"].split("-")[0]), v(r["span"].split("-")[-1])) for r in rows}; order = [r["decision_id"] for r in rows]
db = Path(dp).read_bytes(); D = json.loads(db); E = {e["decision_id"]: e for e in D["entries"]}
files = sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x); assert all(Path(f).name < NEW for f in files if "two_row" in f), files
items, listed = {}, {}
for f in files:
    b = Path(f).read_bytes(); h = sha(b)
    for ln in b.decode("utf-8").splitlines():
        if ln.strip():
            it = json.loads(ln); listed.setdefault(it["id"], set()).update(it.get("decision_ids", [])); items.setdefault(it["id"], (it, f, h))
lines = []
for i, k in pairs:
    if i not in items: raise SystemExit("REFUSED: no item %s" % i)
    if k not in E: raise SystemExit("REFUSED: %s has no entry" % k)
    if k in listed[i]: raise SystemExit("REFUSED: %s already lists %s" % (i, k))
    it, f, h = items[i]; near = any(abs(order.index(k) - order.index(x)) == 1 for x in listed[i] if x in order)
    if not near: raise SystemExit("REFUSED: %s is not next to a row %s is listed under" % (k, i))
    lines.append({"id": i, "book": "Acts", "kind": it["kind"], "decision_ids": [k], "verse": it.get("verse"), "what": it["what"],
                  "also_about": {"file": "sp_durable/" + f.replace("\\", "/"), "sha256": h, "listed_there": sorted(listed[i])},
                  "rule": "R212 point 1: M8-Acts-048 joins the hard list and the item is listed under it too; the break in dispute (9:30/9:31) lies inside M8-Acts-047",
                  "routed_by": "R212 (the coordinating session, 2026-12-23), applied by Acts/fix_pass/tools/fix_edge_r212_p1.py"})
lines.sort(key=lambda o: o["id"]); rb = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in lines).encode("utf-8"); rh = sha(rb)
for o in lines:
    e = E[o["decision_ids"][0]]; assert not any(x.get("item") == o["id"] for x in e.get("end_review_items", [])), o["id"]
    e.setdefault("end_review_items", []).append({"item": o["id"], "words": o["what"], "file": "sp_durable/Acts/fable_end_review/" + NEW, "sha256": rh})
out = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
O = {e["decision_id"]: e for e in json.loads(db)["entries"]}; ch = []
for e in json.loads(out)["entries"]:
    o = O[e["decision_id"]]
    if e != o:
        ch.append(e["decision_id"]); n = len(o.get("end_review_items", [])); assert {k: x for k, x in e.items() if k != "end_review_items"} == {k: x for k, x in o.items() if k != "end_review_items"} and e["end_review_items"][:n] == o.get("end_review_items", [])
assert (json.dumps(json.loads(db), ensure_ascii=False, indent=1) + "\n").encode("utf-8") == db and b"\r" not in out + rb
Path(rop).write_bytes(rb); Path(dop).write_bytes(out)
print(json.dumps({"pairs": len(lines), "entries_changed": ch, "routed_sha256": rh[:12], "disputes_in": sha(db)[:12], "disputes_out": sha(out)[:12]}))
