"""Measure where the scholar-record generator places each revision-log change, against an independent placement by the
change's own span (W5 'span'; W3 span 'after' or the fix-up rows' span for the row). Reads only; writes one JSON to argv[1]."""
import sys, json, collections
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev/scholar_record")); sys.dont_write_bytecode = True
import gen_scholar_record as g
doc, ctx = g.build(str(SP / "Rev/scholar_record/book_params.v1.json"), str(SP / "Rev")); inp = ctx["inp"]
fin = inp.final; inv = {}
for rid, sp in fin.map.items(): inv.setdefault(str(sp), []).append(rid)
out, gen_count, ind_count = [], collections.Counter(), collections.Counter()
for rel, d in inp.of_kind("change_log"):
    ns = inp.ns_of(rel, d)
    rowspan = {}
    for ch in d.get("changes", []) or []:
        s = ch.get("span") or (ch.get("after") if ch.get("field") == "span" else None)
        if s: rowspan[(rel, ch.get("row_id"))] = s
    for ch in d.get("changes", []) or []:
        rid = ch.get("row_id"); ns_span = ns.map.get(rid)
        gen = sorted(g.place_id(inp, ns, rid))
        own = ch.get("span") or (ch.get("after") if ch.get("field") == "span" else None) or rowspan.get((rel, rid))
        try:
            ind = sorted(g.place(inp, own)) if own else None
        except BaseException as e:
            ind = "ERR %s" % e
        for r in gen: gen_count[r] += 1
        out.append({"log": rel, "ns": getattr(ns, "name", str(ns))[:90], "row_id": rid, "field": ch.get("field"), "order": ch.get("order"),
                    "ns_span": str(ns_span), "own_span": own, "placed_by_generator": gen, "placed_by_own_span": ind})
res = {"changes": len(out), "placed_total": sum(gen_count.values()), "unplaced": [o for o in out if not o["placed_by_generator"]],
       "generator_per_entry": dict(gen_count), "rows": out, "has_parse_span": hasattr(g, "parse_span")}
Path(sys.argv[1]).write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8", newline="\n")
print("changes", len(out), "| placed total", res["placed_total"], "| unplaced", len(res["unplaced"]), "| parse_span", res["has_parse_span"])
print("ns used:", sorted({o["ns"] for o in out}))
for o in out[:3]: print(" ", {k: o[k] for k in ("row_id", "field", "ns_span", "own_span", "placed_by_generator")})
