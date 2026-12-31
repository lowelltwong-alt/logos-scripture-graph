import sys, json, re
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for cl in CLAUSE.split(r[f]):
            if len(cl.split()) >= 4 and not TIER.search(cl):
                print(r["decision_id"], f, "|", cl[:150])
