"""fxdiff.py PART OUT: the fix-up rows against the landed rows, matched by span; every changed field must be ordered."""
import json, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); part, out = sys.argv[1], Path(sys.argv[2])
A = [json.loads(l) for l in (SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (part, part))).read_text(encoding="utf-8").splitlines()]
B = [json.loads(l) for l in (out / ("fixup_%s_rows.jsonl" % part)).read_text(encoding="utf-8").splitlines()]
C = json.loads((out / ("fixup_%s_changes.json" % part)).read_text(encoding="utf-8")); R = json.loads((SP / ("Rev/review/landed/ruling_PB_%s.json" % part)).read_text(encoding="utf-8"))
lines = {json.loads(l)["span"]: l for l in (SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (part, part))).read_text(encoding="utf-8").splitlines()}
ordered = {(o["row_id"], f) for o in R["fixup_orders"] for f in (o.get("fields") or [o.get("field")])}; IDF = {"decision_id", "writer_decision_id", "chunk_index_in_book"}
bs = {r["span"]: r for r in B}; gone = [a for a in A if a["span"] not in bs]; new = [b for b in B if b["span"] not in lines]
print("landed", len(A), "new", len(B), "| spans gone", [(a["decision_id"], a["span"]) for a in gone], "| spans new", [(b["decision_id"], b["span"]) for b in new])
ch, bad, idmoved = [], [], 0
for a in A:
    b = bs.get(a["span"])
    if not b: continue
    if list(a) != list(b): bad.append("field order " + a["decision_id"])
    for f in a:
        if a[f] != b.get(f):
            if f in IDF: idmoved += 1
            else:
                ch.append((a["decision_id"], f))
                if (a["decision_id"], f) not in ordered: bad.append("UNORDERED %s.%s" % (a["decision_id"], f))
print("changed fields", len(ch), "| identity fields moved", idmoved, "| problems", bad)
rec = {(c["row_id"], c["field"]) for c in C["changes"]}; print("recorded pairs", len(rec), "| changed but not recorded", sorted(set(ch) - rec)[:6], "| orders recorded", len({c["order"] for c in C["changes"]}), "of", len(R["fixup_orders"]), "| blocked", len(C["blocked"]))
