"""Compare two greek_disagreements files pair by pair (key: verse + word number): decision_id, edge flag, whether the row speaks of the word, the judgment.
usage: cmp_gd.py OLD.json NEW.json"""
import json, sys
a, b = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); A, B = (d.get("pairs") or d.get("disagreements") for d in (a, b))
key = lambda p: (p["verse"], p.get("n") or p.get("word_n") or p["rp"].get("n") or p["rp"]["word"])  # noqa: E731
print("rows", a["rows_sha256"][:12], "->", b["rows_sha256"][:12], "| pairs", len(A), "->", len(B), "| fields", sorted(B[0]))
ia, ib = {key(p): p for p in A}, {key(p): p for p in B}; print("only old", sorted(set(ia) - set(ib)), "only new", sorted(set(ib) - set(ia)))
for k in sorted(set(ia) & set(ib)):
    x, y = ia[k], ib[k]; d = [f for f in sorted(set(x) | set(y)) if x.get(f) != y.get(f)]
    if d: print(k, {f: (str(x.get(f))[:70], str(y.get(f))[:70]) for f in d})
