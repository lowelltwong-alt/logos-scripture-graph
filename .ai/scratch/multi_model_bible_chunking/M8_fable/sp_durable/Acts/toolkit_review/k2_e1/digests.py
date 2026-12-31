"""Compare every pinned input's sha256 with the brief's table. Prints mismatches and a count only."""
import hashlib
from k2paths import P, out_utf8
out_utf8()
bad = 0
for k, (p, exp) in P.items():
    with open(p, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if got != exp:
        bad += 1
        print("MISMATCH", k, p, "expected", exp, "got", got)
print("checked", len(P), "mismatches", bad)
