import json, re, collections
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W9\work"
j = json.load(open(W + r"\W9_rows.jsonl.validator_report.json", encoding="utf-8"))
def a(s): return s.encode("ascii", "replace").decode()
for m in ("web_quotes", "universals", "register"):
    v = j[m]
    print("##", m, type(v).__name__)
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, list):
                print("  ", k, "list", len(x))
                cl = collections.Counter()
                for it in x:
                    s = a(json.dumps(it, ensure_ascii=False))
                    key = re.sub(r"W9-\d+|\d+", "N", s)[:70]
                    cl[key] += 1
                for key, n in cl.most_common(8): print("      ", n, key)
                for it in x[:3]: print("      eg", a(json.dumps(it, ensure_ascii=False))[:420])
            elif isinstance(x, dict):
                print("  ", k, "dict", a(json.dumps(x, ensure_ascii=False))[:500])
            else: print("  ", k, "=", a(json.dumps(x, ensure_ascii=False))[:300])
    else: print(a(json.dumps(v, ensure_ascii=False))[:800])
print(a(json.dumps(j["summary"], ensure_ascii=False))[:700])
for l in open(W + r"\o_s4.txt", encoding="utf-8"):
    if re.match(r"rp:Rev\.(20\.6|20\.7|21\.3):", l) and re.search(r'"V-[^"]*"', l):
        print(l.split(" | ")[0], re.search(r'"V-[^"]*"', l).group(0), re.search(r'"tier": "(\w+)", "src": "([^"]+)"', l).groups())
