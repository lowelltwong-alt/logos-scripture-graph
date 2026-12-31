import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4\work"
a = json.load(open(W + "\\W4_rows.jsonl.validator_report.json", encoding="utf-8"))
b = json.load(open(W + "\\W4_rows_corrected.jsonl.validator_report.json", encoding="utf-8"))
print("top keys", list(b.keys())[:30])
def flat(o, path=""):
    out = []
    if isinstance(o, dict):
        for k, v in o.items():
            out += flat(v, path + "/" + str(k))
    elif isinstance(o, list):
        if o and all(not isinstance(x, (dict, list)) for x in o):
            out.append((path, json.dumps(o, ensure_ascii=False)))
        else:
            for i, v in enumerate(o):
                out += flat(v, path + "[]")
    else:
        out.append((path, json.dumps(o, ensure_ascii=False)))
    return out
from collections import Counter
ca = Counter(flat(a)); cb = Counter(flat(b))
new = cb - ca; gone = ca - cb
print("new", sum(new.values()), "gone", sum(gone.values()))
for (p, v), n in list(new.items())[:60]:
    print("NEW", n, p[-70:], v[:230])
for (p, v), n in list(gone.items())[:25]:
    print("GONE", n, p[-70:], v[:160])
