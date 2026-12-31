import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
L = open(SP + "\\Rev\\Rev_web_clean.txt", encoding="utf-8", newline="").read().split("\n")
ne = [x for x in L if x.strip()]
print("web nonempty", len(ne), [repr(x[:70]) for x in ne[:3]], [repr(x[:60]) for x in ne if "2:12" in x[:12] or "Rev.2.12" in x[:12]][:2])
for f in ("pmarks_Rev.json", "rev_device_inventory.json", "rev_web_departures.v1.json"):
    o = json.load(open(SP + "\\Rev\\" + f, encoding="utf-8"))
    print("==", f)
    for k, v in o.items():
        if isinstance(v, dict):
            ks = list(v.keys())
            print(" ", k, "dict", len(v), ks[:8], "| first:", json.dumps(v[ks[0]], ensure_ascii=False)[:150] if ks else "")
        elif isinstance(v, list):
            print(" ", k, "list", len(v), json.dumps(v[0], ensure_ascii=False)[:200] if v else "")
        else:
            print(" ", k, repr(v)[:110])
