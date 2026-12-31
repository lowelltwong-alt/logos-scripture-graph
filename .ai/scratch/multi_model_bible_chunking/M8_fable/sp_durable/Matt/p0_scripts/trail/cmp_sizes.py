"""Do two sizes files agree decision by decision (chars, lines, parts)? usage: cmp_sizes.py A.json B.json"""
import json, sys
a, b = (json.load(open(p, encoding="utf-8"))["per"] for p in sys.argv[1:3]); print("same decisions:", a.keys() == b.keys(), "| differing:", [d for d in a if a[d] != b.get(d)][:5])
