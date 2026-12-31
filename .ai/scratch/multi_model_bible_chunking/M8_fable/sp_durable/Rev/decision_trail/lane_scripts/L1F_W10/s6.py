import json, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
d = json.load(open(OUT + r"\work\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
print(list(d.keys()))
def walk(name, v, depth=0):
    if isinstance(v, dict):
        print("  " * depth + name, "{%d}" % len(v), list(v.keys())[:14])
        if depth < 2:
            for k, x in v.items(): walk(k, x, depth + 1)
    elif isinstance(v, list):
        print("  " * depth + name, "[%d]" % len(v))
        c = collections.Counter()
        for x in v:
            if isinstance(x, dict):
                c[tuple((k, str(x.get(k))[:60]) for k in ("check", "rule", "kind", "code", "id", "type") if k in x)] += 1
        for k, n in c.most_common(12): print("  " * depth + "   ", n, k)
        for x in v[:3]: print("  " * depth + "    eg", json.dumps(x, ensure_ascii=False)[:420])
    else:
        print("  " * depth + name, "=", str(v)[:200])
for k, v in d.items(): walk(k, v)
