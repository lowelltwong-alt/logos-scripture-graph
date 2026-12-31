import sys, json, os
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
for rel, key in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.loads(rd(rel)).get(key)
    items = v if isinstance(v, list) else ([{"k": k, "v": x} for k, x in v.items()] if isinstance(v, dict) else [v])
    print("=====", key, type(v).__name__, len(items))
    for it in items:
        print(" -", json.dumps(it, ensure_ascii=False)[:330])
