import json, sys
R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
w = next(r for r in R if "parse_decoded" in r); print(json.dumps(w, ensure_ascii=False)[:1900])
k = next(r for r in R if r.get("kind") == "strongs"); print({a: (type(b).__name__, json.dumps(b, ensure_ascii=False)[:160]) for a, b in k.items()})
