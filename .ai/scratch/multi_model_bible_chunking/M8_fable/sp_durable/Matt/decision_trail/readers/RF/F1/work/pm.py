import json, sys
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d = json.load(open(p, encoding="utf-8"))
lo, hi = int(sys.argv[1]), int(sys.argv[2])
def ch(x):
    s = str(x)
    s = s.replace("Matt.", "")
    for sep in (":", "."):
        if sep in s:
            try:
                return int(s.split(sep)[0]), s
            except ValueError:
                pass
    return None, s
for k in ("rp_paragraph_starts", "rp_paragraph_midverse", "web_paragraph_starts", "web_paragraph_midverse", "sbl_variant_sites"):
    v = d.get(k)
    if v is None:
        print(k, "MISSING; keys:", list(d.keys())[:30]); continue
    items = list(v.keys()) if isinstance(v, dict) else list(v)
    out = []
    for it in items:
        if isinstance(it, dict):
            it = it.get("ref") or it.get("verse") or json.dumps(it, ensure_ascii=False)[:40]
        c, s = ch(it)
        if c is not None and lo <= c <= hi:
            out.append(s)
    print(k, len(out), ":", " ".join(out))
