"""Print a numbered line range (max 120 lines) of one pinned file, by key. Usage: rd.py KEY START END [KEY START END ...]"""
import sys
from k2paths import lines, out_utf8
out_utf8()
a = sys.argv[1:]
total = 0
for i in range(0, len(a), 3):
    k, s, e = a[i], int(a[i + 1]), int(a[i + 2])
    L = lines(k)
    e = min(e, len(L))
    if e - s + 1 > 120:
        e = s + 119
    print("=== %s %d-%d of %d" % (k, s, e, len(L)))
    for n in range(s, e + 1):
        print("%d\t%s" % (n, L[n - 1].rstrip("\r")))
    total += e - s + 1
    if total > 480:
        print("STOP: per-call cap")
        break
