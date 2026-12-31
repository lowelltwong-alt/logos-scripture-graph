import json, re, sys
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\landed")
for P in ("W3", "W5"):
    d = json.loads((R / ("ruling_PB_%s.json" % P)).read_text(encoding="utf-8")); L = d.get("rulings") or d.get("finding_rulings")
    key = next(k for k in L[0] if k in ("finding_id", "id", "finding")); by = {r[key]: r for r in L}
    print(P, "rulings", len(L), "keys", list(L[0])[:8])
    for r in L:
        if len(str(r.get("reason", "")).split()) < 8:
            t = [x for x in re.findall(r"(?:L1F?|L2O?|PB)-W\d+-\d+", r["reason"]) if x != r[key]]
            print("  ", r[key], "|", r["reason"], "->", [(x, len(str(by[x]["reason"]).split()) if x in by else "MISSING") for x in t])
