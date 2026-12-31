"""Orchestrator text fix (Acts, 2026-12-22): replace one exact phrase in one string field of one row, by a ruling of the coordinating session.
Refuses unless the row exists once, the field is a string, OLD occurs in it exactly once and NEW differs; no other field of that row and no other row
changes (checked). Create-only. First use: M8-Acts-031 strongest_rejected_alternative, 'break at the next morning' -> 'break at the next day' (ruling of
2026-12-22: 7:26's τῇ ἐπιούσῃ ἡμέρᾳ names a day, not a morning; the same error FX3's n68 fixed; the confirm reader checks it).
usage, from sp_durable: orch_fix_acts.py ROWS.jsonl OUT.jsonl ROW_ID FIELD OLD NEW"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
src, dst, rid, field, old, new = sys.argv[1:7]; lines = Path(src).read_text(encoding="utf-8").split("\n")
hits = [i for i, l in enumerate(lines) if l and json.loads(l).get("decision_id") == rid]
if len(hits) != 1: sys.exit("REFUSED: %s found %d times" % (rid, len(hits)))
r = json.loads(lines[hits[0]]); v = r.get(field)
if not isinstance(v, str) or v.count(old) != 1 or old == new: sys.exit("REFUSED: %s.%s is not a string holding the old phrase exactly once" % (rid, field))
m = dict(r); m[field] = v.replace(old, new)
if {k: x for k, x in m.items() if k != field} != {k: x for k, x in r.items() if k != field}: sys.exit("REFUSED: another field changed")
out = list(lines); out[hits[0]] = json.dumps(m, ensure_ascii=False)
if [l for i, l in enumerate(out) if i != hits[0]] != [l for i, l in enumerate(lines) if i != hits[0]]: sys.exit("REFUSED: another row changed")
with open(dst, "xb") as fh: fh.write("\n".join(out).encode("utf-8"))
i = v.index(old); print(json.dumps({"row": rid, "field": field, "before": v[max(0, i - 40):i + len(old) + 40], "after": m[field][max(0, i - 40):i + len(new) + 40]}, ensure_ascii=False))
