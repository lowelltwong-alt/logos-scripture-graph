"""Search named pinned files (by key, exact paths) for a regex. Prints key:line and a 170-char slice.
Usage: fnd.py REGEX KEY[,KEY...] [MAXHITS]"""
import re, sys
from k2paths import lines, out_utf8
out_utf8()
rx = re.compile(sys.argv[1])
keys = sys.argv[2].split(",")
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 60
n = 0
for k in keys:
    for i, l in enumerate(lines(k), 1):
        if rx.search(l):
            n += 1
            if n <= mx:
                print("%s:%d\t%s" % (k, i, l.rstrip("\r")[:170]))
print("hits", n)
