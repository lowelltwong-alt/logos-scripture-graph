"""The after-lanes batch inventory (the orchestrating session's ruling: false marks, row statements and thin grades, each an orchestrator fix plus one
blind confirm reader under OW-40; plus the class items). Reads every in-force reader's filed record check (K6-K11, K50-K69; 113 from K69 only, since
K69's grade stands for 113) and lists every mark that is not true and every grade that is not real, with the reader's own words byte for byte.
usage: gen_batch_inventory.py READERS_DIR OUT.json LANE... (create-only)"""
import hashlib, json, sys
from pathlib import Path
R, out, lanes = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]; items, src = [], {}
for k in lanes:
    p = R / k / ("record_check_%s.json" % k); raw = p.read_bytes(); d = json.loads(raw); src[k] = {"file": "decision_trail/readers/%s/%s" % (k, p.name), "sha256": hashlib.sha256(raw).hexdigest()}
    for u in d["decisions"]:
        did = u["decision_id"]
        if did == "M8-Matt-113" and k != "K69":
            continue
        if u.get("grade") != "real": items.append({"lane": k, "decision_id": did, "kind": "grade", "mark": u.get("grade"), "words": u.get("grade_why")})
        for part in ("entry", "story"):
            if u.get(part) != "true": items.append({"lane": k, "decision_id": did, "kind": part, "mark": u.get(part), "words": u.get(part + "_faults")})
    for f in ("row_statements_false", "boundary_wrong", "front_faults", "words", "decisions_missing"):
        for x in d.get(f) or []:
            if f == "words" and isinstance(x, dict) and x.get("mark", "false") == "true": continue
            items.append({"lane": k, "decision_id": x.get("decision_id") if isinstance(x, dict) else None, "kind": f, "mark": "false" if f != "decisions_missing" else "missing", "words": x})
tally = {}
for i in items: tally["%s %s" % (i["kind"], i["mark"])] = tally.get("%s %s" % (i["kind"], i["mark"]), 0) + 1
rep = {"schema": "m8_after_lanes_batch_inventory.v1", "book": "Matt", "sources": src, "tally": tally, "items": items}
out.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(tally, ensure_ascii=False))
