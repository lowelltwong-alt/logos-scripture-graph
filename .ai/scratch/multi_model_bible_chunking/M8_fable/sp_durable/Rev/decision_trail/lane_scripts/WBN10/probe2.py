import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def ty(v):
    if isinstance(v, dict):
        return "dict%d[%s]" % (len(v), ",".join(list(map(str, v.keys()))[:6]))
    if isinstance(v, list):
        return "list%d<%s>" % (len(v), json.dumps(v[0], ensure_ascii=False)[:70] if v else "")
    return type(v).__name__
p = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("PMARKS:", "; ".join("%s=%s" % (k, ty(v)) for k, v in p.items())[:1500])
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("DEVICE:", "; ".join("%s=%s" % (k, ty(v)) for k, v in d.items())[:1800])
w = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("DEPART:", "; ".join("%s=%s" % (k, ty(v)) for k, v in w.items())[:600] if isinstance(w, dict) else ty(w))
for name in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n")
    print(name, len(L), repr(L[0][:60]))
