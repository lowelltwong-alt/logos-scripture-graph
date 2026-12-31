"""K1 structure probe: print key/type/size outlines of the pinned JSON files (no values beyond short scalars)."""
import json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"


def outline(o, depth, maxd, pre=""):
    if depth > maxd:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            desc = type(v).__name__
            if isinstance(v, (list, dict)):
                desc += "[%d]" % len(v)
            elif isinstance(v, str):
                desc += ":" + repr(v[:70])
            else:
                desc += ":" + repr(v)
            print(pre + str(k) + " " + desc)
            if isinstance(v, dict):
                outline(v, depth + 1, maxd, pre + "  ")
            elif isinstance(v, list) and v and isinstance(v[0], dict) and depth + 1 <= maxd:
                print(pre + "  [0]:")
                outline(v[0], depth + 2, maxd, pre + "    ")
            elif isinstance(v, list) and v and not isinstance(v[0], (dict, list)):
                print(pre + "  sample " + repr(v[:4])[:120])


for rel, maxd in [(a.split("=")[0], int(a.split("=")[1])) for a in sys.argv[1:]]:
    print("=== " + rel)
    with open(os.path.join(SP, rel), encoding="utf-8") as f:
        outline(json.load(f), 0, maxd)
