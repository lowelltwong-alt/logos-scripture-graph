"""Print line ranges of one named file: rng.py PATH A-B [C-D ...]; each range at most 120 lines."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
p = sys.argv[1]
lines = open(p, encoding="utf-8", newline="").read().split("\n")
for r in sys.argv[2:]:
    a, b = (int(x) for x in r.split("-"))
    if b - a + 1 > 120:
        sys.exit("range over 120 lines: %s" % r)
    print("=== %s %d-%d" % (p.rsplit("\\", 1)[-1].rsplit("/", 1)[-1], a, b))
    for i in range(a, min(b, len(lines)) + 1):
        print("%d\t%s" % (i, lines[i - 1].rstrip("\r")))
