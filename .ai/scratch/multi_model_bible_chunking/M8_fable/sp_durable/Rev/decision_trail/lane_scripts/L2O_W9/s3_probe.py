import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding='utf-8'))
print("pmarks keys:", {k: type(v).__name__ for k, v in pm.items()})
for k in ('rp_paragraph_starts', 'rp_paragraph_midverse', 'sbl_variant_sites', 'rp_sbl_differences', 'web_paragraph_starts'):
    v = pm.get(k)
    if isinstance(v, list): print(k, "sample", v[:3])
    elif isinstance(v, dict): print(k, "dict sample", list(v.items())[:2])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding='utf-8'))
print("dep keys:", list(dep.keys()) if isinstance(dep, dict) else type(dep))
items = dep.get('departures') if isinstance(dep, dict) else dep
if isinstance(items, list):
    print("dep n", len(items), "sample keys", list(items[0].keys()))
    for d in items:
        s = json.dumps(d, ensure_ascii=False)
        if any(t in s for t in ('Rev.19.', 'Rev.20.', 'Rev.21.1', 'Rev.21.2', 'Rev.21.3', 'Rev.21.4', 'Rev.21.5', 'Rev.21.6', 'Rev.21.7', 'Rev.21.8', '"19:', '"20:', '"21:')):
            print("DEP", s[:600])
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding='utf-8'))
print("dev keys:", list(dev.keys()))
csc = dev['citation_sweep_constants']
def inr(r):
    try:
        c, v = (int(x) for x in str(r).replace('Rev.', '').replace(':', '.').split('.')[:2])
    except Exception:
        return False
    return (c == 19 and v >= 10) or c == 20 or (c == 21 and v <= 9)
for k, v in csc.items():
    if k.endswith('_PAIRS') and isinstance(v, list):
        hits = [p for p in v if inr(p if not isinstance(p, (list, tuple)) else "%s.%s" % tuple(p[:2]))]
        if hits: print(k, hits)
print("sample pair form:", next((csc[k][:2] for k in csc if k.endswith('_PAIRS') and csc[k]), None))
ex = SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl"
with open(ex, encoding='utf-8') as f:
    h = json.loads(f.readline())
    print("header:", json.dumps(h, ensure_ascii=False)[:1500])
    seen = {}
    for line in f:
        r = json.loads(line)
        t = r.get('kind') or r.get('type') or r.get('row_type') or ('word' if 'id' in r else 'lemma')
        if t not in seen:
            seen[t] = 1
            print("ROW", t, json.dumps(r, ensure_ascii=False)[:1500])
        else:
            seen[t] += 1
    print(seen)
