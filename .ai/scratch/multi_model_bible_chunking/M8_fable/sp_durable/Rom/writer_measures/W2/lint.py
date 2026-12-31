import json, re, sys
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
GA = "Greek witnesses: Robinson-Pierpont"
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        txt = r[f]
        i = txt.find(GA)
        if i >= 0: txt = txt[:i]
        for cl in CLAUSE.split(txt):
            if len(cl.split()) >= 4 and not TIER.search(cl):
                print(r["decision_id"], f, "UNTIERED:", cl[:90])
print("lint done")
