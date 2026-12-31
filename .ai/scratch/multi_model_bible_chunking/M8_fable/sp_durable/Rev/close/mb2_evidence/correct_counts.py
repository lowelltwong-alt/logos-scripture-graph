"""Correct per-entry change counts for Revelation's two revision logs, placing each change by its log's own id_map
(a change is keyed by its LANDED id, measured: every W5 change span matches the id_map entry of its landed id, 32 of 40 only that one; it goes to the new row carrying that landed id). Compares with the scholar record's
printed counts. Reads only; writes argv[1]."""
import sys, json, re, collections
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev/scholar_record")); sys.dont_write_bytecode = True
import gen_scholar_record as g
doc, ctx = g.build(str(SP / "Rev/scholar_record/book_params.v1.json"), str(SP / "Rev")); inp = ctx["inp"]
true, how, gen = collections.Counter(), collections.Counter(), collections.Counter()
for rel, d in inp.of_kind("change_log"):
    ns = inp.ns_of(rel, d); im = d["id_map"]
    by_new = {e["new_id"]: e["span"] for e in im}
    by_landed = {}
    for e in im:
        for l in (e.get("landed_ids") or [e.get("landed_id")]): by_landed.setdefault(l, e["span"])
    for ch in d["changes"]:
        rid = ch["row_id"]
        if ch.get("span"): span, h = ch["span"], "own_span (W5: every change names its row's span; a split landed row has two new rows)"
        elif rid in by_landed: span, h = by_landed[rid], "landed_id"
        elif rid in by_new: span, h = by_new[rid], "new_id"
        else: span, h = None, "unmapped"
        how[h] += 1
        for r in (g.place(inp, span) if span else []): true[r] += 1
        for r in g.place_id(inp, ns, rid): gen[r] += 1
label = {r["decision_id"]: r["span"] for r in inp.rows} if inp.rows and "decision_id" in inp.rows[0] else {}
diff = {k: {"printed": gen[k], "true": true[k], "span": label.get(k)} for k in sorted(set(gen) | set(true)) if gen[k] != true[k]}
res = {"changes": sum(how.values()), "placed_how": dict(how), "true_total_placed": sum(true.values()), "printed_total_placed": sum(gen.values()),
       "entries_with_wrong_count": len(diff), "wrong": diff}
Path(sys.argv[1]).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({k: v for k, v in res.items() if k != "wrong"})); print({k: (v["printed"], v["true"], v["span"]) for k, v in diff.items()})
