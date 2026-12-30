import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
a = {}
for x in open(OUT + "rows_fixed.jsonl", encoding="utf-8").read().split("\n"):
    if x: r = json.loads(x); a[r["decision_id"]] = r
G = [("n_a.txt", "W1-005 W1-006 W2-001 W2-002 W2-003 W2-004 W2-005 W2-006 W2-008 W2-009 W2-010 W3-002 W3-006 W3-007 W3-008 W3-010 W3-011 W3-012 W4-001"),
     ("n_b.txt", "W5-003 W5-005 W5-006 W5-008 W6-005 W6-008 W7-001 W7-002 W7-009 W7-010 W8-003 W8-005 W8-006 W9-002 W9-008 W9-011 W9-012 W9-013"),
     ("n_c.txt", "W10-004 W10-005 W10-006 W10-014 W11-004 W11-007 W11-009 W11-010 W11-011")]
for f, ids in G:
    with open(f, "w", encoding="utf-8", newline="\n") as h:
        for k in ids.split():
            r = a[k]; n = r["device_notes"].split(" Greek witnesses: Robinson-Pierpont")[0]
            h.write("== %s %s\nN: %s\nR: %s\n" % (k, r["span"], n, " | ".join(r["boundary_evidence_refs"])))
