import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        if o: print(path, "n=%d" % len(o))
        for v in o[:int(sys.argv[2])]:
            print("    ", json.dumps(v, ensure_ascii=False)[:330])
    elif isinstance(o, str) and len(o) > 300:
        print(path, "=", o[:300])
    else:
        print(path, "=", o)
walk(d, "")
