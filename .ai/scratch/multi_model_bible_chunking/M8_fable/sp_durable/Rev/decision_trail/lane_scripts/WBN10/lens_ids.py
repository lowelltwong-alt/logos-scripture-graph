import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pat = re.compile(r"^L\w+-W10-\d+$")
def walk(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and pat.match(v) and k in ("id", "finding_id"):
                out.append(o)
        for v in o.values():
            walk(v, out)
    elif isinstance(o, list):
        for v in o:
            walk(v, out)
for lens in ("L1", "L1F", "L2", "L2O"):
    j = json.load(open(SP + r"\Rev\review\landed\lens_%s_W10.json" % lens, encoding="utf-8"))
    out = []
    walk(j, out)
    seen = []
    for d in out:
        i = d.get("id") or d.get("finding_id")
        row = d.get("row_id") or d.get("decision_id") or d.get("row") or ""
        s = "%s:%s:%s" % (i.split("-")[-1], str(row).replace("W10-", ""), (d.get("field") or "")[:12])
        if s not in seen:
            seen.append(s)
    print(lens, "top keys", list(j.keys())[:12] if isinstance(j, dict) else type(j))
    print("  ", " ".join(seen))
    if len(sys.argv) > 1 and isinstance(j, dict):
        for k in ("end_review", "for_end_review", "unresolved_uncertainty"):
            if k in j:
                print("  ", k, "=", json.dumps(j[k], ensure_ascii=False)[:900])
