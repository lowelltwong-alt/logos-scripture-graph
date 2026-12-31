"""Provenance check of confirm-reader entry parts (course C, the orchestrating session's ruling 2026-12-22): for each item, the installed entry's confirm position (same 'who');
(1) every ' || ' piece of its evidence is byte for byte 'AT: WHY' of an edge record in the A-file of the confirm run that checked this row (review/r1/confirm/C*/A*.json, rows[decision]);
(2) every 'been shown the break at X' in its view is among that run's shown_places in decision_trail/readers/shown_before.v3.json. usage: check_provenance.py SP_MATT ITEMS.json DISPUTES OUT.json ID..."""
import json, re, sys
from pathlib import Path
B = Path(sys.argv[1]); I = {x["id"]: x for x in json.load(open(sys.argv[2], encoding="utf-8"))}; E = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[3], encoding="utf-8"))["entries"]}
SH = json.load(open(B / "decision_trail/readers/shown_before.v3.json", encoding="utf-8"))["readers"]; AF = sorted((B / "review/r1/confirm").glob("C*/A*.json")); res, bad = [], 0
for i in sys.argv[5:]:
    x = I[i]; d = x["decision"]; who = json.loads(re.match(r'\{"who": ("(?:[^"\\]|\\.)*")', x["now"]).group(1)); pos = [p for p in E[d]["positions"] if p.get("who") == who]; assert len(pos) == 1, i; pos = pos[0]
    runs = [f for f in AF if any(r.get("decision_id") == "M8-Matt-" + d for r in (json.load(open(f, encoding="utf-8")).get("rows") or []))]; edges = [(f, e) for f in AF for e in json.load(open(f, encoding="utf-8")).get("edges", [])]
    run_ids = sorted({f.parent.name for f in runs}); pieces = [("view", z) for z in (pos.get("view") or "").split(" || ")[1:]] + [("evidence", z) for z in (pos.get("evidence") or "").split(" || ")[1:]]; out = {"id": i, "decision": d, "confirm_runs": run_ids, "pieces": [], "shown": []}
    for k, p in pieces:
        p = re.sub(r"^\[[^\]]+\] ", "", p); q = p.rstrip(".") if p.endswith(".") and not any(p == "%s: %s" % (e.get("at"), e.get("why")) for _, e in edges) else p
        m = [(f.relative_to(B).as_posix(), e["at"]) for f, e in edges if q == "%s: %s" % (e.get("at"), e.get("why")) or p == "%s: %s" % (e.get("at"), e.get("why"))]
        out["pieces"].append({"in": k, "piece": p[:160], "match": m}); bad += not m
    for s in re.findall(r"been shown the breaks? at ([^,()]+?)(?:,| by )", pos.get("view") or ""):
        for X in re.split(r",? and |, ", s.strip()):
            ok = [w for w, v in SH.items() if w.startswith("confirm") and X in v.get("shown_places", [])]; out["shown"].append({"place": X, "in_shown_before_of": ok}); bad += not ok
    res.append(out)
rep = {"schema": "m8_fc_provenance_check.v1", "rule": "each ' || ' piece of view and evidence = an edge record 'AT: WHY' of a confirm run (review/r1/confirm/C*/A*.json edges), byte for byte; each shown place among a confirm reader's shown_places (shown_before.v3.json)", "items": res, "failures": bad, "verdict": "PASS" if not bad else "FAIL"}
open(sys.argv[4], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(rep["verdict"], "failures", bad, "|", "; ".join("%s %s pieces %d/%d shown %d/%d" % (r["id"], ",".join(r["confirm_runs"]), sum(1 for p in r["pieces"] if p["match"]), len(r["pieces"]), sum(1 for s in r["shown"] if s["in_shown_before_of"]), len(r["shown"])) for r in res))
