import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def short(v, d=0):
    if isinstance(v, dict):
        ks = list(v.keys())
        return "{%d keys: %s}" % (len(ks), ", ".join(str(k) for k in ks[:14]))
    if isinstance(v, list):
        return "[%d items; first=%s]" % (len(v), json.dumps(v[0], ensure_ascii=False)[:200] if v else "")
    return json.dumps(v, ensure_ascii=False)[:160]
for name in ("pmarks_Rev.json", "rev_device_inventory.json", "rev_web_departures.v1.json"):
    j = json.load(open(SP + "\\Rev\\" + name, encoding="utf-8"))
    print("==", name, short(j))
    if isinstance(j, dict):
        for k, v in j.items():
            print("  ", k, "->", short(v))
            if isinstance(v, dict):
                for k2, v2 in list(v.items())[:12]:
                    print("      ", k2, "->", short(v2))
for name in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n")
    print("==", name, len(L), "lines")
    for l in L[:2]:
        print("   ", repr(l[:90]))
rows = [json.loads(l) for l in open(SP + r"\Rev\review\accepted\W10_rows.jsonl", encoding="utf-8") if l.strip()]
print("rows", len(rows), [(r["decision_id"], r["span"], r["unit_type"], r["confidence"]) for r in rows])
