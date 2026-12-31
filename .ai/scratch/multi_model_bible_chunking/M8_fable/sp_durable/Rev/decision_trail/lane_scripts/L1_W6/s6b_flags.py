import json, collections
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6\work"
rep = json.load(open(W + r"\W6_rows.jsonl.validator_report.json", encoding="utf-8"))
for name in ("universals", "register", "web_quotes", "role_tokens"):
    m = rep[name]
    print("==", name, "keys:", list(m.keys()) if isinstance(m, dict) else type(m).__name__)
    def walk(o, path=""):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, path + "/" + k)
        elif isinstance(o, list) and o:
            c = collections.Counter()
            for e in o:
                if isinstance(e, dict):
                    c[str(e.get("rule") or e.get("check") or e.get("kind") or e.get("type") or e.get("code") or sorted(e.keys())[:4])] += 1
                else: c[str(e)[:70]] += 1
            print("  list", path, len(o), c.most_common(8))
            for e in o[:2]: print("    ex", json.dumps(e, ensure_ascii=False)[:260])
        elif isinstance(o, (str, int, bool)) and path.count("/") <= 2:
            print("  ", path, str(o)[:120])
    walk(m)
