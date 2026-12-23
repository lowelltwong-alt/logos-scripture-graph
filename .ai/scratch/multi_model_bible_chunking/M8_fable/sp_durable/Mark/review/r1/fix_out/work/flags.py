import json
from collections import Counter
x = json.load(open("before_rows.jsonl.validator_report.json", encoding="utf-8")); y = json.load(open("copy_rows.jsonl.validator_report.json", encoding="utf-8"))
def walk(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, path + (k,))
    elif isinstance(o, list):
        for v in o: yield path, json.dumps(v, ensure_ascii=False, sort_keys=True)
import re
norm = lambda s: re.sub(r'"(line|row|index|n)": \d+', "", s)
X = Counter((p, norm(s)) for p, s in walk(x)); Y = Counter((p, norm(s)) for p, s in walk(y))
print(list(y.keys()))
new = Y - X; old = X - Y; print("new", sum(new.values()), "gone", sum(old.values()))
for (p, s), n in sorted(new.items(), key=lambda t: str(t)): print("+", ".".join(map(str, p))[:50], s[:330])
