"""The model that served each older run of Luke, read from the model field of the run's own record where that record is still on this computer. Nothing is inferred: a run without a record says UNAVAILABLE.
usage, from SP: models_measured.py SUBAGENTS_DIR WORKER_RUNS.jsonl OUT.json"""
import json, sys
from pathlib import Path
PS, W, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); o = {}
if OUT.exists(): sys.exit("REFUSED: %s is there already" % OUT)
for r in map(json.loads, open(W, encoding="utf-8")):
    if r["model_measured"]: continue
    p = PS / ("agent-%s.jsonl" % r["agent_id"]); models, first, n = set(), None, 0
    if not p.is_file(): o[r["run"]] = {"models": [], "note": "UNAVAILABLE: the run's own record is not on this computer"}; continue
    for l in p.open(encoding="utf-8"):
        try: d = json.loads(l)
        except ValueError: continue
        m = (d.get("message") or {}).get("model"); first = first or d.get("timestamp")
        if m: models.add(m); n += 1
    o[r["run"]] = {"models": sorted(models), "replies_read": n, "first_record_at": first, "ordered": r["model_ordered"]}
OUT.write_text(json.dumps({"schema": "m8_luke_models_measured.v1", "how": "the model field of every reply in the run's own record", "runs": o}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(o), "runs;", sum(bool(x["models"]) for x in o.values()), "measured;", [k for k, x in o.items() if x["models"] and x["models"] != [x["ordered"]]])
for k, x in o.items():
    if not x["models"]: print("unavailable", k)
