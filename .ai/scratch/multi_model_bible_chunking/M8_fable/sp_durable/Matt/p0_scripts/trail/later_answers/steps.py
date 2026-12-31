import json, sys, glob, re
sys.stdout.reconfigure(encoding="utf-8")
rd = lambda f: [json.loads(x) for x in open(f, encoding="utf-8") if x.strip()]
def ends(f): return {r["span"].split("-")[1][5:] for r in rd(f)}
prev = ends("review/r1/reviewed_rows.jsonl")
for b in range(1, 10):
    n = glob.glob(f"review/r1/rows_fixed.b{b}.jsonl") + (glob.glob("review/r1/rows_fixed.jsonl") if b == 1 else [])
    if not n: print(b, "no file"); continue
    e = ends(n[0]); print(b, n[0], len(e), "gone", sorted(prev - e), "new", sorted(e - prev)); prev = e
d = json.load(open("review/r1/FIX_LIST.b1-b9.json", encoding="utf-8"))
print(type(d).__name__, list(d)[:12] if isinstance(d, dict) else len(d))
its = d["items"] if isinstance(d, dict) and "items" in d else d
print(list(its[0])); 
for i, it in enumerate(its):
    s = json.dumps(it, ensure_ascii=False)
    if any(k in str(it.get("kind", "")).lower() for k in ("bound", "merge", "split", "move", "edge", "join")): print(i, {k: (str(v)[:70]) for k, v in it.items() if k in ("id", "item", "rows", "kind", "source", "ruling", "finding", "asked_by")})
