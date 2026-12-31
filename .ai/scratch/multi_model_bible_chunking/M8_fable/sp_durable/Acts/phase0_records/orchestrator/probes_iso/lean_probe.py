"""Run main's lean_quality_check functions (exported copy, read-only) on the Acts plan's parent spans."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import lean_quality_check as q
WT = Path(r"C:\wt\logos-t423-m8-fable")
q.WEB_ZIP = WT / "data" / "raw" / "bible" / "eng-web" / "usfm" / "eng-web_usfm.zip"
plan = json.loads((WT / ".ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/strategy_plan_Acts.json")
                  .read_text(encoding="utf-8"))
rows = []
for p in plan["parents"]:
    s = "%s-%s" % (p["start"], p["end"])
    m = re.fullmatch(r"(?:Acts\.)?(\d+)[:.](\d+)\s*-\s*(?:Acts\.)?(\d+)[:.](\d+)", s)
    if not m:
        raise SystemExit("unparsed parent span %r keys %s" % (s, sorted(p)))
    rows.append({"span": "Acts.%s.%s-Acts.%s.%s" % m.groups(), "decision_id": p.get("id")})
r = q.check_rows("Acts", rows)
v = q.web_verses("ACT")
openv = [k for k, t in v.items() if t and t.rstrip(q.CLOSERS) and t.rstrip(q.CLOSERS)[-1] not in ".?!"]
empty = [k for k, t in v.items() if not t]
print("web_verses", r["web_verses"], "empty_text", empty)
print("parents", r["chunks"], "coverage_ok", r["coverage_ok"], "errors", r["errors"][:5])
print("parent open_ends", [(o["decision_id"], o["span"], o["ends_with"][-40:]) for o in r["open_ends"]])
print("verses ending open (candidate row ends)", len(openv), openv[:20])
