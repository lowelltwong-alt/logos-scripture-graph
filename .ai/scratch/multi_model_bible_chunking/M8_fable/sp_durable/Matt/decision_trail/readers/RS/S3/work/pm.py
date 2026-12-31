import json, sys
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d = json.load(open(P, encoding="utf-8"))
if len(sys.argv) == 1:
    print({k: (type(v).__name__, (list(v)[:3] if hasattr(v, '__iter__') else v)) for k, v in d.items()})
    sys.exit()
a, b = sys.argv[1], sys.argv[2]
def key(r):
    c, v = r.split(":"); return int(c) * 1000 + int(v)
lo, hi = key(a), key(b)
def norm(x):
    if isinstance(x, dict):
        return list(x.keys())
    return x
for k in ["rp_paragraph_starts", "rp_paragraph_midverse", "web_paragraph_starts", "web_paragraph_midverse", "sbl_variant_sites"]:
    v = d.get(k)
    if v is None:
        print(k, "MISSING"); continue
    items = norm(v)
    out = []
    for it in items:
        s = it if isinstance(it, str) else str(it)
        ref = s.replace("Matt.", "").replace(".", ":") if "Matt" in s else s
        try:
            kk = key(ref.split()[0].strip("[]',\"") )
        except Exception:
            continue
        if lo <= kk <= hi:
            out.append(ref)
    print(k, out)
