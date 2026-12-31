import json, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
for k in m:
    if k.startswith("seam_decision"):
        d = m[k]; print(k, "|", (d.get("decision") if isinstance(d, dict) else str(d))[:330])
