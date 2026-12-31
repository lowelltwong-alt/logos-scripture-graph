"""Which entries and fields differ between two disputes.json files, with the count of added characters per field. usage: dis_diff.py OLD NEW"""
import json, sys
a, b = ({e["decision_id"]: e for e in json.load(open(p, encoding="utf-8"))["entries"]} for p in sys.argv[1:3]); out = {}
for d in sorted(set(a) | set(b)):
    for k in sorted(set(a.get(d, {})) | set(b.get(d, {}))):
        x, y = a.get(d, {}).get(k), b.get(d, {}).get(k)
        if x != y: out.setdefault(k, []).append("%s(%+d)" % (d[-3:], len(json.dumps(y, ensure_ascii=False)) - len(json.dumps(x, ensure_ascii=False))))
for k, v in out.items(): print(k, len(v), " ".join(v)[:400])
