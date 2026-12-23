import json, re
from collections import Counter
L = {}
for k, f in (("b", "before_rows.jsonl.validator_report.json"), ("a", "copy_rows.jsonl.validator_report.json")):
    j = json.load(open(f, encoding="utf-8")); c = Counter()
    for m in ("mark_symmetry", "universals", "register", "ngram7", "cap_sweep", "web_quotes", "citation_sweep"):
        def walk(o, p):
            if isinstance(o, dict):
                if "decision_id" in o or "id" in o:
                    d = {x: v for x, v in o.items() if x not in ("file", "line", "row", "index", "offset", "pos", "start", "end", "chunk_index_in_book")}
                    c[m + " " + p + " " + json.dumps(d, ensure_ascii=False, sort_keys=True)[:420]] += 1
                else:
                    for x, v in o.items(): walk(v, p + "." + x)
            elif isinstance(o, list):
                for v in o: walk(v, p)
        walk(j[m], "")
    L[k] = c
n = L["a"] - L["b"]; g = L["b"] - L["a"]
print("new", sum(n.values()), "gone", sum(g.values())); print(Counter(x.split(" ")[0] + x.split(" ")[1] for x in n)); print(Counter(x.split(" ")[0] + x.split(" ")[1] for x in g))
for x in sorted(n): print("+", x[:400])
