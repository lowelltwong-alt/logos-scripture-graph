import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); C = json.load(open(sys.argv[1], encoding="utf-8"))
strip = lambda s: re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED)[^)]*\)", "", s)
kinds = {}
for o in C: kinds[o["k"]] = kinds.get(o["k"], 0) + 1
print(kinds)
for o in C:
    q = strip(o["s"])
    if o["k"].startswith("cue"): print("CUE", o["row"], o["field"][:6], "|", q[:420])
    if (o["row"] == "W3-008" and "Mark's usage" in q) or (o["row"] == "W9-011" and "those days" in q) or (o["row"] == "W3-001" and "seaside" in q): print("**", o["row"], o["field"][:6], "|", q)
