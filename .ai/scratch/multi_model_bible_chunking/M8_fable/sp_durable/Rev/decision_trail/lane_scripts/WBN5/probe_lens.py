import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
# usage: probe_lens.py <lens e.g. L2_W3> <needle substring> [maxchars]
lens, needle = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
d = json.load(open(SP + r"\Rev\review\landed\lens_%s.json" % lens, encoding="utf-8"))
hits = []
def walk(o, path, anc):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + "." + k, anc + [o])
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + "[%d]" % i, anc + [o])
    elif isinstance(o, str) and needle in o:
        hits.append((path, anc))
walk(d, "", [])
print("top keys", list(d.keys()) if isinstance(d, dict) else type(d), "hits", len(hits))
for path, anc in hits[:6]:
    print("==", path)
    # print the nearest ancestor dict that is a layer_recheck entry (has 'layer_rows') else the parent
    tgt = None
    for a in reversed(anc):
        if isinstance(a, dict) and "layer_rows" in a:
            tgt = a; break
    if tgt is None:
        tgt = anc[-1]
    s = json.dumps(tgt, ensure_ascii=False)
    print(s[:mx])
