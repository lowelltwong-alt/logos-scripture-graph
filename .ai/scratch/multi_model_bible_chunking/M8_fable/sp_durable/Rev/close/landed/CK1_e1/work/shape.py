"""Print a JSON file's shape: keys to depth D, scalars truncated to W chars. usage: shape.py FILE [D] [W] [KEYPATH]"""
import json, sys

p = sys.argv[1]
D = int(sys.argv[2]) if len(sys.argv) > 2 else 2
W = int(sys.argv[3]) if len(sys.argv) > 3 else 80
doc = json.loads(open(p, "rb").read().decode("utf-8-sig"))
if len(sys.argv) > 4:
    for k in sys.argv[4].split("/"):
        doc = doc[int(k)] if isinstance(doc, list) else doc[k]


def show(x, d, ind):
    pad = " " * ind
    if isinstance(x, dict):
        if d <= 0:
            print(pad + "{%d keys: %s}" % (len(x), ", ".join(list(x)[:12])))
            return
        for k, v in x.items():
            if isinstance(v, (dict, list)):
                print(pad + str(k) + ":")
                show(v, d - 1, ind + 1)
            else:
                print(pad + "%s: %s" % (k, json.dumps(v, ensure_ascii=False)[:W]))
    elif isinstance(x, list):
        if d <= 0 or not x:
            print(pad + "[%d items]" % len(x) + (" e.g. " + json.dumps(x[0], ensure_ascii=False)[:W] if x else ""))
            return
        if all(not isinstance(v, (dict, list)) for v in x):
            print(pad + json.dumps(x, ensure_ascii=False)[:W * 2])
            return
        for i, v in enumerate(x[:6]):
            print(pad + "[%d]" % i)
            show(v, d - 1, ind + 1)
        if len(x) > 6:
            print(pad + "... %d more" % (len(x) - 6))
    else:
        print(pad + json.dumps(x, ensure_ascii=False)[:W])


show(doc, D, 0)
