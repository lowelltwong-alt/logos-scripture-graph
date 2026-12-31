import json, sys
A, B = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3])
print("top keys differ:", [k for k in set(A) | set(B) if k != "pairs" and A.get(k) != B.get(k)])
print("pairs", len(A["pairs"]), len(B["pairs"])); [print(a["verse"], "|", a["boundary_rests_on_it"][:60], "->", b["boundary_rests_on_it"][:90]) for a, b in zip(A["pairs"], B["pairs"]) if a != b]
