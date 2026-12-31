import json, re, sys
lens = json.load(open(sys.argv[2], encoding="utf-8"))
# every layer row in the lens whose book_occurrences src names the extract file
n = tot = other = 0; srcs = {}
def walk(o):
    global n, tot, other
    if isinstance(o, dict):
        bo = o.get("book_occurrences")
        if isinstance(bo, dict):
            for w, v in bo.items():
                if isinstance(v, dict) and "src" in v:
                    tot += 1; srcs[(v.get("tier"), v.get("src"))] = srcs.get((v.get("tier"), v.get("src")), 0) + 1
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(lens)
for k, v in sorted(srcs.items(), key=lambda x: -x[1]): print(v, k)
ex = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
shown = 0
for r in ex:
    if isinstance(r.get("book_occurrences"), dict) and shown < 1:
        shown += 1; print("extract row keys", list(r.keys())[:14]); print(json.dumps({k: r[k] for k in r if k in ("layer", "kind", "record", "lexeme_key", "key", "book_occurrences", "method", "src")}, ensure_ascii=False)[:700])
print("extract rows with book_occurrences:", sum(1 for r in ex if isinstance(r.get("book_occurrences"), dict)))
