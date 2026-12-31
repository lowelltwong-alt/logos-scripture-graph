"""OPEN items of a dispose output, one line each: n, decision, lane, mark, finding_kind, state, verses_named, and the text cut to N chars. usage: open_items2.py DISPOSE.json N [FROM TO]"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); D = json.load(open(sys.argv[1], encoding="utf-8")); n = int(sys.argv[2])
op = [x for x in D if str(x.get("disposition", "")).startswith("OPEN") or x.get("disposition") is None and "OPEN" in json.dumps(x)[:0]]
op = [x for x in D if "OPEN" in str(x.get("disposition", x.get("outcome", "")))]
a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(op))
for i, x in enumerate(op[a:b], a): print(i, x["decision"], x["lane"], x["mark"], x.get("finding_kind"), x.get("state"), x.get("verses_named"), "|", x["text"][:n].replace("\n", " "))
print(len(op), "open;", "keys:", sorted(D[0].keys()))
