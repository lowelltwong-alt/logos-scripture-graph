import json, sys, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
L = sys.argv[1]; what = sys.argv[2]
d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W4.json" % L), encoding="utf-8"))
def short(v, n):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
if what == "findings":
    for f in d["findings"]:
        print("-----")
        for k, v in f.items():
            print(" ", k, ":", short(v, int(sys.argv[3]) if len(sys.argv) > 3 else 3000))
elif what == "rest":
    for k in d:
        if k in ("findings", "rows_checked"): continue
        print("##", k, ":", short(d[k], 6000))
elif what == "rc_keys":
    for r in d["rows_checked"]:
        print({k: (len(json.dumps(v, ensure_ascii=False))) for k, v in r.items()})
elif what == "rc":
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
    for r in d["rows_checked"]:
        print("-----")
        for k, v in r.items():
            if k == "layer_recheck": continue
            print(" ", k, ":", short(v, n))
elif what == "layer":
    # print non-AGREES layer_recheck records in full, and counts
    from collections import Counter
    for r in d["rows_checked"]:
        lr = r.get("layer_recheck")
        if lr is None: print(r.get("row_id"), "no layer_recheck"); continue
        if isinstance(lr, dict):
            print(r.get("row_id"), "dict keys", {k: (len(v) if isinstance(v, list) else short(v, 300)) for k, v in lr.items()})
            items = []
            for k, v in lr.items():
                if isinstance(v, list): items += [x for x in v if isinstance(x, dict)]
        else:
            items = lr
        c = Counter(json.dumps({k: v for k, v in x.items() if k in ("verdict", "status", "result")}, ensure_ascii=False) for x in items)
        print(r.get("row_id"), len(items), dict(c))
        for x in items:
            s = json.dumps(x, ensure_ascii=False)
            if "CONFLICT" in s or "UNAVAIL" in s or "PARTIAL" in s:
                print("   *", short(s, 1500))
