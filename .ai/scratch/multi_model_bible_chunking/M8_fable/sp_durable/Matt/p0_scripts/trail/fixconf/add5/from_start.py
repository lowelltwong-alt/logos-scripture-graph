"""Text of an entry field from a start string, N chars. usage: from_start.py DISPUTES N DEC|FIELD|START ..."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); E = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[1], encoding="utf-8"))["entries"]}; n = int(sys.argv[2])
def get(o, path):
    for m in re.finditer(r"([a-z_]+)|\[(\d+)\]", path): o = o[m.group(1)] if m.group(1) else o[int(m.group(2))]
    return o
for a in sys.argv[3:]:
    d, f, s = a.split("|"); t = get(E[d], f); assert t.count(s) == 1, (a, t.count(s)); print("==", d, f, "|", t[t.index(s):][:n])
