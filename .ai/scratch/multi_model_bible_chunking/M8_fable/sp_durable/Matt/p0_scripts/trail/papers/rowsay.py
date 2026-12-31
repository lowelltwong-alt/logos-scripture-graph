"""rowsay.py ROWS WIDTH TERM...   every row text holding TERM (case ignored), all fields, with the place."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
def walk(v, p=""):
    if isinstance(v, str): yield p, v
    elif isinstance(v, dict):
        for k, w in v.items(): yield from walk(w, p + "/" + k)
    elif isinstance(v, list):
        for i, w in enumerate(v): yield from walk(w, p + "/" + str(i))
W = int(sys.argv[2]); rows = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8")]
for t in sys.argv[3:]:
    n = 0; out = []
    for r in rows:
        for p, s in walk(r):
            i = s.lower().find(t.lower())
            while i >= 0:
                n += 1; out.append(f"  {r['decision_id'][-3:]}{p[:26]} …{s[max(0,i-W):i+W]}".replace("\n", " ")); i = s.lower().find(t.lower(), i+1)
    print("##", t, n); print("\n".join(out[:14]))
