import json, re
GR = re.compile(r"((?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03 ,\u00b7\u0387’]*)) \((rp|sbl):Rev\.(\d+)\.(\d+)\)")
for line in open("W7_rows.draft.jsonl", encoding="utf-8"):
    r = json.loads(line)
    seen = []
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for m in GR.finditer(r[f]):
            t = "%s%s.%s=%s" % (m.group(2)[0], m.group(3), m.group(4), m.group(1).strip())
            if t not in seen: seen.append(t)
    print(r["decision_id"], r["span"], " | ".join(seen))
