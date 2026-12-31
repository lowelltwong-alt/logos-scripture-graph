"""Old and new value of one field of one entry in two disputes files (cut W). usage: field_diff.py OLD NEW DEC FIELD W"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); a, b = ([e for e in json.load(open(p, encoding="utf-8"))["entries"] if e["decision_id"].endswith(sys.argv[3])][0].get(sys.argv[4]) for p in sys.argv[1:3]); w = int(sys.argv[5])
if isinstance(a, dict):
    for k in set(a) | set(b or {}):
        if a.get(k) != (b or {}).get(k): print(k, "| OLD", json.dumps(a.get(k), ensure_ascii=False)[-w:], "\n   | NEW", json.dumps((b or {}).get(k), ensure_ascii=False)[-w:])
else: print("OLD", json.dumps(a, ensure_ascii=False)[-w:], "\nNEW", json.dumps(b, ensure_ascii=False)[-w:])
