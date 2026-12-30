import json, sys
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d = json.load(open(p, encoding="utf-8"))
def show(o, depth=0, name="root"):
    pad = "  " * depth
    if isinstance(o, dict):
        print(pad, name, "dict", len(o), list(o.keys())[:12])
        if depth < 2:
            for k in list(o.keys())[:14]:
                show(o[k], depth + 1, k)
    elif isinstance(o, list):
        print(pad, name, "list", len(o), str(o[:6])[:300])
    else:
        print(pad, name, type(o).__name__, str(o)[:200])
show(d)
