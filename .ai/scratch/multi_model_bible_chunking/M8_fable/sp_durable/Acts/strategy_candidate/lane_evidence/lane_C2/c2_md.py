"""Lane C2 Stage B: read the pinned candidate md (read-only) through this script.
usage: python -B c2_md.py outline | lines A B | grep PATTERN   (PATTERN is a Python regex; prints line numbers + 160 chars)"""
import sys, re, hashlib
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\strategy_candidate\book_strategy_Acts.a1.md"
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest() == "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"
L = b.decode("utf-8").split("\n")
m = sys.argv[1]
if m == "outline":
    print("lines", len(L), "chars", len(b))
    for i, ln in enumerate(L, 1):
        if ln.startswith("#"):
            print(i, ln[:120])
elif m == "lines":
    a, z = int(sys.argv[2]), int(sys.argv[3])
    for i in range(a, min(z, len(L)) + 1):
        print("%d|%s" % (i, L[i - 1]))
elif m == "grep":
    pat = re.compile(sys.argv[2])
    for i, ln in enumerate(L, 1):
        for mm in pat.finditer(ln):
            s = max(0, mm.start() - 70)
            print("%d|%s" % (i, ln[s:s + 170])); break
