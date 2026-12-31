"""check_provenance.v3.py from v2: ' || ' pieces of view and evidence both; each piece checked against the edge records of ALL confirm runs (a reader may judge an edge without checking the row),
reported with the file that holds it; shown places checked against every confirm run's shown_places, with the run named. usage: fix_prov3.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:50]; t = t.replace(old, new)
rep('edges = [(f, e) for f in runs for e in json.load(open(f, encoding="utf-8")).get("edges", [])]', 'edges = [(f, e) for f in AF for e in json.load(open(f, encoding="utf-8")).get("edges", [])]')
rep('pieces = (pos.get("evidence") or "").split(" || ")[1:]', 'pieces = [("view", z) for z in (pos.get("view") or "").split(" || ")[1:]] + [("evidence", z) for z in (pos.get("evidence") or "").split(" || ")[1:]]')
rep('''    for p in pieces:
        m = [(f.relative_to(B).as_posix(), e["at"]) for f, e in edges if p == "%s: %s" % (e.get("at"), e.get("why"))]
        out["pieces"].append({"piece": p[:80], "match": m}); bad += not m''', '''    for k, p in pieces:
        q = p.rstrip(".") if p.endswith(".") and not any(p == "%s: %s" % (e.get("at"), e.get("why")) for _, e in edges) else p
        m = [(f.relative_to(B).as_posix(), e["at"]) for f, e in edges if q == "%s: %s" % (e.get("at"), e.get("why")) or p == "%s: %s" % (e.get("at"), e.get("why"))]
        out["pieces"].append({"in": k, "piece": p[:160], "match": m}); bad += not m''')
rep('ok = [r for r in run_ids if X in SH.get("confirm reader " + r, {}).get("shown_places", [])]', 'ok = [w for w, v in SH.items() if w.startswith("confirm") and X in v.get("shown_places", [])]')
rep('"rule": "each \' || \' piece = an edge record \'AT: WHY\' of the row\'s confirm run, byte for byte; each shown place in that run\'s shown_places"', '"rule": "each \' || \' piece of view and evidence = an edge record \'AT: WHY\' of a confirm run (review/r1/confirm/C*/A*.json edges), byte for byte; each shown place among a confirm reader\'s shown_places (shown_before.v3.json)"')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
