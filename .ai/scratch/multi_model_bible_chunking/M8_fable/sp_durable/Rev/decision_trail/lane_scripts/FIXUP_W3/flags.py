import json, collections
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
def leaves(o):
    if isinstance(o, dict):
        if not any(isinstance(v, (dict, list)) for v in o.values()): yield o; return
        for v in o.values(): yield from leaves(v)
    elif isinstance(o, list):
        for v in o: yield from leaves(v) if isinstance(v, (dict, list)) else iter([{"_": v}])
for fn in ("landed_suite.jsonl", "suite_copy.jsonl"):
    d = json.load(open(W + "\\" + fn + ".validator_report.json", encoding="utf-8"))
    print("==", fn, "top keys", list(d)[:12])
    res = d.get("results") or d.get("checks") or d
    for name in ("universals", "register"):
        x = res.get(name) if isinstance(res, dict) else next(r for r in res if r.get("name") == name)
        s = json.dumps(x, ensure_ascii=False)
        c = collections.Counter()
        for l in leaves(x):
            key = next((str(l[k]).lower() for k in ("term", "word", "token", "match", "pattern", "kind", "rule", "hit") if k in l), None)
            if key: c[key] += 1
        print(name, len(s), type(x).__name__, list(x)[:8] if isinstance(x, dict) else "", c.most_common(14) or s[:500])
