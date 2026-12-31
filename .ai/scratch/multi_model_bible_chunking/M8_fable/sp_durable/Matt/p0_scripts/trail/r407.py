"""R40-7 names row 107, which was joined into 106 in the first batch of corrections; the item now names 106 and keeps the old number in a field of its own. No other byte changes.
usage: r407.py ROUTED ROWS OUT"""
import json, sys
raw = open(sys.argv[1], "rb").read().decode("utf-8"); L = raw.split("\n"); ids = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in open(sys.argv[2], encoding="utf-8")}; n = 0
for i, l in enumerate(L):
    if not l.strip(): continue
    x = json.loads(l); gone = [d for d in x["decision_ids"] if d not in ids]
    if not gone: continue
    assert x["id"] == "R40-7" and gone == ["M8-Matt-107"], (x["id"], gone); print("before", x["decision_ids"], x["order"][:300]); assert ids["M8-Matt-106"] == "Matt.16.13-Matt.16.20"
    x["decision_ids"] = list(dict.fromkeys("M8-Matt-106" if d == "M8-Matt-107" else d for d in x["decision_ids"])); x["decision_ids_when_sent_on"] = ["M8-Matt-107"]; x["note"] = "Row M8-Matt-107 (16:17-20) was joined into M8-Matt-106 (16:13-20) after this question was sent on."; L[i] = json.dumps(x, ensure_ascii=False); n += 1
assert n == 1; open(sys.argv[3], "xb").write("\n".join(L).encode("utf-8")); print("changed", n)
