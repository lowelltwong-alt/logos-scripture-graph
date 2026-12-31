#!/usr/bin/env python3
"""Romans: the trail of every seam, from the writer's row to the boss's ruling. Index only: it extracts and points, it judges nothing.

One entry for each seam that stands in the reviewed rows and for each writer's seam that does not stand any more. An entry
gives the writer's rows on both sides, every lens finding on the row that opens or closes at the seam, the disposition each
finding got with its reason, the fix-up orders that name the row, the second-round dispositions, and the whole-book
questions asked of it by name. LEVEL is mechanical:
  SEAM_CHANGED       the writer's seam is gone, or a seam stands that the writer did not have
  SPAN_QUESTIONED    a lens finding has the field span, or the whole-book questions ask the seam by name
  REASON_QUESTIONED  a lens finding on a seam field (rationale, rival, confidence, unit_type) of a row at the seam
  NOT_QUESTIONED     none of these
A finding on a row counts at both of the row's seams (AT says which side); a finding names a row, not a seam, so the reader of the scholar
record settles which side it speaks to.
For a seam the writer did not have, and for a seam the whole-book questions ask by name, the findings on the row that holds it inside count too. usage: gen_boundary_trail_index.py [--check]   (run from SP, writes Rom/review/boundary_trail_index.v1.json)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
SP = Path(__file__).resolve().parents[2]; RV = SP / "Rom/review"; OUT = RV / "boundary_trail_index.v1.json"; src = {}
def load(rel, lines=False):
    b = (SP / rel).read_bytes(); src[rel] = hashlib.sha256(b).hexdigest(); t = b.decode("utf-8")
    return [json.loads(x) for x in t.splitlines() if x] if lines else json.loads(t)
SEAM_FIELDS = ("span", "boundary_rationale", "strongest_rejected_alternative", "confidence", "unit_type")
key = lambda v: tuple(int(x) for x in v.split(".")[-2:]); ends = lambda r: [s for s in (r["span"].split("-") if isinstance(r["span"], str) else [r["span"]["start"], r["span"]["end"]])]
def ends_of(r):
    a = ends(r); a = a if len(a) == 2 else a * 2; return key(a[0]), key(a[1])
comp = load("Rom/review/reviewed_book_composition.v1.json"); wri, fin = [], []
for P in ["W%d" % i for i in range(1, 10)]:
    wri += load("Rom/writer/%s_rows.jsonl" % P, True); fin += load(comp["parts"][P]["path"], True)
find, disp, orders, disp2 = collections.defaultdict(list), {}, collections.defaultdict(list), collections.defaultdict(list)
for i in range(1, 10):
    P = "W%d" % i
    for L in ("L1", "L2"):
        rel = "Rom/review/landed/lens_%s_%s.json" % (L, P)
        for f in load(rel)["findings"]: find[f["row_id"]].append(dict(f, lens=L, file=rel))
    for tag in ("PB", "PB2"):
        rel = "Rom/review/landed/ruling_%s_%s.json" % (tag, P)
        if not (SP / rel).is_file(): continue
        j = load(rel)
        for r in j["rulings"]:
            e = {"ruling_file": rel, "disposition": r.get("disposition"), "ref": r.get("ref"), "reason": r.get("reason")}
            if tag == "PB": disp[r["finding_id"]] = e
            else: disp2[r.get("finding_id") or r.get("id")].append(e)
        for o in j["fixup_orders"]:
            for rid in re.findall(r"W\d-\d{3}", json.dumps([o.get("row_id"), o.get("rows")])): orders[rid].append({"ruling_file": rel, "order": o["id"], "fields": o.get("fields"), "text": o.get("order")})
bb = load("Rom/review/landed/ruling_BB_BOOK.json"); asked = {}
for s in bb["seams_re_ruled"]: asked[tuple(tuple(int(x) for x in v.split(":")) for v in s["seam"].split("/"))] = {"ruling_file": "Rom/review/landed/ruling_BB_BOOK.json", "question": s["question_id"], "ruling": s["ruling"]}
def seams(rows): return {(ends_of(a)[1], ends_of(b)[0]): (a, b) for a, b in zip(rows, rows[1:])}
sw, sf = seams(wri), seams(fin); out = []; used = set()
wid = {r["decision_id"]: ends_of(r) for r in wri}
for k in sorted(set(sw) | set(sf) | set(asked)):
    here = []
    for rid, (a, b) in wid.items():
        if b == k[0] or a == k[1] or (a <= k[0] and k[1] <= b and (k in asked or k not in sw)):
            for f in find[rid]:
                at = "before" if b == k[0] else "after" if a == k[1] else "inside"
                here.append({"finding": f["id"], "lens": f["lens"], "lens_file": f["file"], "row": rid, "row_is": at, "field": f["field"], "kind": f["kind"], "first_ruling": disp.get(f["id"]), "second_ruling": disp2.get(f["id"], [])}); used.add(f["id"])
    ids = [r["decision_id"] for r in sw[k]] if k in sw else [rid for rid, (a, b) in wid.items() if a <= k[0] and k[1] <= b]
    lv = "SEAM_CHANGED" if (k in sw) != (k in sf) else "SPAN_QUESTIONED" if k in asked or any(f["field"] == "span" for f in here) else "REASON_QUESTIONED" if any(f["field"] in SEAM_FIELDS for f in here) else "NOT_QUESTIONED"
    c = sf.get(k); out.append({"seam": "%d:%d/%d:%d" % (k[0] + k[1]), "level": lv, "stands_in_reviewed_rows": k in sf, "stood_in_writer_rows": k in sw, "writer_rows": ids, "reviewed_rows": [r["decision_id"] for r in c] if c else [],
        "confidence_of_the_row_after": c[1]["confidence"] if c else None, "findings": here, "fixup_orders": [o for rid in ids for o in orders.get(rid, [])], "whole_book_question": asked.get(k)})
allf = {f["id"] for v in find.values() for f in v}
doc = {"schema": "rom_boundary_trail_index.v1", "book": "Rom", "tier": "EXTRACTED: ids, fields, dispositions and reasons are copied from the named files; LEVEL is computed by the rule in the generator's docstring", "counts": {"seams_standing": len(sf), "entries": len(out), "levels": dict(sorted(collections.Counter(e["level"] for e in out).items())),
       "lens_findings": len(allf), "findings_at_a_seam": len(used), "findings_at_no_seam": sorted(allf - used), "findings_without_a_first_ruling": sorted(allf - set(disp))}, "sources": src, "seams": out}
b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if "--check" in sys.argv: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif __name__ == "__main__":
    t = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    with open(t, "xb") as o: o.write(b)
    print(json.dumps(doc["counts"])[:1500], hashlib.sha256(b).hexdigest()[:12], len(b)); print([(e["seam"], e["level"]) for e in out if e["level"] in ("SEAM_CHANGED", "SPAN_QUESTIONED")])
