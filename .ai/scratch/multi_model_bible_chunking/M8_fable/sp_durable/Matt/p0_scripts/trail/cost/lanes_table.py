import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
for k, v in sorted(d["lanes"].items(), key=lambda x: int(x[0][1:])):
    print(k, v["decisions"], v["tr_chars"], v["calls"], v["largest"], v["real"], round(v["real"] / max(v["largest"], 1), 2), round(d["fit_lean_K50_K70"]["residual_by_lane"][k], 2))
