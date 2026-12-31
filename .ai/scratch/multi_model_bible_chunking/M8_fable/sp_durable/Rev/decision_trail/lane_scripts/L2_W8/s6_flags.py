import json, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W8\work"
rep = json.load(open(OUT + r"\W8_rows.jsonl.validator_report.json", encoding="utf-8"))
print("summary", json.dumps(rep["summary"], ensure_ascii=False)[:600])
for name in ("universals", "register"):
    v = rep[name]
    print("==", name, type(v).__name__, list(v.keys()) if isinstance(v, dict) else len(v))
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, list):
                print("  ", k, "len", len(x))
                c = collections.Counter()
                for it in x:
                    if isinstance(it, dict):
                        c[json.dumps({kk: it[kk] for kk in it if kk in ("rule", "kind", "class", "word", "term", "check", "type", "pattern")}, ensure_ascii=False)] += 1
                for a, b in c.most_common(25): print("      ", b, a)
                for it in x[:4]: print("      eg", json.dumps(it, ensure_ascii=False)[:330])
            else:
                print("  ", k, json.dumps(x, ensure_ascii=False)[:400])
