"""do the K findings match the layer they name in the reader's own report, and which readers are they? usage: kmatch.py SORT.json"""
import json, sys, re, collections as C
sys.stdout.reconfigure(encoding="utf-8"); S = json.load(open(sys.argv[1], encoding="utf-8"))["values"]
by, bad, only = C.Counter(), [], C.Counter()
for v in S:
    ks = [c for c in v.get("corrections", []) if c["kind"] == "K"]
    if not ks: continue
    good = []
    for c in ks:
        f, d = c["finding"], c["detail"]; w = re.search(r"\((.*)\)", f)[1]
        ok = ("story" in w and d.get("story") in ("false", "incomplete")) or ("entry" in w and d.get("entry") in ("false", "incomplete")) or ("grade thin" in w and d.get("grade") == "thin")
        by[c["by"]] += 1; good.append(ok)
        if not ok: bad.append((v["path"], f, d))
    only["some layer-matched" if any(good) else "none"] += 1
    early = {c["by"] for c in ks if int(c["by"][1:]) < 50}; only["early readers only" if len(early) == len({c["by"] for c in ks}) else "has a lean reader"] += 1
print(sorted(by.items(), key=lambda x: int(x[0][1:]))); print(only); print(len(bad), bad[:12])
