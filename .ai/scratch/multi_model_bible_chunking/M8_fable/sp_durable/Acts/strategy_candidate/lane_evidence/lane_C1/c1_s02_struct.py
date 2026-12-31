import json, sys
sys.dont_write_bytecode = True
from c1_common import *
def sk(o, depth=0, maxd=2, name="root"):
    pad = "  " * depth
    if isinstance(o, dict):
        print(pad + name, "dict", len(o), list(o.keys())[:25])
        if depth < maxd:
            for k, v in list(o.items())[:25]:
                if isinstance(v, (dict, list)):
                    sk(v, depth + 1, maxd, k)
                else:
                    print(pad + "  " + k, "=", repr(v)[:140])
    elif isinstance(o, list):
        print(pad + name, "list", len(o), repr(o[:3])[:200] if not (o and isinstance(o[0], (dict, list))) else "")
        if o and isinstance(o[0], dict) and depth < maxd:
            sk(o[0], depth + 1, maxd, name + "[0]")
for k in sys.argv[1:]:
    print("=====", k)
    sk(rj(k), maxd=int(__import__("os").environ.get("MAXD", "2")))
