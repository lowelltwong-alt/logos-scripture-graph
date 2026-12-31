import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 230
for rel, key in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(os.path.join(SP, rel), encoding="utf-8"))[key]
    items = v if isinstance(v, list) else list(v.items())
    print("==", key, os.path.basename(rel), type(v).__name__, len(items), "total chars", len(json.dumps(v, ensure_ascii=False)))
    for i, it in enumerate(items):
        s = it if isinstance(it, str) else json.dumps(it, ensure_ascii=False)
        print(" ", i, s[:N].replace("\n", " "))
d = json.load(open(os.path.join(SP, r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
s = json.dumps(d, ensure_ascii=False)
import re
print("departure refs in ch 7-8:", sorted(set(re.findall(r"Rev\.[78]\.\d+|\b[78]:\d+\b", s))))
