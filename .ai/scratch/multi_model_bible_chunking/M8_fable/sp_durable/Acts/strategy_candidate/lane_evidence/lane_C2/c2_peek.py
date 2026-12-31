"""Lane C2: show file formats (short slices only)."""
import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
for name in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt"):
    with open(SP + "\\Acts\\" + name, encoding="utf-8") as f:
        lines = f.read().split("\n")
    print("==", name, "lines", len(lines))
    for ln in lines[:7]:
        print("  |", ln[:110])
pm = json.load(open(SP + r"\Acts\pmarks_Acts.json", encoding="utf-8"))
print("== pmarks keys")
def shape(o, d=0):
    if isinstance(o, dict):
        for k, v in list(o.items())[:14]:
            s = type(v).__name__
            if isinstance(v, (list, dict)):
                s += "[%d]" % len(v)
            else:
                s += " " + str(v)[:70]
            print("  " * (d + 1) + k + ": " + s)
            if isinstance(v, dict) and d < 1:
                shape(v, d + 1)
            if isinstance(v, list) and v and d < 1:
                print("  " * (d + 2) + "e.g. " + json.dumps(v[0], ensure_ascii=False)[:150])
shape(pm)
om = json.load(open(SP + r"\Acts\web_greek_offset_map.json", encoding="utf-8"))
print("== offset map keys", list(om.keys()))
