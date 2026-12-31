"""For given decisions: each 'WEB ... X:1' match (the generator's rule) with 60 chars around it, and the field. usage: web_ctx.py ROWS ID..."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l)
    if r["decision_id"][-3:] not in sys.argv[2:]: continue
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals"):
        for t in ([r.get(k)] if isinstance(r.get(k), str) else (r.get(k) or [])):
            for m in re.finditer(r"WEB[^.;()]{0,80}?\b\d+:1\b(?!\d)", str(t)): print(r["decision_id"][-3:], r["span"], k, "|", str(t)[max(0, m.start() - 40):m.end() + 40])
